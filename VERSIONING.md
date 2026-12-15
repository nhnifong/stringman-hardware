# Hardware versioning

A hardware version is one buildable Stringman. Its name has two parts: a
family codename and a number, e.g. **Arpeggio 1.0**. The git tag, the Onshape
version name and the GitHub release are all spelled `arpeggio-1.0`.

At that tag, every file in this repo describes the same robot. The parts list,
STLs, STEP, print files and guides all match the Onshape version that
`hardware.toml` names. A link to that tag, or to its release, stays correct
for anyone building that version.

## What changes the number

**New family** (Arpeggio → next codename): a new design, where most parts
change. Treat it like a new product.

**Major version** (1.x → 2.0): parts from the old version don't fit the new
one, or the software has to know which version it is running on. For example:
a different motor, a changed spool diameter, a new board, a new mounting
interface between parts.

**Minor version** (1.0 → 1.1): any change to what you print or buy, where the
two versions still work together. For example: a printed part that is
stronger or prints better but fits the same way, a part replaced by an
equivalent one, different screw lengths.

**No new version:**

- Prices and where to buy parts. These are sourcing, which is kept outside
  this repo and keyed by the part `id` in `parts.csv`.
- Fixes and clarifications in the guides, such as typos, better photos or a
  missing step, when the hardware is unchanged. These get a docs-only release
  with a third number, `arpeggio-1.0.1`. The robot is still Arpeggio 1.0, and
  its downloads stay on the `arpeggio-1.0` release. The website shows the newest
  docs for each hardware version.

If in doubt, it's a minor version. Version numbers cost nothing, and an
unversioned change is how drift starts.

## Branches and tags

- `main` holds the next version being prepared. `hardware.toml` has
  `status = "draft"` there, and its Onshape version can still change.
- Each release gets a tag (`arpeggio-1.0`). Tags are never moved or reused. If
  a release turns out to be wrong, release the next minor version.
- Docs fixes for a released version are tagged from `main` while `main` still
  describes that version. Once `main` has moved on, use a branch for that version
  (`arpeggio-1.0.x`), created from its latest tag.

## Marking the hardware

Emboss the version on a printed part, such as the inside of the gripper back
plate or the anchor frame, so you can tell which guides a robot needs by
looking at it. Record which version shipped with each kit.

## Software compatibility

`hardware.toml` gives the oldest `nf_robot` release that supports this
version. A major hardware version should also be declared in the firmware,
so the software can tell which hardware it's running on.
