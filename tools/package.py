#!/usr/bin/env python3
"""Collect a version's release files into a folder, plus its release notes.

    python tools/package.py dist [--docs site]

Writes the STL zip, the STEP zip (if any), the print files (each prefixed with the tag),
parts.csv, optionally a zip of the built docs, and dist/NOTES.md, which is
the CHANGELOG.md section for this version with the Onshape link appended.

A docs-only release (hardware.docs_patch) holds just the docs zip and notes.
The hardware files stay on the version's own release, where the docs link.
"""

import argparse
import re
import shutil
import sys
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import manifest as mf  # noqa: E402


def zip_dir(src: Path, dest: Path, top: str, extra: tuple[Path, ...] = ()):
    """Zip src's files, plus any extra files, under one top folder."""
    with zipfile.ZipFile(dest, "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(src.rglob("*")):
            if f.is_file():
                z.write(f, f"{top}/{f.relative_to(src).as_posix()}")
        for f in extra:
            z.write(f, f"{top}/{f.name}")


def changelog_section(tag: str) -> str:
    text = (mf.ROOT / "CHANGELOG.md").read_text()
    match = re.search(rf"^## {re.escape(tag)}(?![\w.]).*?$(.*?)(?=^## |\Z)", text, re.M | re.S)
    if not match or not match.group(1).strip():
        sys.exit(f"CHANGELOG.md has no '## {tag}' section with notes")
    return match.group(1).strip()


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("out", type=Path)
    parser.add_argument("--docs", type=Path, help="built docs folder to include as a zip")
    args = parser.parse_args()

    m = mf.load()
    tag = mf.tag(m)
    out = args.out
    out.mkdir(parents=True, exist_ok=True)

    if args.docs:
        zip_dir(args.docs, out / mf.docs_zip_name(m), mf.docs_zip_name(m).removesuffix(".zip"))
    if mf.docs_patch(m):
        if not args.docs:
            sys.exit("A docs-only release needs --docs")
        notes = changelog_section(mf.release_tag(m))
        notes += f"\n\nOnly the docs changed. Downloads for this version are on [{tag}]({mf.release_url(m)}).\n"
        (out / "NOTES.md").write_text(notes)
        print(f"Packaged {mf.release_tag(m)} (docs only) into {out}/")
        return

    zip_dir(mf.STL_DIR, out / mf.stl_zip_name(m), f"stringman-{tag}-stls", (mf.ROOT / "LICENSE",))
    if m.get("step"):
        zip_dir(mf.STEP_DIR, out / mf.step_zip_name(m), f"stringman-{tag}-step", (mf.ROOT / "LICENSE",))
    for p in m.get("print_file", []):
        shutil.copy2(mf.ROOT / p["file"], out / mf.print_asset_name(m, p["file"]))
    shutil.copy2(mf.PARTS_CSV, out / f"stringman-{tag}-parts.csv")

    notes = changelog_section(tag)
    notes += f"\n\nCAD: [{tag} in Onshape]({mf.onshape_url(m)})\n"
    (out / "NOTES.md").write_text(notes)
    print(f"Packaged {tag} into {out}/")


if __name__ == "__main__":
    main()
