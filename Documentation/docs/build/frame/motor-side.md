# 3.2 Motor Side

The two **back** legs. Each carries one XY motor in a mount with two bearing stacks for the belts.
Build side **A** first, then repeat for **B**.

## Parts

| Qty | Part | Notes |
|---|---|---|
| 1 | 4040 extrusion, 290 mm | joins the two legs at the bottom |
| 1 | 2020 extrusion, ~254 mm | joins the two motor mounts at the top |
| 2 | NEMA 17 stepper motor | |
| 2 | GT2 20T drive pulley, 5 mm bore, 6 mm belt | |
| 2 | `Framing 4040 Spacer` | |
| 1 each | `Frame Leg Bottom A`, `Frame Leg Bottom B` | |
| 2 each | `Frame Leg Middle`, `Frame Leg Spacer` | |
| 8 | M5x60 socket head screw | 4 per leg |

**Per side (A and B):**

| Qty | Part |
|---|---|
| 1 | `Top Motor Frame` (PLA) |
| 1 each | `Upper Motor mount`, `Lower Motor mount` (PETG recommended) |
| 6 | flanged ball bearing F695-2RS |
| 6 | M5 washer |
| 2 | M5x30 button head screw |
| 4 | M5x10 button head screw |
| 4 | M5 T-nut (self-aligning preferred) |
| 4 | M3x30 socket head screw |

## Steps

**1. Stack the legs** as on the idler side, with `Top Motor Frame` on top. Dovetails face outward,
leg bottoms point outward.

<div class="grid" markdown>

![Motor leg A, stacked](../../assets/frame/motor-01-leg-a.jpg){ width="150" }

![Motor leg B, stacked](../../assets/frame/motor-01-leg-b.jpg){ width="150" }

</div>

**2. Build the bearing stacks.** This is the fiddliest step: a second pair of hands helps. Hold the
`Upper Motor mount` **upside down** and build two stacks on it, each on an **M5x30** button head
screw:
- stack 1: 2 bearings and 2 washers;
- stack 2: 4 bearings and 4 washers.

<div class="grid" markdown>

![Bearing stacks on the upside-down upper motor mount](../../assets/frame/motor-02-stacks-a.jpg){ width="380" }

![The same stacks from the other side](../../assets/frame/motor-02-stacks-b.jpg){ width="380" }

</div>

**3. Close the mount.** Set the `Lower Motor mount` onto the stacks. Keep the button head screws
in: if one falls out, its stack comes apart.

![Upper and lower motor mount with the bearing stacks between them](../../assets/frame/motor-03-mount-halves.jpg){ width="400" }

**4. Fit the pulleys and the motor.**
1. Fit a GT2 20T pulley on each motor shaft and tighten its set screws. Fit one pulley **upside
   down** relative to the other: that motor is for side **B**.
2. Turn the mount the right way up. The motor goes on the **lower** motor mount. Fasten it with
   **4 M3x30** socket head screws from the **top**, through both mount halves into the motor.

![Motor and pulley on the motor mount, side A](../../assets/frame/motor-04-motor.jpg){ width="400" }

**5. Fit the mount into the frame.** Press the motor mount assembly into `Top Motor Frame`. It is
tight and may need the mallet. Check the through holes line up and the mount sits square.

![Motor mount going into the top motor frame](../../assets/frame/motor-05-into-frame.jpg){ width="400" }

**6. Add the T-nuts.** Put **4 M5x10** button head screws through the mount, two through the upper
and two through the lower piece, each into an **M5 T-nut** on the inside. Leave them loose.

![M5x10 screws and T-nuts in the motor mount](../../assets/frame/motor-06-t-nuts.jpg){ width="320" }

**7. Repeat for B.**

**8. Join the legs.**
1. Slide the ~254 mm 2020 extrusion into side A's T-nuts, adjusting each nut into the slot.
2. Fasten a `Framing 4040 Spacer` and the 290 mm 4040 extrusion to the leg with **4 M5x60** socket
   head screws.
3. Bring in side B the same way: 4040 spacer and 4 M5x60 into the 4040, and the 2020 into its
   T-nuts. Centre the 2020 between the two motor mounts, then tighten everything.

<div class="grid" markdown>

![Side A with the 2020 and 4040 ready to slide in](../../assets/frame/motor-07-extrusion.jpg){ width="400" }

![The finished motor side](../../assets/frame/motor-08-motor-side.jpg){ width="320" }

</div>

Next: [CoreXY gantry](gantry.md).
