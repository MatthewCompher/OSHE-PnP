# Testing and Troubleshooting

## Feeder cycle test

Picks from a feeder and drops the part in the reject bin, N times, without vision. It measures
the feeder and the pick on their own:

```bash
python -m pnpvision feeder-cycle F1 --n 20
```

It reports how many picks came up with a part. Each try is logged, so `report` includes it
([pnpvision Commands](../guides/commands.md)).

For the feeder alone, `FEEDER_TOGGLE SLOT=n COUNT=3` in the Mainsail console should give three
clean advances of one pocket each.

## Problems

| Symptom | Check |
|---|---|
| Servo doesn't move | `FEEDER_SET SLOT=n ANGLE=45`; servo 5 V supply on; its ground joined to the Uno; signal on the slot's [Uno pin](index.md#slots). Then the [wiring check](#wiring-check) |
| Servo buzzes at rest | normal only during a stroke; after `FEEDER_TOGGLE` it should go limp. If it buzzes at 0° or 180°, see [Pulse range](#pulse-range) |
| Tape doesn't advance far enough | reel drags ([Reel Holder](../build/reel-holder.md)); lever not reaching the next hole: [tune the stroke angle](#tuning-the-stroke-angle) |
| Tape advances, but the pick is empty | part bounced out: keep the plain 400/400 ms stroke ([Stroke shape](#stroke-shape-plain-or-s-curve)); check the cover tape is peeled back far enough |
| 0402 parts thrown out of their pockets | known problem, see [Start Here](../start-here.md#2-0402-placing-works-feeding-isnt-reliable) |
| Part picked off-centre every time | [re-teach the pick spot](teaching.md) |
| Servo gets hot or slips | stripped gears: [replace the servo](#replacing-a-servo) |
| Error about a missing `[servo feeder_N]` | that slot isn't configured (or is commented out) in `pnp_feeders.cfg` |
| Cameras disconnect while F1 is working | known problem, see [Start Here](../start-here.md#1-cameras-disconnect-while-f1-is-working) |

General machine problems: [Troubleshooting](../help/troubleshooting.md).

## Tuning the stroke angle

The stroke angle is how far the lever swings. It must pull the tape **exactly one pocket**. Each
slot has its own value in `variable_stroke_angles` in `pnp_feeders.cfg` (slot 1 first).

1. [Load tape](loading-tape.md).
2. Try a value live, without restarting. Write the whole list, slot 1 first, with **no spaces**
   (the console splits parameters at spaces). For example, to try 110° on slot 1:

   ```
   SET_GCODE_VARIABLE MACRO=FEEDER_TOGGLE VARIABLE=stroke_angles VALUE=[110,105,90]
   FEEDER_TOGGLE SLOT=1 COUNT=3
   ```

3. Change it in 5° steps until each stroke advances exactly one pocket. Each degree adds about
   9.4 µs of pulse (pulse = 650 + angle × 9.44 µs, so 90° = 1500 µs, 105° = 1642 µs).
4. If the servo buzzes or stalls at the end of the stroke, it is pushing against a stop: back off a
   few degrees.
5. Make it permanent: edit the existing `variable_stroke_angles` line in `pnp_feeders.cfg` (don't
   add a second one), save, and run `RESTART`. A live change is lost on restart.
6. Check with `FEEDER_TOGGLE SLOT=n COUNT=3`.

To change where the lever starts instead of how far it swings, edit that slot's entry in
`variable_rest_angles`.

## Stroke shape: plain or S-curve

Each slot can use one of two stroke shapes, set in the `FEEDER_TOGGLE` macro in
`pnp_feeders.cfg`:

- **Plain** (`ramp_step_deg` = 0, the default on all slots): the servo jumps straight to the
  stroke angle, waits `out_ms` (400 ms), jumps back and waits `back_ms` (400 ms).
- **S-curve** (`ramp_step_deg` > 0): the servo moves in small steps along a smooth curve with a
  gentle start and a gentle stop, out and back, and waits at the top before coming back. Use it to
  try a gentler stroke on tape whose parts get flicked out of their pockets.

| Variable (one value per slot, slot 1 first) | S-curve meaning |
|---|---|
| `variable_ramp_step_deg` | size of each step in degrees. 0 = plain stroke |
| `variable_ramp_step_ms` | time between steps (larger = gentler and slower) |
| `variable_ramp_top_ms` | pause at the top of the stroke before coming back |

`out_ms` and `back_ms` are not used while a slot is on the S-curve. One S-curve stroke takes about
2 × (stroke angle ÷ step) × step_ms + top_ms. For example, 3° steps 15 ms apart with a 300 ms pause
on a 105° stroke take about 1.4 s, against 0.8 s for the plain stroke.

Try it live on slot 1 (the other slots stay plain), then feed a few times:

```
SET_GCODE_VARIABLE MACRO=FEEDER_TOGGLE VARIABLE=ramp_step_deg VALUE=[3,0,0]
SET_GCODE_VARIABLE MACRO=FEEDER_TOGGLE VARIABLE=ramp_step_ms VALUE=[15,15,15]
SET_GCODE_VARIABLE MACRO=FEEDER_TOGGLE VARIABLE=ramp_top_ms VALUE=[300,300,300]
FEEDER_TOGGLE SLOT=1 COUNT=5
```

Set `ramp_step_deg` back to 0 to return to the plain stroke. To keep a setting, edit the same
variables in `pnp_feeders.cfg` and run `RESTART`.

!!! note "What we found"
    Keep the plain stroke for 0603 and 0805: slower strokes made those parts bounce. On 0402 tape
    the S-curve did not stop F1 throwing parts, and on F2 it made the claw miss the sprocket holes,
    so all slots are plain. See [Start Here](../start-here.md#2-0402-placing-works-feeding-isnt-reliable).

## Pulse range

Each `[servo feeder_N]` section in `pnp_feeders.cfg` maps 0–180° to 650–2350 µs
(`minimum_pulse_width: 0.00065`, `maximum_pulse_width: 0.00235`). A wider range made the servo
strain and whine at 0°; a narrower one made the stroke come up short.

If a new servo buzzes at 0° or 180°, narrow both ends by the same amount (for example `0.0007` and
`0.0023`), so 90° stays at 1500 µs. Then [re-check the stroke angle](#tuning-the-stroke-angle),
because the same angle now gives a shorter swing.

## Wiring check

When a servo doesn't move. Slot pins are in the [slot table](index.md#slots); the wiring rules are
in [Electronics and Wiring](../build/electronics.md#wiring-rules-we-learned).

1. **Did the command run?** If Klipper replies without an error, the macro ran: the fault is
   between the Uno pin and the servo.
2. **Is the pin putting out pulses?** Run `FEEDER_SET SLOT=n ANGLE=180` and measure DC volts from
   the slot's pin to an Uno GND: about **0.5–0.6 V**. At `ANGLE=0`: about **0.15–0.2 V**. After
   `FEEDER_SET SLOT=n OFF=1`: **0 V**. A reading that changes with the angle means the Uno side
   works.
3. **Servo side:** the ground wire from the 5 V supply to the Uno is in place; about 5 V measured
   at the servo plug itself; the signal wire (orange, yellow or white) is in the right digital pin
   (D3, D5 and D6 are easy to mix up, and "5" is not A5).
4. **Swap test:** put a servo that works on the suspect pin, and the suspect servo on a pin that
   works. Whichever the fault follows (servo or pin) is the problem.
5. **Check what the Pi runs:** open `pnp_feeders.cfg` in Mainsail and check that each
   `[servo feeder_N]` pin matches the wiring.

## Replacing a servo

Use an MG90S-type metal-gear servo, 180° (not a "360°" continuous-rotation one).

1. Remove the old servo and fit the new one, with the arm off.
2. Connect it, then run `FEEDER_SET SLOT=n ANGLE=0`. With the servo holding 0°, press the arm on in
   its rest position and tighten the arm screw. This makes 0° in `pnp_feeders.cfg` match the
   lever's rest position.
3. `FEEDER_SET SLOT=n OFF=1`.
4. [Load tape](loading-tape.md) and check with `FEEDER_TOGGLE SLOT=n COUNT=3`. If the stroke is
   short or long, [tune the stroke angle](#tuning-the-stroke-angle).