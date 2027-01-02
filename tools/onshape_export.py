#!/usr/bin/env python3
"""Export cad/ from the Onshape version named in hardware.toml.

    export ONSHAPE_ACCESS_KEY=... ONSHAPE_SECRET_KEY=...   # from dev-portal.onshape.com
    python tools/onshape_export.py --list      # tabs, parts and configuration inputs in that version
    python tools/onshape_export.py --dry-run   # match every [[stl]] and [[step]] to Onshape, download nothing
    python tools/onshape_export.py             # update cad/stl/ and cad/step/, write cad/export.json
    python tools/onshape_export.py --all       # the same, but download unchanged files too

Only ever exports from a version (/v/), never a workspace, so the files can't
pick up edits made after the version was created. Each file comes from one
part studio listed under [studio] in hardware.toml, in the configuration its
entry gives. cad/export.json records the version and each file's checksum;
tools/check.py refuses files that don't match.

Onshape plans have a yearly API request quota, so STLs are downloaded as one
zip per part studio and configuration. --no-step skips the STEP files, which
need several requests each.

Files are kept, not downloaded again, when neither their part studio nor their
entry in hardware.toml changed since they were exported. Onshape only reports
changes per tab, so a change to one part downloads every STL from its studio.
A STEP is still kept if every part in it has an STL that came back identical.
"""

import argparse
import hashlib
import io
import json
import os
import shutil
import sys
import tempfile
import time
import zipfile
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlparse

import requests

sys.path.insert(0, str(Path(__file__).resolve().parent))
import manifest as mf  # noqa: E402

API = "https://cad.onshape.com/api"


class Onshape:
    def __init__(self):
        access = os.environ.get("ONSHAPE_ACCESS_KEY")
        secret = os.environ.get("ONSHAPE_SECRET_KEY")
        if not access or not secret:
            sys.exit("Set ONSHAPE_ACCESS_KEY and ONSHAPE_SECRET_KEY (API keys from dev-portal.onshape.com).")
        self.session = requests.Session()
        self.auth = (access, secret)
        self.requests = 0

    def request(self, method: str, url: str, **kwargs) -> requests.Response:
        if not url.startswith("http"):
            url = API + url
        # Exports answer with a redirect to the file. Follow it by hand so the
        # credentials go along only to Onshape's own hosts.
        for _ in range(5):
            host = urlparse(url).hostname or ""
            auth = self.auth if host == "onshape.com" or host.endswith(".onshape.com") else None
            for attempt in range(6):
                self.requests += 1
                r = self.session.request(method, url, auth=auth, allow_redirects=False, timeout=300, **kwargs)
                if r.status_code != 429:
                    break
                # Onshape limits bursts of requests; wait as long as it asks, or back off.
                retry_after = r.headers.get("Retry-After", "")
                wait = int(retry_after) if retry_after.isdigit() else 15 * 2 ** attempt
                if wait > 600:
                    sys.exit(f"Onshape rate limit: asked to wait {wait} s. Try again later.")
                print(f"Onshape rate limit reached, waiting {wait} s", file=sys.stderr)
                time.sleep(wait)
            if r.status_code in (301, 302, 303, 307, 308):
                url = r.headers["Location"]
                if r.status_code == 303:
                    method, kwargs = "GET", {}
                continue
            if not r.ok:
                sys.exit(f"Onshape API {method} {url} failed: {r.status_code} {r.text[:500]}")
            return r
        sys.exit(f"Too many redirects from {url}")

    def json(self, method: str, url: str, **kwargs):
        return self.request(method, url, headers={"Accept": "application/json"}, **kwargs).json()


def version_path(m: dict) -> str:
    o = m["onshape"]
    return f"/d/{o['document_id']}/v/{o['version_id']}"


def check_version_name(api: Onshape, m: dict, allow_mismatch: bool):
    o = m["onshape"]
    version = api.json("GET", f"/documents/d/{o['document_id']}/versions/{o['version_id']}")
    name, want = version.get("name"), mf.expected_version_name(m)
    print(f"Onshape version {o['version_id']} is named {name!r} (created {version.get('createdAt', '?')})")
    if name != want:
        msg = (f"Onshape version is named {name!r}, but hardware.toml expects {want!r} "
               "(onshape.version_name, or the tag if that's unset).")
        if not allow_mismatch:
            sys.exit(msg + " Wrong version id? Otherwise --allow-name-mismatch.")
        print("warning: " + msg, file=sys.stderr)


