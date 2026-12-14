# Bill of Materials

Everything you buy to build one V3 machine. Printed parts are in
[Print the Parts](printing.md).

- **Qty** is what one machine uses. **Pack** is what one listing gives; buy enough packs for the
  quantity, and expect leftovers.
- **Price** is what the team paid (before shipping), in US dollars, unless it says *est.*
  Prices change: treat them as a guide.
- Links are examples of where the team bought each part. Any part with the same specification works.

!!! warning "Ongoing"
    The toolhead and wiring guides are still being written, so a few of their parts (LEDs, USB
    hub, wire and connectors) are not listed yet, and some prices are missing.

## Cost

| | |
|---|---|
| **Known spend** (parts below with a price) | **$433.54** |
| Air compressor (not included; see [Pneumatics](#pneumatics)) | about $126 to $139 |
| Salvaged from an Ender 3 (est.) | 24 V supply ~$30, 3 NEMA 17 ~$27, most of the extrusion |
| Not priced yet | Raspberry Pi 4, touchscreen (est. $25 to $50), MGN12 rail, idler pulleys, belt, crimps, solenoid valve, fasteners, heat-set inserts |

!!! tip "Start from an Ender 3"
    A scrap Ender 3 gives about 75 % of the aluminium extrusion, the 24 V power supply and the
    three NEMA 17 motors. Without one, buy all of them.

## Motion

| Qty | Part | Pack | Price | Example source |
|---|---|---|---|---|
| 20 | Flanged ball bearing **F695-2RS**, 5 x 13 x 4 mm | 10 | $7 / pack (2 packs) | [Amazon](https://a.co/d/02z6Dnox) |
| 2 | **MGN9** linear rail **400 mm** + MGN9H carriage | 2 rails + 2 carriages | $35 | [Amazon](https://a.co/d/03srTmkb) |
| 1 | **MGN12** linear rail **300 mm** + MGN12H carriage | 1 | | [Amazon](https://a.co/d/03euEKWs) |
| 2 | GT2 20T **idler** pulley, 5 mm bore, 6 mm belt | 5 | | [Amazon](https://a.co/d/01uoUCxN) |
| 2 | GT2 20T **drive** pulley, 5 mm bore, 6 mm belt | | | any (ours came from the lab) |
| 1 roll | GT2 timing belt, 6 mm wide | 5 m | | [Amazon](https://a.co/d/0fU0YKmf) |
| 4 | Copper belt crimps, GT2 6 mm | 12 | | [Amazon](https://a.co/d/0eFaux05) |
| 3 | NEMA 17 stepper motor (2 for XY, 1 for Z) | | salvaged (est. $27 for 3) | from an Ender 3 |
| 31 | Brass tapered heat-set insert, M3 x 0.5 mm, McMaster **94180A331** (frame 2, staging plate 11, feeders 18) | | | McMaster-Carr |

## Electronics and power

| Qty | Part | Price | Example source |
|---|---|---|---|
| 1 | **BigTreeTech Octopus Pro V1.1** (STM32H723) | $96 | BIQU (make sure it is the **Pro**, not the plain Octopus V1.1) |
| 4 | **TMC5160T** stepper drivers (X, Y, Z, nozzle rotation) | $57.56 for 4 | [BIQU, 4-pack](https://biqu.equipment/products/bigtreetech-tmc5160-v1-0-driver-spi-mode-silent-high-precision-stepstick-stepper-motor-driver-with-heatsink-for-skr-v1-3-gen-v1-4-reprap?variant=40301979500642) |
| 1 | **Raspberry Pi 4** | | |
| 1 | 5" touchscreen, EastRising **ER-TFTV050A3** | est. $25 to $50 | |
| 1 | 24 V power supply | salvaged (est. $30) | from an Ender 3 |
| 1 | **Mean Well LRS-50-5** (5 V, 10 A): feeder servos and peel motors, Arduino and lights | $18.50 | |
| 1 | **Arduino Uno R3**: second Klipper MCU (feeder servos, lights) | | |
| 1 | Down camera: **Arducam 12MP USB**, M12 manual-focus lens | $59.99 | [Amazon](https://a.co/d/09Hs0OEY) |
| 1 | Up camera: **720P USB 2.0 UVC**, 120° (InnoMaker U20CAM-720P) | $15.99 | [Amazon](https://a.co/d/0aNI2xKb) |

## Feeders

Three feeders ([Feeder Hardware](feeders.md)). The feeder design is licensed **CC BY-NC 4.0**
(non-commercial), unlike the rest of the machine: see
[Contributing and License](../project/contributing.md#license).

| Qty | Part | Notes |
|---|---|---|
| 3 | **MG90S**-type metal-gear micro servo, **180°** | not a "360°" continuous-rotation servo; plastic-gear servos strip |
| 3 | N20 6 V gear motor | cover-tape peel motor |
| 3 | limit switch | starts and stops the peel motor |
| | hook-up wire | servo signal to the Uno; power to the 5 V rail |

Heat-set inserts and fasteners for the feeders are included in the totals above and below.

## Reel holder

| Qty | Part | Notes |
|---|---|---|
| 1 | Stainless steel rod, **5 mm x 300 mm** | any rod of that size |
| 650 mm | PVC pipe, **1-1/4 in** (about 42 mm / 1.66 in outside diameter) | cut into two 300 mm rollers |

## Toolhead

| Qty | Part | Pack | Price | Example source |
|---|---|---|---|---|
| 1 | **LumenPnP v4 toolhead kit**: nozzle holder, nozzle camera mask, NEMA 11 hollow-shaft stepper, rotary pneumatic fitting, grease, 2 spare O-rings | 1 | $60 | [Opulo](https://www.opulo.io/products/lumenpnp-toolhead-kit) |
| 1 | Molex **51065-0600** Micro-Latch housing, 6-pos, 2.0 mm (NEMA 11 plug) | 10 (minimum order) | $12.50 for both lines | [Newark 74AC2990](https://www.newark.com/molex/51065-0600/connector-rcpt-6pos-1row-2mm/dp/74AC2990) |
| 6 | Molex **50212-8100** Micro-Latch crimp socket, 24 AWG | 30 (minimum order) | (above) | [Newark 95C1851](https://www.newark.com/molex/50212-8100/contact-24awg-socket-crimp/dp/95C1851) |
| 1 or more | Samsung **CP40** nozzle tips | 6 (N045 and up) | $35 (eBay) | eBay or AliExpress |

**Nozzle tips:** one tip runs the machine, like one nozzle size on a 3D printer. **N08** (the
default) handles 0603 and 0805. Add **N045** for 0402 and smaller (0402 is not yet thoroughly
tested). The Micro-Latch terminals are small: use a crimper made for them.

## Pneumatics

| Qty | Part | Pack | Price | Example source |
|---|---|---|---|---|
| 1 | Venturi vacuum generator **CV-10HS**, the version with **6 mm push-in connectors** and a silencer | 1 | $9 | [Amazon](https://a.co/d/085N9sIh) |
| 1 | Solenoid valve **3V210-08** (Tailonz), 3/2 normally closed, **12 V DC** 4 W, 1/4 in NPT | 1 | | [Amazon](https://a.co/d/0agdVysP) |
| 1 | Flow control valve **SCF-6**, push-to-connect, 6 mm | 6 | $10 / 6-pack | [Amazon](https://a.co/d/04JkQgdU) |
| 1 roll | PU air tubing, 6 mm OD x 4 mm ID (with fittings) | 9 m | $10 | [Amazon](https://a.co/d/03n3w6PQ) |
| 3 | Push-to-connect fittings, 6 mm x **1/4 in NPT** male (valve P and A, compressor outlet) | | | came with the tubing; extras: [Amazon kit](https://a.co/d/02curJLS) |
| 1 | Muffler for the valve's R (exhaust) port (usually 1/8 in NPT; check your valve) | | | |
| 1 | Flyback diode, 1N4007 or 1N5819, across the valve coil | | | |
| | PTFE thread tape, for every NPT thread | | | |
| 1 | Adapter from your compressor's quick coupler to 6 mm tube | | | depends on the compressor |

The valve coil is **12 V**: set the Octopus FAN2 header's voltage jumper to 12 V. Plumbing and
wiring are on the [Pneumatics](pneumatics.md) page.

**Air compressor:** any compressor with a **tank** that delivers at least **about 70 psi** and
**about 0.9 SCFM** (25 L/min). Compressors are rated in SCFM at 90 psi: check the label. Examples:

| Example | Price | Notes |
|---|---|---|
| [RIDGID 6 gal, 150 psi pancake](https://www.homedepot.com/p/RIDGID-6-Gal-150-PSI-Portable-Electric-Oil-Free-Jobsite-Pancake-Air-Compressor-with-Dual-Pressure-Gauges-and-2-Quick-Couplers-02106416/330282430) | $139 | plenty of flow; bigger and louder |
| [Senco PC1010, 1 gal, 1/2 HP](https://www.homedepot.com/p/Senco-1-Gal-1-2-HP-Portable-Electric-Air-Compressor-PC1010/100615090) | $126 | small and quieter; check its rated flow meets 0.9 SCFM |

## Aluminium extrusion

20-series V-slot, cut to length.

| Qty | Profile | Length | Use |
|---|---|---|---|
| 2 | 4040 | 290 mm | bottom cross-members, idler and motor sides |
| 1 | 2020 | ~254 mm | between the two motor mounts |
| 2 | 2040 | 400 mm | Y axis (MGN9 rails) |
| 1 | 2020 | 345 mm | X axis (MGN12 rail) |
| 2 | 2040 | 392 mm | staging plate |

## Fasteners

All metric. SHCS = socket head cap screw, BHCS = button head. Counts are for a machine **without**
the acrylic panel; the differences with it are noted. The [build pages](frame/index.md) say where
each one goes.

| Qty | Fastener | Where |
|---|---|---|
| 16 | M5x60 SHCS | legs to the 4040 extrusions |
| 8 | M5x50 SHCS | gantry onto the frame |
| 8 | M5x40 SHCS | idler axles (2), XY joint axles (6) |
| 2 | M5x35 SHCS | idler holders |
| 4 | M5x30 BHCS | motor mount bearing stacks |
| 4 | M5x25 BHCS | XY joints, top |
| 4 | M5x16 BHCS | XY joints, bottom |
| 8 | M5x10 BHCS | motor mounts to the 2020 |
| 4 | M5x10 SHCS | touchscreen arm to the gantry |
| 2 | M4x16 SHCS | touchscreen arm |
| 2 | M3x40 SHCS | belt tension screws |
| 8 | M3x30 SHCS | motors |
| 4 | M3x25 SHCS | up camera mount |
| 8 (16 with acrylic) | M3x16 SHCS | adjustable plate brackets (and plate corners with acrylic) |
| 19 | M3x12 SHCS | XY joints to carriages (8), plate brackets (8), camera datum (3) |
| 14 (6 with acrylic) | M3x10 SHCS | plate corners (8), PCB mounts (6) |
| ~26 | M3x8 SHCS | linear rails (every other hole) |
| 27 | M3 screw, short (length not critical) | feeders, 9 each |
| 10 (8 with acrylic) | M3x6 SHCS | double brackets (8), plate spacers (2) |
| 4 | M2.5x16 SHCS | up camera module |
| 8 | M2.5x8 SHCS | touchscreen and Pi |
| 10 | M5 hex nut | |
| 2 | M4 hex nut | |
| 21 | M3 hex nut | staging plate 8, up camera 4, feeders 9 |
| 4 | M2.5 hex nut | |
| 28 | M5 washer | |
| 2 | M3 washer | |
| 20 | M5 T-nut, 20-series (self-aligning preferred) | |
| ~52 | M3 T-nut, 20-series, self-aligning | rails ~26, staging plate 26 |
| 3 | T-nut and screw | one per feeder, on the front rail |

A metric socket head and button head assortment covers most of these; buy the long M5 screws
(M5x60, M5x50, M5x40) separately.
