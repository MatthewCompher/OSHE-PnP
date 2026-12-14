# Problems and Troubleshooting

The **Problems** list in the sidebar checks the plate whenever anything changes. Click a problem to
jump to the first part it's about.

## Errors (block slicing)

| Message | Cause | Fix |
|---|---|---|
| *N parts share N reference(s)…* | Parts with the same reference | Annotate in KiCad (*Tools › Geographical Reannotate* in the PCB editor), or tick **Auto-number** for testing |
| *Unnumbered reference(s): R?…* | Parts never annotated | As above |
| *Part centre outside the board outline* | A part's pad centre is off the board or in a cut-out | Move the part, or fix the outline in KiCad, or [exclude the part](parts.md#excluding-parts) |
| *No height for package(s)…* | No setting, footprint field or typical height | **Edit heights…**, or add a `Height` field in KiCad ([Part Heights](parts.md#part-heights)) |
| *There are no SMD parts to place on the … side* | Nothing to place on this side | Nothing to do if that's expected; otherwise check the parts have the SMD attribute |
| *Nothing to place on the … side: every part is excluded or do-not-populate* | You excluded everything | Include some parts (right-click › Include, or **Include all**) |
| *Fewer than 2 visible copper pads…* | Can't align the board | Pads need a solder-mask opening on this side; add fiducials |

## Warnings (slicing still works)

| Message | Meaning |
|---|---|
| *N part(s) were numbered automatically…* | Auto-number is on; the names exist only in the job file |
| *N package height(s) are typical values…* | Check them in **Edit heights…** |
| *Within 0.5 mm of the board edge* | A part's centre is very near the edge (rectangular boards only) |
| *Footprint origin isn't the pad centre for…* | The part is picked at its pad centre, as the format asks. Check this is the part's middle; it matters for parts with lopsided pads |
| *Not placed, but kept in the job with "skip": true (… do-not-populate, … excluded by you)* | Information: they're listed but not placed |
| *Part(s) you won't place have no known height, so they were left out of the job file* | The format needs a height for every entry; set one if you want them listed |
| *Part(s) you won't place are off the board, so they were left out of the job file* | Every entry must be on the board, so these aren't listed at all |
| *Alignment pad(s) … have a look-alike pad closer than 3 mm* | Vision could confuse them: pick other pads, add fiducials, or lower the clearance if the board sits accurately ([Alignment Pads](alignment.md)) |
| *The alignment pads are close together or nearly in a line* | Rotation will be less accurate: pick pads further apart |
| *All alignment pads belong to parts in this job and get covered…* | Fine for a normal run; re-aligning after a stop would need other pads. Fiducials fix this |
| *You've picked 1 alignment pad; pick at least 2* | You're picking by hand; add another |
| *The alignment pads you picked aren't on the board any more* | The footprints were deleted; the automatic choice is used |
| *Edge.Cuts shape(s) lie outside the main board edge* | Extra outlines (a panel?); only the largest is used |
| *Board file format … is newer than tested* | Saved by a newer KiCad; check the preview carefully |

## When a board won't open

| Message | Fix |
|---|---|
| *…is from KiCad 5 or older* | Open and save it in KiCad 6 or newer |
| *…is not a KiCad board* | You opened a schematic or another file; choose the `.kicad_pcb` |
| *board outline (Edge.Cuts) is not closed: there is a gap near (x, y)* | Close the gap in KiCad (DRC finds it). The coordinates are KiCad's |
| *the board has no outline* | Draw the outline on the Edge.Cuts layer |

## Troubleshooting

**The window doesn't open, or an error appears in the terminal**

- `No module named 'pnpslice.src'`, or an import line containing `src.pnpslice`: VS Code rewrote
  imports when files were moved. Correct imports start with `from .` (or `from ..` in the `ui`
  folder) and never contain `src`. When VS Code offers to "update imports" after you move a file,
  click **No**.
- `No module named 'pnpslice.ui.app'` (or another file): that file is missing or in the wrong
  folder. The layout must be `Slicer\src\pnpslice\` for the main files and
  `Slicer\src\pnpslice\ui\` for `app.py`, `main_window.py`, `board_view.py`, `theme.py` and
  `__init__.py`.
- `run.py` must be in `Slicer\`, next to `pyproject.toml`, not inside `src`.
- PySide6 failed to install: read the error in the terminal (often a Python version PySide6
  doesn't support yet: use Python 3.10–3.13). Meanwhile, `MODE = "text"` in `run.py` still works.

**The board looks wrong**

- Mirrored or upside down on Plate 2: that's expected. It's the board turned over. Compare it with
  the real board flipped left-to-right.
- Parts in the wrong place: run `check-gerbers` ([Command Line](reference.md#command-line)), or
  `MODE = "text"` in `run.py`, which runs it, against freshly plotted Gerbers. `[OK]` on both sides
  means pnpslice reads the pads exactly where KiCad puts them.
- A part's pick point isn't its middle: check the *Footprint origin isn't the pad centre* warning,
  and the footprint in KiCad.

**Changes in KiCad don't show:** save in KiCad, then press **F5**.

**Slice plate does nothing:** there are errors. A message lists them, and so does Problems.

**Export job… is greyed out:** slice the current plate first. Changing a setting also clears the
slice.

**Pick by hand doesn't respond:** it only works in Prepare, and only on candidate pads (green or
red). Hover until a pad gets a white outline, then click.

**Running the tests:** VS Code's **Testing** panel (flask icon) › **Run All Tests**. They all pass
on a correct setup. The window tests are skipped if PySide6 isn't installed. See also
[Testing & Results](../testing/index.md#software-tests).