def _message(obj: dict) -> dict:
    """Onshape wraps typed JSON objects as {"btType": ..., "message": {...}}; accept either form."""
    return obj.get("message", obj) if isinstance(obj, dict) else {}


def configuration_parameters(api: Onshape, m: dict, element_id: str) -> list[dict]:
    data = api.json("GET", f"/partstudios{version_path(m)}/e/{element_id}/configuration")
    return data.get("configurationParameters", [])


def configuration_inputs(api: Onshape, m: dict, element_id: str) -> list[str]:
    """One line per configuration input: its id, name and the option ids to use in hardware.toml."""
    lines = []
    for raw in configuration_parameters(api, m, element_id):
        p = _message(raw)
        options = [_message(o) for o in p.get("options", [])]
        if options:
            values = ", ".join(f"{o.get('option')} ({o.get('optionName')})" for o in options)
        else:
            values = f"{raw.get('btType', '?')}, not a list"
        lines.append(f"{p.get('parameterId')} \"{p.get('parameterName')}\": {values}")
    return lines


def parts_in(api: Onshape, m: dict, element_id: str, configuration: str = "") -> list[dict]:
    params = {"configuration": configuration} if configuration else {}
    return api.json("GET", f"/parts{version_path(m)}/e/{element_id}", params=params)


def list_contents(api: Onshape, m: dict):
    elements = api.json("GET", f"/documents{version_path(m)}/elements")
    known = {st["element_id"]: key for key, st in m.get("studio", {}).items()}
    for e in elements:
        key = known.get(e["id"])
        label = f"  [studio.{key}]" if key else ""
        print(f"{e['id']}  {e.get('elementType', ''):<12} {e['name']}{label}")
        if e.get("elementType") != "PARTSTUDIO":
            continue
        for line in configuration_inputs(api, m, e["id"]):
            print(f"    configuration {line}")
        for p in sorted(parts_in(api, m, e["id"]), key=lambda p: p["name"]):
            print(f"    part {p['partId']:<8} {p['name']}")


def studio_element(m: dict, entry: dict, problems: list[str]) -> str | None:
    key = entry.get("studio")
    eid = m.get("studio", {}).get(key, {}).get("element_id")
    if not mf.is_set(key) or not mf.is_set(eid):
        problems.append(f"{entry['file']}: set its studio, and that studio's element_id (see --list)")
        return None
    if entry.get("configuration") == "TODO":
        problems.append(f"{entry['file']}: configuration is still TODO")
        return None
    return eid


def element_microversions(api: Onshape, m: dict) -> dict[str, str | None]:
    """Every tab in the version, with the id of the last change made to it."""
    elements = api.json("GET", f"/documents{version_path(m)}/elements")
    return {e["id"]: e.get("microversionId") for e in elements}


def fingerprint(m: dict, entry: dict, microversions: dict[str, str | None]) -> str | None:
    """Identifies everything that decides an exported file's contents; None if that isn't known."""
    eid = m.get("studio", {}).get(entry.get("studio"), {}).get("element_id")
    if not microversions.get(eid):
        return None
    source = {k: entry.get(k) for k in ("part", "parts", "configuration", "configuration_name", "copies")}
    source |= {"document": m["onshape"]["document_id"], "element": eid, "microversion": microversions[eid]}
    if entry["file"].endswith(".stl"):
        source["tolerances"] = [m["onshape"]["stl_angle_tolerance"], m["onshape"]["stl_chord_tolerance"]]
    return hashlib.sha256(json.dumps(source, sort_keys=True).encode()).hexdigest()


def intact_sources() -> dict[str, str]:
    """The recorded fingerprint of each file in cad/ that is still exactly as exported."""
    if not mf.EXPORT_RECORD.exists():
        return {}
    record = json.loads(mf.EXPORT_RECORD.read_text())
    sources = {}
    for rel, source in record.get("sources", {}).items():
        path = mf.ROOT / "cad" / rel
        if path.is_file() and sha256(path) == record["files"].get(rel):
            sources[rel] = source
    return sources


def step_parts_digest(m: dict, step: dict, stl_dir: Path) -> str | None:
    """Identifies the shapes in a STEP by the STLs of its parts; None if they don't cover all of it."""
    digests = []
    for name in step.get("parts", []):
        stls = [s for s in m["stl"] if (s["studio"], s["part"]) == (step["studio"], name)
                and s.get("configuration", "") == step.get("configuration", "")
                and "configuration_name" not in s and "copies" not in s]  # only one copy gets an STL
        if not stls:
            return None
        digests.append(sha256(stl_dir / stls[0]["file"]))
    return hashlib.sha256(json.dumps([step["parts"], digests]).encode()).hexdigest() if digests else None


