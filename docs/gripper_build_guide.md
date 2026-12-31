# Gripper Build Guide

Hardware version: **{{ hw.name }}**

**Print time**: 20 hours  
**Build time**: 2 hours

## Resources

 * [Hardware Kit](https://neufangled.com/stringman-hardware-kit)
 * [Print Guide](print_guide.md)
 * [Parts list for this version](index.md#parts-list) (prices and where to buy them: [Bill of Materials](https://neufangled.com/bom))

## Tool list

 - Mini screwdriver with a bit set. [Manual](https://www.amazon.com/dp/B01KB02F9C) or [Electric](https://www.amazon.com/dp/B09MR5HFPB)
 - Super glue ([loctite super glue “professional liquid”](https://www.amazon.com/dp/B07VL6MP94?ref_=ppx_hzsearch_conn_dt_b_fed_asin_title_1&th=1) recommended)
 - exacto/hobby knife
 - flush cut wire clippers or other tool for removing support material from prints.

### Soldering

None required for the gripper

## Fingers

Attach a fork to the back of a finger pad. Forks and finger pads are both symmetrical. There is no left and right finger pad, only a left and right geared lever. Insert a D3 M2.5 20mm shoulder bolt through the upper hole, passing through both parts, followed by an M2 lock nut on the other side. Tighten the nylock nut until no slack remains, then back off until the rod can swing. Repeat for the other finger.

![](images/grip_arp/PXL_20261229_181812064.webp){ loading=lazy, width=45% }
![](images/grip_arp/PXL_20261229_181856652.webp){ loading=lazy, width=45% }

Select either geared lever. Slide in a geared lever into the finger assembly with it's flat face coplanar with the finger's flat flace.
Insert a D3 M2.5 20mm shoulder bolt through the assembly and a M2 lock nut on the other side.

Tighten and then back off just until the mechanism moves freely. Repeat with the other finger.

![](images/grip_arp/PXL_20261229_181824643.webp){ loading=lazy, width=45% }
![](images/grip_arp/PXL_20261229_181903814.webp){ loading=lazy, width=45% }
![](images/grip_arp/PXL_20261229_181948732.webp){ loading=lazy, width=45% }
![](images/grip_arp/PXL_20261229_182016340.webp){ loading=lazy, width=45% }
![](images/grip_arp/PXL_20261229_182046338.webp){ loading=lazy, width=45% }
![](images/grip_arp/PXL_20260330_133816709.webp){ loading=lazy, width=45% }

### Assemble a pressure sensor

(kits include this part pre-assembled)

Locate the pressure sense connector. It is a 2-pin 1.00mm pitch male JST-SH connector with 20cm wire ends. Place heat shrink tubing on the wires and solder them to the pressure sensitive resistor. Polarity is irrelevant. Clip the wings off the JST-SH connector with flush cut wire clippers and feed the plug through the channel in the finger.

Select the finger that has a wire channel inside it. Feed the plug of the pressure sensor through the channel and then stick the resistor pad onto the finger.

![](images/grip_arp/PXL_20260330_133909419.webp){ loading=lazy, width=45% }
![](images/grip_arp/PXL_20260330_134037513.webp){ loading=lazy, width=45% }
![](images/grip_arp/PXL_20260330_134113767.webp){ loading=lazy, width=45% }
![](images/grip_arp/PXL_20260330_134148958.webp){ loading=lazy, width=45% }

### Apply grip tape on the fingers

prepare at least four strips of 110x37mm fingerboard grip tape.

Lay the finger on the table face up with the finger pad and gear lever's flat faces coplanar, using the linkage as support.

Stick one pad of grip tape on the finger in the longer direction. Start from the top edge of the finger (nearest the gear) make one end of the foam meet this edge, stick down the foam and you will have about 10mm sticking off the end. Fold it over the edge.
Press the finger flat against a desk to firmly stick it down everywhere.

![](images/grip_arp/PXL_20260330_135418346.webp){ loading=lazy, width=45% }
![](images/grip_arp/PXL_20260330_135449560.webp){ loading=lazy, width=45% }
![](images/grip_arp/PXL_20260330_135501452.webp){ loading=lazy, width=45% }
![](images/grip_arp/PXL_20260330_135507886.webp){ loading=lazy, width=45% }
![](images/grip_arp/PXL_20260330_135521402.webp){ loading=lazy, width=45% }


In a perpendicular direction stick another sheet of adhesive foam over the fingertip, folding 10 mm around each side.

![](images/grip_arp/PXL_20260330_135546329.webp){ loading=lazy, width=45% }
![](images/grip_arp/PXL_20260330_135613874.webp){ loading=lazy, width=45% }
![](images/grip_arp/PXL_20260330_135618907.webp){ loading=lazy, width=45% }

Then with a hobby knife, cut away any excess foam.

![](images/grip_arp/PXL_20260330_135633225.webp){ loading=lazy, width=45% }
![](images/grip_arp/PXL_20260330_135719443.webp){ loading=lazy, width=45% }

Flip the finger face up and cut the foam right down the crack where the two finger peices slide past eachother as pictured, and flex the joint to make sure everything stays stuck in place.

Repeat with the other finger.

![](images/grip_arp/PXL_20260330_135740587.webp){ loading=lazy, width=45% }
![](images/grip_arp/PXL_20260330_135756602.webp){ loading=lazy, width=45% }
![](images/grip_arp/PXL_20260330_140024529.webp){ loading=lazy, width=45% }

## Motors

Unpack the motors and save the small M2x6 tapping screws and the M3x6 screws. If you are using FDM printed gears, save the aluminum servo horns too.
Plug a three wire SPOX cable into each motor. (The wire that comes in the box with the motor)

![](images/grip_arp/PXL_20261218_151545149.webp){ loading=lazy, width=45% }
![](images/grip_arp/PXL_20261218_151219168.webp){ loading=lazy, width=45% }

=== "Resin printed gears"

    ### Finger drive motor { data-toc-label="Finger drive motor (resin)" }

    Press the included 3-wire serial servo cable into one of the sockets on the back of the motor.

    ![](images/grip_arp/PXL_20261219_213633957.webp){ loading=lazy, width=45% }

    You will need one motor, the finger drive gear SLA printed in rigid 4000, and one of the motor's included M3x6 screws

    ![](images/grip_arp/PXL_20261229_183857683.webp){ loading=lazy, width=45% }

    Press the finger drive gear onto the splined shaft of the motor, then secure it with the M3x6 screw in the center.

    ![](images/grip_arp/PXL_20261229_183946444.webp){ loading=lazy, width=45% }

    ### Wrist drive motor { data-toc-label="Wrist drive motor (resin)" }

    On the other motor, first install the motor mounting bracket with four of the motor's included m2 tapping screws.

    ![](images/grip_arp/PXL_20261231_203731165.webp){ loading=lazy, width=45% } <!-- motor with cable, resin wrist gear, bracket, four M2 tapping screws and one M3x6 screw laid out -->
    ![](images/grip_arp/PXL_20261231_203743779.webp){ loading=lazy, width=45% } <!-- bracket placed on the motor, screws not yet in -->
    ![](images/grip_arp/PXL_20261231_203827297.webp){ loading=lazy, width=45% } <!-- bracket secured with four screws -->

    Press the wrist drive gear onto the splined shaft of the motor and secure it in with one of the motor's included M3x6 screws in the center.

    ![](images/grip_arp/PXL_20261231_203845888.webp){ loading=lazy, width=45% } <!-- resin gear on the shaft, M3x6 screw going into the center -->
    ![](images/grip_arp/PXL_20261231_203912589.webp){ loading=lazy, width=45% } <!-- resin gear secured with the center screw -->

    Press the included 3-wire serial servo cable into one of the sockets on the back of the motor.

    ![](images/grip_arp/PXL_20261231_203933303.webp){ loading=lazy, width=45% } <!-- cable plugged into the back of the motor -->

=== "FDM printed gears"

    FDM printed gears need these five altered parts, printed as a set. The bracket, back plate and lid replace the standard ones, which don't fit the servo horns. See the [print guide](print_guide.md#fdm-alternative-for-servo-horns) for material and settings.

     * [Finger drive gear]({{ hw.stl_url("Gripper/Horn mounts/Gripper - drive gear.stl") }})
     * [Wrist drive gear]({{ hw.stl_url("Gripper/Horn mounts/Gripper - Wrist servo helical gear.stl") }})
     * [Motor bracket]({{ hw.stl_url("Gripper/Horn mounts/Gripper - motor bracket.stl") }})
     * [Back plate]({{ hw.stl_url("Gripper/Horn mounts/Gripper - back plate.stl") }})
     * [Mechanism lid]({{ hw.stl_url("Gripper/Horn mounts/Gripper - mechanism lid.stl") }})

    The files have the same names as the standard parts, so keep them in a separate folder.

    ### Finger drive motor { data-toc-label="Finger drive motor (FDM)" }

    Press the included 3-wire serial servo cable into one of the sockets on the back of the motor.

    ![](images/grip_arp/PXL_20261219_213633957.webp){ loading=lazy, width=45% }

    The FDM gear cannot use a splined shaft. It bolts to the included alumnium servo horn instead.

    You will need one motor, the printed horn variant of the finger drive gear, and three of the motors included M3x6 screws.

    ![](images/grip_arp/PXL_20260202_235805556.webp){ loading=lazy, width=45% } <!-- motors, servo horns and center screws laid out -->

    Screw the horn to the motor with one screw in the center.

    ![](images/grip_arp/PXL_20260203_000043825.webp){ loading=lazy, width=45% } <!-- horns secured on both motors with the center screw -->

    Press two more M3x6 screws from the motor bag into the slots on the sides of the printed gear, then screw it into the horn, evenly by alternating from side to side until both screws are fully seated.

    ![](images/grip_arp/PXL_20260331_214540392.webp){ loading=lazy, width=45% } <!-- M3x6 screw pressed into the side slot of an earlier herringbone version of the gear -->
    ![](images/grip_arp/PXL_20260331_214646763.webp){ loading=lazy, width=45% } <!-- gear screwed down to the horn -->

    ### Wrist drive motor { data-toc-label="Wrist drive motor (FDM)" }

    This gear also bolts to an aluminum servo horn instead of the splined shaft. Use the bracket and gear from the Horn mounts folder.

    You will need the other motor, its servo horn, the horn mount variants of the motor bracket and wrist drive gear, and three of the motor's included M3x6 screws.

    First install the motor mounting bracket with four of the motor's included m2 tapping screws.

    ![](images/grip_arp/PXL_20261218_151249428.webp){ loading=lazy, width=45% }

    Press the servo horn onto the splined shaft of the motor and secure it with one M3x6 screw in the center.

    ![](images/grip_arp/PXL_20260203_005244290.webp){ loading=lazy, width=45% } <!-- horn secured, bracket installed (earlier bracket design) -->

    Place the wrist drive gear on the horn with its two outer holes lined up with the horn's threaded holes, then secure it with two M3x6 screws, one on each side of the center.

    ![](images/grip_arp/PXL_20260203_005323886.webp){ loading=lazy, width=45% } <!-- wrist gear and its two M3x6 screws ready to install -->
    ![](images/grip_arp/PXL_20260203_005434275.webp){ loading=lazy, width=45% } <!-- wrist gear secured to the horn with two screws -->

    Press the included 3-wire serial servo cable into one of the sockets on the back of the motor.

    ![](images/grip_arp/PXL_20261218_151451101.webp){ loading=lazy, width=45% }

## Body Assembly

### Assemble mechanism lid (top plate)

After printing, tear the ears off the mechanism lid print. Clean up the area the sacreficial bridge was supporting with a sharp tool.

Separate four of the M2x6 tapping screws from the motor bag. Place them in the holes around the motor slot on the mechanism lid part. Hold the motor in place with it's drive gear coming through the big hole, then tighten every screw.

![](images/grip_arp/PXL_20261229_184106620.webp){ loading=lazy, width=45% } <!-- the four M2x6 tapping screws -->
![](images/grip_arp/PXL_20261229_184042241.webp){ loading=lazy, width=45% } <!-- inside of the lid with the four screws started in their holes -->
![](images/grip_arp/PXL_20261229_184138054.webp){ loading=lazy, width=45% } <!-- motor held against the outside of the lid, gear poking through -->
![](images/grip_arp/PXL_20261229_184205517.webp){ loading=lazy, width=45% } <!-- inside of the lid: gear and the 4 mounting screws installed -->
![](images/grip_arp/PXL_20261229_184209329.webp){ loading=lazy, width=45% } <!-- side view: motor on the outside of the lid, gear on the inside -->

### Install finger levers

Locate the printed back plate (the largest piece)
Before continuing, make sure all support material has been removed from screw holes.

Insert an M3x8 screw in the center hole in the back and screw it in till it cannot go any further. This provides mechanical support to the peg on the opposite side.

![](images/grip_arp/PXL_20261231_025050204.webp){ loading=lazy, width=45% } <!-- driving the M3x8 screw into the center hole in the back of the plate -->
![](images/grip_arp/PXL_20261231_025121214.webp){ loading=lazy, width=45% } <!-- the M3x8 screw fully seated in the back of the plate -->

Collect two D3 M2.5 20mm shoulder bolts, four M3 washers, and two M2 lock nuts.

Insert the shoulder bolts into the back plate from the bottom, hold them in as you place it on the table. A bean bag can also serve as a good place to put the device while assembling it. Place two M3 washers onto them as shown.

![](images/grip_arp/PXL_20261231_025212584.webp){ loading=lazy, width=45% } <!-- both shoulder bolts standing up through the back plate with a washer on each -->

Mesh the two geared levers together in the closed position, making sure they are aligned correctly. They must remain meshed the entire time. Use a rubber band to hold them together if necessary.  

![](images/grip_arp/PXL_20261229_184818466.webp){ loading=lazy, width=45% } <!-- finger pair held closed with the geared levers meshed -->

Feed the plug of the pressure sense wire through the smile shaped slot in back_plate, and place the fingers on the bolts simultaneously, keeping them meshed, and keeping the sense wire from being pinched anywhere. I find it helpful to do this at the edge of a table.

![](images/grip_arp/PXL_20261229_184825525.webp){ loading=lazy, width=45% } <!-- back plate at the edge of the table, bolts and lower washers in place -->
![](images/grip_arp/PXL_20261229_184831021.webp){ loading=lazy, width=45% } <!-- sensor plug entering the smile shaped slot -->
![](images/grip_arp/PXL_20261229_184834204.webp){ loading=lazy, width=45% } <!-- sensor plug through the slot and out below the plate -->
![](images/grip_arp/PXL_20261229_184846460.webp){ loading=lazy, width=45% } <!-- side view: lowering the levers onto the bolts -->
![](images/grip_arp/PXL_20261229_184858114.webp){ loading=lazy, width=45% } <!-- levers seated, bolt ends protruding -->
![](images/grip_arp/fingers_onto_backplate.mp4){ loading=lazy, width=45% }

Place an M3 washer over each of the two bolts after they protrude from the hole in the geared lever.

![](images/grip_arp/PXL_20261229_184910842.webp){ loading=lazy, width=45% } <!-- upper washers placed over the bolts -->

Stop the shoulder bolts from coming out the back during the next step by taping them down, or hold them in with your fingers.

![](images/grip_arp/PXL_20261229_184925379.webp){ loading=lazy, width=45% } <!-- fingers on the back plate, lid and motor assembly beside it -->

Place the mechanism lid and finger motor assembly onto the back plate, gently wiggle everything in order to get it to fit. The two shoulder bolts bolts should go through the holes in mechanism_lid and the drive gear should mesh with the finger gears. The alignment tabs on the sides should line up. If you have trouble getting it on there, try pulling the  bolts back a bit into the fingers, make the gear mesh first, then push the bolts through, just don't lose those washers. It's much easier if you let everything hang a little bit loose.

![](images/grip_arp/PXL_20261229_184956303.webp){ loading=lazy, width=45% } <!-- lowering the lid, drive gear first, onto the fingers and bolts -->
![](images/grip_arp/lid_onto_backplate.mp4){ loading=lazy, width=45% }

Insert two M2 lock nuts into the hexagonal holes. Tighten the bolts from behind and then back off enough that the geared levers move freely. If you taped the bolts in, force your tool through the tape rather than fighting to take it off first.

![](images/grip_arp/PXL_20261229_185112222.webp){ loading=lazy, width=45% } <!-- lid seated, lock nuts in the hexagonal holes -->

Secure the lid around the edges with four tapping M3x10 screws

![](images/grip_arp/PXL_20261229_185221346.webp){ loading=lazy, width=45% } <!-- top-down: four screws installed around the edges of the lid -->

Swing the two fork-shaped linkages up and into their slots. Secure them on the mechanism_lid side with two M3x14 screws. The back side comes later.

![](images/grip_arp/PXL_20261229_185246549.webp){ loading=lazy, width=45% } <!-- one linkage swung into its slot, the other still out, with the two screws -->
![](images/grip_arp/PXL_20261229_185309068.webp){ loading=lazy, width=45% } <!-- driving the linkage screws from the lid side -->
![](images/grip_arp/PXL_20261229_185335226.webp){ loading=lazy, width=45% } <!-- both linkage screws installed -->

Flip the gripper over and insert an M4x12 screw in the remaining hole on the other side. This screw serves as a tail stock or pivot for the drive gear.

![](images/grip_arp/PXL_20261229_185351923.webp){ loading=lazy, width=45% } <!-- back of the gripper with the M4x12 screw beside its hole -->
![](images/grip_arp/PXL_20261229_185406745.webp){ loading=lazy, width=45% } <!-- M4x12 screw installed -->

### Rangefinder

Locate the laser rangefinder and the four wire cable pictured below

!!! tip "If you sourced it yourself, you may need to solder the header"

    Solder the straight header onto the laser rangefinder. You can solder all six or just the four labeled VIN, GND, SCL, and SDA.

![](images/grip_arp/PXL_20261229_191149471.webp){ loading=lazy, width=45% } <!-- rangefinder with header soldered on, and the four wire cable -->

Plug the 4p rectangular dupont plug into the rangefinder. Red should be on the outer edge as pictured below. 
Screw the rangefinder into it's seat with two M2x4 screws. Route the rangefinger cable and finger motor cable through the hole to the other side.

![](images/grip_arp/PXL_20261229_191200653.webp){ loading=lazy, width=45% } <!-- cable plugged into the rangefinder, red wire on VIN at the outer edge -->
![](images/grip_arp/PXL_20261229_191211509.webp){ loading=lazy, width=45% } <!-- feeding the cable through the slot in the lid -->
![](images/grip_arp/PXL_20261229_191305066.webp){ loading=lazy, width=45% } <!-- the two M2x4 screws -->
![](images/grip_arp/PXL_20261229_191401217.webp){ loading=lazy, width=45% } <!-- rangefinder screwed into its seat, cables routed through the hole -->

## Wrist motor

Attach The wrist motor bracket to the gripper with two M3x10 tapping screws.

![](images/grip_arp/PXL_20261229_185502923.webp){ loading=lazy, width=45% } <!-- wrist motor and bracket set in place on the back plate, screw holes still empty -->
![](images/grip_arp/PXL_20261229_185530588.webp){ loading=lazy, width=45% } <!-- first bracket screw installed, on the face of the back plate -->
![](images/grip_arp/PXL_20261229_185534570.webp){ loading=lazy, width=45% } <!-- second bracket screw installed, on the side -->

Leave the wrist motor unconnected for now. They both ship with ID 1 and will have to be plugged in one at a time to set their IDs. The motors can be daisy chained, and the usual layout is to feed the finger motor to the other side to plug into the hat, and the wrist motor to the other side to plug into the finger motor.

## Electronics

Select a raspberry pi zero 2w. you can either buy the one with the full header, or one with no header and solder header pins on only the first 6 pins of each row. If the pi does not have header pins, solder on a full set. You may find [this jig](https://makerworld.com/en/models/947851-raspberry-pi-zero-header-soldering-tool#profileId-915061) useful if you are soldering the header

Stick a heat sink onto both the black chip (SOC) and the silver one (radio box)
Flip the board over and stick two more heat sinks on the bottom under the chips.

![](images/grip_arp/PXL_20261028_145609742.webp){ loading=lazy, width=45% } <!-- edge view of the Pi Zero with heat sinks on both top and bottom -->

Press the Stringman Gripper Hat onto the raspberry pi.

![](images/grip_arp/PXL_20261028_145640263.webp){ loading=lazy, width=45% } <!-- pressing the Stringman Gripper Hat onto the Pi's header -->

Insert **three** spacers between the two boards, and insert M2.5x18 through the boards and spacers. Only these three corners are used since the ribbon cable is in the path of one of them. use screws and spacers only in the three holes pictured.

![](images/grip_arp/PXL_20261028_145709105.webp){ loading=lazy, width=45% } <!-- Hat + Pi stack with yellow spacers and screws installed -->

Unpack one [**Wide** angle Rasberry Pi Camera Module 3](https://www.digikey.com/en/products/detail/raspberry-pi/SC1224/17278644) and install an 8cm mini cable. The wide end of the mini ribbon cable plugs in the camera. Very carefully and gently pull out both sides of the black retaining clip in the Raspberry Pis ribbon cable connector. Insert the ribbon cable, black side up, under the retention clip. Push the clip back in to secure it. If the clip falls out, you can put it back in with tweezers by inserting one side at a time.

Screw the camera to the camera mount with two M2x4 screws in opposite corners.

![](images/grip_arp/PXL_20261028_145549219.webp){ loading=lazy, width=45% } <!-- camera board screwed into the black camera mount, ribbon cable attached -->

Attach the other end of the ribbon cable to the Raspberry Pi Zero 2W.
The black side of the cable goes up, contacts down, towards the boards. the small pastic retainer must be out when you seat the ribbon, then pressed in gently on both side.
Be careful, it is very delicate. 

![](images/grip_arp/PXL_20261028_145740463.webp){ loading=lazy, width=45% } <!-- close-up: ribbon cable inserted in the Pi's camera connector -->
![](images/grip_arp/PXL_20261028_145749664.webp){ loading=lazy, width=45% } <!-- same close-up, slightly different angle (near-duplicate of previous) -->

Then, folding the ribbon as pictured, place the board stack on the mount and screw it in in the three corners that have screws. There is no screw in the fourth corner in order to leave space for the ribbon.

![](images/grip_arp/PXL_20261028_145758023.webp){ loading=lazy, width=45% } <!-- layout: board stack connected by ribbon to camera in its mount, laid flat -->
![](images/grip_arp/PXL_20261028_145809045.webp){ loading=lazy, width=45% } <!-- folding the ribbon and lowering the board stack onto the camera mount -->
![](images/grip_arp/PXL_20261028_145816676.webp){ loading=lazy, width=45% } <!-- board stack sitting on the mount, inserting the screws -->
![](images/grip_arp/PXL_20261028_145901146.webp){ loading=lazy, width=45% } <!-- board stack screwed onto the mount, camera visible below -->

Install a fan, blowing inwards towards the pi (sticker faces pi), using two M3x10 screws at the bottom, and plug it into the 4-pin JST-SH connector labelled "FAN" on the gripper hat. These screws ship with the fan usually when buying it from SHCHV

![](images/grip_arp/PXL_20261028_145931973.webp){ loading=lazy, width=45% } <!-- fan screwed onto the bottom of the mount, cable unplugged -->
![](images/grip_arp/PXL_20261028_145956118.webp){ loading=lazy, width=45% } <!-- top of Hat: fan cable plugged into FAN connector -->

!!! tip "use the right connector"

    There are two 4-pin JST-SH connectors. FAN is on the long edge of the board. The other one is for the rangefinder. Since it's on that edge, you have to plug it in before putting the electronics assembly onto the body.

Open the gripper fingers. Attach the camera mount assembly to the back plate with an M3x6 countersunk screw.

![](images/grip_arp/PXL_20261229_195049808.webp){ loading=lazy, width=45% } <!-- gripper body with fingers open, ready for the electronics mount -->
![](images/grip_arp/PXL_20261229_195057247.webp){ loading=lazy, width=45% } <!-- holding the electronics mount assembly up against the back plate -->
![](images/grip_arp/PXL_20261229_195112863.webp){ loading=lazy, width=45% } <!-- driving the center countersunk screw to attach the mount to the back plate -->

Screw two M3x14 screws into the holes that both hold on the electronics mount and secure the forks from the side that was left unfastened earlier.

![](images/grip_arp/PXL_20261229_195130386.webp){ loading=lazy, width=45% } <!-- driving a side screw through the mount ear into the fork -->
![](images/grip_arp/PXL_20261229_195156950.webp){ loading=lazy, width=45% } <!-- electronics mount installed, both side screws in -->

### Plug everything in

Plug the 2-wire red-black pressure sense plug coming out of the finger into the Gripper Hat's "pressure" socket.

![](images/grip_arp/PXL_20261229_195314916.webp){ loading=lazy, width=45% } <!-- tweezers plugging the red/black pressure sense cable into the Hat -->

Feed the the 3-wire finger drive motor cable through the hole in the frame edge and plug it into it's socket on the gripper hat.

![](images/grip_arp/PXL_20261229_195358858.webp){ loading=lazy, width=45% } <!-- tweezers plugging the 3-wire finger motor cable into the Hat -->

Feed the the 4-wire rangefinder cable through the hole in the frame edge and plug it into it's socket on the short edge of the gripper hat.

![](images/grip_arp/PXL_20261229_195412770.webp){ loading=lazy, width=45% } <!-- tweezers plugging the 4-wire rangefinder cable into the short-edge socket -->

Unpack the 64cm cable with male JST ZH plugs at both ends. Thread it through the hole at the top of the gripper until it comes out of the body near the raspberry pi. Plug this into the socket marked 24v/GND on the Gripper Hat. Stuff a loop of slack from this wire of about 10cm into the other wires. This makes it the right length for the pole added later.

![](images/grip_arp/PXL_20260623_152534718.webp){ loading=lazy, width=45% }
![](images/grip_arp/PXL_20261229_195514540.webp){ loading=lazy, width=45% } <!-- red/black power cable going into the hole in the top of the body -->
![](images/grip_arp/PXL_20261229_195601183.webp){ loading=lazy, width=45% } <!-- tweezers plugging the power cable into the 24v/GND socket -->

Image an SD card according to the instructions in [Raspi Setup](https://neufangled.com/docs/raspi_setup/) and insert it into the SD card slot.

![](images/grip_arp/PXL_20261229_195741656.webp){ loading=lazy, width=45% } <!-- tweezers pointing at the SD card inserted in the Pi's slot -->

## Pole and Marker

The marker is a large apriltag attached at the top of the pole where Stringman's lateral lines meet.
It was previously called the gantry and so you may find it referred to by that name.
The marker is connected to the gripper by a [27cm carbon fiber tube with a diameter of 10mm](https://www.aliexpress.us/item/3256809941492177.html). The tube can be cut to length either with a hacksaw or chop saw (slowly). Don't breath the dust.

Put a 10x15x4 bearing onto the tube followed by a 3/8" x 7/8" steel washer. the bearing belongs *above* the washer in the final orientation, so the bearing is closer to the marker end (top) and the washer to the gear end (bottom).

Now the marker will be attached to the top of the tube.

You can either print the marker in multi color for a more durable result or print it in white and add stickers.

=== "Multi-material print"

    If printing in multicolor, download `flat_marker_colored.3mf` from the [downloads](index.md#downloads) for this version

    Print in white and black PLA

    STLs are on the [downloads page](index.md#downloads)

=== "Single material with stickers"

    If printing with a single color printer, print in white PLA then apply stickers to all sides.

    This is the [sticker paper on amazon](https://www.amazon.com/dp/B092444Z49) and the [document with the marker images is here](https://docs.google.com/document/d/1B41dnssHsm1Db0LiHVgLatEv6H1jt0amIagw2v5_7dU/edit?usp=sharing). It must be printed without margins. The sticker for this part is "gantry"
    Cut the sticker sheet along the two grey lines to form two rectangular stickers of two tags each.

    ![](images/grip_arp/PXL_20260205_164916211.webp){ loading=lazy, width=45% } 
    ![](images/grip_arp/PXL_20260205_165341642.webp){ loading=lazy, width=45% } 

    Score a triangle in a corner on the back of each one. This makes it easier to remove the backing.
    Pleace a sticker onto the box so it straddles one corner and a marker ends up on each face. Note the orientation, the "stem" of the tree is at the bottom.

    ![](images/grip_arp/PXL_20260205_165401639.webp){ loading=lazy, width=45% } 
    ![](images/grip_arp/PXL_20260205_165456666.webp){ loading=lazy, width=45% } 
    ![](images/grip_arp/PXL_20260205_165525637.webp){ loading=lazy, width=45% } 
    ![](images/grip_arp/PXL_20260205_165608693.webp){ loading=lazy, width=45% } 
    ![](images/grip_arp/PXL_20260205_165947320.webp){ loading=lazy, width=45% } 

#### Glue-up

Prepare JB-weld Pasticweld Epoxy, a paper plate, a mixing stick, the pole with the bearing and washer in place, the marker and hang bar, and the helical gear cap.

Mix a small batch of epoxy according to the instructions. The remaining steps must be completed in five minutes.

![](images/grip_arp/PXL_20260808_191425561.webp){ loading=lazy, width=45% } 

Score, scratch or sand the bottom 10mm end of the tube for maximum glue adhesion. Spread epoxy onto that 10mm bottom end, then slide on the helical gear cap. Slide the washer down to the gear so the extra squeeze out makes it stick to the gear. Do not yet slide the bearing down so it stays clean while the epoxy sets.

![](images/grip_arp/gear_cap.png){ loading=lazy, width=45% } 

Apply epoxy to the top 4cm of the tube. Push it into the hole at the bottom fo the marker until fully seated. Clean off excess epoxy.

![](images/grip_arp/PXL_20260808_191648711.webp){ loading=lazy, width=45% } 
![](images/grip_arp/PXL_20260808_191911174.webp){ loading=lazy, width=45% } 

Insert the hang bar with the rounded corners facing down into the opening in the marker as shown.
Almost push it all the way, apply some epoxy at the joint then push it all the way in.

![](images/grip_arp/PXL_20260808_222125407.webp){ loading=lazy, width=45% } 
![](images/grip_arp/PXL_20260808_222236257.webp){ loading=lazy, width=45% }

Look through the tube to make sure it's clear. If there is a blob of epoxy partially blocking it, clear it now, while it's wet. Clear it with a coffee stirrer or disposable chopstick.

Allow these glue joints to cure for 24h.

Completed marker and pole

![](images/grip_arp/PXL_20260808_222254176.webp){ loading=lazy, width=45% } 

## Attach the pole and marker to the gripper

Feed the power supply plug from the gripper up through the pole of the marker tag until it comes out the top. If it gets hung up inside the tube, twist the tube back and forth and that tends to free it.

![](images/grip_arp/PXL_20261229_200511301.webp){ loading=lazy, width=45% }

Seat the gear and bearing into the wrist socket. The rotation doesn't matter it will be determined later during calibration. Press the gear in until the teeth mesh and the bearing is fully seated, then press the wrist block down into the cavity and secure with three M2x6 tapping screws from the STS3215 bag.

![](images/grip_arp/PXL_20261229_200546831.webp){ loading=lazy, width=45% }
![](images/grip_arp/PXL_20261229_200556255.webp){ loading=lazy, width=45% }
![](images/grip_arp/PXL_20261229_200620458.webp){ loading=lazy, width=45% }
![](images/grip_arp/PXL_20261229_200733818.webp){ loading=lazy, width=45% }

Install the front and back covers of the gripper with four M2x6 tapping screws. Ensure the cover is pressed all the way on so that the camera's viewing hole is not obstructed.

![](images/grip_arp/PXL_20260925_183558039.webp){ loading=lazy, width=45% }
![](images/grip_arp/complete_gripper.webp){ loading=lazy, width=45% }