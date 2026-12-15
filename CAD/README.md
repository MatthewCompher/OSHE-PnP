# Pick and Place CAD Documentation

<div align="center">

![The assembled V3, front view](../Documentation/docs/assets/lab.jpg)

*The assembled V3, front view. The full CAD model is in `/V3-Active/Master Assembly`.*

</div>

This directory contains all mechanical design files for the OSHE Pick and Place project.

Each subsystem is organized in the preceding folders. Various STL and STEP files are available here for the current version of the pick-and-place machine.

Our system currently includes a CoreXY based motion structure, 3D printed base structures, PCB staging plate support, pneumatic and electrical separation, and the modified 0816-feeder and reel holder we used in the making of our project.

Each iteration of the Pick and Place is technically buildable and usable for your needs. It is highly recommended to stick to V3 as it is the most complete state of the project.

The major differences between V3 and previous iterations are in the motion system overhaul as well as the utilization of a custom LumenPnP based toolhead.

With every version of the project, it is highly recommended to start with an Ender 3. A scrap, nonfunctioning Ender 3 today can save potentially $100 in parts, although it is not required for the build of the project.

With every version of the machine, certain hardware features are not required for a minimum setup, and exact extrusion lengths are not specifically mandated. Belt lengths, extrusion lengths, motion system hardware, are all proportionally relative. HMI display is not necessary for function.

## Folder Structure
* **/V1-Legacy**: Baseline Ender 3 conversion (Fall 2025).
* **/V2-Legacy**: Klipper-integrated version with roller axes and a printed toolhead (Spring 2026).
* **/V3-Active**: The most up to date, Klipper based PnP, now with a CoreXY system and improved toolhead with vision validation system . The final iteration of the Michigan Tech student led project (Fall 2026). Note that V3 also features an air compressor compared to V2's diaphragm pump.
* `Ender-3-Full-Assembly.step`: Included as a reference model for Ender 3 3D printer, which we used to design around for aluminum extrusion and electrical hardware.

