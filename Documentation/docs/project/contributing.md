# Contributing and License

## Contributing

Everything is on GitHub: [OSHE-Github/OSHE-PnP](https://github.com/OSHE-Github/OSHE-PnP). Other OSHE
projects and how to get involved: [oshe.io](https://oshe.io).

- **Report a problem or suggest a change**: open an issue.
- **Change something**: fork, change, and open a pull request.
- Run the tests first: `pytest` in `Software/pnpvision` and `Software/Slicer`.
- **Edit these docs**: the pencil icon on every page opens the Markdown file on GitHub. To preview
  locally:
  ```powershell
  py -3.14 -m pip install -r Documentation/requirements-docs.txt
  py -3.14 -m mkdocs serve -f Documentation/mkdocs.yml
  ```
  then open http://127.0.0.1:8000/ (Python 3.14 or older; details in
  `Documentation/README.md`). Run `mkdocs build --strict` before committing.

### Repository layout

| Folder | Contents |
|---|---|
| `CAD/` | `V3-Active`, `V2-Legacy`, `V1-Legacy` (STEP, STL, 3MF) |
| `BOMs/` | V1/V2 bills of materials; the V3 one is in the docs (`Documentation/docs/build/bom.md`) |
| `Software/pnpvision/` | machine software (Python) |
| `Software/Slicer/` | pnpslice (Python, Qt) |
| `Software/Klipper/` | Klipper and touchscreen configuration |
| `Documentation/` | these docs (`docs/`), sample images and data (`samples/`) |
| `Media/` | photos |
| `Archive/` | experiments and tools from earlier versions |

## License

| What | License |
|---|---|
| Hardware (CAD, BOM) | **CERN-OHL-S v2** (`LICENSE-HARDWARE`), except the tape feeder and the PUG cable mounts |
| Tape feeder (`CAD/V3-Active/Feeder/Modified 0816 Feeder/`) | **CC BY-NC 4.0**: non-commercial only (see below) |
| PUG cable mounts (`Toolhead/PUG Mount 1, 2`, `Electrical/Misc/Frame PUG 1, 2`) | **GPL-3.0** (`LICENSE-SOFTWARE`), from the original PUG design |
| Software | **GPL-3.0** (`LICENSE-SOFTWARE`) |
| Documentation and media | **CC BY-SA 4.0** |

You may use, study, change and share the design. If you share a modified version, it must stay
under the same licenses.

!!! warning "The tape feeder is non-commercial"
    The feeder is our modification of the 0816 feeder by mgrl, which is licensed
    [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). Our changes keep that licence,
    so the feeder files may be used, changed and shared with credit, but **not commercially**. The
    rest of the machine is CERN-OHL-S and may be built and sold; it can drive other feeder designs
    ([More feeders, or a different feeder](../feeders/index.md#more-feeders-or-a-different-feeder)),
    so a commercial build only needs a different feeder.

### Third-party work

| Used | From | License |
|---|---|---|
| Toolhead design basis | LumenPnP by Opulo | see Opulo's LumenPnP repository (compatibility with CERN-OHL-S being checked) |
| Feeder | [0816 SMT feeder by mgrl](https://docs.mgrl.de/maschine:pickandplace:feeder:0816feeder), via the [low-profile worm-gear remix](https://makerworld.com/en/models/778189-0816-low-profile-worm-gear-feeder-pick-and-place) by [Hermida](https://makerworld.com/en/@ihermida) on MakerWorld, modified by us | **CC BY-NC 4.0** (non-commercial), the licence of both the original and the remix; our modifications use the same licence |
| Wiring harness ends (PUG mounts) | remixed from [PUG: Parametric Umbilical Gland](https://www.printables.com/model/378567-pug-parametric-umbilical-gland) on Printables | **GPL-3.0**; our remixes use the same licence |
| CoreXY layout | inspired by Voron 2.3 (no parts copied) | GPL-3.0 |
| Firmware and host | Klipper, Moonraker, Mainsail, KlipperScreen, crowsnest | GPL-3.0 |
| Light effects | klipper-led_effect | GPL-3.0 |
| Legacy firmware | Marlin | GPL-3.0 |
