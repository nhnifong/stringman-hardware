# Stringman Hardware {{ hw.name }}

This is the documentation for **{{ hw.name }}**. The guides, parts list and
printable files here all match the CAD version linked below, and none of
them change after release.

If your robot's printed parts show a different version, read the guides for
that version instead.

## Guides

1. [Print Guide](print_guide.md)
2. [Anchor Build Guide](anchor_build_guide.md)
3. [Gripper Build Guide](gripper_build_guide.md)
4. [Wire Guide](wire_guide.md)
5. [Unboxing and Installation](install_guide.md)

## Downloads

| | |
|---|---|
| CAD (Onshape, this exact version) | [{{ hw.tag }} in Onshape]({{ hw.onshape_url }}) |
| STLs for printing | [stringman-{{ hw.tag }}-stls.zip]({{ hw.stls_url }}) |
| Parts as STEP, for other CAD software | [stringman-{{ hw.tag }}-step.zip]({{ hw.step_url }}) |
| Print-ready Bambu project | [Bambu 3MF]({{ hw.bambu_url }}) |
| Everything in this release | [Release {{ hw.tag }}]({{ hw.release_url }}) |
| Circuit boards | [stringman-pcbs]({{ hw.pcbs_url }}) |

The software runs on {{ hw.name }} from
[nf_robot](https://github.com/nhnifong/cranebot3-firmware) {{ hw.nf_robot_min }} onward.

## Parts list

These are the purchased parts for one complete robot (two anchors and a
gripper). For prices and where to buy them in your region, see the
[Bill of Materials](https://neufangled.com/bom).

{{ hw.parts_table }}

## Printed parts

The [Print Guide](print_guide.md) gives the settings for each part.

{{ hw.print_table }}

## License

The Stringman hardware designs (CAD document, STL and STEP files, print files
and parts list) are released under the
[CERN-OHL-W 2.0 license](https://ohwr.org/cern_ohl_w_v2.pdf), with this
addendum:

> The user assumes full responsibility for any injury, damage, or loss resulting from the installation or use of the hardware.

This documentation is licensed under
[Creative Commons BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
