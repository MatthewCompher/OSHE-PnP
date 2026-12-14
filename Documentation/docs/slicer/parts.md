# Excluding Parts and Heights

## Excluding parts

You can leave parts out of a job without touching KiCad: for example a feeder that isn't loaded
yet, a part you'll fit by hand, or one you want to test on its own.

**Excluded parts stay in the job file with `"skip": true`.** The
[job format](../guides/job-format.md) describes this as "kept for completeness, not placed", so
the runner knows about the part and can log it, but never picks it. Do-not-populate parts from
KiCad are handled exactly the same way.

### How to exclude parts

| Where | How |
|---|---|
| **Parts table** | **Untick** the box next to the reference. Tick it again to include the part |
| **Board view** | **Right-click** a part › **Exclude R12** (or **Include R12**) |
| **A whole package** | Right-click any part of that package (on the board or in the table) › **Exclude all 23 × R_0805_2012Metric on this plate**. Useful when a whole feeder isn't loaded |
| **Undo everything on a plate** | Click **Include all (N excluded)** under the Plate section, or right-click › **Include everything on this plate** |

Right-click without moving the mouse to open the menu. Right-click and drag still pans.

### What changes

- Excluded parts are **faded** on the board and labelled `(excluded)` when labels are showing.
  In the Parts table their box is unticked and the reference is greyed.
- The **Plate** section and the plate button count only parts that will be placed, for example
  *56 parts to place (+8 excluded: kept with skip)*.
- In **Preview** they keep their place in the order, labelled `(skip)`, and the nozzle path goes
  past them.
- Their pads are **never covered**, so they become good [alignment pad](alignment.md) candidates.
- Exclusions are **saved with the board** ([the settings file](slice-export.md#the-settings-file-next-to-your-board)).
  They're tied to KiCad's internal ID for each footprint, so they survive reannotating and moving
  parts. Like any setting, changing them clears the current slice; slice again.

### Rules

- An excluded part still needs a **unique reference**, because every entry in the job file must
  have one.
- An excluded part that is **off the board**, or whose package has **no known height**, is simply
  left out of the file (with a warning) instead of blocking the slice. Every entry in the file must
  be on the board and have a height.
- If **every** part on a plate is excluded or do-not-populate, there's nothing to place and
  slicing is blocked.
- Do-not-populate parts can't be included from pnpslice; change that in KiCad. Their box is
  greyed out.

## Part heights

The runner needs each part's **height** to work out how far down to place it. pnpslice takes each
package's height from the first of these that has one:

1. **Your setting**: a height you entered in **Edit heights…**, saved for this board.
2. **The KiCad footprint field**: a field named `Height` (also `Height_mm`, `Component Height` or
   `Max Height`), with a value like `1.75` or `1.75 mm`.
3. **The typical height for the package**: a built-in table for common KiCad footprints (chip
   resistors, capacitors and LEDs, SOD, SMA/SMB, SOT-23/89/223, SOIC, SSOP, TSSOP, MSOP, QFP, QFN,
   DFN).

If none of these has a height, slicing is blocked until you set one.

!!! warning "Typical heights are a starting point"
    A warning lists packages using them, because real parts vary. Capacitors in particular get
    taller with higher values. Check them against your parts' datasheets.

### The heights dialog

**Edit heights…** lists every package on the board (both sides), how many parts use it, the
current height, and where that height comes from.

- To set a height, double-click the **Height (mm)** cell, type the value, and press Enter.
  **From** changes to *your setting*.
- To go back to the default, clear the cell.
- Click **OK** to save. Values must be between 0 and 50 mm.

Heights you set are saved in the board's
[settings file](slice-export.md#the-settings-file-next-to-your-board), so you only enter them once.