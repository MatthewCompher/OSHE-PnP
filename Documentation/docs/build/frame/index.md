# 3. Frame and Motion

The frame is built as four sub-assemblies that come together at the end:

1. [Idler side](idler-side.md): the two **front** legs with the belt tensioners, joined by a 4040
   extrusion.
2. [Motor side](motor-side.md): the two **back** legs with the XY motors, joined by a 4040 and a
   2020 extrusion.
3. [CoreXY gantry](gantry.md): the two XY joints, the X rail and the two Y rails.
4. [Staging plate](staging-plate.md): the plate the board sits on, on its two extrusions and
   brackets.
5. [Put it together](final-assembly.md): join everything, then add the belts, up camera, board
   mounts and touchscreen.

Every printed part is listed with its quantity in [Print the Parts](../printing.md), and every
purchased part in the [Bill of Materials](../bom.md).

## Before you start

- **Material:** PLA works for every part; PETG is recommended for the XY motor mounts (Motor Side),
  in case a motor ever runs hot.
- **Set aside 8 M5x50 socket head screws.** They join the gantry to the frame at the very end.
- **Tools:** metric hex keys, a **rubber mallet** (the dovetailed leg parts are a tight fit), and a
  **soldering iron** for the heat-set inserts.
- **Leg bottoms point outward**, on every leg.
- **A and B parts are mirror images.** Never mix A and B parts in one leg. The leg middles, leg
  spacers and 4040 spacers are the same on every leg.
- **Bearing stacks:** wherever flanged bearings are used, they go in pairs with the **flanges on the
  outside**, and an **M5 washer above and below** each pair.

## Purchased parts used in this section

| Part | Qty | Used in |
|---|---|---|
| Flanged ball bearing F695-2RS (5 x 13 x 4 mm) | 20 | idler side 4, motor side 12, gantry 4 |
| MGN9 400 mm rail + MGN9H carriage | 2 | gantry (Y) |
| MGN12 300 mm rail + MGN12H carriage | 1 | gantry (X) |
| GT2 20T idler pulley, 5 mm bore | 2 | gantry |
| GT2 20T drive pulley, 5 mm bore, 6 mm belt | 2 | motor side |
| NEMA 17 stepper | 2 | motor side (the third NEMA 17 drives Z) |
| GT2 6 mm belt + copper crimps | 2 belts, 4 crimps | belts |
| Brass tapered heat-set insert M3 (McMaster 94180A331) | 13 | idler side 2, staging plate 11 |
| Extrusion: 4040 x 290 mm (2), 2020 x ~254 mm (1), 2040 x 400 mm (2), 2020 x 345 mm (1), 2040 x 392 mm (2) | | most of it can come from a donor Ender 3 |

Fasteners are listed on each page and totalled in the [Bill of Materials](../bom.md#fasteners).