def intact_step_parts() -> dict[str, str]:
    """The recorded step_parts_digest of each STEP in cad/ that is still exactly as exported."""
    if not mf.EXPORT_RECORD.exists():
        return {}
    record = json.loads(mf.EXPORT_RECORD.read_text())
    return {rel: digest for rel, digest in record.get("step_parts", {}).items()
            if (mf.ROOT / "cad" / rel).is_file() and sha256(mf.ROOT / "cad" / rel) == record["files"].get(rel)}


def check_rollback(api: Onshape, m: dict, used: set[str], tabs: set[str], problems: list[str]) -> set[str]:
    """Versions freeze each part studio's rollback bar, and exports can't override it.

    Features below the bar would be silently missing, so refuse to export them.
    Returns the studios whose features refer to another tab (a derived part, a
    custom feature): those can change without their own tab changing.
    """
    linked = set()
    for key, st in m.get("studio", {}).items():
        if key not in used or not mf.is_set(st.get("element_id")):
            continue
        data = api.json("GET", f"/partstudios{version_path(m)}/e/{st['element_id']}/features",
                        params={"noSketchGeometry": "true"})
        at, total = data["rollbackIndex"], len(data["features"])
        if 0 <= at < total:
            problems.append(f"studio {key!r} is rolled back to feature {at} of {total} in this Onshape version. "
                            "Roll it to the end, create a new version and use that version's id")
        text = json.dumps(data)
        if any(tab in text for tab in tabs - {st["element_id"]}):
            linked.add(key)
    return linked


def resolve(api: Onshape, m: dict, stl_entries: list[dict], step_entries: list[dict],
            tabs: set[str]) -> tuple[list[dict], list[dict], set[str]]:
    """Find the Onshape part(s) for the given [[stl]] and [[step]] entries; stop on anything missing or ambiguous.

    Also returns the studios that depend on other tabs (see check_rollback).
    """
    cache: dict[tuple[str, str], list] = {}
    problems: list[str] = []
    linked = check_rollback(api, m, {e.get("studio") for e in stl_entries + step_entries}, tabs, problems)
    copies = {(s["studio"], s["part"]): s["copies"] for s in m["stl"] if "copies" in s}

    def lookup(eid: str, config: str) -> list:
        if (eid, config) not in cache:
            cache[(eid, config)] = parts_in(api, m, eid, config)
        return cache[(eid, config)]

    def find(entry: dict, eid: str, name: str) -> list[str]:
        """The ids of every copy of a part; empty, with a problem noted, if the count is wrong."""
        matches = [p for p in lookup(eid, entry.get("configuration", "")) if p["name"] == name]
        if len(matches) == copies.get((entry["studio"], name), 1):
            return [p["partId"] for p in matches]
        where = f"studio {entry['studio']!r}" + (f", configuration {entry['configuration']}" if entry.get("configuration") else "")
        problems.append(f"{entry['file']}: {len(matches) or 'no'} parts named {name!r} in {where}")
        return []

    stls = []
    configurations = {}
    for s in stl_entries:
        eid = studio_element(m, s, problems)
        if eid and (label := s.get("configuration_name")):
            if eid not in configurations:
                options = {}
                for raw in configuration_parameters(api, m, eid):
                    param = _message(raw)
                    for option in param.get("options", []):
                        item = _message(option)
                        name = item["optionName"].casefold()
                        value = f"{param['parameterId']}={item['option']}"
                        options.setdefault(name, []).append(value)
                configurations[eid] = options
            matches = configurations[eid].get(label.casefold(), [])
            if len(matches) != 1:
                problems.append(f"{s['file']}: expected one configuration named {label!r}, found {len(matches)}")
                continue
            s = {**s, "configuration": matches[0]}
        if eid and (ids := find(s, eid, s["part"])):
            stls.append({**s, "element_id": eid, "part_id": ids[0]})  # copies are identical: print one file

    steps = []
    for s in step_entries:
        eid = studio_element(m, s, problems)
        if not eid:
            continue
        if "parts" in s:
            found = [find(s, eid, name) for name in s["parts"]]
            if not all(found):
                continue
            ids = [pid for copies_of_part in found for pid in copies_of_part]  # a STEP shows every copy in place
        else:
            ids = [p["partId"] for p in lookup(eid, s.get("configuration", ""))]
        steps.append({**s, "element_id": eid, "part_ids": ids})

    if problems:
        sys.exit("Couldn't match hardware.toml to Onshape:\n  " + "\n  ".join(problems))
    return stls, steps, linked


