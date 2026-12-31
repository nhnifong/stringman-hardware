# Anchor Build Guide

Hardware version: **{{ hw.name }}**

**Print time**: 40h  
**Build time**: 1.5h

## Resources

 * [Hardware Kit](https://neufangled.com/stringman-hardware-kit)
 * [Print Guide](print_guide.md)
 * [Parts list for this version](index.md#parts-list) (prices and where to buy them: [Bill of Materials](https://neufangled.com/bom))

## Tool list

 - Mini screwdriver with a bit set. [Manual](https://www.amazon.com/dp/B01KB02F9C) or [Electric](https://www.amazon.com/dp/B09MR5HFPB)
 - Super glue ([loctite super glue “professional liquid”](https://www.amazon.com/dp/B07VL6MP94?ref_=ppx_hzsearch_conn_dt_b_fed_asin_title_1&th=1) recommended)
 - Wire strippers ranging from 18 to 28 AWG 
 - [Crimping tool with JST-PH housings](https://www.amazon.com/Taiss-Crimping-Connector-Connectors-Ratcheting/dp/B0C6PTZQ8Q)

### Soldering

Two steps require splicing connectors onto the end of the gray FEP powerline.
Performing a soldered splice is the strongest if done according to the method described at [Splice the line](#splice-the-line).

An alternative is [26-24 AWG solder seal connectors](https://www.amazon.com/dp/B0CL1Q75VS). They will work, but have less tensile strength and could break if either end of the line takes the full weight of the gripper, which shouldn't happen under normal use.

## Spools

A full system needs three regular having fishing line, referred to below as "regular" spools and one power spool which has cable wound on it.
Spool side A is different on the powerline spool, it has a wider center hole. By convention, regular spools are usually printed in blue, and power spools are printed in orange.

Attach side A to side B by aligning the tabs and twisting to lock it in place. If you printer gives a loose fit, fix these with cyanoacrylate glue.

![](images/anc_arp/spool_align.webp){ loading=lazy, width=45% }
![](images/anc_arp/spool_tab.webp){ loading=lazy, width=45% }
![](images/anc_arp/spool_locked.webp){ loading=lazy, width=45% } 

### Regular spools (create 3 per system)

Pop the support material out of the screw head pockets if you haven't already by pushing a tool through them.

![](images/anc_arp/spool_support_push.webp){ loading=lazy, width=45% }
![](images/anc_arp/spool_support_out.webp){ loading=lazy, width=45% }

Press the spool onto the motor until fully seated. twist until the holes align, secure with 3 M3x8 screws.

![](images/anc_arp/spool_motor_parts.webp){ loading=lazy, width=45% }
![](images/anc_arp/spool_motor_seated.webp){ loading=lazy, width=45% }
![](images/anc_arp/spool_motor_screws.webp){ loading=lazy, width=45% }

Put an M4x12 screw through a 4x13x5 bearing follow by 2 M4 washers, then screw it into the 4 mm hole in the center of the spool with a dab of superglue or loctite.

![](images/anc_arp/spool_bearing_parts.webp){ loading=lazy, width=45% }
![](images/anc_arp/spool_bearing_stack.webp){ loading=lazy, width=45% }
![](images/anc_arp/spool_bearing_installed.webp){ loading=lazy, width=45% }
![](images/anc_arp/spool_bearing_side.webp){ loading=lazy, width=45% }

Thats one regular spool complete. Build a total of three regular spools

### Powerline spools (create 1 per system)

#### Prepare the slip ring

Trim the non-spinning leads of the slip ring to 13cm, and strip to 3mm.

![](images/anc_arp/PXL_20261218_135429660.webp){ loading=lazy, width=45% }

Crimp a JST PH female wire terminal onto both stripped ends, and insert them into a 2P JST-PH female housing. GND goes on pin 1 as pictured, and 24v on pin 2.
Pin 1 is on the right when looking directly into the mating front face with the keying ridge facing up.

![](images/anc_arp/PXL_20261218_135516586.webp){ loading=lazy, width=45% }
![](images/anc_arp/PXL_20261218_135807776.webp){ loading=lazy, width=45% }
![](images/anc_arp/PXL_20261218_140426262.MP.webp){ loading=lazy, width=45% }

Place the slip ring into the slip ring block and secure it using 2 M3x8 screws with an m4 washer on each in the 2 out of 3 accessible screw holes. 

![](images/anc_arp/PXL_20260406_222724209.webp){ loading=lazy, width=45% } 

### Assemble the spool

Glue the 1cm abs tube (included in the kit) into the hole in the powerline spool side A. You can use a coin to press it in. 

![](images/anc_arp/power_spool_tube_parts.webp){ loading=lazy, width=45% }
![](images/anc_arp/power_spool_tube_placed.webp){ loading=lazy, width=45% }
![](images/anc_arp/power_spool_tube_coin.webp){ loading=lazy, width=45% }

Set this aside for the glue to dry completely before proceeding.

??? tip "Creating the 1cm tube"

    Use an "imp" pipe cutter to cut an 10 mm long peice of 10 mm diameter ABS tube. The same tube used on the marker tag of the arp gripper.

    ![](images/anc_arp/PXL_20260406_205618415.webp){ loading=lazy, width=45% } 
    ![](images/anc_arp/PXL_20260406_210024131.webp){ loading=lazy, width=45% } 

When dry, put 3/8 * 7/8 stainless steel washer on the plastic tube, followed by a 10x15x4 bearing.

![](images/anc_arp/power_spool_bearing_parts.webp){ loading=lazy, width=45% }
![](images/anc_arp/power_spool_bearing_fitted.webp){ loading=lazy, width=45% }

Double check that the washer and blue bearing are fitted onto the protruding plastic tube, then thread the slip ring wires from its rotating side through the tube in the spool about half way, and using the access you still have to the back of the spool, thread the wire out the side of the spool through the wire hole. Ensure the two wires dont cross so they sit flat in the channel. don't sinch it all the way down yet in order to leave room for the screws that secure the motor.

![](images/anc_arp/power_spool_wire_insert.webp){ loading=lazy, width=45% }
![](images/anc_arp/power_spool_wire_through.webp){ loading=lazy, width=45% }
![](images/anc_arp/power_spool_wire_loop.webp){ loading=lazy, width=45% }
![](images/anc_arp/power_spool_wire_channel.webp){ loading=lazy, width=45% }
![](images/anc_arp/power_spool_wire_slack.webp){ loading=lazy, width=45% }

Press the motor into the spool, align the holes and secure with 3 M3x8 screws.
Now fully seat the slip ring against the side of the spool by gently pulling the wires through.

![](images/anc_arp/power_spool_motor_insert.webp){ loading=lazy, width=45% }
![](images/anc_arp/power_spool_motor_screws.webp){ loading=lazy, width=45% }
![](images/anc_arp/power_spool_motor_secured.webp){ loading=lazy, width=45% }
![](images/anc_arp/power_spool_slip_ring_seated.webp){ loading=lazy, width=45% }

!!! tip "Avoid cross threading the motor screws"

    Whenever you screw M3x8 screws into these motors, first turn the screw backwards one full turn until you feel it drop into the thread, then tighten. Cross threading will irreversibly damage the motor's internal threads.


## Electronics

Assemble a Raspberry Pi 3A+ with a Stringman imaged SD card and single heat sink on the broadcom chip. Note that the 3A+ image is different from the Zero2W image. See [Image SD card](https://neufangled.com/docs/raspi_setup/#image-sd-card) for downloads and flashing instructions.

![](images/anc_arp/PXL_20260925_180133525.webp){ loading=lazy, width=45% }

Solder a spring antenna onto the QIACHIP RX480E-1A receiver and solder the receiver to the stringman anchor hat as shown.

### Pair the receiver

The receiver works with any 433mhz learning code remote.

Before connecting the anchor hat to a raspberry pi, bind the receiver to two buttons on the remote that will turn the system on and off.

Connect power to the hat's barrel jack. Press the button near the barrel jack three times to place the receiver in latching mode. You should see it's light flashing. press the button you will use to turn on the system, followed by the button you will use to turn it off. The receiver is now bound, remove the power and wait about 20 seconds for the hat's capacitors to discharge. 

### Install the hat on the pi

Press the anchor hat onto the pi.
Put cylindrical spacers in the corners between the two boards and insert two M2.5x18 screws in the holes at the corners, through the hat, spacers, and pi.

Under the barrel jack, wedge an "odd spacer 2". the part looks like a single peg lego piece and supports the barrel jack so it can't bend the hat down when you push a plug into it.

![](images/anc_arp/PXL_20260925_180204058.webp){ loading=lazy, width=45% }
![](images/anc_arp/PXL_20260925_180109641.webp){ loading=lazy, width=45% }

!!! warning "Protect the SD card"

    The SD card sits opposite the spacer. Do NOT put any force on the SD card or its slot when installing the odd spacer, cards can crack easily.


### Camera sub-assembly.
    
Carefully unpack the a Camera Module 3 standard FOV. Leave the white (full size) ribbon cable attached.

With the camera face down on something soft to protect it's autofocus mechanism, screw it into the adjustable tilt adapter as shown using two M2x4 screws in opposite corners.

![](images/anc_arp/PXL_20261218_142326628.webp){ loading=lazy, width=45% } 
![](images/anc_arp/PXL_20261218_142349551.webp){ loading=lazy, width=45% }

Insert the other end of the ribbon cable into the rasberry pi 3a's camera ribbon connector (the one near the center of the board) as pictured. The ribbon cable has excess length, so tuck an extra fold of it under the hat.

![](images/anc_arp/PXL_20261218_142456504.webp){ loading=lazy, width=45% } 
![](images/anc_arp/PXL_20261218_142510454.webp){ loading=lazy, width=45% } 

### Install Pi into anchor frame.

Screw the raspberry pi into the electronics box on the bottom of the frame. First using the two M2.5x18 screws, followed by one M2.5x6 screw in the remaining accessible corner. The camera should hang out of the window at the front.

![](images/anc_arp/PXL_20260925_180426721.webp){ loading=lazy, width=45% } 
![](images/anc_arp/PXL_20260925_180446842.webp){ loading=lazy, width=45% } 
![](images/anc_arp/PXL_20260925_180509302.webp){ loading=lazy, width=45% } 
![](images/anc_arp/PXL_20260925_180721337.webp){ loading=lazy, width=45% } 

flip the camera over and wedge it between the two protrusions on the frame.
Insert the toothed arm into the corresponding slot on the frame.
Take care to align the screw holes on each side and screw two M2.5x6 screws into the the sides of the adapter, securing it to the frame.

The first is easy, the second requires some slight bending of the camera adapter. This is intentional and keeps the toothed arm tightly engaged. It should be possible after adding these screws to click back and forth to different tilt settings by pushing against the top or bottom of the adapter. Two teeth showing is a normal setting suitable for most rooms.

If you plan to use a USB-ethernet adapter to connect during winding, postpone the final attachment of the camera to leave the USB port accessible.

![](images/anc_arp/PXL_20260925_180551290.mp4){ loading=lazy, width=45% } 

![](images/anc_arp/PXL_20260808_142731765.webp){ loading=lazy, width=45% } 
![](images/anc_arp/PXL_20260808_142742175.webp){ loading=lazy, width=45% }
![](images/anc_arp/PXL_20260808_142958823.webp){ loading=lazy, width=45% }

### Install the fan

Install a 4-wire 3007 PWM fan blowing out in the slot in the back of the frame. Feed the wire through, plug it into the matching port on the hat, then secure it with two M3x8 screws in opposite corners. For most fans of this type, that means the sticker faces out.

![](images/anc_arp/PXL_20261028_173857071.webp){ loading=lazy, width=45% }
![](images/anc_arp/PXL_20261028_173922360.webp){ loading=lazy, width=45% }

## Frame

Flip the frame right side up. From this point on it can be very helpful to have a beanbag to place the mechanism on at any angle while driving screws.

![](images/anc_arp/PXL_20261028_173944888.webp){ loading=lazy, width=45% }

Install the lower spool first. Insert the plug downwards through the rectangular hole on the lower spool side of the frame. Align the motor's shaft so the gap points down and the flat sides are vertical. slide it into the slot, pulling the wire through as you go. seat it fimly in the slot, and in the bearing cup on the other side. spin and confirm it's not crooked. Secure the motor from the outside of the frame with 3 M3x8 screws.

![](images/anc_arp/lower_spool_parts.webp){ loading=lazy, width=45% }
![](images/anc_arp/lower_spool_shaft.webp){ loading=lazy, width=45% }
![](images/anc_arp/lower_spool_thread_plug.webp){ loading=lazy, width=45% }
![](images/anc_arp/lower_spool_slot.webp){ loading=lazy, width=45% }
![](images/anc_arp/lower_spool_seated.webp){ loading=lazy, width=45% }
![](images/anc_arp/lower_spool_screws.webp){ loading=lazy, width=45% }

Install the upper spool next. Complete one anchor with a regular upper spool and one anchor with a powerline upper spool.

=== "Regular upper spool"

    Press the printed regular bearing block onto the bearing that protrudes from the unmounted spool.

    ![](images/anc_arp/upper_spool_parts.webp){ loading=lazy, width=45% }
    ![](images/anc_arp/upper_spool_block.webp){ loading=lazy, width=45% }
    ![](images/anc_arp/upper_spool_block_side.webp){ loading=lazy, width=45% }

    Thread the motor's plug through the frame past the electronics, align the shaft, and align the bearing block on the other side then slide it straight down.

    ![](images/anc_arp/upper_spool_thread_plug.webp){ loading=lazy, width=45% }
    ![](images/anc_arp/upper_spool_shaft.webp){ loading=lazy, width=45% }
    ![](images/anc_arp/upper_spool_lowering.webp){ loading=lazy, width=45% }
    ![](images/anc_arp/upper_spool_seated.webp){ loading=lazy, width=45% }

    Secure the motor with 3 M3x8 screws from the outside of the frame, and secure the bearing block with two M3x10 tapping screws.

    ![](images/anc_arp/upper_spool_motor_screws.webp){ loading=lazy, width=45% }
    ![](images/anc_arp/upper_spool_block_screws.webp){ loading=lazy, width=45% }
    ![](images/anc_arp/upper_spool_block_secured.webp){ loading=lazy, width=45% }
    ![](images/anc_arp/upper_spool_done.webp){ loading=lazy, width=45% }

=== "Powerline upper spool"

    The powerline spool already has the slip ring block on it from a [previous step](#powerline-spools-create-1-per-system). Sinch the wire down firmly by pulling it through the spool till the slip ring cannot get any closer to the spool.

    ![](images/anc_arp/power_upper_spool_parts.webp){ loading=lazy, width=45% }

    Thread the motor's plug through the frame past the electronics, align the shaft, and align the slip ring block on the other side then slide it straight down.

    ![](images/anc_arp/power_upper_spool_shaft.webp){ loading=lazy, width=45% }
    ![](images/anc_arp/power_upper_spool_lowering.webp){ loading=lazy, width=45% }
    ![](images/anc_arp/power_upper_spool_seated.webp){ loading=lazy, width=45% }

    Secure the motor with 3 M3x8 screws from the outside of the frame

    ![](images/anc_arp/power_upper_spool_motor_screws.webp){ loading=lazy, width=45% }
    
    Thread the JST-PH plug from the slip ring down through the channel in the center of the frame and out near the electronics. It can remain unplugged for now.

    ![](images/anc_arp/power_upper_spool_plug_channel.webp){ loading=lazy, width=45% }
    ![](images/anc_arp/power_upper_spool_plug_out.webp){ loading=lazy, width=45% }
    
    Secure the slip ring block with two M3x10 tapping screws.

    ![](images/anc_arp/power_upper_spool_block_secured.webp){ loading=lazy, width=45% }

!!! warning "bearing block may have to be pushed away from the spool"

    The block should not touch the spool. if it does, pry it back by 2mm with a flat object. The spool should spin freely.

    ![](images/anc_arp/PXL_20261028_174359714.webp){ loading=lazy, width=45% } <!-- close-up from above: bearing block seated between the spools -->
    ![](images/anc_arp/PXL_20261028_174431682.webp){ loading=lazy, width=45% } <!-- same close-up with a screwdriver driving a bearing block screw -->

The part titled "sunglasses" is a U-shaped bar which should be printed in the same color as the anchor cover (white usually). Secure the "sunglasses" to the top of the frame with 4 M3x10 tapping screws.

![](images/anc_arp/sunglasses_part.webp){ loading=lazy, width=45% }
![](images/anc_arp/sunglasses_top.webp){ loading=lazy, width=45% }
![](images/anc_arp/sunglasses_side.webp){ loading=lazy, width=45% }

## Spool winding

Winding is performed by running a post-assembly script on the anchor (qa-anchor-arp)
It sets motor ids, winds the correct amount of line for the spool type, and checks the camera.

This video summarizes the process for a non powerline anchor:

![](images/anc_arp/non_powerline_spool_summary.mp4){ loading=lazy, width=45% }

Flip the anchor onto it's back on a beanbag, plug in the upper motor, but leave the other disconnected. If this is a power anchor leave the slip ring disconnected too. Connect power to the barrel jack.

You can connect the anchor to your network in one of two ways.

1. Moving the camera out of the way to access the USB port where you can connect a [USB to ethernet adapter](https://www.amazon.com/dp/B00L32UUJK).
2. Connect to wifi by showing a QR code to the camera after powerup as described [here](install_guide.md#connect-all-components-to-wifi).

![](images/anc_arp/winding_one_motor_plugged.webp){ loading=lazy, width=45% }

With the anchor powered on and connected to your network, log into the anchor over ssh.

    ssh pi@<hostname or ip>

Password `Fo0bar!!`. Then run

    /opt/robot/env/bin/pip install --upgrade "nf_robot[pi]"
    /opt/robot/env/bin/qa-anchor-arp --wind-speed 0.25

Follow the prompts. It will ask you to plug in motors in a way that the ID's can be set correctly.

!!! note "If you lose your connection at this step, just log back in and run the script again, it will pick up where it left off."

Once motor ids are set, it prompts you to wind the spools. If you are not ready to wind a particular spool or need to skip it, answer no (n) at the prompt for that spool, you can come back to it later by running the script again.

### Fishing line spools

Before winding a fishing line (regular) spool, tie the end of the line to the small tie off point on the spool with a [buntline hitch](https://www.animatedknots.com/buntline-hitch-knot).

![](images/anc_arp/fishing_line_supply.webp){ loading=lazy, width=45% }
![](images/anc_arp/fishing_line_tie_off.webp){ loading=lazy, width=45% }
![](images/anc_arp/fishing_line_hitch_loose.webp){ loading=lazy, width=45% }
![](images/anc_arp/fishing_line_hitch_snug.webp){ loading=lazy, width=45% }

Hold the supply spool loosely in a clear place. Winding starts after answering yes (y) for a spool and pressing enter in the `/opt/robot/env/bin/qa-anchor-arp` script.

![](images/anc_arp/fishing_line_winding.mp4){ loading=lazy, width=45% }

When winding is finished, feed the line end out of the sunglasses from back to front, then tie a carabiner on the end with a [palomar knot](https://www.animatedknots.com/palomar-knot). If you have both colors, tie silver on the left side, and black on the right side. That way it matches the bar colors on the marker.

![](images/anc_arp/fishing_line_line_end.webp){ loading=lazy, width=45% }
![](images/anc_arp/fishing_line_through_sunglasses.webp){ loading=lazy, width=45% }
![](images/anc_arp/fishing_line_carabiner.webp){ loading=lazy, width=45% }

### Power line spools

Rotate the powerline spool backwards with the red and black leads wrapping around it until the tie off point is showing. cut the red and black leads about 3cm from the tie off point as shown.

![](images/anc_arp/powerline_cut_leads.webp){ loading=lazy, width=45% }

Feed the bare end of the cable into the front of the "sunglasses". Pull a lot of slack through, and then feed the cable through the spool's tie off hole in the other direction, from the back of the anchor to the front, as pictured.

![](images/anc_arp/powerline_through_sunglasses.webp){ loading=lazy, width=45% }
![](images/anc_arp/powerline_through_tie_off.webp){ loading=lazy, width=45% }

Pull more slack through the tie off hole and tie a simple square knot. **Do not cinch it tight yet**.

![](images/anc_arp/powerline_tie_off_knot.webp){ loading=lazy, width=45% }
![](images/anc_arp/powerline_knot_rotated.webp){ loading=lazy, width=45% }

#### Splice the line

Place the anchor so that the grey wire and the red/black leads of the slip ring can be butted together in a helping hands or printed wire splicing jig.

Collect one 2mm heat shrink, one 3mm heat shrink, and two 5mm heat shrinks. Cut the two narrow ones in half. Place a 5mm over the grey wire, and the two halves of the 3mm over the red and black wires. Set the other peices aside for later.

![](images/anc_arp/splice_heat_shrink.webp){ loading=lazy, width=45% }
![](images/anc_arp/splice_tubes_on.webp){ loading=lazy, width=45% }

Splice the grey power line to the slip ring wires using solder and heat shrink. The strongest Splice is made by making a hook with the exposed wire at the end of each line, hooking each to it's partner, sqeezing it tight, then soldering it, and covering it in heat shrink.

 * <span class="wire-brown">Brown</span> to <span class="wire-red">Red</span>
 * <span class="wire-blue">Blue</span> to <span class="wire-black">Black</span>

![](images/anc_arp/splice_stripped.webp){ loading=lazy, width=45% }
![](images/anc_arp/splice_hooks.webp){ loading=lazy, width=45% }
![](images/anc_arp/splice_joined.webp){ loading=lazy, width=45% }

Shrink the 3mm tube around the individual conductors, and the 5mm tube around those.

![](images/anc_arp/splice_inner_shrink.webp){ loading=lazy, width=45% }
![](images/anc_arp/splice_complete.webp){ loading=lazy, width=45% }

!!! tip "Stripping"

    I get the best results stripping the jacket of the cable with the 18 AWG jaws of my wire stripper, and the cores with 28 AWG on a smaller wire stripper.

Now take out the slack in the square knot enough the covered splice sits at the base of the spool, but not enough that the splice takes any of the weight. The knot should take the weight if it comes to that.

![](images/anc_arp/powerline_knot_slack.webp){ loading=lazy, width=45% }
![](images/anc_arp/powerline_knot_cinched.webp){ loading=lazy, width=45% }

#### Wind the powerline cable

Once the splice is complete, winding the powerline cable is similar to the fishing line. I typically put light tension on the wire by letting it slide over my thumbnail as it is wound. Unless you are experienced at winding powerline spools, run the script at a quarter of normal winding speed:

    /opt/robot/env/bin/qa-anchor-arp --wind-speed 0.25

Answer yes (y) to the upper spool and press Enter to begin winding.

![](images/anc_arp/powerline_winding_thumbnail.webp){ loading=lazy, width=45% }

When winding is complete, confirm the slip ring is not plugged into the PCB so it's not energized, and cut the powerline to length.

Tie a carabiner to the end of the line with a [buntline hitch](https://www.animatedknots.com/buntline-hitch-knot) such that the knot takes the weight and the splice at the end is protected from any mechanical stress.

![](images/anc_arp/powerline_carabiner_loop.webp){ loading=lazy, width=45% }
![](images/anc_arp/powerline_carabiner_hitch.webp){ loading=lazy, width=45% }

Finally, splice the JST-ZH male connector onto the end of the powerline about 5cm below the carabiner knot using the same splice technique from the other end of the powerline, and with heat shrink tubing on both the individual conductors and the outer jacket.

Blue to black, brown to red.

![](images/anc_arp/powerline_jst_splice_done.webp){ loading=lazy, width=45% }

### Finishing the anchor

The script will prompt you to measure the friction of the motors. before answering yes to this step, pull out a 30cm of slack between the carabiner and hole and let lines hang free. Run the friction measurement.

Finally the script prompts for a camera feed test, and then completes. Power off the anchor by running `sudo shutdown now` and pulling the power when the light goes off.

Once powered off, if this is a powerline spool, connect the slip ring's power to the PCB.

Finally, make sure the black motor cables are tucked away properly in the cavity under the anchor.

![](images/anc_arp/PXL_20260621_211428575.webp){ loading=lazy, width=45% }

If an ethernet adapter was used, remove it and put the camera back where it belongs and secure it with two M2.5x6 screws as shown in the section where it was originally described.

Guide the lines through the holes of the face plate, sliding the face on from the front until the two side wings click past the protrusions on the 'sunglasses' part. Secure the face with a single M2.5x6 screw on the bottom.

## Create the Eyelets

Create two eyelets. Print two copies of the body in a strong material, ideally in a color that matches your wall. For example white Polymaker Fiberon PET-FG15.

Insert an M4 lock nut in the back of each eyelet body, then screw an M4 eye bolt bolt in from the front.

![](images/anc_arp/eyelet_nut.webp){ loading=lazy, width=45% }
![](images/anc_arp/eyelet_bolt.webp){ loading=lazy, width=45% }
![](images/anc_arp/eyelet_complete.webp){ loading=lazy, width=45% }

Complete!

Refer to the [Unboxing and Installation](install_guide.md) page when you are ready to mount it in a room.