# Overview image

The source of `docs/images/overview.webp`, the X-ray of the gripper and the
anchor at the top of the docs. It's drawn from `cad/step/Gripper.step` and
`cad/step/Anchor.step`. To redraw it after a new export (needs a GPU, or
OpenGL 3.3 through EGL):

    python3 -m venv /tmp/overview-venv
    /tmp/overview-venv/bin/pip install -r art/overview/requirements.txt
    /tmp/overview-venv/bin/python art/overview/render.py

This writes `overview.png`, the full-size master, and the smaller docs copy.
Both are lossless: lossy WebP puts visible bands in the dark background.

- `render.py`: the layout, how opaque each part is, and the finger positions.
  Parts are found by their Onshape names, so a renamed part needs a change here.
- `xray.py`: the renderer. Each surface is translucent and coloured by depth.
- `tessellate.py`: turns a STEP file into triangles. Results are kept in
  `cache/` under the STEP file's checksum, so a new export is picked up by itself.

The widest finger position, 40 degrees, is allowed by the linkage but hasn't
been checked against the real end stops.
