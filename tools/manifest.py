"""Read hardware.toml and derive the names and URLs that depend on it.

Used by tools/check.py, tools/onshape_export.py and the docs hook, so a
version's tag, release file names and links are spelled in one place.
"""

import csv
import tomllib
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent.parent
MANIFEST = ROOT / "hardware.toml"
PARTS_CSV = ROOT / "parts.csv"
STL_DIR = ROOT / "cad" / "stl"
STEP_DIR = ROOT / "cad" / "step"
EXPORT_RECORD = ROOT / "cad" / "export.json"

REPO_URL = "https://github.com/nhnifong/stringman-hardware"
PARTS_COLUMNS = ["id", "name", "anchors qty", "gripper qty", "alternative", "note"]


def load(path: Path = MANIFEST) -> dict:
    with open(path, "rb") as f:
        return tomllib.load(f)


def tag(m: dict) -> str:
    """The hardware version's git tag, Onshape version name and GitHub release, e.g. arpeggio-1.0."""
    return f"{m['hardware']['family']}-{m['hardware']['version']}"


def docs_patch(m: dict) -> int:
    return m["hardware"].get("docs_patch", 0)


def release_tag(m: dict) -> str:
    """The git tag this tree is released under: tag(), or e.g. arpeggio-1.0.1 for a docs-only release."""
    return f"{tag(m)}.{docs_patch(m)}" if docs_patch(m) else tag(m)


def release_title(m: dict) -> str:
    title = f"Stringman {display_name(m)}"
    return f"{title}, docs update {docs_patch(m)}" if docs_patch(m) else title


def display_name(m: dict) -> str:
    return f"{m['hardware']['family'].capitalize()} {m['hardware']['version']}"


def is_set(value) -> bool:
    return bool(value) and value != "TODO"


def onshape_url(m: dict) -> str:
    o = m["onshape"]
    return f"https://cad.onshape.com/documents/{o['document_id']}/v/{o['version_id']}"


def release_url(m: dict) -> str:
    return f"{REPO_URL}/releases/tag/{tag(m)}"


def asset_url(m: dict, filename: str) -> str:
    return f"{REPO_URL}/releases/download/{tag(m)}/{filename}"


def stl_url(m: dict, file: str) -> str:
    """Direct download of one STL: from the release's tag, or main while the version is a draft."""
    ref = tag(m) if m["hardware"]["status"] == "released" else "main"
    return f"{REPO_URL}/raw/{ref}/{quote(f'cad/stl/{file}')}"


def stl_zip_name(m: dict) -> str:
    return f"stringman-{tag(m)}-stls.zip"


def docs_zip_name(m: dict) -> str:
    return f"stringman-{release_tag(m)}-docs.zip"


def step_zip_name(m: dict) -> str:
    return f"stringman-{tag(m)}-step.zip"


def print_asset_name(m: dict, path: str) -> str:
    """Release file name for a print/ file: prefixed with the tag so downloads stay distinct."""
    return f"stringman-{tag(m)}-{Path(path).name}"


def expected_version_name(m: dict) -> str:
    """Older Onshape versions predate the naming rule and keep their own name."""
    name = m["onshape"].get("version_name")
    return name if is_set(name) else tag(m)


def pcbs_url(m: dict) -> str:
    p = m["pcbs"]
    return f"{p['repo']}/tree/{p['ref']}" if is_set(p.get("ref")) else p["repo"]


def read_parts(path: Path = PARTS_CSV) -> tuple[list[str], list[dict]]:
    with open(path, newline="") as f:
        reader = csv.DictReader(f)
        return list(reader.fieldnames or []), list(reader)


def total_qty(part: dict) -> str:
    """How many of a part one robot needs. A part with neither quantity is one set for the whole robot."""
    split = [part["anchors qty"], part["gripper qty"]]
    return f"{sum(float(q) for q in split if q):g}" if any(split) else "1"
