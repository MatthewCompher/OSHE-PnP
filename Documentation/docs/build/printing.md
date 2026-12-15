# 1. Print the Parts

Print everything in `CAD/V3-Active/`. Start with the frame and motion parts: they take longest.
All files are STEP; open them in your slicer (or any CAD program) and export what it needs.

## Print settings

| Setting | Value |
|---|---|
| Material | **PLA** for everything works. **PETG is recommended for the parts that hold motors**: the XY motor mounts (`Upper` and `Lower Motor mount` A and B) and the toolhead's `Main Body` and `Motor Block`. They shouldn't get hot, but if a motor ever did, PETG wouldn't soften |
| Layer height | 0.2 mm |
| Walls | 2 or more |
| Infill | 12 % gyroid |
| Supports | tree supports, only where the part needs them |
| Nozzle | 0.4 mm |

## Parts by folder

Parts named **A** and **B** are mirror images: print one of each. Quantities are for one machine.
The whole machine is in `Master Assembly/F2026 Assembly.zip`: unzip it for `F2026 Assembly.step`,
which opens in any CAD program. For editing the model in Fusion 360 there is also an optional
archive, `F2026.Assembly.f3z`, on the [v3.0 release page](https://github.com/OSHE-Github/OSHE-PnP/releases/tag/v3.0) (too big for the repository).
You don't need it to build the machine.

Where a file name ends in **xN** (for example `Panel Clip x6`), print N of it; otherwise print one,
unless the table says differently.

### Framing
| Folder / file | Qty | Notes |
|---|---|---|
| `Framing/Frame Leg Bottom A`, `Frame Leg Bottom B` | 2 each | one A and one B per side |
| `Framing/Frame Leg Middle` | 4 | one per leg |
| `Framing/Frame Leg Spacer` | 4 | one per leg |
| `Framing/Framing 4040 Spacer` | 4 | optionally make one of them `Framing 4040 Spacer Logo` (cosmetic): front left, on the B idler leg |
| `Framing/TOP idler A`, `TOP idler B` | 1 set each | `Top Tensioner Mount`, `Upper Idler`, `Lower Idler`, `Tensioner`: the two **front** corners |
| `Framing/TOP motor A`, `TOP motor B` | 1 set each | `Top Motor Frame`, plus `Upper Motor mount` and `Lower Motor mount` (PETG recommended): the two **back** corners |

### CoreXY gantry
| File | Qty | Notes |
|---|---|---|
| `CoreXY Gantry/UpperA`, `LowerA` | 1 each | right XY joint |
| `CoreXY Gantry/UpperB`, `LowerB` | 1 each | left XY joint |
| `CoreXY Gantry/RailSpacer` | 8 (optional) | 4 under each MGN9 rail; they sit in the V-slot and help line the rail up |

### Toolhead
Print settings for the toolhead: 15 % gyroid, 4 walls, 5 top and bottom layers, no supports
([4. Toolhead](toolhead.md#print)). The editable Fusion 360 design is `Toolhead/PNP Toolhead.f3d`.

| File | Qty | Notes |
|---|---|---|
| `Toolhead/Main Body`, `Motor Block` | 1 each | **PETG** |
| `Toolhead/Block` | 1 | joins the toolhead to the MGN12 carriage |
| `Toolhead/Belt Retainer x2` | 2 | clamp the CoreXY belts to the `Block` |
| `Toolhead/Tensioner` | 1 | accent colour; Z belt tensioner |
| `Toolhead/Belt Clamp` **or** `Belt Clamp Thick` | 1 | accent colour; either one |
| `Toolhead/Spacer` | 1 | Z idler spacer |
| `Toolhead/Stopper 1`, `Stopper 2` | 1 each | accent colour; Z rail stoppers |
| `Toolhead/LED Mount 1`, `LED Mount 2` | 1 each | accent colour; down-camera lights |
| `Toolhead/PUG Mount 1`, `PUG Mount 2` | 1 each | accent colour; or `PG7 Mount` instead, for a PG7 cable gland |
| `Toolhead/Logo Plate` | 1 | |
| `Toolhead/Logo Insert` | 1 | **translucent** |

**PUG** (parametric umbilical gland) grips each end of the wiring harness ("umbilical") that runs to
the toolhead: it takes the strain off the wires and lets the harness flex a little. Our PUG mounts
are remixed from [PUG: Parametric Umbilical Gland](https://www.printables.com/model/378567-pug-parametric-umbilical-gland) on Printables.


### Staging plate
| Folder / file | Qty | Notes |
|---|---|---|
| `Staging/Plate/Four Quarters/Tile LL, LR, UL, UR` | 1 each | the plate in four quarters (smaller printers), **or** |
| `Staging/Plate/Two Halves/Tiling Staging Plate Model`, `... Model Camera` | 1 each | the plate in two halves (larger printers); the "Camera" half has the up-camera opening |
| `Staging/Plate/Spacers/Staging Plate Spacer` | 2 | needed when you **skip the acrylic** panel |
| `Staging/Plate/OPTIONAL Acrylic/Acrylic Panel` (+ `Acrylic 2D.dxf`) | 1 (optional) | cut on a CNC, not printed: a dust and electronics cover between the extrusion and the plate |
| `Staging/Brackets/PlateBracket` | 4 | adjustable-height plate brackets |
| `Staging/Brackets/Double M3 Bracket 20mm` | 4 | one on each end of the two plate extrusions |
| `Staging/Mounts/PCB Mount Static`, `PCB Mount Dynamic` | 2 static, 1 dynamic (at least) | board mounts |
| `Staging/Mounts/CameraDatum.3mf` | 1 | multi-colour datum, **or** the `CameraDatum NO AMS` parts (`MainBody`, `4mmGrid`, `Dot`) printed separately |
| `Staging/Mounts/DiscardBinV3` | 1 | reject bin |
| `Staging/Mounts/Up Camera Mount/CameraMount`, `LightPlate`, `LightDiffuser` | 1 each | up camera and its LED ring under the plate; print the diffuser in a **translucent** material |

### Feeders
| Folder | Notes |
|---|---|
| `Feeder/Modified 0816 Feeder/` (one STEP file): `bigSide`, `LittleSide`, `tape spring lever`, `swiper` | our modified parts: one of each per feeder |
| From the [worm-gear remix on MakerWorld](https://makerworld.com/en/models/778189-0816-low-profile-worm-gear-feeder-pick-and-place): `0816-automatic-feeder-8mm`, `assembly_feeder_8mm v1`, `lever`, `link`, `spring`, `worm`, `0.7m-15T-6mm-gear`, `0.7m-16T-6mm-gear`, `backDoor` | unchanged parts, not in this repository: one of each per feeder |
| `Feeder/Tape Alignment/LeftEndV2`, `RightEndV2`, `RibV4` | [reel holder](reel-holder.md): one left end, one right end, and one more rib than you have reels |
| `Feeder/Manual Feeder/ManualFeederLeftV2`, `RightV2` | a hand-loaded track (no servo) |

The feeder parts are licensed **CC BY-NC 4.0** (non-commercial). Settings and assembly:
[Feeder Hardware](feeders.md).

### Electrical
| Folder / file | Qty | Notes |
|---|---|---|
| `Electrical/HMI/Frame`, `FrameEnd`, `Arm` | 1 each | touchscreen and Raspberry Pi shell |
| `Electrical/Electronic Mounts/24V PSU Mount 1`, `24V PSU Mount 2 x2` | 1 + 2 | 24 V supply |
| `Electrical/Electronic Mounts/5V PSU Mount 1`, `5V PSU Mount 2` | 1 each | 5 V supply (Mean Well LRS-50-5) |
| `Electrical/Electronic Mounts/Arduino Mount`, `Control Board Mount` | 1 each | Arduino Uno, Octopus Pro |
| `Electrical/Electronic Panels/Electronics Base L1-L3, R1-R3` | 1 each | side panels, left and right ([7. Panels](panels.md), optional) |
| `Electrical/Electronic Panels/Electronics Cap L1-L3, R1-R3` | 1 each | plus the optional `Cap L2 / R2 Multicolor Insert` |
| `Electrical/Electronic Panels/Electronics LED L1-L3, R1-R3` | 1 each | |
| `Electrical/Electronic Panels/Back Inlet`, `Back Solid` | 1 each | `Back Inlet` is required: it holds the AC inlet |
| `Electrical/Electronic Panels/Panel Clip x6` | 6 | accent colour; only with a bottom panel |
| `Electrical/Misc/Frame PUG 1`, `Frame PUG 2` | 1 each | hold the frame end of the wiring harness (see PUG below) |
| `Electrical/Misc/TPU Foot x4` | 4 (optional) | print in **TPU**; one under each leg |

Panels print in PLA at 10 to 15 % gyroid, 2 to 3 walls ([7. Panels](panels.md#print)). Where the mounts go: [5. Electronics and Wiring](electronics.md#mount-the-electronics).

!!! tip "The camera datum must be flat and crisp"
    The cameras use the datum's white dots as their reference. Print it slowly with a fresh, flat
    first layer, and don't sand the dots.