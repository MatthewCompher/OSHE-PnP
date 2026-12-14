# Teaching a Feeder

Tells pnpvision where a feeder's pick spot is and what package it holds. Do it once per feeder,
and again if the feeder moves. Load the tape first: [Loading Tape](loading-tape.md).

1. **Vision home** ([Visual homing](../calibration/motion-homing.md#4-visual-homing)). Feed a part
   into the pick window.
2. Jog the nozzle (Mainsail, Z 30 or higher first) over the part, then lower it in small steps
   until it **just touches** the part.
3. Save it:
   ```bash
   python -m pnpvision teach-feeder F1 --servo 1 --package R_0603_1608Metric
   ```
   - `--servo` is the feeder's [slot](index.md#slots) number in `pnp_feeders.cfg`.
   - `--package` must match the KiCad footprint name in your jobs
     ([Make a Job](../operate/make-a-job.md)).
   - `--value 10k` limits the feeder to parts with that value.
   - For a hand-loaded track without a servo: `--manual --tape-angle <deg>`.
4. Lift the nozzle.

All pnpvision commands: [pnpvision Commands](../guides/commands.md).

## Two parts per stroke (0402)

0402 paper tape has a pocket every **2 mm**, but the lever moves the tape one 4 mm sprocket hole,
so each stroke shows two parts. Put the **N045** tip on first
([Nozzle Tips](../guides/nozzle-tips.md)), then teach both, in the order to pick them:

```bash
python -m pnpvision teach-feeder F1 --servo 1 --package R_0402_1005Metric   # first part
python -m pnpvision teach-feeder F1 --pocket 2                              # the next one, ~2 mm along
```

The feeder then strokes only after the second pick. An empty pocket just moves on to the next
one. Teaching pocket 1 again (with `--package`) goes back to one part per stroke.

The saved spot is in `calibration/feeders.json`. During jobs the pick position refines itself
from the up camera (how far off-centre each part was picked).

Check it with [feeder-cycle](troubleshooting.md#feeder-cycle-test).