def stl_groups(stls: list[dict]) -> list[list[dict]]:
    """Entries that one request can export: same part studio, same configuration."""
    groups: dict[tuple[str, str], list[dict]] = {}
    for s in stls:
        groups.setdefault((s["element_id"], s.get("configuration", "")), []).append(s)
    return list(groups.values())


def export_stls(api: Onshape, m: dict, group: list[dict], dest: Path):
    params = {
        "partIds": ",".join(dict.fromkeys(p["part_id"] for p in group)),
        "mode": "binary",
        "units": "millimeter",
        "grouping": "false",  # a zip with one STL per part
        "angleTolerance": m["onshape"]["stl_angle_tolerance"],
        "chordTolerance": m["onshape"]["stl_chord_tolerance"],
    }
    if group[0].get("configuration"):
        params["configuration"] = group[0]["configuration"]
    r = api.request("GET", f"/partstudios{version_path(m)}/e/{group[0]['element_id']}/stl", params=params)
    for part, data in split_stls(r.content, group):
        path = dest / part["file"]
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)


def split_stls(content: bytes, group: list[dict]) -> list[tuple[dict, bytes]]:
    """Pair each entry with its STL. Files in the zip are named "<tab name> - <part name>.stl"."""
    if not content.startswith(b"PK"):
        if len({p["part_id"] for p in group}) != 1:
            sys.exit("Expected a zip of STLs from Onshape, got a single file")
        return [(p, content) for p in group]
    result = []
    with zipfile.ZipFile(io.BytesIO(content)) as z:
        names = z.namelist()
        for p in group:
            matches = [n for n in names if n.endswith(f" - {p['part']}.stl")]
            if len(matches) != 1:
                sys.exit(f"{p['file']}: {len(matches) or 'no'} files for part {p['part']!r} in Onshape's zip: {names}")
            result.append((p, z.read(matches[0])))
    return result


