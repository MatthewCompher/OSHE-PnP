# Licence: CC BY-NC 4.0 (non-commercial)

The tape feeder design in this folder is licensed under the
**Creative Commons Attribution-NonCommercial 4.0 International** licence (CC BY-NC 4.0):
<https://creativecommons.org/licenses/by-nc/4.0/> (full legal text:
<https://creativecommons.org/licenses/by-nc/4.0/legalcode>).

**This folder is an exception to the rest of the repository.** The other hardware files of the
OSHE Pick and Place are licensed under CERN-OHL-S v2 (`LICENSE-HARDWARE` at the repository root),
which allows commercial use. These feeder files do **not**: you may use, copy, change and share
them, with credit, but **not for commercial purposes**.

## Credits

- **Original design:** the 0816 SMT Automatic Feeder by **mgrl**,
  <https://docs.mgrl.de/maschine:pickandplace:feeder:0816feeder>, licensed CC BY-NC 4.0.
- **Remix:** the low-profile worm-gear version of the 0816 feeder by **Hermida**
  (<https://makerworld.com/en/@ihermida>) on MakerWorld,
  <https://makerworld.com/en/models/778189-0816-low-profile-worm-gear-feeder-pick-and-place>,
  licensed CC BY-NC 4.0.
- **Modifications:** the OSHE Pick and Place team (Michigan Technological University, Open Source
  Hardware Enterprise, <https://oshe.io>), Fall 2026: changed to fit standard fasteners and set
  up for Klipper control. Our modifications are released under the same
  CC BY-NC 4.0 licence.

## What's in this folder

One STEP file with the parts we modified: `bigSide`, `LittleSide`, `tape spring lever` and
`swiper`. The other printed parts are unchanged from the remix: download them from
<https://makerworld.com/en/models/778189-0816-low-profile-worm-gear-feeder-pick-and-place>.

The `Inventor/` folder holds the editable Autodesk Inventor part files the team worked from
(`assembly_feeder_8mm v1.ipt`, `swiper.ipt`). The full Inventor assembly is not included.

Purchased parts (servo, peel motor, limit switch, heat-set inserts, fasteners) are not modelled
here.