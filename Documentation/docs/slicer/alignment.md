# Alignment Pads

Before placing, the machine centres its down-looking camera on each **alignment pad** to find
exactly where the board is and how it's rotated. pnpslice chooses them automatically, and you can
override its choice.

## What makes a good alignment pad

- **Visible:** copper with a solder-mask opening on the side being placed.
- **Distinct:** no pad of **similar shape and size** within the **look-alike clearance** (3 mm by
  default, as the [job format](../guides/job-format.md) asks).
    - "Similar" means the same kind of shape (rectangle, oval or circle) and both sides within 25%
      of each other.
    - Twin pads of the same resistor count as look-alikes.
- **Spread out**, ideally near opposite corners, and **not in a line**. With 3 or more pads, the
  runner can measure rotation as well as position.
- **Stays visible**, ideally. In order of preference:
    1. fiducials;
    2. pads of parts that aren't placed in this job (through-hole, do-not-populate);
    3. pads of parts placed late in the order.

    A part covers its own pads once it's placed, which matters if the job is stopped and needs
    re-aligning.

## The Alignment pads section

| Control | What it does |
|---|---|
| **Pads** (2–4) | How many pads to choose automatically. 3 is recommended |
| **Look-alike clearance ≥** | The distinct rule. Default 3 mm. Lower it only if the board sits accurately on the machine: a look-alike must be more than twice the board's possible position error away |
| The list | Each chosen pad, for example `A  R12 pad 1 · 1.025×1.4 · look-alike 3.40 mm · covered at #57` |
| **Pick by hand** | Choose pads yourself by clicking them on the board |
| **Auto** | Forget your picks and go back to the automatic choice |
| *chosen automatically* / *picked by hand* | Which of the two is in use |

**Reading a list entry:**

- **look-alike 3.40 mm**: the distance to the nearest similar pad.
- **covered at #57**: placement step 57 places that pad's part.
- **stays visible** or **fiducial**: the pad is never covered.
- **⚠ too close**: the pad doesn't meet the clearance.

Pads are named A, B, C, D: **A** is nearest the origin, and the rest follow counter-clockwise
around the board.

## Picking by hand

1. Click **Pick by hand**. The button turns purple, and every candidate pad turns **green**
   (distinct) or **red** (has a look-alike too close).
2. Hover a pad: the status bar shows its details.
3. **Click a pad** to add it, or click a chosen pad to remove it. You can pick 2 to 4 pads.
4. Click **Pick by hand** again when you're done.

When you start, your list begins with the automatic choice, so you can adjust it rather than start
from scratch. With fewer than 2 picked, the automatic choice is used and a warning says so.

Your picks are **saved per side**. They're tied to each footprint's internal ID and pad number, so
they still work after you reannotate or move parts in KiCad. If a picked footprint is deleted, a
warning tells you and the remaining picks (or the automatic choice) are used.

## If no pad is distinct

Some boards have no pad that meets the clearance. On dense boards every pad often has a twin close
by. pnpslice then uses the **most distinct pads available** and shows a warning. The proper fix is
to add **fiducials** in KiCad.

On the machine, the alignment pads are what [Run a Job](../operate/run-a-job.md#put-the-board-on-the-plate)
looks for when it finds the board.