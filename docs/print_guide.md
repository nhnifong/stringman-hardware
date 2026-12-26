# Print Guide

Hardware version: **{{ hw.name }}**

Total print time about 80h

![](images/print/image10.webp){ loading=lazy, width=45% } 

The main FDM print is available as a [Bambu 3MF file here]({{ hw.bambu_url }}) with all the settings already applied.

## Defaults

Unless a part says otherwise:

 - Material: PLA
 - 2 walls, 15% grid infill
 - Print 1 of each part
 - Supports: tree supports, build plate only, 0.5mm XY distance to part

The exceptions to the support default are the **regular bearing block**, the **slip ring block**, and the **sunglasses** — print these three without supports.

Covers, faces, fingers, geared levers, linkage, and parking hooks are all visible on the finished build, so pick their colors with the look of the finished robot in mind. Color is irrelevant for everything else.

Do not use PET for any gears. It squeaks.

## Anchor

### Cover (2x)

 - Visible — choose color to match walls or crown moulding
 - Print on bottom face, the only large flat face.

### Frame (2x)

 - Print in **PCTG or PETG-CF**. Not PLA - this part needs strength and heat tolerance.
 - 2 walls, 22% adaptive cubic
 - Tree supports, build plate only, critical regions only, 0.5mm XY distance to part
 - Bambu super cool tack plate reccomended

### Regular bearing block (1x) and Slip ring block (1x)

 - No supports
 - Print on side face

### Spool A Power (1x), Spool A Regular (3x), Spool B (4x)

 - tree supports for recessed holes
 - Twist lock A's and B's together to create complete spools.

### Stud mount (2x)

 - 5 wall thickness, 30% cubic infill. May be visible if you remove the anchors, so white PET-GF15 is a great choice.
 - Can be converted for tripod use by adding a 1/4" coarse thread insert to the hole at the bottom.

### Sunglasses (2x)

 - No supports
 - Should match the color of the anchor cover and is externally visible, therefore the same white PLA as the cover.
 - 4 wall thickness, 30% cubic infill.

### Tilt adapter (2x)

 - PLA any color
 - very fine details - 0.16mm layers.

## Eyelet

### Body (2x)

 - match wall color
 - 3 walls
 - PET-GF15

## Gripper

### Back plate (1x), Camera mount (1x), Mechanism lid (1x), Motor bracket (1x)

 - Default settings, color almost irrelevant, though small bits may be visible with the fingers open.

### Flat Marker (1x)

 - If multicolor is available use `flat_marker_colored.3mf`
 - Otherwise print in white, and apply stickers.
 - 2 wall, 15% grid infill.

### Hang Bar (1x)

 - Black PLA, Auxillary part for flat marker.

### Finger drive gear (1x) and wrist servo helical gear (1x)

The {{ hw.name }} hardware kit from [Neufangled](https://neufangled.com/stringman) includes both gears printed in Formlabs Rigid 4000 resin. Each gear presses directly onto its servo’s splined shaft. If you have these gears, skip printing them and use the standard back plate, mechanism lid, and motor bracket.

#### FDM alternative for servo horns

If the resin gears are unavailable, use the **Gripper/Horn mounts** folder in the [STL archive]({{ hw.stls_url }}). Print one of each of the five parts in that folder as a matched set. The two gears attach to servo horns. Replace the standard back plate, mechanism lid, and motor bracket with the versions in this folder so the gears line up.

 - **Finger drive gear and wrist servo helical gear** — FDM print both horn-mount versions in PCTG with 3 walls and 100% infill. For the finger drive gear, use a 265°C nozzle.
 - **Back plate, mechanism lid, and motor bracket** — use the default print settings.

### Face Back (1x) and Face Front (1x)

 - Visible — choose color deliberately
 - It is a good idea to merge the parts in the slicer and print them with their open faces towards eachother so they share tree supports.

### Finger (2x)

 - Visible — choose color deliberately
 - Otherwise default settings

### Geared lever left (1x) and Geared lever right (1x)

 - Visible — choose color deliberately
 - Otherwise default settings

### Linkage (2x) (part of the finger)

 - Visible — choose color deliberately
 - Otherwise default settings

### Spacer (7x)

 - Default settings
 - three for the gripper, two for each anchor.

### Odd Spacer 2 (2x)

 - Default settings
 - One for each anchor. It provides back support to the barrel jack.

### Wrist pole helical gear (1x), Wrist removal block (1x)

 - Default settings, color irrelevant

## Extras

### Parking hook (1x) Parking support bar (1x)

 - Visible — match wall color
 - 2 wall, 11% cubic infill
