# Slicer (pnpslice)

pnpslice turns a KiCad board into **job files** for the machine. It works like a 3D-printer
slicer: open a board, check it, **slice** each side, step through the result in **Preview**, then
**export** the job file the machine's runner reads. The file format itself is described in
[Job File Format](../guides/job-format.md).

The short version is on [Make a Job](../operate/make-a-job.md). These pages cover everything
the program does:

| Page | What's in it |
|---|---|
| [The Window](window.md) | opening a board, plates and the board frame, moving around, colours and marks, the sidebar |
| [Excluding Parts and Heights](parts.md) | leaving parts out of a job, and where part heights come from |
| [Alignment Pads](alignment.md) | the pads the machine uses to find the board, and picking them by hand |
| [Slice, Preview and Export](slice-export.md) | placement order, Preview, the job file and the settings file |
| [Problems and Troubleshooting](problems.md) | every message and how to fix it |
| [Command Line and Shortcuts](reference.md) | the terminal commands, keys and mouse |

## What pnpslice does (and doesn't do)

**It does the board side of the work:**

- reads your `.kicad_pcb` file (KiCad 6 or newer) directly: parts, pads and outline;
- converts KiCad's coordinates into the **board frame** the runner expects (origin at the
  board's lower-left corner, +Y up, bottom side mirrored);
- works out each part's pick point, rotation and height;
- checks for problems (duplicate references, missing heights, parts off the board…);
- puts the placements in a sensible order;
- chooses 2–4 **alignment pads** the machine's camera can find;
- writes one job file per board side.

**It deliberately does not** put machine coordinates, Z heights, feeder positions or nozzle
choices in the job file. The runner works all of that out on the machine, because it depends on
where the board lands, how each part sits on the nozzle, and the machine's calibration.
(Optionally it also writes a **dry-run G-code** of the placements in board coordinates: see
[Exporting](slice-export.md#exporting-the-job-file).)

**Only SMD parts are placed.** Through-hole parts are skipped, and so are parts marked *Exclude
from position files* or *Not in schematic / board only*. Parts marked *Do not populate* in KiCad,
and parts you **exclude** in pnpslice, stay in the job file flagged to be skipped (see
[Excluding Parts](parts.md#excluding-parts) and [What's in a job file](slice-export.md#whats-in-a-job-file)).

## Starting the program

=== "Windows app (easiest)"

    Double-click **`pnpslice.exe`**: nothing to install. Build it once with
    `Software/Slicer/build_exe.ps1` (it lands in `Software/Slicer/dist/`), or download it from the
    [v3.0 release page](https://github.com/OSHE-Github/OSHE-PnP/releases/tag/v3.0).

    It opens the board you used last; dropping a `.kicad_pcb` file onto `pnpslice.exe` opens that
    board instead. The first start takes a few seconds while it unpacks.

=== "From VS Code (from source)"

    1. Open the `Software/Slicer` folder in VS Code.
    2. Open `run.py`.
    3. Click the **▶ Run** button in the top-right corner.

    **The first time,** the terminal asks:

    ```
    The slicer window needs PySide6 (the Qt toolkit, about 100 MB download).
    Install it now? [Y/n]
    ```

    Press **Enter**. It installs once, and then the window opens.

### Which board opens

When you click Run, `run.py` decides what to open:

1. If `BOARD` at the top of `run.py` is set to a path, it opens that board.
2. Otherwise, it opens the first `Test PCB.kicad_pcb` it finds anywhere under `tests\fixtures`
   (the [Test PCB](../testing/test-pcb.md)).
3. Otherwise, it reopens the last board you used, or shows an empty window.

To always open one of your own boards, edit the line near the top of `run.py`:

```python
BOARD = r"C:\Users\you\Projects\My Board\My Board.kicad_pcb"
```

Keep the `r` before the quotes; it stops Windows backslashes being misread.

### Text-only mode

Set `MODE = "text"` in `run.py` to get a printed summary and the Gerber pad check in the terminal
instead of the window. This is useful for a quick check, or if Qt won't install.

## Getting your KiCad board ready

pnpslice reads exactly what's in the `.kicad_pcb` file, so most problems are fixed in KiCad.
Before slicing a real board, check the following.

| Check | Why | Where in KiCad |
|---|---|---|
| **Every part has its own reference** (`R1`, `R2`, … not `R?` or `R0805` ×30) | The runner logs, retries and resumes by reference | Schematic: *Tools › Annotate Schematic*, then *Update PCB*. PCB only: *Tools › Geographical Reannotate* |
| **SMD parts have the SMD attribute** | Only SMD parts are placed | Footprint properties › *Fabrication attributes* › Component type = SMD |
| **Parts you won't fit are marked Do not populate** | They're kept in the job with `skip` | Footprint or symbol properties › *Do not populate* |
| **The board outline is closed**, on **Edge.Cuts** | The outline sets the origin and checks parts are on the board | Run DRC; it reports gaps in the outline |
| **2–3 fiducials**, if you can | The best alignment targets: round, distinct, never covered by parts | Library `Fiducial`, e.g. `Fiducial_1mm_Mask2mm`, near opposite corners |
| *(Optional)* **a `Height` field** on footprints whose height you know | Overrides the typical height for that package | Footprint properties › add field `Height`, value like `1.75` or `1.75 mm` |

Save the board in KiCad before opening it in pnpslice. If you change it later, press **F5** in
pnpslice to reload.

## A complete job, start to finish

1. **In KiCad:** annotate, check the SMD and Do-not-populate attributes, run DRC, and ideally add
   fiducials. Save.
2. **Open** the board in pnpslice. Look at **Problems** and fix any ✖ errors.
3. **Plate 1 · Top:**
    1. Check the parts table and the drawing look right.
    2. Exclude anything you won't place this time (untick it, or right-click a package).
    3. **Edit heights…**: confirm or correct the heights.
    4. Check the **alignment pads**. Prefer green, distinct pads near the corners.
    5. **Slice plate**. Step through **Preview**, watching the order and the path.
    6. **Export job…** → `<board>-top.job.json`.
4. **Plate 2 · Bottom:** the same steps → `<board>-bottom.job.json`. Compare the picture with the
   real board turned over, especially pin 1 positions.
5. Give the job files to the machine: [Load Jobs from SD / USB](../operate/load-jobs.md).
6. If you change the board in KiCad later: save, press **F5**, slice and export again. Your
   heights and alignment picks are kept.