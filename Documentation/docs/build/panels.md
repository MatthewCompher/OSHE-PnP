# 7. Panels

Printed side and back panels close in the electronics under the staging plate and hold the optional
frame LED strips. **Only the `Back Inlet` panel is needed for the machine to work** (it holds the
AC power inlet); the rest are optional but recommended: they keep hands and dust away from the
electronics and the mains wiring.

![The panels fitted](../assets/panels/panels-16.jpg){ width="520" }

## Print

| Setting | Value |
|---|---|
| Material | PLA |
| Infill | 10 to 15 % gyroid |
| Walls | 2 to 3 |
| Top / bottom layers | 5 |
| Supports | none needed |

The `Panel Clip`s look best in an accent colour. For a two-colour logo, load
`Electronics Cap L2 Multicolor Insert` (and `R2`) together with `Electronics Cap L2` (and `R2`) as one
multi-material print.

## Parts

**Printed** (`CAD/V3-Active/Electrical/Electronic Panels/`)

| Qty | Part | Notes |
|---|---|---|
| 1 each | `Electronics Base L1`, `L2`, `L3`, `R1`, `R2`, `R3` | side panels, left and right |
| 1 each | `Electronics Cap L1`, `L2`, `L3`, `R1`, `R2`, `R3` | top edge of the side panels |
| 1 each | `Electronics LED L1`, `L2`, `L3`, `R1`, `R2`, `R3` | LED mounts under the Y-axis extrusion |
| 1 | `Back Inlet` | **required**: holds the AC inlet |
| 1 | `Back Solid` | |
| 6 | `Panel Clip x6` | accent colour; only if you add a bottom panel |

**Purchased** (links in the [Bill of Materials](bom.md))

| Qty | Part | Notes |
|---|---|---|
| 1 | AC power inlet | ours came from the Ender 3 power supply |
| 2 | WS2812B LED strips for the frame lights (optional) | 44 LEDs in all |
| 38 | M3 heat-set insert | |
| 44 | M3x8 screw | |
| 4 | M3x10 screw | back panels |
| 16 | M3 spring T-nut | LED mounts and back panels |

## Side panels

The steps show the **left** side; repeat them for the right.

![A finished side panel](../assets/panels/panels-04.jpg){ width="440" }

**1. Heat-set inserts.** Press M3 inserts into the marked holes of pieces 1, 2 and 3 of the
`Electronics Base`, `Electronics LED` and `Electronics Cap`.

![Insert positions](../assets/panels/panels-05.jpg){ width="440" }

**2. LED mounts.** Fix the first `Electronics LED` mount under the **Y-axis 2040 extrusion** with
M3 spring T-nuts and **M3x8** screws, then the other two the same way.

<div class="grid" markdown>

![The first LED mount under the Y-axis extrusion](../assets/panels/panels-06.jpg){ width="380" }

![The remaining LED mounts](../assets/panels/panels-07.jpg){ width="380" }

</div>

**3. Caps (and frame LEDs).** Fix the cap panels onto the LED mounts with **M3x8** screws. If you
want the frame lights, sandwich the LED strip in the slot between the LED mounts and the caps now.
Leave enough wire to reach the Arduino and to run around the back of the machine to the strip on
the other side.

![Caps on the LED mounts](../assets/panels/panels-08.jpg){ width="480" }

**4. Base panels.** Fix the base panel pieces with **M3x8** screws.

![The base panels](../assets/panels/panels-09.jpg){ width="480" }

**5. Panel clips (optional).** If you add a flat bottom panel (not part of the CAD), hold it with
the `Panel Clip`s and **M3x8** screws.

![Panel clips holding a bottom panel](../assets/panels/panels-10.jpg){ width="480" }

**6. Repeat steps 2 to 5 for the right side.**

## Back panels

![The back inlet panel](../assets/panels/panels-12.jpg){ width="440" }

**7. Heat-set inserts.** Press M3 inserts into the marked holes of the back panel.

![Back panel inserts](../assets/panels/panels-13.jpg){ width="400" }

**8. AC inlet.** Fit the AC power inlet in the cutout of the `Back Inlet` panel with **M3x8**
screws. Its wiring is in [Electronics and Wiring](electronics.md#wiring).

![The AC inlet in its cutout](../assets/panels/panels-14.jpg){ width="400" }

**9. Fit the back panels** with **M3x10** screws into M3 spring T-nuts.

![Back panels fixed with M3x10 screws](../assets/panels/panels-15.jpg){ width="480" }

Next: [Feeder hardware](feeders.md).
