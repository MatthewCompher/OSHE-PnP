# Command Line and Shortcuts

## Command line

Everything except Preview also works from a terminal. That's useful for scripts, or for checking a
board quickly.

From the `Software/Slicer` folder in VS Code's terminal (PowerShell):

```powershell
$env:PYTHONPATH = "src"
python -m pnpslice.cli info  "tests\fixtures\Test PCB\Test PCB.kicad_pcb"
python -m pnpslice.cli slice "tests\fixtures\Test PCB\Test PCB.kicad_pcb" --auto-number
```

If you install the project with `pip install -e .`, you can type `pnpslice` instead of
`python -m pnpslice.cli`.

| Command | What it does |
|---|---|
| `info BOARD [--json]` | Outline, parts per plate, skipped parts, problems. Exit code 1 if references need fixing |
| `slice BOARD [--side top\|bottom\|both] [-o FOLDER] [--auto-number] [--gcode]` | Writes the job file(s), next to the board unless `-o` is given. Uses the board's saved settings. Lists any problems; a side with errors isn't written, and the exit code is 1. `--gcode` also writes the [dry-run G-code](slice-export.md#dry-run-g-code-optional) |
| `check-gerbers BOARD GERBER_FOLDER [--tol MM]` | Checks every SMD pad centre pnpslice computes against KiCad's copper Gerbers. A good check of a new board or a new KiCad version |

## Keyboard and mouse

### Anywhere in the window

| Key | Action |
|---|---|
| `Ctrl+O` | Open board |
| `F5` | Reload the board |
| `Ctrl+R` | Slice the current plate |
| `Ctrl+E` | Export the job (after slicing) |

### Board view (click on the board first)

| Key / mouse | Action |
|---|---|
| Mouse wheel | Zoom at the cursor |
| Drag empty space (left), or drag anywhere (middle or right) | Pan |
| `F`, or double-click empty space | Fit the board |
| `+` / `−` | Zoom in / out |
| Click a part | Select it (Prepare) or jump to its step (Preview) |
| Click a pad (in Pick by hand) | Add or remove it as an alignment pad |
| Right-click a part (no drag) | Part menu: exclude or include it, or its whole package |

### Preview

| Key | Action |
|---|---|
| `↑` / `→` | Next placement |
| `↓` / `←` | Previous placement |
| `Page Up` / `Page Down` | 10 placements forward / back |
| `Home` / `End` | First / last placement |