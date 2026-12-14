# The Window

## The window at a glance

![The pnpslice window in Preview, with the Test PCB's top plate sliced and step 67 of 92 selected](../assets/media/Slicer.png)

*The window in **Preview**: the Test PCB's top plate is sliced, step 67 of 92 (R0603_19) is
highlighted, and the alignment pads A, B and C are ringed in magenta.*

- **Top bar:**
    - **Prepare** and **Preview** switch between setting up a plate and checking the sliced result.
    - **Open board…** and **Reload** load or re-read a board.
    - **Slice plate** works out the job.
    - **Export job…** saves it.
- **Plate bar:** choose the side, and switch **Labels**, **Grid** and **Fit**. For the bottom
  plate it also reminds you the view is mirrored.
- **Sidebar:** everything about the current board and plate. In **Prepare** it shows Board, Plate,
  Slice settings, Alignment pads, Problems and Parts; in **Preview** (above) it shows Job, Warnings
  and the Placement order. It scrolls if the window is short.
- **Board view:** the board as the machine will see it.
- **Slider** (Preview only, on the right): steps through the placements.
- **Status bar:** the cursor position in board millimetres, details of the part under the mouse,
  and the zoom level.

## Opening a board

There are three ways to open a board:

- **Open board…** (or `Ctrl+O`): choose a `.kicad_pcb` file.
- **Drag** a `.kicad_pcb` file from File Explorer onto the window.
- **Run `run.py`** (see [Which board opens](index.md#which-board-opens)).

**Reload** (or `F5`) re-reads the same file. Use it after saving changes in KiCad: the view,
plate and settings stay as they were. Reloading also clears any sliced results, since they may be
out of date.

If a board can't be opened, a message says why. Common causes are a KiCad 5 file (open and save
it in KiCad 6 or newer) or an outline with a gap. See
[When a board won't open](problems.md#when-a-board-wont-open).

## Plates and the board frame

A **plate** is one side of the board, the same idea as a plate in OrcaSlicer:

| Plate | Side | How it's drawn |
|---|---|---|
| **Plate 1 · Top** | The top (F.Cu) | Looking down at the top, the same as KiCad |
| **Plate 2 · Bottom** | The bottom (B.Cu) | The board **turned over left-to-right**, looking at the underside, **mirrored** compared with KiCad |

Each plate becomes its own job file. A double-sided board needs two jobs: you place one side,
turn the board over, and place the other.

The number in brackets on each button is how many parts that side will place. A **✓** appears
after a plate has been sliced.

### The board frame

All coordinates shown in pnpslice, and written to job files, are in the **board frame**:

- **Origin (0, 0)** is the **lower-left corner** of the board outline's bounding box, *as seen
  from the side being placed*. It's marked in the view with a red **X** arrow and a green **Y**
  arrow.
- **+X is right, +Y is up.** Everything on the board has coordinates ≥ 0.
- **Angles** are degrees, **counter-clockwise positive**, as seen from the side being placed, in
  the range −180 to 180. 0 means the part sits as drawn in its KiCad library footprint.

For the **bottom** plate, pnpslice mirrors left-to-right for you: `x = board width − KiCad x`
and `angle = 180 − KiCad angle`. What you see on Plate 2 is exactly what you see with the real
board turned over. Comparing the two is the best check that everything is right.

KiCad's own page origin and its downward Y axis never appear in pnpslice.

## Moving around the board view

| Action | How |
|---|---|
| Zoom | **Mouse wheel**, centred on the cursor. Or `+` / `−` with the view focused |
| Pan | **Drag empty board space** with the left button, or drag **anywhere** with the middle or right button |
| Part menu | **Right-click** a part (without dragging): exclude or include it, or its whole package ([Excluding Parts](parts.md#excluding-parts)) |
| Fit the board | **Fit** button, the `F` key, or **double-click** empty space |
| Part details | **Hover** a part: a tooltip shows reference, value, package, X/Y and rotation, and the status bar repeats it |
| Select a part | **Click** it. Its row in the Parts table is highlighted |
| Find a part | Click its row in the **Parts** table: the view centres on it |
| Deselect | Click empty space |
| Labels | **Labels** button. Part references appear once you're zoomed in far enough (about 14 pixels per mm) |
| Grid | **Grid** button. 5 mm grid, plus 1 mm lines when zoomed in |

The **status bar** shows the cursor position in board millimetres, useful for checking against
calipers on the real board.

## What the colours and marks mean

=== "Prepare"

    | Mark | Meaning |
    |---|---|
    | Green board, yellow edge | The board outline (Edge.Cuts) |
    | Gold shapes | Copper pads |
    | **Orange** pad | **Pin 1**, shown on parts with more than two pads |
    | Small white **+** | The **pick point**: the centre of the part's pads, where the nozzle picks |
    | **Faded** part | Excluded by you, or do-not-populate in KiCad: in the job with `skip`, never placed |
    | Thin line from the + | The part's **rotation**: its library +X direction. Shown when selected or zoomed in |
    | Teal box | The selected part |
    | **Magenta ring** with A, B, C… | An **alignment pad** |
    | Red / green arrows at (0, 0) | The board-frame origin and axes |

=== "Pick by hand (alignment)"

    | Mark | Meaning |
    |---|---|
    | **Green** pad | Distinct: no look-alike pad within the clearance |
    | **Red** pad | Has a look-alike pad too close |
    | White outline | The pad under the mouse |

=== "Preview"

    | Mark | Meaning |
    |---|---|
    | Dark grey part | Already placed at this step |
    | **Teal** part with `#n REF` | The part placed **at this step** |
    | Faded pads | Not placed yet |
    | `(skip)` | Excluded or do-not-populate: in the job, never placed |
    | Thin teal line | The path the nozzle takes between placements |
    | Grey alignment ring | That alignment pad's part has been placed, so the pad is now covered |

## The Prepare sidebar

### Board

Name, size, thickness, the KiCad version that saved the file, and the file name. Hover the file
name to see its full path.

### Plate

The side, how many parts it will place, a count per package, and anything **skipped** with the
reason (through-hole, board-only, excluded from position files). Parts you excluded and
do-not-populate parts are counted separately, because they stay in the job. When any are
excluded, an **Include all** button appears here.

### Slice settings

- **Auto-number duplicate references.** For testing only. Parts that share a reference (or have
  none, like `R?`) get numbered names in the job file: `R0805_1`, `R0805_2`, …
    - Numbering follows reading order on that plate: rows from top to bottom, then left to right.
    - References that are already unique are left alone. Names that already exist are skipped.
    - Your KiCad file is **not** changed. For real jobs, annotate in KiCad instead.
- **Edit heights…** opens the heights table (see [Part Heights](parts.md#part-heights)). The note
  next to it says where the current heights come from.
- **Order:** lowest parts first, one package at a time, shortest path (see
  [Placement order](slice-export.md#placement-order)).

### Alignment pads

The pads the camera will use to find the board, with the controls to change them. See
[Alignment Pads](alignment.md).

### Problems

A live check of the plate, updated whenever anything changes:

- **✖ red** = **error**: blocks slicing until fixed.
- **⚠ amber** = **warning**: slicing still works, but read it.
- **✔ Ready to slice** = no errors.

**Click a problem** to jump to the first part it's about. Every message is explained on
[Problems and Troubleshooting](problems.md).

### Parts

Every part on this plate: **Ref, Package, X, Y, Rot, H** (height).

- Click a column header to **sort**.
- Type in the filter box to show only matching references, values or packages.
- Click a row to select the part and centre the view on it.
- Hover **H** to see where that height came from.
- **Untick** a part's box to exclude it, or right-click a row for the part menu
  ([Excluding Parts](parts.md#excluding-parts)).
- Do-not-populate parts are shown as `R5 (DNP)`, greyed, with no box.