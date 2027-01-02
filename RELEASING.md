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
   `onshape.version_id`, set `docs_patch = 0`, remove `onshape.version_name` (new versions are named
   like the tag), and update the `[[stl]]` and `[[step]]` lists for any parts
   that were added, removed, renamed or moved to another part studio. Fill in every `TODO`. Set `pcbs.ref` and
   `firmware.nf_robot_min` if they changed.

3. **Export.** With Onshape API keys set (create them at dev-portal.onshape.com):

       python tools/onshape_export.py --list      # part studios, parts, configuration ids
       python tools/onshape_export.py --dry-run   # every entry matched?
       python tools/onshape_export.py

   This updates `cad/stl/` and `cad/step/`, and writes `cad/export.json`. To
   save API requests, files from part studios that haven't changed since the
   last export are kept; `--all` downloads everything.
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

## Fixing the guides of a released version

When only the docs change, not the hardware, release `arpeggio-1.0.1`:

1. If `main` already describes a newer version, work on a branch from the
   version's latest tag: `git switch -c arpeggio-1.0.x arpeggio-1.0`.
2. Edit `docs/`, add 1 to `docs_patch` in `hardware.toml` (leave `version`
   alone), and add a `## arpeggio-1.0.1` section to `CHANGELOG.md`.
3. Check, commit, tag and push the branch and the tag:

       python tools/check.py --tag arpeggio-1.0.1
       git commit -am "Arpeggio 1.0.1 docs"
       git tag arpeggio-1.0.1
       git push origin HEAD arpeggio-1.0.1

   The check fails if `cad/`, `print/`, `parts.csv` or anything else in
   `hardware.toml` differs from `arpeggio-1.0`. CI publishes a release with only
   the docs, and the hardware release stays marked "Latest".
4. Bump the pinned docs version in the website repo.
