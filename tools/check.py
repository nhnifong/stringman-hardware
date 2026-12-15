#!/usr/bin/env python3
"""Check that this tree is a consistent hardware version.

    python tools/check.py                    # what CI runs on every push
    python tools/check.py --tag arpeggio-1.0 # what CI runs on a release tag

Files that Git LFS hasn't downloaded are checked by the checksum in their
pointer. Only --tag for a hardware release needs the real files, to package them.

Always checked: the manifest's fields, parts.csv, and that any exported CAD
files match the export record. With --tag, or once hardware.toml says
status = "released": no TODOs left, the tag matches the manifest, and every
STL, STEP and print file is present and was exported from the
manifest's Onshape version.

With hardware.docs_patch set, also checks that nothing but the docs changed
since the hardware version's own tag.
"""

import argparse
import hashlib
import json
import re
import subprocess
import sys
import tomllib
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import manifest as mf  # noqa: E402

ID_PATTERN = re.compile(r"^[a-z0-9][a-z0-9.-]*$")
VERSION_PATTERN = re.compile(r"^\d+\.\d+$")


def lfs_oid(path: Path) -> str | None:
    """The sha256 in a Git LFS pointer, when the real file hasn't been downloaded."""
    with open(path, "rb") as f:
        head = f.read(200)
    if not head.startswith(b"version https://git-lfs"):
        return None
    match = re.search(rb"^oid sha256:([0-9a-f]{64})$", head, re.M)
    return match.group(1).decode() if match else None


def sha256(path: Path) -> str:
    if oid := lfs_oid(path):
        return oid
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def find_todos(value, where="") -> list[str]:
    if isinstance(value, dict):
        return [t for k, v in value.items() for t in find_todos(v, f"{where}.{k}" if where else k)]
    if isinstance(value, list):
        return [t for i, v in enumerate(value) for t in find_todos(v, f"{where}[{i}]")]
    return [where] if value == "TODO" else []


def check_manifest(m: dict, release: bool) -> list[str]:
    problems = []
    hw = m.get("hardware", {})
    if not re.fullmatch(r"[a-z]+", hw.get("family", "")):
        problems.append("hardware.family must be a lowercase word, e.g. arpeggio")
    if not VERSION_PATTERN.match(str(hw.get("version", ""))):
        problems.append('hardware.version must look like "1.0" (a string, major.minor)')
    patch = hw.get("docs_patch", 0)
    if type(patch) is not int or patch < 0:
        problems.append("hardware.docs_patch must be 0 or a positive integer")
    if hw.get("status") not in ("draft", "released"):
        problems.append('hardware.status must be "draft" or "released"')
    for key in ("document_id", "version_id"):
        if not re.fullmatch(r"[0-9a-f]{24}", m.get("onshape", {}).get(key, "")):
            problems.append(f"onshape.{key} must be a 24-character Onshape id")
    for key in ("stl_angle_tolerance", "stl_chord_tolerance"):
        value = m.get("onshape", {}).get(key)
        if not isinstance(value, (int, float)) or value <= 0:
            problems.append(f"onshape.{key} must be a positive number")

    studios = m.get("studio", {})
    for key, st in studios.items():
        eid = st.get("element_id", "")
        if eid != "TODO" and not re.fullmatch(r"[0-9a-f]{24}", eid):
            problems.append(f"studio.{key}.element_id must be a 24-character Onshape id")

    def check_entries(kind: str, suffix: str):
        entries = m.get(kind, [])
        seen = set()
        for e in entries:
            f = e.get("file", "")
            if not f.endswith(suffix):
                problems.append(f"{kind} {f!r}: file must end in {suffix}")
            if f in seen:
                problems.append(f"{kind} {f!r} is listed twice")
            seen.add(f)
            st = e.get("studio")
            if not st:
                problems.append(f"{kind} {f!r}: every entry needs a studio")
            elif st != "TODO" and st not in studios:
                problems.append(f"{kind} {f!r}: studio {st!r} is not defined under [studio]")
        return entries

    if not check_entries("stl", ".stl"):
        problems.append("no [[stl]] entries")
    for s in m.get("stl", []):
        if not s.get("part"):
            problems.append(f"stl {s.get('file')!r} has no part name")
        if not isinstance(s.get("qty"), int) or s["qty"] < 1:
            problems.append(f"stl {s.get('file')!r}: qty must be a positive integer")
    check_entries("step", ".step")
    for s in m.get("step", []):
        if "parts" in s and not (isinstance(s["parts"], list) and s["parts"]):
            problems.append(f"step {s.get('file')!r}: parts must be a non-empty list of part names")

    if release:
        problems += [f"{where} is still TODO" for where in find_todos(m)]
    return problems


def check_parts() -> list[str]:
    problems = []
    columns, rows = mf.read_parts()
    if columns != mf.PARTS_COLUMNS:
        return [f"parts.csv columns must be exactly {mf.PARTS_COLUMNS}, found {columns}"]
    ids = set()
    for n, r in enumerate(rows, start=2):
        pid = r["id"]
        if not ID_PATTERN.match(pid):
            problems.append(f"parts.csv line {n}: id {pid!r} must be lowercase letters, digits, '.' and '-'")
        if pid in ids:
            problems.append(f"parts.csv line {n}: id {pid!r} is used twice")
        ids.add(pid)
        if not r["name"].strip():
            problems.append(f"parts.csv line {n}: no name")
        try:
            total = float(r["quantity"])
        except ValueError:
            problems.append(f"parts.csv line {n} ({pid}): quantity {r['quantity']!r} is not a number")
            continue
        split = [r["anchors qty"], r["gripper qty"]]
        if any(split):
            try:
                if sum(float(x) for x in split if x) != total:
                    problems.append(f"parts.csv line {n} ({pid}): anchors + gripper qty != quantity")
            except ValueError:
                problems.append(f"parts.csv line {n} ({pid}): anchors/gripper qty must be numbers")
    return problems


