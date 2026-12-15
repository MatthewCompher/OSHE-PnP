# 4. Toolhead

The toolhead carries everything that moves with the nozzle: the **Z axis** (a NEMA 17 driving a
short belt on an MGN7 rail), the **rotation motor** (the NEMA 11 from the LumenPnP kit, turning the
CP40 nozzle), the **down camera** and its two LEDs, and a lit logo. It mounts on the X carriage
(the MGN12) through a printed `Block`, which also clamps the two CoreXY belts.

The toolhead design is based on the [LumenPnP](https://www.opulo.io) toolhead by Opulo.

![The finished toolhead](../assets/toolhead/toolhead-22.jpg){ width="300" }

## Print

| Setting | Value |
|---|---|
| Material | PLA, except **`Main Body` and `Motor Block` in PETG** (higher heat resistance) |
| Infill | 15 % gyroid |
| Walls | 4 |
| Top / bottom layers | 5 |
| Supports | none needed |

Files are in `CAD/V3-Active/Toolhead/`; the editable Fusion 360 design is `PNP Toolhead.f3d`.

## Parts

**Printed**

| Qty | Part | Notes |
|---|---|---|
| 1 | `Main Body` | **PETG** |
| 1 | `Motor Block` | **PETG**; holds the rotation motor |
| 1 | `Spacer` | for the Z idler |
| 1 each | `Stopper 1`, `Stopper 2` | accent colour; Z rail stoppers |
| 1 | `Tensioner` | accent colour; Z belt tensioner |
| 1 | `Belt Clamp` **or** `Belt Clamp Thick` | accent colour; either one, the thick one is a little stronger |
| 1 | `Logo Plate` | |
| 1 | `Logo Insert` | **translucent** material: the logo LED shines through it |
| 1 each | `PUG Mount 1`, `PUG Mount 2` | accent colour; grip the wiring harness (or use `PG7 Mount` with a PG7 cable gland instead) |
| 1 each | `LED Mount 1`, `LED Mount 2` | accent colour; the down-camera lights |
| 1 | `Block` | joins the toolhead to the MGN12 carriage |
| 2 | `Belt Retainer` | clamp the CoreXY belts to the `Block` |

**Purchased** (links in the [Bill of Materials](bom.md))

| Qty | Part |
|---|---|
| 1 | NEMA 17 stepper (Z) |
| 1 | LumenPnP toolhead kit: NEMA 11 hollow-shaft motor, nozzle adapter, rotary fitting, camera mask |
| 1 | GT2 20T drive pulley, 5 mm bore |
| 1 | GT2 20T idler, 5 mm bore |
| | GT2 belt, 6 mm (a short loop for Z) |
| 1 | MGN7H linear rail, 100 mm, with carriage |
| 1 | down camera: Arducam 12MP USB |
| 3 | WS2812B single-LED boards (2 camera lights, 1 logo) |
| 1 | Samsung CP40 nozzle tip, N08 to start |
| | wire, 22 or 24 AWG |

**Inserts and fasteners**

| Qty | Part | Where |
|---|---|---|
| 9 | M2 heat-set insert | Main Body (rail 5, camera 4) |
| 8 | M3 heat-set insert | Main Body, Motor Block, Tensioner, PUG Mount 1 |
| 4 | M2x4 screw | rotation motor block |
| 4 | M2x6 screw | camera |
| 5 | M2x8 screw | MGN7 rail |
| 4 | M2.5x4 screw | rotation motor |
| 6 | M3x6 screw | LED mounts (2), belt retainers (2 each, 4) |
| 9 | M3x8 screw | Z motor 4, rail stoppers 2, belt clamp 1, PUG mount 2 |
| 1 | M3x30 screw | belt tensioner |
| 1 | M5x25 screw | Z idler |
| 1 + | M5 washer | Z idler, to adjust its position if needed |
| 4 | M3x8 socket head screw | `Block` to the MGN12 carriage |
| 2 | M3x10 socket head screw | toolhead to the `Block` |

## Build the toolhead

**1. Heat-set inserts.** Press the inserts into the marked holes of the `Main Body`: the larger
holes take **M3** inserts, the smaller ones **M2**.

![Insert positions on the main body](../assets/toolhead/toolhead-04.jpg){ width="480" }

**2. Z motor.** Fit the NEMA 17 in its place with **4 M3x8** screws.

![Z motor and its four screws](../assets/toolhead/toolhead-05.jpg){ width="300" }

**3. Pulley.** Fit the GT2 pulley on the Z motor, the way round shown. The end of the shaft should
be about flush with the top of the pulley. Thread-locker on the set screws is a good idea.

![The pulley on the Z motor](../assets/toolhead/toolhead-06.jpg){ width="360" }

**4. Idler.** Fit the GT2 idler and the `Spacer` with an **M5x25** screw threaded into the main
body. If the belt doesn't run straight later, shift the idler with M5 washers or extra spacers.

![Idler and spacer](../assets/toolhead/toolhead-07.jpg){ width="420" }

**5. Z rail.** Fit the MGN7 rail with **5 M2x8** screws. Don't take the carriage off the rail to do
it (the picture leaves it out only to show the screws). Keep rubber stoppers on the rail ends until
the printed ones are on.

![The MGN7 rail and its five screws](../assets/toolhead/toolhead-08.jpg){ width="360" }

**6. Rail stoppers.** Fit `Stopper 1` and `Stopper 2` with **2 M3x8** screws. They can be a tight
fit, depending on your rail.

![The two rail stoppers](../assets/toolhead/toolhead-09.jpg){ width="440" }

**7. More inserts.** Press **M3** inserts into the `Motor Block` and the `Tensioner`.

![Inserts in the motor block and tensioner](../assets/toolhead/toolhead-10.jpg){ width="400" }

**8. Rotation motor block.** Fix the `Motor Block` to the MGN7 carriage with **4 M2x4** screws.

![Motor block on the Z carriage](../assets/toolhead/toolhead-11.jpg){ width="320" }

**9. Belt tensioner.** Slide one end of the belt into the slot in the `Tensioner`, then fit the
tensioner with the **M3x30** screw. Tighten it only until the top of the tensioner is flush with
the top of the motor block.

![Belt tensioner and its slot](../assets/toolhead/toolhead-12.jpg){ width="400" }

**10. Belt.** Wrap the belt around the pulley and the idler. Cut it so it ends just past the belt
clamp, then fit the `Belt Clamp` (or `Belt Clamp Thick`) with an **M3x8** screw.

![Belt around the pulley and idler, and the belt clamp](../assets/toolhead/toolhead-13.jpg){ width="480" }

**11. Tension the belt** with the M3x30 tensioner screw, just tight enough that it doesn't slip.

![Tensioning with the M3x30 screw](../assets/toolhead/toolhead-14.jpg){ width="300" }

**12. Rotation motor.** Fit the NEMA 11 with **4 M2.5x4** screws, then fit the nozzle adapter onto
the motor.

![Rotation motor and nozzle adapter](../assets/toolhead/toolhead-15.jpg){ width="440" }

**13. Logo.** Put the `Logo Insert` and its LED into the `Logo Plate`, and slide the plate into the
main body.

![Logo plate sliding into the main body](../assets/toolhead/toolhead-16.jpg){ width="320" }

**14. PUG mount.** Press an **M3** insert into `PUG Mount 1`. Fix it to the toolhead with an
**M3x8** screw. Once the wiring harness is in place, fit `PUG Mount 2` around it with another
**M3x8**.

<div class="grid" markdown>

![Insert in the first PUG half](../assets/toolhead/toolhead-17.jpg){ width="240" }

![The two PUG halves on the toolhead](../assets/toolhead/toolhead-18.jpg){ width="440" }

</div>

**15. Camera LED mounts.** Fit `LED Mount 1` and `LED Mount 2` with **M3x6** screws.

![The two LED mounts](../assets/toolhead/toolhead-19.jpg){ width="360" }

**16. LED wiring.** The three LEDs are one chain: from the main control board to the **logo LED**
first, then the **left** camera LED, then the **right** camera LED (that's LED 1, 2 and 3 in
[Lighting](../guides/lighting.md)). Cut the wires to follow the route shown, and put each LED in its
slot once it's wired.

![LED wire route](../assets/toolhead/toolhead-20.jpg){ width="440" }

**17. Down camera.** Fit the camera with **4 M2x6** screws. Its cable follows the same route as the
LED wires.

![The down camera and its four screws](../assets/toolhead/toolhead-21.jpg){ width="360" }

**18. Nozzle tip.** Push an **N08** CP40 tip onto the nozzle adapter ([Nozzle Tips](../guides/nozzle-tips.md)).

## Mount it on the gantry

The `Block` goes on the X carriage first, then the CoreXY belts are clamped to it, then the
toolhead goes on the block.

1. Fix the `Block` to the MGN12 carriage with **4 M3x8** socket head screws.
2. **Run the first CoreXY belt** in the CoreXY pattern (each belt runs motor -> idlers -> XY joint,
   the two crossing at the back) and clamp its ends to the `Block` with a `Belt Retainer` and
   **2 M3x6** screws. Crimp each belt end with a copper crimp.
3. **Cut the second belt to exactly the same length** as the first, run it the same way on the
   other side, and clamp it with the second `Belt Retainer` and **2 M3x6** screws.
4. **Tension both belts** with the M3x40 screws in the idler-side tensioners
   ([3.1 Idler Side](frame/idler-side.md)): just tight enough that they don't slip, and both
   equally tight.
5. Fix the toolhead to the `Block` with **2 M3x10** socket head screws.
6. Move the carriage by hand (motors unplugged) over the whole area: it must glide without tight
   spots.

The down camera then sits about 11.5 mm above a PCB. Its wiring (camera USB to the Pi, LEDs and
both motors to the Octopus, the NEMA 11 through its Molex Micro-Latch plug) is in
[Electronics and Wiring](electronics.md).

Next: [Electronics and wiring](electronics.md).
