# OSHE Pick and Place (V3)

[![Project State](https://img.shields.io/badge/State-Complete%20%28Fall%202026%29-brightgreen)](https://github.com/OSHE-Github/OSHE-PnP/releases/tag/v3.0)
![Software License](https://img.shields.io/badge/Software-GNU%20GPL%20v3-blue)
![Hardware License](https://img.shields.io/badge/Hardware-CERN--OHL--S%20v2-green)
![Docs License](https://img.shields.io/badge/Docs-CC%20BY--SA%204.0-lightgrey)
![Platform](https://img.shields.io/badge/Platform-Klipper-orange)

<div align="center">

![The OSHE Pick and Place V3 with its reel holder, tape feeders and touchscreen](Documentation/docs/assets/hero.jpg)

</div>

## 🎯 Summary

The **OSHE Pick and Place** is a low-cost, open-source machine that places surface-mount parts
onto printed circuit boards. It starts from the parts of a Creality Ender 3 3D printer and adds a
3D-printed **CoreXY** frame (inspired by the Voron 2.3), a LumenPnP-style vacuum toolhead with
Samsung CP40 nozzle tips, **two cameras**, servo tape feeders and its own software. It is built by
students of the **[Open Source Hardware Enterprise (oshe.io)](https://oshe.io)** at Michigan
Technological University, so that small labs and hobbyists can assemble boards without an
industrial machine.

**Project state: complete (Fall 2026), released as V3.0.** The physical design and the software
are complete, and the machine meets its specifications with **0603 and 0805** parts, running whole
jobs from its touchscreen. Smaller parts (0402) and other packages need more testing, and the tape
feeders are the least reliable part. The full build guide (frame, toolhead, wiring, pneumatics, panels, feeders), the bill of
materials and the CAD are written and released as [v3.0](https://github.com/OSHE-Github/OSHE-PnP/releases/tag/v3.0);
what's left is in [What's still missing](#-whats-still-missing).

### 🛠️ What V3 does (acceptance runs, 2026-11-18)

| | Result |
|---|---|
| **Speed** | ~**511 parts per hour** on average over four 23-part runs (best 527); target 500 |
| **Picks from tape** | **97.9 %** (92 of 94, 0603 resistors); target 95 % |
| **Placement accuracy** | mean error **0.075 - 0.094 mm** per board, worst 0.229 mm |
| **Vision** | every part checked on the nozzle by the up camera (size, angle, on its side, upside down) and corrected before placing; the down camera finds the board from its own pads (no fiducials needed) and checks placed parts; all 193 + 138 decisions judged correct by hand |
| **No laptop needed** | jobs load from an SD card / USB stick and run from the touchscreen, with Continue / Stop / **Emergency stop** on screen |
| **Design to board** | KiCad `.kicad_pcb` -> **pnpslice** (Windows app or Python) -> job file -> machine |

Full numbers, plots and the test procedure: `Documentation/docs/testing/`.

---

## 📂 Documentation

> [!IMPORTANT]
> The **V3 documentation site** is online at **[pnp.oshe.io](https://pnp.oshe.io)**: build, software
> setup, calibration, running jobs, feeders, safety, troubleshooting and results. Its source is in
> [`Documentation/`](Documentation) (it also reads on GitHub, starting at
> [`Documentation/docs/index.md`](Documentation/docs/index.md)).

| Start here | Link |
|---|---|
| **Start here: state of the machine, open problems** | [Documentation/docs/start-here.md](Documentation/docs/start-here.md) |
| How it works, specs | [Documentation/docs/overview](Documentation/docs/overview/index.md) |
| **Safety** (read first) | [Documentation/docs/overview/safety.md](Documentation/docs/overview/safety.md) |
| Building one | [Documentation/docs/build](Documentation/docs/build/index.md) |
| Downloads (Fusion 360 archive of the whole machine, `pnpslice.exe`) | [v3.0 release](https://github.com/OSHE-Github/OSHE-PnP/releases/tag/v3.0) |
| **Bill of materials** (parts, links, prices) | [Documentation/docs/build/bom.md](Documentation/docs/build/bom.md) |
| Installing the software | [Documentation/docs/software/install.md](Documentation/docs/software/install.md) |
| Running a job | [Documentation/docs/operate](Documentation/docs/operate/index.md) |
| Results | [Documentation/docs/testing/results.md](Documentation/docs/testing/results.md) |
| Older versions (V1/V2) | [History](Documentation/docs/project/history.md) and the [V2 manual (Google Doc)](https://docs.google.com/document/d/1zdPMhOE8R7Szz68Ky9EoDyxVyp7iftD7q8Uco1WKPY8/edit?usp=sharing) |

---

## 📋 Repository Structure

| Folder | Contents |
|---|---|
| [`CAD/`](CAD) | STEP / 3MF / DXF files: `V3-Active` (current), `V2-Legacy`, `V1-Legacy` |
| [`BOMs/`](BOMs) | V1/V2 bills of materials (`Legacy/`); the V3 one is in the docs: [Bill of Materials](Documentation/docs/build/bom.md) |
| [`Software/Klipper/`](Software/Klipper) | Klipper config (`printer.cfg`, macros, feeders, lights) and the touchscreen Job page |
| [`Software/pnpvision/`](Software/pnpvision) | the machine software on the Pi: calibration, board alignment, job runner, reports |
| [`Software/Slicer/`](Software/Slicer) | **pnpslice**: KiCad board -> job file (Windows app or Python) |
| [`Software/Legacy-Marlin/`](Software/Legacy-Marlin) | old V1 firmware, not used by V3 |
| [`Documentation/`](Documentation) | the documentation site (`docs/`) and sample machine outputs (`samples/`) |
| [`Media/`](Media) | photos, renders, videos |
| [`Archive/`](Archive) | earlier tools and the obsolete Nano feeder firmware; the camera-calibration tool in there is still used by V3 |

<div align="center">

![V3 placing 0603 resistors at real speed](Documentation/docs/assets/media/job-realtime.gif)

*V3 placing parts at real speed: feed, pick, up-camera check, place.*

</div>

## 💻 Getting Started

1. Read **[Safety](Documentation/docs/overview/safety.md)** and **[How It Works](Documentation/docs/overview/index.md)**.
2. Build: print `CAD/V3-Active`, take apart an Ender 3, assemble ([Build](Documentation/docs/build/index.md)).
3. Install MainsailOS, Klipper and pnpvision on a Raspberry Pi 4 ([Install from Scratch](Documentation/docs/software/install.md)).
4. Calibrate the cameras once ([Calibration](Documentation/docs/calibration/index.md)).
5. Slice your KiCad board with **pnpslice** and run it ([Running Jobs](Documentation/docs/operate/index.md)).
   The Windows app `pnpslice.exe` is on the [v3.0 release page](https://github.com/OSHE-Github/OSHE-PnP/releases/tag/v3.0) (or build it with
   `Software/Slicer/build_exe.ps1`); or run pnpslice from Python on any OS.

Questions, ideas and other OSHE projects: **[oshe.io](https://oshe.io)** and the
[OSHE GitHub](https://github.com/OSHE-Github).

## 🚧 What's still missing

- A formal wiring diagram (the wiring guide is photo-based) and wire gauges throughout
- Fastener prices in the bill of materials, and the machine's measured footprint
- Reliable 0402 feeding, and our feeder F1 (out of service: its servo failed); the feeders are the
  weakest part of V3 ([Known Limitations](Documentation/docs/overview/limitations.md))
- A long (multi-hour) test run
- A hardware emergency-stop switch (the machine has a software emergency stop on the touchscreen)

## ⚠️ Safety in one paragraph

The gantry moves at up to 400 mm/s: keep hands out while the touchscreen shows **JOB RUNNING**.
**EMERGENCY STOP** is on the touchscreen (Job page and Pick & Place menu) and in Mainsail; for a
hard stop switch off the power supply. The machine is wired to mains: **unplug it before touching the
electronics**. The compressor and venturi exhaust are loud: **wear hearing protection during long
runs**. Details: [Safety](Documentation/docs/overview/safety.md).

## 👥 Team

**Current team (Fall 2026, V3):** Joey P and Matthew C (on the project since V1),
Jake G and Isaac A (joined for V3).

**Past contributors (V1 Fall 2025, V2 Spring 2026):** Donn B, Raymond N, Toby C, Loyal S.

## 🤝 Project Sponsors

<img src="Media/Sponsors/harbor-country-marine.png" alt="Harbor Country Marine" width="320">

**Harbor Country Marine**: thank you for supporting the project.

---

## ⚖️ License

Every file in this repository is covered by one of the licenses below.

### LICENSE-SOFTWARE (GNU GPL v3)
All source code, firmware, scripts, and configuration files anywhere in this repository, including `/Software` and any code in `/Archive`, are licensed under the [GNU General Public License v3.0](LICENSE-SOFTWARE).

The firmware in `/Software/Legacy-Marlin` is based on [Marlin](https://github.com/MarlinFirmware/Marlin) (© Marlin Firmware contributors, GPL v3). Our modifications to it are also released under GPL v3.

### LICENSE-HARDWARE (CERN-OHL-S v2)
All hardware design files and documentation anywhere in this repository, including `/CAD`, `/BOMs`, hardware in `/Archive`, and this README, are licensed under the [CERN Open Hardware Licence Version 2 – Strongly Reciprocal](LICENSE-HARDWARE), **except the two exceptions below**.

### Exception: the tape feeder (CC BY-NC 4.0, non-commercial)
The tape feeder in [`/CAD/V3-Active/Feeder/Modified 0816 Feeder`](CAD/V3-Active/Feeder/Modified%200816%20Feeder) is **not** covered by CERN-OHL-S. It is our modification of the [0816 SMT feeder by mgrl](https://docs.mgrl.de/maschine:pickandplace:feeder:0816feeder), via the [low-profile worm-gear remix by Hermida](https://makerworld.com/en/models/778189-0816-low-profile-worm-gear-feeder-pick-and-place) ([Hermida on MakerWorld](https://makerworld.com/en/@ihermida)), and keeps their licence: [Creative Commons Attribution-NonCommercial 4.0](https://creativecommons.org/licenses/by-nc/4.0/) (CC BY-NC 4.0). You may use, change and share it, with credit, but **not for commercial purposes**. The rest of the machine does not depend on this feeder: it can drive other feeder designs, so a commercial build only needs a different feeder. See the folder's [LICENSE](CAD/V3-Active/Feeder/Modified%200816%20Feeder/LICENSE.md).

### Exception: the PUG cable mounts (GPL v3)
The wiring-harness mounts `CAD/V3-Active/Toolhead/PUG Mount 1`, `PUG Mount 2` and `CAD/V3-Active/Electrical/Misc/Frame PUG 1`, `Frame PUG 2` are remixed from [PUG: Parametric Umbilical Gland](https://www.printables.com/model/378567-pug-parametric-umbilical-gland) on Printables, which is licensed under the [GNU General Public License v3.0](LICENSE-SOFTWARE). Our remixes keep that licence. Commercial use is allowed; shared changes must stay under GPL v3.

### Media (CC BY-SA 4.0)
Photos, renders, and other images, including everything in `/Media`, are licensed under [Creative Commons Attribution-ShareAlike 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

Any file not clearly covered above falls under CERN-OHL-S v2.

---
*Developed under the Michigan Technological University Open Source Hardware Enterprise ([oshe.io](https://oshe.io)).*

*ABET Accrediting: [Checklist](https://docs.google.com/document/d/1hHnjDPqjZ3jRmd8Yd_ip3oN7XcyjQFGSi8Tkr0fagdQ/edit?usp=sharing)*
