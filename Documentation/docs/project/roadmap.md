# Roadmap

## Ongoing (being written or built now)

- **V3 CAD**: native CAD files, the V3 toolhead and `PnP_Full_Assembly_V3.step` in the repository
- **V3 bill of materials**: remaining links and prices (see [Bill of Materials](../build/bom.md))
- **Step-by-step V3 build guide**: the frame, gantry and staging plate are written; the toolhead,
  belts and wiring guides are still to come
- **V3 wiring diagram**, power supply rating and wire gauges
- **Port and cable labels** on the machine
- **Photos** of the V3 machine in these docs
- **Merge** the V3 work into [OSHE-Github/OSHE-PnP](https://github.com/OSHE-Github/OSHE-PnP)

## Next improvements

- **Hardware emergency stop** in the 24 V line
- **More feeders**: fix or redesign F2/F3 (stronger servos, a lever that reliably catches the tape)
- Overlap the feeder stroke with motion; pre-turn the nozzle on the way to the up camera (speed)
- Correct the 45° rotation shortfall
- More packages: 0402, 1206, SOIC-8, with tested tip heights
- **Simpler staging plate brackets**: replace the adjustable-height brackets (designed for another project) with a fixed bracket and less hardware
- **Printed covers instead of the acrylic panel**: the same dust and electronics protection without a CNC
- Run the dry-run G-code on the machine (`PNP_BOARD_MOVE` with the saved board alignment)
- Package the slicer as a release download for every version

## Ideas for later

- More than one nozzle / a tip changer
- More reel space and larger reels; front and back loading
- A soldering or paste module
- OpenPnP support
