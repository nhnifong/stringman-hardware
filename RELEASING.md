# Releasing a hardware version

Releasing `arpeggio-1.1`, for example:

1. **Finish the CAD.** Roll every part studio to the end: a version freezes the
   rollback bar, and the export refuses a studio that's rolled back. Then, in
   Onshape, create a version of the Stringman document
   named exactly `arpeggio-1.1` (Version and history → Create version). Copy
   the id after `/v/` in its URL. If a part is still being developed in the
   main workspace, keep it on an Onshape branch instead so the version only
   contains what's being released.

2. **Update `hardware.toml`.** Set `version = "1.1"` and
   `onshape.version_id`, remove `onshape.version_name` (new versions are named
   like the tag), and update the `[[stl]]` and `[[step]]` lists for any parts
   that were added, removed, renamed or moved to another part studio. Fill in every `TODO`. Set `pcbs.ref` and
   `firmware.nf_robot_min` if they changed.

3. **Export.** With Onshape API keys set (create them at dev-portal.onshape.com):

       python tools/onshape_export.py --list      # part studios, parts, configuration ids
       python tools/onshape_export.py --dry-run   # every entry matched?
       python tools/onshape_export.py

   This replaces `cad/stl/` and `cad/step/`, and writes `cad/export.json`.
   Use `git diff --stat cad/` to see which parts changed.

4. **Remake the print files** in `print/` if any STL in them changed. The
   Bambu project has to be rebuilt by hand from the new STLs.

5. **Update the parts list and guides.** Edit `parts.csv` (give a new or
   swapped part a new `id`), the guides for anything that changed, and
   `CHANGELOG.md` with a `## arpeggio-1.1` section that says what changed
   and whether parts from 1.0 still fit.

6. **Check and tag.** Set `status = "released"`, then:

       python tools/check.py --tag arpeggio-1.1
       git commit -am "Arpeggio 1.1"
       git tag arpeggio-1.1
       git push origin main arpeggio-1.1

   CI checks everything again, builds the docs, and publishes the GitHub
   release with the STL zip, STEP, print files, parts list and a zip of the
   docs.

7. **Start the next version.** On `main`, set `status = "draft"`.

8. **Point the website at it** by bumping the pinned hardware tag in the
   website repo.
