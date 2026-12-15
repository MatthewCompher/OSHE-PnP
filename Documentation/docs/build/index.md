# Build

This section takes you from a donor Ender 3 to a machine ready for [Software Setup](../software/index.md).

!!! warning "Ongoing: parts of the V3 build guide"
    The [frame and motion](frame/index.md) guide (with hardware counts and pictures) and the
    [bill of materials](bom.md) are written. The **toolhead** guide, the **belt routing** and the
    **wiring diagram** are still being written.

## Order

1. [Print the parts](printing.md)
2. [Take apart the Ender 3](teardown.md)
3. [Frame and motion](frame/index.md): legs, CoreXY gantry, staging plate, up camera, touchscreen
4. [Electronics and wiring](electronics.md)
5. [Pneumatics](pneumatics.md)
6. [Feeder hardware](feeders.md)
7. [Reel holder](reel-holder.md)
8. Then: [Software Setup](../software/index.md) and [Calibration](../calibration/index.md)

## Before you start

### Tools
- Metric hex keys for M2, M2.5, M3, M4 and M5 screws (and 1.5 mm for set screws), and a metric wrench set
- Needle-nose pliers, wire strippers, a ratcheting crimper for small terminals and a ferrule crimper (examples in the [Bill of Materials](bom.md#tools))
- Soldering iron (heat-set inserts, LED wiring)
- A 3D printer for large parts (tested: Bambu Lab A1, Prusa CORE One, Voron 2.4)
- A computer to flash the SD card and run the slicer

### Skills
- Basic 3D printing and heat-set inserts
- Crimping connectors
- Using a terminal over SSH (the setup commands are all written out)

### Materials
- A Creality Ender 3 (a broken one is fine): most of the extrusion, the motors and pulleys, the
  24 V power supply and hardware ([teardown](teardown.md))
- Filament: PLA for everything; PETG recommended for the parts that hold motors
- M3 and M5 spring T-nuts, M2 to M5 screws, M2 and M3 heat-set inserts
- Everything else (electronics, cameras, rails, bearings, pneumatics, fasteners): see the [Bill of Materials](bom.md)

## Where the files are

Everything is open source: start from [oshe.io](https://oshe.io) or go straight to the
[repository](https://github.com/OSHE-Github/OSHE-PnP).

| What | Repository folder |
|---|---|
| CAD (STEP, STL, 3MF) | `CAD/V3-Active/` (Framing, CoreXY Gantry, Toolhead, Staging, Feeder, Electrical; the whole machine in Master Assembly); the reel holder is in `Feeder/Tape Alignment` |
| Bill of materials | [Bill of Materials](bom.md) (V1/V2: `BOMs/Legacy/`) |
| Klipper configuration | `Software/Klipper/` |
| Machine software | `Software/pnpvision/` |
| Slicer | `Software/Slicer/` |
| Photos | `Media/` |