## Design Environment
* Autodesk Fusion 360, SolidWorks, OnShape and Autodesk Inventor were used for modeling and integration of our Pick and Place.
* Every printed part is exported to `.step` (some also `.stl` / `.3mf`) and opens in any CAD program.
* Editable source files: the whole machine as a Fusion 360 archive (on the [v3.0 release page](https://github.com/OSHE-Github/OSHE-PnP/releases/tag/v3.0)), the toolhead as `V3-Active/Toolhead/PNP Toolhead.f3d`, and the feeder's Inventor parts in `V3-Active/Feeder/Modified 0816 Feeder/Inventor/`.

## V3 Directory
Parts named **A** and **B** are mirror images: print one of each. Print settings, quantities and
the full parts list are in the docs: [Print the Parts](../Documentation/docs/build/printing.md);
step-by-step assembly is in the [Build guide](../Documentation/docs/build/index.md) (frame and motion,
toolhead, electronics, panels, feeders, reel holder).

* **/Framing**: legs (`Frame Leg Bottom A/B`, `Middle`, `Spacer`), 4040 spacers (an optional logo version), and the CoreXY corners
    * `TOP motor A` / `TOP motor B`: the two **back** corners with the motors (frame, upper and lower motor mounts)
    * `TOP idler A` / `TOP idler B`: the two **front** corners (upper and lower idlers, tensioner and its mount)
* **/CoreXY Gantry**: the two XY joints (`UpperA` + `LowerA` right, `UpperB` + `LowerB` left) and `RailSpacer` (optional rail alignment strips)
* **/Toolhead**: the LumenPnP-based toolhead as built (main body, block, motor block, belt clamps and tensioner, LED mounts, cable mounts, logo plate), plus `PNP Toolhead.f3d`, the editable Fusion 360 design of the whole toolhead
* **/Staging**: the plate and everything on it
    * `/Plate/Four Quarters` (tiles LL, LR, UL, UR) **or** `/Plate/Two Halves` (for a large printer; the "Camera" half has the up-camera opening), `/Plate/OPTIONAL Acrylic` (CNC-cut cover panel + DXF), `/Plate/Spacers` (needed when you skip the acrylic)
    * `/Brackets`: `PlateBracket` (adjustable height) and `Double M3 Bracket 20mm`
    * `/Mounts`: `PCB Mount Static` + `PCB Mount Dynamic`, the camera datum (`CameraDatum.3mf` multi-colour, or the `CameraDatum NO AMS` parts), the reject bin (`DiscardBinV3`), and `/Up Camera Mount` (camera mount, LED light plate, diffuser)
* **/Feeder**: `/Modified 0816 Feeder` (the servo feeder), `/Tape Alignment` (the [reel holder](../Documentation/docs/build/reel-holder.md): end pieces and ribs), `/Manual Feeder` (hand-loaded track)
* **/Electrical**: `/HMI` touchscreen frame, arm and end mount; `/Electronic Mounts` (24 V and 5 V supply, Arduino and control board mounts); `/Electronic Panels` (side and back panels, optional except `Back Inlet`); `/Misc` (`Frame PUG 1, 2` harness mounts and the optional TPU feet)
* **/Master Assembly**: the whole machine as `F2026 Assembly.zip` (the STEP file, zipped from ~96 MB to ~15 MB; unzip, then open in any CAD program). For editing in Fusion 360 there is also an optional archive, `F2026.Assembly.f3z` (~118 MB), too big for the repository: it is on the [v3.0 release page](https://github.com/OSHE-Github/OSHE-PnP/releases/tag/v3.0). You don't need it to build the machine.

> [!NOTE]
> File names ending in **xN** mean print N of that part.

### V2 Directory (outdated)
* **/AxisSupport**: Supporting pieces for rolling the Y-axis along the X-axis
    * `YAxisSupportA.step`: Mounts the Y-axis with rollers, featuring an end stop for alignment, for the side of the Y-motor (print one)
    * `YAxisSupportB.step`: Mounts the Y-axis with rollers openly (print one)
* **/Clamping**: PCB Clamping mechanism
    * `ClampingAssembly.step`: Reference assembly of the clamp
    * `clampMount.step`, `clamp.step`, and `clampMountMirror.step`: Extrusion attachments for mount and clamping piece (print one of each)
    * `THandle.step`, `TSlotShaftCollar.step`, and `TSlotSpacer.step`: Printable clamping components to tension PCB. Print two of each, acquiring two compression springs.
* **/ElectricalEnclosure**: Housing for control board, Raspberry Pi, etc
    * `EncAssembly.step`: Reference assembly of constructed enclosure
    * Print one of each component in this folder. We utilized an Ender 3 fan and installed it on the back piece
* **/Framing**: The PnP structure and axis mounts
    * `BOT_leg.step` and `BOT_leg_MIRROR.step`: Print two of each to build idler, motor, mirrored idler, and mirrored motor structures, standard length
    * `MID_leg.step`: Print four of these for each of the four structure assemblies
    * `TOP_idler.step` and `TOP_idler_MIRROR.step`: Print one of each for the regular idler mount and mirrored idler structure
    * `TOP_motor.step` and `TOP_motor_MIRROR.step`: Print one of each for the regular motor mount and mirrored motor structure
    * *OPTIONALLY* `BOT_leg_LP.step` and `BOT_leg_LP_MIRROR.step`:  Alternative leg models for a lower profile, shorter machine
* **/PneumaticEnclosure**: Housing for vacuum pump and solenoid
    * `BackFrontPanel.step`: Print two of these for the front and back sides
    * `Baseplate.step`: Print one to build the base of the enclosure
    * `Sidepanel.step`: Print two of these for the smallest sides of the enclosure
    * `Top.step`: Print one of these for the top of the enclosure
* **/PushPullFeeder**: The Mark Maker, fully 3D printed tape and reel feeder (PETG)
    * `PushPullFeeder1.stl` and `PushPullFeeder2.stl`: Phase 1 and phase 2 of printing the feeder
    * `PushPullFeeder.scad`: The base code for the OpenSCAD model, venture if you dare
* **/Toolhead**: Nearly fully 3D printable toolhead with Z rotation
    * Print one of everything here
    * Supports are absolutely necessary for many components
    * `Prongs.step`: Print four of each of these for the 3D printed nozzle support, recommended in PETG for flexure
    * `Tool_Head_Assembly.step`: Reference assembly of constructed toolhead
* `PnP_Full_Assembly_V2.step`: **Master File** 

## Hardware Attribution
We utilize and build upon the work of the open-source community:
* **PUG (Parametric Umbilical Gland):** the harness end mounts (`/V3-Active/Toolhead/PUG Mount 1, 2` and `/V3-Active/Electrical/Misc/Frame PUG 1, 2`) are remixed from [PUG: Parametric Umbilical Gland](https://www.printables.com/model/378567-pug-parametric-umbilical-gland) on Printables. A PUG grips each end of the toolhead wiring harness for strain relief and a little springiness.
    * **Licence: GPL-3.0** (the original's licence; full text in `LICENSE-SOFTWARE`). These four files are an exception to CERN-OHL-S.
* **Push-Pull Feeder:** Designed by **Mark Maker**.
    * [Push-Pull Feeder Repository](https://github.com/markmaker/PushPullFeeder)
    * Our implementation includes optimization for use with 4040 v-slotted aluminum extrusion (commonly found on Ender 3), found in `/V2-Legacy/PushPullFeeder`.
    * We found our modified feeder is pretty unreliable, and in our testing, we struggled to have it operate consistently with our current modifications to work with 40-wide extrusion.
* **0816 SMT Automatic Feeder:** the original design is by **mgrl** ([mgrl.de](https://docs.mgrl.de/maschine:pickandplace:feeder:0816feeder)).
    * **Licence: CC BY-NC 4.0 (non-commercial).** The feeder files in `/V3-Active/Feeder/Modified 0816 Feeder` keep this licence; they are the one exception to CERN-OHL-S in this repository. See that folder's `LICENSE.md`.
    * We started from the **low-profile worm-gear** remix of it by **Hermida** on MakerWorld ([@ihermida](https://makerworld.com/en/@ihermida), CC BY-NC 4.0; link below) and modified that further to fit the standard fasteners we had on hand (`/V3-Active/Feeder`).
    * [Original 0816 Website](https://docs.mgrl.de/maschine:pickandplace:feeder:0816feeder)
    * [0816 Low-Profile Worm Gear Feeder (pick and place)](https://makerworld.com/en/models/778189-0816-low-profile-worm-gear-feeder-pick-and-place#profileId-714997)
    * Our implementation references the original 0816 feeder with the low profile enhancements, modified to fit standard fastener hardware we had on hand `/V3-Active/Feeder`. Please follow their guides and documentation for additional information.
    * **What's in the folder:** one STEP file with the parts we modified (`bigSide`, `LittleSide`, `tape spring lever`, `swiper`), and an `Inventor/` folder with the editable Inventor part files (`assembly_feeder_8mm v1.ipt`, `swiper.ipt`; no full assembly). The other printed parts are unchanged: download them from the remix on MakerWorld (link above). Purchased parts (servo, motor, inserts, fasteners) aren't modelled.

## Fabrication Guide
* **Material (V3):** PLA unless stated otherwise; PETG for the upper and lower motor mounts. (V2: PETG for motor mounts, the Push Pull Feeder and structure.)
* **Minimal Settings:** 0.2mm layer height, 2+ perimeters, 12% Gyroid infill, tree supports recommended
*The Push Pull Feeder is recommended by Mark Maker to be printed with more specific settings. See the attributed repository for more information.*
* **Hardware:** Our components were printed and verified across the **Bambu Lab A1**, **Prusa Core 1**, and **Voron 2.4** platforms with their respective slicers.
    * Standard 0.4mm nozzle recommended