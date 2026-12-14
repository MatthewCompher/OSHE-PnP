# 6. Feeder Hardware

V3 uses the **0816 tape feeder** (original design by mgrl), via a
[low-profile worm-gear remix](https://makerworld.com/en/models/778189-0816-low-profile-worm-gear-feeder-pick-and-place)
by [Hermida](https://makerworld.com/en/@ihermida) on MakerWorld that we modified further to fit standard fasteners. Each feeder has two moving
parts:

- a **servo** swings a lever that advances the tape by one pocket (4 mm for 0603/0805 paper tape);
- a small **peel motor** winds up the cover tape through a worm gear. A limit switch starts it
  when the cover tape goes slack and stops it once the tape is tight again, so it needs no control.
  This take-up mechanism is the remix's, unchanged.

This machine was built with three of them; the reels sit in the [reel holder](reel-holder.md). More feeders, or a different feeder design, can be used: see [More feeders, or a different feeder](../feeders/index.md#more-feeders-or-a-different-feeder).

The feeder design is licensed **CC BY-NC 4.0** (non-commercial), not CERN-OHL-S like the rest of the
hardware: see [Contributing and License](../project/contributing.md#license).

## Parts per feeder

| Qty | Part | Notes |
|---|---|---|
| 1 set | printed parts | one of each part in [Print the Parts: Feeders](printing.md#feeders) |
| 1 | MG90S-type metal-gear micro servo, **180°** | not a "360°" continuous-rotation servo; plastic-gear servos strip |
| 1 | N20 6 V gear motor | the cover-tape peel motor |
| 1 | limit switch | switches the peel motor (see the remix's model for where it sits) |
| 6 | M3 brass tapered heat-set inserts | |
| 9 | M3 screws, short | the exact length isn't critical |
| 3 | M3 nuts | |
| 1 | T-nut and screw | holds the feeder on the front rail |
| | hook-up wire | servo signal to the Uno; servo and motor power to the 5 V rail |

Shared by all feeders: the **Arduino Uno** (already in the machine as the second Klipper MCU) and
a **separate 5 V supply** with a +/− rail that powers every servo and peel motor, rated 3 A or more (this machine uses a Mean Well LRS-50-5, 5 V 10 A; see the [Bill of Materials](bom.md#electronics-and-power))
([Electronics and Wiring](electronics.md#components)).

## Print

The parts come from two places ([print list](printing.md#feeders)):

- **Our modified parts** (`bigSide`, `LittleSide`, `tape spring lever`, `swiper`) are one STEP file
  in `CAD/V3-Active/Feeder/Modified 0816 Feeder/`. Most slicers (Bambu Studio, OrcaSlicer,
  PrusaSlicer) open STEP files directly.
- **All the other printed parts are unchanged:** download them from the
  [worm-gear remix on MakerWorld](https://makerworld.com/en/models/778189-0816-low-profile-worm-gear-feeder-pick-and-place).

Purchased parts (servo, peel motor, limit switch, inserts and fasteners) aren't modelled.

The feeder parts were printed in PLA at 0.2 mm layers, 15 % infill, 3 walls and tree supports.
The remix's own 3MF puts some parts on PETG and TPU plates: print those parts in the material its
plates specify. Install the heat-set inserts with a soldering iron before assembly.

## Assemble

The feeder goes together like a standard 0816 feeder: everything mounts on the big side, then the
little side closes it like a cover.

1. Install the heat-set inserts with a soldering iron.
2. Fit everything else to **bigSide**: `lever`, `link`, `spring`, `tape spring lever`, `worm`, the
   15T and 16T gears, `backDoor`, the N20 peel motor and its limit switch, in the same places as
   on a standard 0816 feeder. The remix leaves a channel for the motor wires.
3. **Fit the servo arm at 0°.** Connect the servo (step 7), run `FEEDER_SET SLOT=n ANGLE=0`, and
   with the servo holding 0° press the arm (`swiper`) on in its rest position. Tighten the arm
   screw: a loose arm causes skipped or double feeds. Then `FEEDER_SET SLOT=n OFF=1`.
4. Screw the servo, with its arm on, into the feeder.
5. Put **LittleSide** on as the cover and screw it closed.
6. Check the lever by hand: it must drop into a sprocket hole, pull the tape one pocket, and lift
   out cleanly on the way back. The servo should never push the lever into a hard stop.
7. Wire the feeder:

    | Wire | Goes to |
    |---|---|
    | servo signal (orange / yellow / white) | the slot's Uno pin: slot 1 = **D3**, slot 2 = **D6**, slot 3 = **D5** |
    | servo + (red) and − (brown / black) | the 5 V rail, + and − |
    | peel motor, through its limit switch | the 5 V rail, + and −; the motors are daisy-chained from one feeder to the next |

    Join the 5 V rail's − to an Uno GND pin. Never power the servos or motors from the Uno's 5 V
    pin ([wiring rules](electronics.md#wiring-rules-we-learned)). Check the wire order before
    powering up: reversed power kills a micro servo instantly.

8. Mount the feeder on the front rail with a T-nut in the rail's slot. Slots are counted left to
   right from the front; slot 1 is the feeder against the
   [datum](../calibration/motion-homing.md#5-datum-reference).
9. Make sure the reel turns freely in the [reel holder](reel-holder.md): a dragging reel is the
   most common cause of short feeds.

## Set up and test

1. [Load tape](../feeders/loading-tape.md) and run `FEEDER_TOGGLE SLOT=n COUNT=3`: three clean
   advances of one pocket each.
2. If the tape falls short or the servo buzzes at the end of the stroke,
   [tune the stroke angle](../feeders/troubleshooting.md#tuning-the-stroke-angle). The feeders on
   this machine use 105° (F1, F2) and 90° (F3); start a new feeder at 105°.
3. [Teach the pick spot](../feeders/teaching.md).

The servo settings, macros and slot table are in [Feeders](../feeders/index.md).

Next: the [reel holder](reel-holder.md).