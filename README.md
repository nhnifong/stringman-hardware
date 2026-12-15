# Stringman Hardware

Everything needed to build [Stringman](https://neufangled.com/stringman), a
room-scale cable robot: printable parts, CAD, parts list and build guides,
versioned together.

**To build one, start from a [release](https://github.com/nhnifong/stringman-hardware/releases),
not from `main`.** `main` is the next version while it's being prepared, and
can change at any time.

## What's here

| Path | What it is |
|---|---|
| `hardware.toml` | Which version this is, and the exact Onshape CAD version it matches |
| `parts.csv` | Purchased parts and quantities. Prices and links are on the [Bill of Materials](https://neufangled.com/bom) |
| `cad/stl/`, `cad/step/` | Printable parts (STL) and their exact geometry (STEP), exported from that Onshape version by script |
| `print/` | Slicer projects (Bambu 3MF) made from those STLs |
| `docs/` | Print, build, wiring and installation guides ([mkdocs](https://www.mkdocs.org)) |
| `tools/` | Export from Onshape, consistency checks, release packaging |

The software is in [cranebot3-firmware](https://github.com/nhnifong/cranebot3-firmware),
and the circuit boards are in [stringman-pcbs](https://github.com/nhnifong/stringman-pcbs).

The CAD and print files, images and videos are stored with [Git LFS](https://git-lfs.com).
Install it before cloning, or you'll get small text pointers instead. The zips
attached to each release contain the real files.

## Versions

See [VERSIONING.md](VERSIONING.md) for what the version numbers mean, and
[RELEASING.md](RELEASING.md) for how a version is made.

## Working on the docs

    python3 -m venv venv && source venv/bin/activate
    pip install -r requirements.txt
    mkdocs serve --livereload
    python tools/check.py

The guides use placeholders such as `{{ hw.name }}` and `{{ hw.onshape_url }}`
for anything that changes between versions. They're filled from
`hardware.toml` (see `hooks/hardware.py`), so don't write version numbers or
download links into the pages directly.

Wiring diagrams are generated from `docs/wires/*.yml` with
[WireViz](https://github.com/wireviz/WireViz) (`sudo apt-get install graphviz`, then
`wireviz docs/wires/wires_arp_gripper.yml`).

## License

The hardware is licensed under CERN-OHL-W 2.0 and the documentation under
CC BY-SA 4.0. See [LICENSE](LICENSE).
