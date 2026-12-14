# 3.3 CoreXY Gantry

The moving part of the frame: two **XY joints** riding on the Y rails, joined by the X rail that
carries the toolhead.

## Parts

| Qty | Part | Notes |
|---|---|---|
| 2 | MGN9 400 mm rail + MGN9H carriage | Y axis |
| 1 | MGN12 300 mm rail + MGN12H carriage | X axis |
| 2 | 2040 extrusion, 400 mm | Y axis, carry the MGN9 rails |
| 1 | 2020 extrusion, 345 mm | X axis, carries the MGN12 rail |
| 8 | `RailSpacer` (optional) | 4 under each MGN9 rail, for alignment on V-slot |
| 26 | M3x8 socket head screw + M3 T-nut | rails: 6 for the MGN12, 10 per MGN9 |
| 8 | M3x12 socket head screw | joints to the MGN9 carriages, 4 each |

**Per XY joint:** the right joint is `UpperA` + `LowerA`, the left joint is `UpperB` + `LowerB`.

| Qty | Part |
|---|---|
| 1 | GT2 20T idler pulley, 5 mm bore |
| 2 | flanged ball bearing F695-2RS |
| 3 | M5x40 **socket** head screw |
| 3 | M5 hex nut |
| 2 | M5x25 button head screw |
| 2 | M5x16 button head screw |
| 6 | M5 washer (2 with the bearings, 4 under the button heads) |
| 4 | M5 T-nut |

## XY joints

**1. Stack the joint.** Set `UpperA` on `LowerA` using their alignment features. Do the same with
`UpperB` and `LowerB`.

![UpperA on LowerA](../../assets/frame/gantry-01-joint-halves.jpg){ width="380" }

**2. Add the pulley and bearings.** From the side, fit the GT2 idler pulley and a bearing pair (2
bearings, a washer above and below). The pulley sits **in front**, the bearings behind it.

![Idler pulley and bearing pair in the joint](../../assets/frame/gantry-02-pulley-bearings.jpg){ width="380" }

**3. Fit the axles.** Put **3 M5x40** socket head screws down through the joint, bearings and
pulley, with an **M5 hex nut** under each.

![The three M5x40 screws and their nuts](../../assets/frame/gantry-03-m5x40.jpg){ width="300" }

**4. Add the slot screws.** Each with a washer, put **2 M5x25** button head screws in from above and
**2 M5x16** button head screws in from below, each into its own **M5 T-nut**. Leave them loose.

![Slot screws and T-nuts in the joint](../../assets/frame/gantry-04-slot-bolts.jpg){ width="320" }

Repeat steps 1 to 4 for the other joint.

## X axis

**5. Fit the MGN12 rail** to the 345 mm 2020 extrusion: **M3x8** socket head screws in every other
counterbored hole of the rail, into M3 T-nuts (6 for the 300 mm rail). Put the carriage on with
the plastic loading guide, and keep the plugs in the rail ends, so the carriage's balls don't fall
out.

**6. Fit the X axis between the joints.** Slide the extrusion's ends into the two joints, so the
T-nuts go into its slots, and tighten the top and bottom button head screws on both sides.

![The X rail between the two joints](../../assets/frame/gantry-06-x-rail.jpg){ width="480" }

## Y axis

**7. Fit the MGN9 rails** to the top faces of the two 400 mm 2040 extrusions, the same way as the
MGN12: **M3x8** in every other hole, into M3 T-nuts (10 per 400 mm rail). On V-slot extrusion, lay
4 `RailSpacer`s in the slot under each rail first: they sit flush with the extrusion and keep the
rail straight. Use the rubber end stops so the carriages can't roll off.

**8. Fit the joints to the carriages.** Fasten the right joint to the right MGN9 carriage and the
left joint to the left one, **4 M3x12** socket head screws each.

![The finished gantry from above](../../assets/frame/gantry-08-top-view.jpg){ width="480" }

Next: [Staging plate](staging-plate.md).
