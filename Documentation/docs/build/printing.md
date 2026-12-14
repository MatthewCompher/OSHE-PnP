# 1. Print the Parts

Print everything in `CAD/V3-Active/`. Start with the frame and motion parts: they take longest.
All files are STEP; open them in your slicer (or any CAD program) and export what it needs.

## Print settings

| Setting | Value |
|---|---|
| Material | **PLA** unless a part says otherwise. **PETG** for the upper and lower motor mounts |
| Layer height | 0.2 mm |
| Walls | 2 or more |
| Infill | 12 % gyroid |
| Supports | tree supports, only where the part needs them |
| Nozzle | 0.4 mm |

## Parts by folder

Parts named **A** and **B** are mirror images: print one of each. Quantities are for one machine.

### Framing
| Folder / file | Qty | Notes |
|---|---|---|
| `Framing/Frame Leg Bottom A`, `Frame Leg Bottom B` | 2 each | one A and one B per side |
| `Framing/Frame Leg Middle` | 4 | one per leg |
| `Framing/Frame Leg Spacer` | 4 | one per leg |
| `Framing/Framing 4040 Spacer` | 4 | optionally make one of them `Framing 4040 Spacer Logo` (cosmetic): front left, on the B idler leg |
| `Framing/TOP idler A`, `TOP idler B` | 1 set each | `Top Tensioner Mount`, `Upper Idler`, `Lower Idler`, `Tensioner`: the two **front** corners |
| `Framing/TOP motor A`, `TOP motor B` | 1 set each | `Top Motor Frame`, plus `Upper Motor mount` and `Lower Motor mount` in **PETG**: the two **back** corners |

### X axis (CoreXY joints)
| File | Qty | Notes |
|---|---|---|
| `X-Axis/UpperA`, `LowerA` | 1 each | right XY joint |
| `X-Axis/UpperB`, `LowerB` | 1 each | left XY joint |
| `X-Axis/RailSpacer` | 8 (optional) | 4 under each MGN9 rail; they sit in the V-slot and help line the rail up |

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
| `Feeder/Modified 0816 Feeder/Prints/` (`bigSide`, `LittleSide`, `swiper`, `tape spring lever`) and the remix parts in `Feeder/Modified 0816 Feeder/` (`lever`, `link`, `spring`, `worm`, `0.7m-15T-6mm-gear`, `0.7m-16T-6mm-gear`, `backDoor`) | one set per feeder: see [Feeder Hardware](feeders.md). Licensed **CC BY-NC 4.0** (non-commercial) |
| `Feeder/Tape Alignment/LeftEndV2`, `RightEndV2`, `RibV4` | [reel holder](reel-holder.md): one left end, one right end, and one more rib than you have reels |
| `Feeder/Manual Feeder/ManualFeederLeftV2`, `RightV2` | a hand-loaded track (no servo) |

### Electrical
| Folder | Qty | Notes |
|---|---|---|
| `Electrical/HMI/Frame`, `FrameEnd`, `Arm` | 1 each | touchscreen and Raspberry Pi shell |

!!! note "Coming"
    Optional **TPU feet** for the legs (4) will be added with their files.

!!! warning "Ongoing: still being added"
    - **Toolhead** (`CAD/V3-Active/Toolhead/`): the LumenPnP-based head as built
    - **Modified 0816 feeder** (`CAD/V3-Active/Feeder/Modified 0816 Feeder/`): the parts are in; a single STEP file of the feeder is being added
    - **Electrical mounting brackets** (`CAD/V3-Active/Electrical/Electrical Mounts/`)
    - **Complete assembly** (`PnP_Full_Assembly_V3.step`)
    - Native CAD files (Fusion 360 / SolidWorks / Onshape)

!!! tip "The camera datum must be flat and crisp"
    The cameras use the datum's white dots as their reference. Print it slowly with a fresh, flat
    first layer, and don't sand the dots.
