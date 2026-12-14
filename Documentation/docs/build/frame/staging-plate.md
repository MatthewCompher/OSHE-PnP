# 3.4 Staging Plate

The flat plate the board sits on. It carries the PCB mounts, the camera datum, the reject bin and
the up camera, and hangs between the idler side and the motor side on four brackets.

## Choices

- **Plate:** print it as **four quarters** (smaller printers) or **two halves** (larger
  printers).
- **Acrylic panel (optional):** a CNC-cut panel that sits between the extrusions and the plate. It
  keeps dust off and covers the electronics underneath, and partly stops hands reaching under the
  plate. It is bulky and finicky to fit, and the machine works fine without it: if you skip it,
  keep the wiring under the plate tidy and keep hands out while the machine runs.

## Parts

| Qty | Part | Notes |
|---|---|---|
| 1 set | plate tiles: 4 quarters **or** 2 halves | |
| 1 | `OPTIONAL Acrylic/Acrylic Panel` | optional |
| 2 | `Spacers/Staging Plate Spacer` | only **without** the acrylic |
| 2 | 2040 extrusion, 392 mm | |
| 4 | `Double M3 Bracket 20mm` | |
| 4 | `PlateBracket` (adjustable) | |
| 11 | M3 brass heat-set insert (94180A331) | datum 3, reject bin 2, PCB mounts 6 |
| 8 | M3x10 socket head screw (**M3x16** with the acrylic) | plate to extrusions |
| 10 | M3x6 socket head screw (8 with the acrylic) | double brackets 8, spacers 2 |
| 8 | M3x16 socket head screw | top of the adjustable brackets |
| 8 | M3x12 socket head screw | adjustable to double brackets |
| 8 | M3 hex nut | pressed into the adjustable brackets |
| 26 | M3 T-nut, self-aligning (24 with the acrylic) | |

## Heat-set inserts

The plate has a grid of insert holes at a 30 mm pitch. You don't need to fill them all: fit the
**11** that are used (camera datum 3, reject bin 2, PCB mounts 2 each for three mounts) and add
more later if you move things. The positions are set in `config.toml [layout]`. The camera mount
and the plate-to-extrusion screws don't use inserts.

## Steps

**1. Lay out the plate.** Arrange the tiles (on the acrylic, if you use it). Put a socket head
screw through each outside corner of the tiles: **M3x10** without the acrylic, **M3x16** with it
(8 either way).

![Plate tiles with the corner screws, no acrylic](../../assets/frame/staging-01-plate-bolts.jpg){ width="440" }

**2. Mount it on the extrusions.** Thread an M3 T-nut loosely onto each screw and slide the plate
onto the two 392 mm 2040 extrusions. Without the acrylic, fasten the 2 spacers (one **M3x6** and an
M3 T-nut each) to set the plate's distance from the edge of the extrusions.

![The plate on its two extrusions](../../assets/frame/staging-02-plate-on-2040.jpg){ width="440" }

**3. Fit the double brackets.** Slide a `Double M3 Bracket 20mm` onto each end of both extrusions,
each fastened with **2 M3x6** socket head screws into M3 T-nuts.

![A double bracket on the end of an extrusion](../../assets/frame/staging-03-double-bracket.jpg){ width="360" }

**4. Prepare the adjustable brackets.** Put **2 M3x16** socket head screws into the top of each
`PlateBracket`, each with a T-nut on the end. These later slide into the frame's 4040 extrusions.

![Adjustable plate bracket with its two M3x16 screws](../../assets/frame/staging-04-adjustable-bracket.jpg){ width="280" }

**5. Join the brackets.** Fix each adjustable bracket to a double bracket at the **second-lowest**
hole height, with **2 M3x12** socket head screws into M3 hex nuts pressed into the bracket.

![Adjustable bracket fixed to the double bracket](../../assets/frame/staging-05-bracket-bolt.jpg){ width="380" }

!!! note "Known limitation"
    The adjustable-height brackets were designed to be compatible with another project and carry
    hardware this machine doesn't need. They work, but a simpler fixed bracket is on the
    [Roadmap](../../project/roadmap.md).

Next: [Put it together](final-assembly.md).

## Holding the board

Once the machine is built: put the board against the fixed (static) PCB mounts, slide the dynamic
mount up to it and tighten. The board must not rock: press each corner. The machine finds the
board's exact position itself, so it doesn't have to be placed precisely, just firmly.