def export_step(api: Onshape, m: dict, step: dict, dest: Path):
    body = {"formatName": "STEP", "storeInDocument": False, "partIds": ",".join(step["part_ids"])}
    if step.get("configuration"):
        body["configuration"] = step["configuration"]
    job = api.json("POST", f"/partstudios{version_path(m)}/e/{step['element_id']}/translations", json=body)
    deadline = time.monotonic() + 30 * 60
    wait = 10
    while job.get("requestState") == "ACTIVE":
        if time.monotonic() > deadline:
            sys.exit(f"STEP translation {job['id']} still running after 30 minutes")
        time.sleep(wait)
        wait = min(wait * 2, 60)
        job = api.json("GET", f"/translations/{job['id']}")
    if job.get("requestState") != "DONE":
        sys.exit(f"STEP translation of {step['file']} failed: {job.get('failureReason') or job.get('requestState')}")
    doc = m["onshape"]["document_id"]
    r = api.request("GET", f"/documents/d/{doc}/externaldata/{job['resultExternalDataIds'][0]}")
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_bytes(r.content)


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--list", action="store_true", help="list tabs, parts and configurations, then stop")
    parser.add_argument("--dry-run", action="store_true", help="match parts without downloading")
    parser.add_argument("--all", action="store_true", help="download every file, even if its studio hasn't changed")
    parser.add_argument("--no-step", action="store_true", help="skip STEP exports (keeps the current ones)")
    parser.add_argument("--allow-name-mismatch", action="store_true",
                        help="export even if the Onshape version's name isn't what hardware.toml expects")
    args = parser.parse_args()

    m = mf.load()
    api = Onshape()
    check_version_name(api, m, args.allow_name_mismatch or args.list)
    if args.list:
        list_contents(api, m)
        return

    microversions = element_microversions(api, m)
    recorded = intact_sources()
    sources = {}  # for the new record: each file's path under cad/ and its fingerprint
    kept = []
    wanted = {"stl": [], "step": []}
    for kind in wanted:
        for entry in m.get(kind, []):
            rel = f"{kind}/{entry['file']}"
            source = fingerprint(m, entry, microversions)
            if source and recorded.get(rel) == source and not args.all:
                kept.append(rel)
                sources[rel] = source
            elif kind == "step" and args.no_step:
                # The old file stays. Keep its old fingerprint too, so a later run sees it's out of date.
                if rel in recorded:
                    sources[rel] = recorded[rel]
            else:
                wanted[kind].append(entry)
                sources[rel] = source

    stls, steps, linked = resolve(api, m, wanted["stl"], wanted["step"], set(microversions))
    for kind, entries in wanted.items():
        for entry in entries:
            rel = f"{kind}/{entry['file']}"
            if entry["studio"] in linked or not sources[rel]:
                del sources[rel]  # can't tell when it changes: download it every time
    for key in sorted(linked):
        print(f"Studio {key!r} uses other tabs, so its files are downloaded every time.")
    print(f"Matched {len(stls)} STLs and {len(steps)} STEPs to download; {len(kept)} files are unchanged.")
    if args.dry_run:
        for rel in kept:
            print(f"  keep cad/{rel}")
        for p in stls:
            print(f"  stl  {p['studio']:<10} {p['part_id']:<8} {p.get('configuration', '') or '(default)'} -> cad/stl/{p['file']}")
        for s in steps:
            print(f"  step {s['studio']:<10} {len(s['part_ids'])} parts {s.get('configuration', '') or '(default)'} -> cad/step/{s['file']}")
        print(f"Used {api.requests} requests.")
        return

    # Build the new cad/ beside the old one and swap it in at the end, so a
    # failed export leaves the previous files and record untouched.
    with tempfile.TemporaryDirectory(dir=mf.ROOT / "cad") as tmp:
        tmp = Path(tmp)
        for rel in kept:
            (tmp / rel).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(mf.ROOT / "cad" / rel, tmp / rel)
        groups = stl_groups(stls)
        for n, group in enumerate(groups, start=1):
            config = group[0].get("configuration") or "default configuration"
            print(f"[STL {n}/{len(groups)}] {group[0]['studio']}, {config}: {len(group)} parts")
            export_stls(api, m, group, tmp / "stl")
        horn_dir = tmp / "stl" / "Gripper" / "Horn mounts"
        if horn_dir.exists():
            (horn_dir / "README.txt").write_text(
                "Use these five parts together only when mounting both servo gears on horns.\n"
                "If you have the splined resin gears, use the standard Gripper parts instead.\n"
                "FDM print the finger drive gear and wrist servo helical gear in PCTG with\n"
                "3 walls and 100% infill. Use a 265 C nozzle for the finger drive gear.\n"
                "Print the matching motor bracket, back plate and mechanism lid with the\n"
                "default settings in the print guide. Print one of each part.\n"
            )
        step_parts = intact_step_parts()  # carried over for every STEP that isn't replaced below
        if args.no_step:
            if mf.STEP_DIR.exists():
                shutil.copytree(mf.STEP_DIR, tmp / "step", dirs_exist_ok=True)
        else:
            for n, s in enumerate(steps, start=1):
                rel = f"step/{s['file']}"
                digest = step_parts_digest(m, s, tmp / "stl")
                if digest and step_parts.get(rel) == digest and not args.all:
                    print(f"[STEP {n}/{len(steps)}] {s['file']}: its parts are unchanged, keeping it")
                    (tmp / rel).parent.mkdir(parents=True, exist_ok=True)
                    shutil.copy2(mf.ROOT / "cad" / rel, tmp / rel)
                    continue
                step_parts.pop(rel, None)
                if digest:
                    step_parts[rel] = digest
                print(f"[STEP {n}/{len(steps)}] {s['file']} (Onshape translates these in the background; can take minutes)")
                export_step(api, m, s, tmp / "step" / s["file"])

        record = {
            "document_id": m["onshape"]["document_id"],
            "version_id": m["onshape"]["version_id"],
            "tag": mf.tag(m),
            "exported_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
            "files": {
                f.relative_to(tmp).as_posix(): sha256(f)
                for f in sorted(tmp.rglob("*")) if f.is_file()
            },
            # What each file was made from, so the next export can skip unchanged ones.
            "sources": dict(sorted(sources.items())),
            "step_parts": {rel: d for rel, d in sorted(step_parts.items()) if (tmp / rel).exists()},
        }
        for name in ("stl", "step"):
            shutil.rmtree(mf.ROOT / "cad" / name, ignore_errors=True)
            if (tmp / name).exists():
                shutil.move(tmp / name, mf.ROOT / "cad" / name)
        mf.EXPORT_RECORD.write_text(json.dumps(record, indent=2) + "\n")
    print(f"Wrote {len(record['files'])} files and cad/export.json. Review with `git status`, then run tools/check.py.")
    print(f"Used {api.requests} requests.")


if __name__ == "__main__":
    main()