def check_docs_only(m: dict) -> list[str]:
    """A docs-only release must describe exactly the hardware its version was tagged with."""
    base = mf.tag(m)

    def git(*args: str) -> subprocess.CompletedProcess:
        return subprocess.run(["git", "-C", str(mf.ROOT), *args], capture_output=True, text=True)

    tagged = git("show", f"refs/tags/{base}:hardware.toml")
    if tagged.returncode:
        return [f"hardware.docs_patch is set, but there's no tag {base} to compare with (run git fetch --tags)"]

    problems = []
    diff = git("diff", "--name-only", f"refs/tags/{base}", "--", "cad", "print", "parts.csv")
    if diff.returncode:
        return [f"couldn't compare with {base}: {diff.stderr.strip()}"]
    for path in diff.stdout.splitlines():
        problems.append(f"{path} changed since {base}: that needs a new hardware version, not a docs_patch")

    def hardware_only(manifest: dict) -> dict:
        hw = {k: v for k, v in manifest["hardware"].items() if k not in ("docs_patch", "status")}
        return {**manifest, "hardware": hw}

    if hardware_only(tomllib.loads(tagged.stdout)) != hardware_only(m):
        problems.append(f"hardware.toml changed since {base}: that needs a new hardware version, not a docs_patch")
    return problems


def check_cad(m: dict, release: bool, need_files: bool) -> list[str]:
    """Exported files must be exactly what the export record says, from the manifest's version."""
    problems = []
    listed = {s["file"] for s in m.get("stl", [])}
    present = {p.relative_to(mf.STL_DIR).as_posix() for p in mf.STL_DIR.rglob("*.stl")}
    for extra in sorted(present - listed):
        problems.append(f"cad/stl/{extra} is not in hardware.toml (re-run the export)")

    steps_listed = {s["file"] for s in m.get("step", [])}
    steps_present = {p.relative_to(mf.STEP_DIR).as_posix() for p in mf.STEP_DIR.rglob("*.step")}
    for extra in sorted(steps_present - steps_listed):
        problems.append(f"cad/step/{extra} is not in hardware.toml (re-run the export)")
    present_all = {f"stl/{f}" for f in present} | {f"step/{f}" for f in steps_present}
    if release:
        for missing in sorted(listed - present):
            problems.append(f"cad/stl/{missing} is missing (run tools/onshape_export.py)")
        for missing in sorted(steps_listed - steps_present):
            problems.append(f"cad/step/{missing} is missing (run tools/onshape_export.py)")
        for p in m.get("print_file", []):
            if not (mf.ROOT / p["file"]).exists():
                problems.append(f"{p['file']} is missing")
    if need_files:
        paths = [mf.ROOT / "cad" / f for f in present_all] + [mf.ROOT / p["file"] for p in m.get("print_file", [])]
        for path in sorted(p for p in paths if p.exists() and lfs_oid(p)):
            problems.append(f"{path.relative_to(mf.ROOT)} is a Git LFS pointer, not the file (run git lfs pull)")

    if not mf.EXPORT_RECORD.exists():
        if present_all or release:
            problems.append("cad/export.json is missing: export with tools/onshape_export.py, not by hand")
        return problems

    record = json.loads(mf.EXPORT_RECORD.read_text())
    o = m["onshape"]
    if (record.get("document_id"), record.get("version_id")) != (o["document_id"], o["version_id"]):
        problems.append(
            f"cad/ was exported from Onshape version {record.get('version_id')}, "
            f"but hardware.toml names {o['version_id']}: re-run the export"
        )
    for rel, digest in record.get("files", {}).items():
        path = mf.ROOT / "cad" / rel
        if not path.exists():
            problems.append(f"cad/{rel} is in export.json but missing")
        elif sha256(path) != digest:
            problems.append(f"cad/{rel} was changed after export: re-export instead of editing it")
    recorded = set(record.get("files", {}))
    for rel in sorted(present_all):
        if rel not in recorded:
            problems.append(f"cad/{rel} is not in export.json")
    return problems


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--tag", help="the git tag being released; must match hardware.toml")
    args = parser.parse_args()

    m = mf.load()
    release = bool(args.tag) or m.get("hardware", {}).get("status") == "released"
    problems = check_manifest(m, release)
    if args.tag and not problems and args.tag != mf.release_tag(m):
        problems.append(f"tag {args.tag!r} does not match hardware.toml, which says {mf.release_tag(m)!r}")
    if args.tag and m["hardware"].get("status") != "released":
        problems.append('tagging a release: set hardware.status = "released" first')
    manifest_ok = not problems
    problems += check_parts()
    if manifest_ok:
        problems += check_cad(m, release, need_files=bool(args.tag) and not mf.docs_patch(m))
        if mf.docs_patch(m):
            problems += check_docs_only(m)

    for p in problems:
        print(f"error: {p}", file=sys.stderr)
    if not problems:
        mode = "release" if release else "draft"
        print(f"{mf.release_tag(m)}: ok ({mode} checks)")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
