---
hide:
  - navigation
---

<div class="oshe-hero" markdown>

![OSHE logo](assets/oshe-logo.png){ .oshe-hero-logo }

# OSHE Pick and Place

An open-source pick-and-place machine for surface-mount parts, built from a Creality Ender 3,
a 3D-printed CoreXY frame, a vacuum toolhead, two cameras and its own software.

Made by students of the **Open Source Hardware Enterprise** at Michigan Technological University:
[oshe.io](https://oshe.io) · every file is on
[GitHub](https://github.com/OSHE-Github/OSHE-PnP).

[Start here: state of the machine](start-here.md){ .md-button .md-button--primary }
[How it works](overview/index.md){ .md-button }
[Run a job](operate/index.md){ .md-button }
[See the results](testing/results.md){ .md-button }

</div>

<div class="oshe-stats" markdown>
<div><strong>~511</strong><span>parts per hour (best 527)</span></div>
<div><strong>97.9 %</strong><span>picks from tape (92 / 94)</span></div>
<div><strong>0.08 mm</strong><span>mean placement error</span></div>
<div><strong>331 / 331</strong><span>vision decisions correct</span></div>
</div>

<figure class="oshe-photo">
<img src="assets/hero.jpg" alt="The OSHE Pick and Place V3 with its reel holder, tape feeders and touchscreen">
<figcaption>V3 in the lab: reels in the holder at the front, three tape feeders, touchscreen on the right.</figcaption>
</figure>

<figure class="oshe-video">
<video src="assets/media/job-realtime.mp4" autoplay loop muted playsinline></video>
<figcaption>Placing parts on a test board at real speed.</figcaption>
</figure>

!!! info "Project state: complete (Fall 2026), released as V3.0"
    The physical design and the software are complete, and the machine meets its specifications
    with **0603 and 0805** parts, running whole jobs from the touchscreen (feeder, pick, camera
    check, place). Smaller parts (0402) and other packages need more testing, and the tape feeders
    are the least reliable part ([Known Limitations](overview/limitations.md)).
    The full build guide, from printing to wiring, and the bill of materials are written.

## How a board gets made

<div class="grid cards" markdown>

-   :material-pencil-ruler: **1. Design**

    ---
    Lay out the board in KiCad as usual.

-   :material-layers-triple: **2. Slice**

    ---
    [pnpslice](operate/make-a-job.md) checks the board, orders the parts and writes a job file.

-   :material-sd: **3. Load**

    ---
    Carry the job on an [SD card or USB stick](operate/load-jobs.md) - no network needed.

-   :material-robot-industrial: **4. Run**

    ---
    [Start it on the touchscreen](operate/run-a-job.md): the cameras find the board, check every
    part and correct it before placing.

</div>

## Where do you want to go?

<div class="grid cards" markdown>

-   :material-book-open-variant: **New to the machine**

    ---
    [How It Works](overview/index.md) · [Specifications](overview/specs.md) ·
    [Safety](overview/safety.md)

-   :material-hammer-wrench: **Building one**

    ---
    [Build](build/index.md) -> [Software Setup](software/index.md) ->
    [Calibration](calibration/index.md)

-   :material-play-circle: **Running boards**

    ---
    [Daily startup](operate/startup.md) · [Run a job](operate/run-a-job.md) ·
    [Troubleshooting](help/troubleshooting.md)

</div>

## Table of contents

| Section | Pages |
|---|---|
| **Get to Know It** | [Start Here](start-here.md) · [How It Works](overview/index.md) · [Specifications](overview/specs.md) · [Safety](overview/safety.md) · [Known Limitations](overview/limitations.md) · Project: [Overview and Team](project/index.md) · [History (V1, V2)](project/history.md) · [Design Rationale](project/rationale.md) · [Roadmap](project/roadmap.md) · [Contributing and License](project/contributing.md) · [Revision History](project/revisions.md) |
| **Build** | [Overview](build/index.md) · [1. Print the Parts](build/printing.md) · [2. Take Apart the Ender 3](build/teardown.md) · [3. Frame and Motion](build/frame/index.md) · [4. Toolhead](build/toolhead.md) · [5. Electronics and Wiring](build/electronics.md) · [6. Pneumatics](build/pneumatics.md) · [7. Panels](build/panels.md) · [8. Feeder Hardware](build/feeders.md) · [9. Reel Holder](build/reel-holder.md) · [Bill of Materials](build/bom.md) |
| **Software Setup** | [Overview](software/index.md) · [1. Install from Scratch](software/install.md) · [2. Configuration Files](software/config-files.md) · [3. Touchscreen](software/touchscreen.md) · [Updating](software/updating.md) |
| **Calibration** | [Overview and order](calibration/index.md) · [1. Cameras](calibration/cameras.md) · [2. Motion and Homing](calibration/motion-homing.md) · [3. Nozzle and Up Camera](calibration/nozzle.md) · [4. Reject Bin and Feeders](calibration/bin-feeders.md) · [Recovery Check](calibration/recovery.md) |
| **Running Jobs** | [Overview](operate/index.md) · [1. Daily Startup](operate/startup.md) · [2. Make a Job](operate/make-a-job.md) · [Slicer (pnpslice)](slicer/index.md) · [3. Load Jobs from SD / USB](operate/load-jobs.md) · [4. Run a Job](operate/run-a-job.md) · [5. After the Job](operate/after-the-job.md) · [6. Shutdown](operate/shutdown.md) |
| **Feeders** | [How They Work](feeders/index.md) · [Building Feeders](build/feeders.md) · [Loading Tape](feeders/loading-tape.md) · [Teaching a Feeder](feeders/teaching.md) · [Testing and Troubleshooting](feeders/troubleshooting.md) |
| **Guides** | [Speed Settings](guides/speed.md) · [Nozzle Tips](guides/nozzle-tips.md) · [Lighting](guides/lighting.md) · [Macro Reference](guides/macros.md) · [pnpvision Commands](guides/commands.md) · [Moonraker and Cameras](guides/moonraker.md) · [Job File Format](guides/job-format.md) |
| **Testing & Results** | [Overview](testing/index.md) · [Acceptance Tests](testing/acceptance.md) · [Results](testing/results.md) · [Sample Images and Data](testing/samples.md) · [Test PCB](testing/test-pcb.md) |
| **Help** | [Troubleshooting](help/troubleshooting.md) · [FAQ](help/faq.md) |

Use the search box at the top to find anything else.

*Sponsored by **Harbor Country Marine** ([Project](project/index.md#sponsors)).*
