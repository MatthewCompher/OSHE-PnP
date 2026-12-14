# Test PCB

The board used for every test, demo and acceptance run. It has footprints only, with no circuit.
Double-sided tape on the board stands in for solder paste: it holds each part where it was placed.
The board covers every size the machine is meant to handle, from 0201 up to SOIC-8, at several
rotations and spacings.

![Render of the Test PCB's top side: 0201, 0402, 0603 and 0805 groups with rotation and spacing labels](../assets/media/PCBRender.png)

*Render of the top side: each package group has its rotations (0° to 180°) and spacing rows
labelled, with a 1 cm scale bar at the top left.*

## Files

All in `Software/Slicer/tests/fixtures/Test PCB/`:

| File | What it is |
|---|---|
| `Test PCB.kicad_pcb`, `.kicad_pro` | the KiCad 10 board |
| `PnPGerbers/` (and `PnPGerbers.zip`) | Gerbers and drill files, ready to send to a board maker |
| `PCB.step`, `PCB1.step`, `PCB1/` | 3D models of the board |
| `Test PCB.pnpslice.json` | pnpslice's saved settings for this board: auto-numbering, alignment, excluded parts |

## Board

| | |
|---|---|
| Size | 46.51 x 54 mm rectangle |
| Thickness | 1.6 mm, two copper layers |
| Parts | 156 SMD footprints: 92 on top, 64 on the bottom |
| Fiducials | none: alignment uses pads (see below) |
| Silkscreen | each group's package and rotation angles, spacings in mm, a 1 cm scale bar and the title "Pick n' Place Test PCB" |

### Top side (92 parts)

| Footprint | Count |
|---|---|
| `R_0201_0603Metric` | 23 |
| `R_0402_1005Metric` | 23 |
| `R_0603_1608Metric` | 23 |
| `R_0805_2012Metric` | 23 |

Each group has parts at 0° to 180° in 30° steps, and rows at several spacings. Placement error
often depends on rotation, and the tight rows show how close parts can go without disturbing
their neighbours.

### Bottom side (64 parts)

| Footprint | Count |
|---|---|
| `R_0201_0603Metric`, `R_0402_1005Metric`, `R_0603_1608Metric`, `R_0805_2012Metric` | 7 each |
| `R_1206_3216Metric` | 30 |
| `SOIC-8_3.9x4.9mm_P1.27mm` | 6 |

There is no job for the bottom side yet; pnpslice slices it as plate 2
([Make a Job](../operate/make-a-job.md)).

## References and alignment

- **References:** the parts are not annotated: they share six names (`R0201`, `R0402`, `R0603`,
  `R0805`, `R1206`, `SOIC8`). pnpslice numbers them automatically (on in this board's settings).
  To give them real references, run Tools > Geographical Reannotate in KiCad and save.
- **Alignment:** with no fiducials, pnpslice uses three pads as alignment points, chosen so no
  look-alike pad sits within 2.5 mm (this board's setting). Adding 2 or 3 fiducials would make
  alignment more robust.

## Jobs

In `Software/pnpvision/jobs/`. Each holds all 92 top-side parts; the parts it doesn't place are
marked to skip.

| Job | Places |
|---|---|
| `Test PCB-top-0603.job.json` | 23 x 0603: the [acceptance test](acceptance.md) job |
| `Test PCB-top-demo.job.json` | 23 x 0603 and 20 x 0805 |
| `Test PCB-top.job.json` | all 92 top-side parts (0201 to 0805) |

Which feeder holds which package is set at the machine, not in the job:
[Teaching a Feeder](../feeders/teaching.md).

## Making one

1. Send `PnPGerbers.zip` to any PCB maker: 2 layers, 1.6 mm. No assembly is needed.
2. Put double-sided tape on the board in place of solder paste, so placed parts stay put.
3. Put the board in the PCB mounts on the plate: [Run a Job](../operate/run-a-job.md#put-the-board-on-the-plate).
4. Run a job, then check it with `check-board`: [After the Job](../operate/after-the-job.md#check-the-board).
5. Take the board out: [After the Job](../operate/after-the-job.md#remove-the-board).