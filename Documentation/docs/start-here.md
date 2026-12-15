# Start Here

This page is for whoever picks the machine up next. It says what works, what state the machine
is in, what is broken and what is known about it, and what to do first. Details such as which
tape is in which feeder change: check the dated sections against the machine. Where this page
disagrees with an older page in these docs, this page is newer.

!!! tip "Status"
    The machine works: it aligns a board from its own pads, picks from tape feeders, checks
    every part with the up camera and places it, run from the touchscreen. It reached the
    acceptance targets in November ([Results](testing/results.md)). Two problems are open, both
    on the feeder side: **the cameras sometimes disconnect from the Pi while feeder F1 is
    working**, and **0402 parts don't feed reliably**. 0402s have been placed (with the N045 tip),
    but the feeders can't present them reliably. Feeders F2 and F3 with 0805 / 0603 parts on the
    N08 tip work; F1 is out of service on this machine (unplugged 2026-12-14).

## What works

| | State |
|---|---|
| Motion, visual homing | reliable; always **Vision home** after power-up or a motor timeout |
| Board alignment from pads (no fiducials) | reliable (`align-board`) |
| Up-camera part check and correction | reliable for 0603 / 0805 on the N08 tip |
| Placement accuracy | about 0.05 mm mean with F2 + F3 (Dec 11, 6 parts); 0.08 mm over the November acceptance runs |
| Speed | about 511 parts per hour (November, 0603 from one feeder) |
| Touchscreen jobs, SD / USB job loading, emergency stop | working |
| Event log and reports (`pnpvision report`) | working |
| Feeders F2 and F3 with 0805 / 0603 | working: 8 / 8 and 17 / 17 test picks on Dec 12, 6 / 6 placed on Dec 11 |
| Feeder F1 | out of service (servo failed, unplugged 2026-12-14); before that it picked 0805 fine (17 / 17) but caused [camera drops](#1-cameras-disconnect-while-f1-is-working) |
| 0402 parts | placed on a board with the N045 tip (Dec 11); feeding them is not reliable: see [0402](#2-0402-placing-works-feeding-isnt-reliable) |

## Machine state (2026-12-14)

| | |
|---|---|
| **F1** (slot 1, Uno D3) | **out of service**: its servo malfunctioned and F1 was unplugged on 2026-12-14. Use F2 and F3 |
| **F2** (slot 2, Uno D6) | 0805 ferrite beads (Murata BLM21A12), moved from F1 on 2026-12-14; teach it for 0805 with the N08 tip after the swap ([Changing the tape](feeders/loading-tape.md#changing-the-tape)) |
| **F3** (slot 3, Uno D5) | 0603 resistors, taught with the N08 tip |
| Nozzle tip | **N08** (0603 and 0805). 0402 uses **N045** |
| Feeder strokes | all plain, 400 ms out / 400 ms back (S-curve turned off in `pnp_feeders.cfg`) |
| USB | both cameras in the Pi's black (USB 2) ports; Uno and Octopus in the blue (USB 3) ports; no hub |
| Board | the test board on the plate was emptied |

**Pi-only settings.** The Pi's copy of `Software/pnpvision/config.toml` has two package edits
that are not in the repository: `[packages."R_0402_1005Metric"]` with `tip = "N045"` and
`flip_check = false`, and `[packages."R_0805_2012Metric"]` with `flip_check = false`. Copy them into
the repository (watch for duplicate sections) before you overwrite the Pi's file.

**Updating the Pi.** The Pi has no internet of its own (it gets it through the laptop's internet
connection sharing). Its pnpvision files were copied over with `scp`, so `git status` there shows
modified files. To update it from GitHub:
`git checkout -- Software/pnpvision/pnpvision && git pull` (keep `config.toml` and `calibration/`).

## Running the machine

Normal operation is in [Running Jobs](operate/index.md): start-up, making a job from KiCad,
loading it, aligning the board and running it from the touchscreen. To put a different part in a
feeder, see [Changing the tape](feeders/loading-tape.md#changing-the-tape).

A job only picks from feeders taught with the package it needs. If two feeders hold the same
package, the runner takes the first one from the left unless the job names its feeders.

All `pnpvision` commands run on the Pi from `~/OSHE-PnP/Software/pnpvision` as
`~/venv-pnp/bin/python -m pnpvision <command>` ([pnpvision Commands](guides/commands.md)).

## Open problems

### 1. Cameras disconnect while F1 is working

**What happens.** Both cameras drop off the Pi's USB within about 2 seconds of each other: the
down camera disconnects first, then the up camera logs
`Failed to set UVC probe control : -71` and disconnects too. The streams show "NO SIGNAL". The
Uno and the Octopus usually stay connected (in one earlier case they dropped too). A run-job that
needs a camera stops and asks the operator. **Unplugging and replugging the cameras, restarting
crowsnest or restarting from Mainsail does not bring them back: only a full power off and on
does.**

**What was tested on 2026-12-12** (with `sudo dmesg -w | grep -i -E "disconnect|uvc"` open):

| Test | Cameras dropped? |
|---|---|
| F1 picks (`feeder-cycle F1`), 0805 tape, S-curve stroke | yes, after about 12 cycles |
| F1 picks, plain stroke | yes, after about 4 cycles |
| Head moving between F1's pick spot and the bin, no feeding | no (15 moves) |
| Head parked over F1, `FEEDER_TOGGLE SLOT=1 COUNT=20` | **yes** |
| Head parked over F3, `FEEDER_TOGGLE SLOT=3 COUNT=20` | no |
| Head parked over the bin (~200 mm away), `FEEDER_TOGGLE SLOT=1 COUNT=20` | no |
| F2 strokes and picks with the head beside F2 (0402 tape) | no (about 35 strokes) |
| F3 picks (`feeder-cycle F3`) | no |
| No stroke; someone trimming F1's cover tape, which ran F1's peel motor | yes, once (head position not noted) |

**What this points to.** Drops happen with F1 working and the down camera nearby, and not with F2
or F3. F1's servo or its cover-tape peel motor (a brushed N20 6 V gear motor that starts and
stops by itself when the tape goes slack) are the suspects. The cause is **not found**.

**Ruled out or unlikely:** Pi power (`vcgencmd get_throttled` was always `0x0`), the compressor,
the venturi valve, static from the tape, CPU / USB load, the stroke shape (S-curve vs plain),
which USB ports the cameras use. The feeder wiring to the Uno has been the same since October
(only the servos were replaced, before Thanksgiving), and the problem was never seen before
Thanksgiving, when the cameras were used in every cycle.

**Not yet tried:** comparing F1's servo and peel motor with F3's (a different servo model, or a
suppression capacitor on one motor and not the other, would explain the difference); swapping F1's
servo or peel motor with F3's to see if the problem moves with the part.

**Tried, didn't help:** a powered USB hub. In a blue (USB 3) port its USB 3 side disconnected
every few seconds even with nothing on it; in a black (USB 2) port nothing behind it appeared at
all. Not used.

**Timing a drop.** The Pi's clock is wrong (no internet), but the logs still line up.
`dmesg` (without `-T`) prints seconds since boot; `klippy.log` has a line
`Start printer at <date> (<unix time> <seconds since boot>)` and a `Stats <seconds since boot>:`
line every second, whose `bytes_write` for `uno` jumps while a feeder strokes. Matching those
shows which feeder was running when a camera dropped.

### 2. 0402: placing works, feeding isn't reliable

0402s were picked, checked and placed with the N045 tip on 2026-12-11. What stops 0402 jobs is
getting the parts presented reliably:

- **F1** throws 0402s out of their pockets: the claw jolts when it drops into the next sprocket
  hole. Slower and S-curve strokes did not fix it.
- **F2** with the same 0402 tape did **not** throw parts in about 35 strokes, but its claw had
  to be held down by hand to catch the holes on every stroke. With the S-curve it stopped catching
  even when held. The 0402 tape itself (thin, rougher holes) may be part of the problem.
- The software side is ready: 0402 uses the **N045** tip (an empty N08 tip looks like an 0402 to
  the up camera). N045: board touch Z39.9, inspect Z35.0. Teach 0402 feeders **with the N045 on**,
  2 pockets per stroke (`teach-feeder F2 ... --package R_0402_1005Metric`, then
  `teach-feeder F2 --pocket 2`; teaching pocket 1 again erases pocket 2).
- 0402 placements landed about 0.13 mm toward machine -Y in December. Re-centre the N045 over the
  up camera before correcting anything.

### 3. Smaller feeder issues

- F3's claw sometimes rides above the sprocket hole and has to be pressed down by hand.
- F1's peel motor jammed once with the 0402 tape.
- Each feed blocks: the head waits about 0.8 s at the pick spot while the servo strokes.

### 4. Minor

- After power-up, the Octopus sometimes reconnects once on USB about a minute after boot while
  idle (seen around the time the motor power comes up). Klipper logs no error. Harmless so far.
- At boot the up camera reconnects once and crowsnest can fail to apply its exposure lock. After
  every boot check:
  `v4l2-ctl -d /dev/v4l/by-id/usb-Innomaker_Innomaker-U20CAM-720P_SN0001-video-index0 --get-ctrl auto_exposure,exposure_time_absolute,white_balance_temperature`
  (want `1`, `80`, `6500`), else `sudo systemctl restart crowsnest`.

## When you pick the machine up

1. Read [Safety](overview/safety.md) and [How It Works](overview/index.md).
2. Compare the machine with [Machine state](#machine-state-2026-12-14): which tape is in which
   feeder, which tip is on. Power on, then check the up camera's exposure lock (above).
3. **Vision home**, then run the [Recovery Check](calibration/recovery.md) if anything was moved.
4. Keep a terminal with `sudo dmesg -w | grep -i -E "disconnect|uvc"` open whenever feeders run.
5. Run a short job from the touchscreen to check everything works before changing anything:
   `jobs/Test PCB-top-demo.job.json` uses only F2 (0805) and F3 (0603).

Use PowerShell `ssh pnp@192.168.137.50` plus `tmux` for long commands (the Pi has 1 GB of
memory; VS Code Remote-SSH and big installs can freeze it).

## Where things are

| What | Where |
|---|---|
| Klipper config, feeder macros | `Software/Klipper/` (`printer.cfg`, `pnp_feeders.cfg`) |
| Machine software | `Software/pnpvision/` (`config.toml`, `calibration/machine.json`, `calibration/feeders.json` on the Pi) |
| Jobs | `Software/pnpvision/jobs/` (`Test PCB-top.job.json` = all 92 parts) |
| KiCad -> job file | `Software/Slicer/` (pnpslice) |
| Setup steps per machine | `Software/pnpvision/SETUP_CHECKLIST.md` |
| Feeder CAD | `CAD/V3-Active/Feeder/Modified 0816 Feeder/` |

## Suggested next steps

1. **Find the camera drop.** Swap F1's servo or peel motor with F3's and repeat the
   "head parked over F1" test. If the drop follows the part, replace or suppress that part.
2. **Make the claws catch on their own** (a light spring or a hold-down over the tape), then try
   0402 again in F2.
3. Feed while the head travels instead of waiting at the pick spot (faster cycles).
4. Make the flip check a per-feeder setting (it is per package now).
5. Finish the wiring diagram and the toolhead and belt guides ([Roadmap](project/roadmap.md)).
