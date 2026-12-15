# Known Limitations

What V3 can't do yet, or does with a caveat. Each item is also on the [Roadmap](../project/roadmap.md).

## Feeders
These are limits of **the feeders we built** (our modification of the 0816 feeder), not of the
machine: the software can drive more feeders, or a different feeder design
([Using other feeders](../feeders/index.md#more-feeders-or-a-different-feeder)). Details and what
has been tried: [Start Here](../start-here.md#open-problems).

- **This build has three feeders.** More can be added (see the link above); until then, other
  packages need a tape swap ([Changing the tape](../feeders/loading-tape.md#changing-the-tape)) or
  hand-loading with the job's **No feeders** option.
- **The cameras could drop off USB while our feeder F1 was working.** Only a power cycle brought them
  back; the cause was not found. F1 is now out of service (unplugged 2026-12-14).
- **0402 feeding isn't reliable.** 0402s place fine with the N045 tip, but the feeders don't present
  them reliably (parts thrown out of the pocket, or the claw missing the sprocket hole).
- **The claws sometimes miss the sprocket hole** and need pressing down by hand.
- **Each feed blocks:** the head waits about 0.8 s at the pick spot while the servo strokes.
- Our feeder design is licensed **CC BY-NC 4.0** (non-commercial), unlike the rest of the hardware
  ([Contributing and License](../project/contributing.md#license)). A commercial build needs a
  different feeder.

## Parts and accuracy
- Tested on **0603 and 0805** parts with the N08 tip (0402s placed with the N045 tip, not yet reliable to feed). Other packages are in the tables but
  not proven.
- Rotations at 45° landed about 4 - 5° short in early tests (0°/90° are within ±1°). Chip parts
  self-align in reflow; a correction can be added.
- The upside-down check works for resistors only (dark top vs white body).
- One nozzle: no tip changer. A job that needs two tips asks you to swap them.

## Vision and setup
- Alignment starts from the last known board position: if the board is put down far from where
  it was, center the down camera on pad A by eye first (`align-board`).
- Bright frame lights wash out the up camera's view of the nozzle bore: keep them at about 15 %.
- `check-machine --apply` assumes the nozzle moved. If the up camera moved instead it gives a wrong
  offset: use `calibrate-offset` ([Recovery Check](../calibration/recovery.md)).
- Sensorless homing alone lands 0.1 - 2 mm off; always use **Vision home** before work.

## Machine
- **Software emergency stop only** (see [Safety](safety.md)).
- **Noise**: the compressor and the venturi exhaust are loud; the sound level has not been measured
  yet. Wear hearing protection for long runs.
- The Pi 4 has 1 GB of memory: large installs must be done over SSH with the touchscreen stopped.
- Moonraker accepts commands from the whole local network without a login.
- No measured long-term (multi-hour) run yet; the longest recorded run is four 23-part jobs back to
  back.
