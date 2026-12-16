"""Fill {{ hw.* }} placeholders in the docs from hardware.toml and parts.csv.

The guides never spell out the version, the Onshape link or a download URL
themselves, so bumping hardware.toml updates every page with it.

{{ hw.stl_url("Extras/clip.stl") }} is the download link of one STL, named by
its `file` in hardware.toml.
"""

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
import manifest as mf  # noqa: E402

PLACEHOLDER = re.compile(r"\{\{\s*hw\.(\w+)(?:\(\"([^\"]+)\"\))?\s*\}\}")


def _cell(text: str) -> str:
    return text.replace("|", "\\|").strip()


def parts_table() -> str:
    _, rows = mf.read_parts()
    lines = ["| Part | Anchors | Gripper | Total | Alternative | Note |", "|---|---|---|---|---|---|"]
    for r in rows:
        cells = (r["name"], r["anchors qty"], r["gripper qty"], mf.total_qty(r), r["alternative"], r["note"])
        lines.append("| " + " | ".join(_cell(c) for c in cells) + " |")
    return "\n".join(lines)


def print_table(m: dict) -> str:
    lines = ["| Part | Qty | File |", "|---|---|---|"]
    for s in m["stl"]:
        # Configurations of one part share its Onshape name; the file name tells them apart.
        name = Path(s["file"]).stem
        qty = f"{s['qty']} (optional)" if s.get("optional") else str(s["qty"])
        lines.append(f"| {_cell(name)} | {qty} | [{_cell(s['file'])}]({mf.stl_url(m, s['file'])}) |")
    return "\n".join(lines)


def values(m: dict) -> dict:
    bambu = next((p["file"] for p in m.get("print_file", []) if p["file"].endswith("stringman_bambu.3mf")), None)
    return {
        "name": mf.display_name(m),
        "version": m["hardware"]["version"],
        "tag": mf.tag(m),
        "status": m["hardware"]["status"],
        "onshape_url": mf.onshape_url(m),
        "release_url": mf.release_url(m),
        "stls_url": mf.asset_url(m, mf.stl_zip_name(m)),
        "step_url": mf.asset_url(m, mf.step_zip_name(m)),
        "bambu_url": mf.asset_url(m, mf.print_asset_name(m, bambu)) if bambu else mf.release_url(m),
        "pcbs_url": mf.pcbs_url(m),
        "nf_robot_min": m["firmware"]["nf_robot_min"],
        "parts_table": parts_table(),
        "print_table": print_table(m),
    }


def on_page_markdown(markdown, page, config, files):
    m = mf.load()
    v = values(m)
    stls = {s["file"] for s in m["stl"]}

    def replace(match):
        key, arg = match.groups()
        if key == "stl_url" and arg:
            if arg not in stls:
                raise KeyError(f"{page.file.src_path}: {arg!r} is not an [[stl]] file in hardware.toml")
            return mf.stl_url(m, arg)
        if key not in v:
            raise KeyError(f"{page.file.src_path}: unknown placeholder hw.{key}; known: {', '.join(sorted(v))}")
        return v[key]

    return PLACEHOLDER.sub(replace, markdown)
