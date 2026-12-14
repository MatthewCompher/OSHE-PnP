# Slice, Preview and Export

## Slicing

Click **Slice plate** (or press `Ctrl+R`) to slice the **current** plate.

- **If there are errors,** a message lists them and you stay in Prepare. Fix them (the Problems
  list says how: [Problems and Troubleshooting](problems.md)) and slice again.
- **Otherwise,** pnpslice switches to **Preview**, the plate button gets a ✓, and **Export job…**
  becomes available.

Slicing is quick; slice again whenever you like. **Changing any setting** (heights, auto-numbering,
alignment, excluded parts) or **reloading** the board throws away existing slices, so you never
export something out of date. The status bar reminds you to slice again.

### Placement order

The runner places parts in file order. pnpslice orders them like this:

1. **By height, lowest first.** The nozzle never has to reach past a taller part that's already
   placed.
2. **Parts of the same height and package together**, smaller packages first, so each feeder is
   used in one run.
3. **Within a package, the shortest path.** Each next part is the nearest one not yet placed,
   starting from where the previous group ended.

On the [Test PCB](../testing/test-pcb.md)'s bottom side, that means all the 0201s first, then
0402, 0603, 0805, 1206, and the SOIC-8s last.

## Preview

Preview shows the sliced job step by step, like the layer slider in OrcaSlicer.

**Moving through the steps:**

- **Slider** on the right: drag it, or click above or below the handle. The number at the top is
  the current step out of the total.
- **Keys** (click on the board first): `↑` / `→` next step, `↓` / `←` previous step,
  `Page Up` / `Page Down` ±10 steps, `Home` first step, `End` last step.
- **Placement order table** in the sidebar: click a row to jump to that step.
- **Click a part** on the board to jump to its step.

**What you see:** placed parts turn dark grey, the current part is teal and labelled `#n REF`, and
parts still to come are faded. A thin line traces the nozzle's path. Alignment rings turn grey once
their pad is covered.

**The Preview sidebar:**

- **Job:** how many placements (and skips), packages, the height range, the alignment pads, and the
  file name the export will use.
- **Warnings:** anything to know before exporting.
- **Placement order:** `#`, **Ref** (as written to the job, auto-numbered if that's on),
  **Package**, **H**.

Click **Prepare** to go back and change things.

## Exporting the job file

In Preview, click **Export job…** (or press `Ctrl+E`). The save dialog suggests:

```
<board name>-top.job.json
<board name>-bottom.job.json
```

It opens in the folder you last exported to, or next to the board the first time. Export each plate
you need; each is a separate file.

**To the machine without a network:** export straight onto an SD card or USB stick (top folder, or
one folder down), then on the machine's touchscreen tap **Pick & Place -> Job -> Load jobs from SD
card / USB stick**. Keep the name ending in `.job.json` and use only letters, digits, spaces, `_`,
`.` and `-`. More on [Load Jobs from SD / USB](../operate/load-jobs.md).

Before giving a file to the runner, it's worth a quick look in VS Code (it's plain JSON, one
placement per line) to see the order and values are what you expect.

### Dry-run G-code (optional)

Tick **+ dry-run G-code** (next to **Export job…**) and the export also writes
`<board>-top_dryrun.gcode` next to the job file: for every part to place, in order, a
`PNP_BOARD_MOVE X= Y=` line in **board coordinates** and a short pause. The setting is remembered.
The command line does the same with `pnpslice slice BOARD --gcode`.

!!! note "The machine runs the job file, not the G-code"
    The dry-run G-code is a preview and record of the placements. The machine runs jobs from the
    `.job.json` (placing needs the cameras, feeders and retries). The `PNP_*` macros it calls are
    not on the machine yet, so if the file is printed, Klipper stops at its first command and
    nothing moves.

## What's in a job file

Here's a shortened example from the Test PCB's bottom side:

```json
{
  "format": "oshe-pnp-job/1",
  "source": {
    "generator": "pnpslice 0.1.0",
    "inputs": ["Test PCB.kicad_pcb"],
    "date": "2026-11-10T03:23:42+00:00"
  },
  "board": {
    "name": "Test PCB",
    "side": "bottom",
    "outline_mm": [[0.0, 0.0], [46.51, 0.0], [46.51, 54.0], [0.0, 54.0]],
    "thickness_mm": 1.6
  },
  "alignment": [
    {"name": "A", "x": 2.0375, "y": 33.5, "shape": "roundrect", "w": 1.125, "h": 1.75, "rot": 0.0, "corner_r": 0.25, "ref": "R1206_15", "pad": "1"},
    ...
  ],
  "placements": [
    {"ref": "R0201_1", "value": "R_0201_0603Metric", "package": "R_0201_0603Metric", "x": 8.0, "y": 22.5, "rot": 0.0, "height_mm": 0.23, "kicad_ref": "R0201"},
    ...
    {"ref": "SOIC8_1", "value": "SOIC-8_3.9x4.9mm_P1.27mm", "package": "SOIC-8_3.9x4.9mm_P1.27mm", "x": 8.5, "y": 5.5, "rot": -90.0, "height_mm": 1.75, "kicad_ref": "SOIC8"}
  ]
}
```

| Field | Meaning |
|---|---|
| `format` | Always `oshe-pnp-job/1` |
| `source` | Where the file came from: pnpslice version, input file, date |
| `board.side` | `top` or `bottom`. Everything else in the file is as seen from this side |
| `board.outline_mm` | The board outline in the board frame, starting at the (0, 0) corner |
| `alignment[]` | 2–4 pads: `name`, centre `x`/`y`, `shape` (`rect`, `roundrect`, `oval`, `circle`), size `w`/`h` and `rot` (or `d` for circles), and the `ref`/`pad` they belong to. `corner_r` is an extra field giving the corner radius of `roundrect` pads |
| `placements[]` | In placement order: `ref`, `value`, `package`, `x`/`y` (the pads' centre = pick point), `rot`, `height_mm` |
| `skip: true` | Excluded by you, or do-not-populate in KiCad: listed but not placed |
| `kicad_ref` | Only on auto-numbered parts: the reference in KiCad |

**Not in the file, on purpose:** `feeder` and `nozzle`. The format says missing means "assigned at
the machine". There are also no machine coordinates, Z values or G-code (the optional dry-run
G-code is a separate file). The full format: [Job File Format](../guides/job-format.md).

## The settings file next to your board

Your choices for a board are saved next to it, as `<board name>.pnpslice.json`, for example:

```json
{
  "pnpslice_settings": 1,
  "heights": {"R_0603_1608Metric": 0.5},
  "auto_number": false,
  "align_count": 3,
  "align_clearance_mm": 3.0,
  "alignment": {"bottom": ["2f577eea-…/1", "…"]},
  "excluded": ["8c1d0e4a-…", "…"]
}
```

- It's written whenever you change a setting, and read when the board opens.
- **To start over**, delete it.
- It's small and safe to commit to Git with the board, so everyone gets the same heights and
  alignment picks.
- If the file is damaged, pnpslice ignores it and uses defaults rather than refusing to open the
  board.

Window size and the last board and folders are remembered separately, by Windows.