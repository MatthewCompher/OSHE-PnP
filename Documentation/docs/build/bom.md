# Bill of Materials

Everything you buy to build one V3 machine, plus filament and tools. Printed parts are in
[Print the Parts](printing.md).

- **Qty** is what one machine uses. **Pack** is what one listing gives; buy enough packs for the
  quantity, and expect leftovers.
- **Price** is what the team paid (before shipping), in US dollars, unless it says *est.*
  Prices change: treat them as a guide.
- Links are examples of where the team bought each part. Any part with the same specification works.

!!! warning "Ongoing"
    The toolhead and wiring guides are still being written, so a few of their parts (USB hub,
    wire and connectors) are not listed yet, and some prices are missing.

## Cost

| | |
|---|---|
| **Parts the team bought** (prices below, before shipping) | **$629.50** |
| **Parts the team salvaged, was given or took from the lab**: what a new builder would pay (est.) | about **$162**: Raspberry Pi 4 (1 GB) ~$45, 24 V supply ~$30, 3 NEMA 17 ~$26, WAGO connectors ~$19, heat-set inserts ~$25, limit switches ~$10, drive pulleys ~$7 |
| Aluminium extrusion | about $120 new ([buying options](#aluminium-extrusion)); mostly free with a donor Ender 3 |
| Filament | about $70 to $90: at least 3 rolls of PLA and 1 of PETG, plus 1 of TPU for the optional feet (see [Filament](#filament)) |
| Air compressor (not included; see [Pneumatics](#pneumatics)) | about $126 to $139 |
| Fasteners | T-nuts about $24 (100 M3 + 50 M5); screws, nuts and washers not priced yet |

!!! tip "Start from an Ender 3"
    A scrap Ender 3 gives about 75 % of the aluminium extrusion, the 24 V power supply and the
    three NEMA 17 motors. Without one, buy all of them.

## Motion

| Qty | Part | Pack | Price | Example source |
|---|---|---|---|---|
| 20 | Flanged ball bearing **F695-2RS**, 5 x 13 x 4 mm | 10 | $7 / pack (2 packs) | [Amazon](https://a.co/d/02z6Dnox) |
| 2 | **MGN9** linear rail **400 mm** + MGN9H carriage | 2 rails + 2 carriages | $35 | [Amazon](https://a.co/d/03srTmkb) |
| 1 | **MGN12** linear rail **300 mm** + MGN12H carriage | 1 | $17.49 | [Amazon](https://a.co/d/03euEKWs) |
| 1 | **MGN7H** linear rail **100 mm** + carriage (toolhead Z) | 1 | $15.49 | [Amazon](https://a.co/d/09Vjky0c) |
| 3 | GT2 20T **idler** pulley, 5 mm bore, 6 mm belt (XY joints 2, toolhead Z 1) | 5 | $8.99 | [Amazon](https://a.co/d/01uoUCxN) |
| 3 | GT2 20T **drive** pulley, 5 mm bore, 6 mm belt (XY motors 2, toolhead Z 1) | 5 | $6.99 (ours came from the lab) | [Amazon, WINSINN 5-pack](https://a.co/d/08JmLCp3) |
| 1 roll | GT2 timing belt, 6 mm wide: one 5 m roll covers both XY belts with a little to spare | 5 m | $10.90 | [Amazon](https://a.co/d/0iqYXP9n) |
| 4 | Copper belt crimps, GT2 6 mm | 12 | $10.99 | [Amazon](https://a.co/d/0eFaux05) |
| 3 | **Usongshine** NEMA 17 stepper motor (2 for XY, 1 for Z) | | salvaged; about $8.56 each | from an Ender 3, or [AliExpress](https://www.aliexpress.us/item/3256804400589021.html) |
| 93 | Brass heat-set insert, **M3** (frame 2, staging plate 11, feeders 18, toolhead 8, electronics mounts 16, side and back panels 38) | 300 | $12.99 | [Amazon, 300 M3](https://a.co/d/01mqKjOE), or McMaster **94180A331** |
| 9 | Brass heat-set insert, **M2** (toolhead) | | $11.99 (M2 to M6 assortment) | [Amazon assortment](https://a.co/d/05qansWp) (40 M2 x 4 x 3.2 in it) |

## Electronics and power

| Qty | Part | Price | Example source |
|---|---|---|---|
| 1 | **BigTreeTech Octopus Pro V1.1** (STM32H723), without drivers | $96.58 | [BIQU](https://biqu.equipment/collections/control-board/products/bigtreetech-octopus-pro-v1-0-chip-f446): choose **Octopus Pro V1.1 with Chip H723 / Without drivers**. Ours came with its blade fuses fitted; the listing says the H723 version may not, so check before powering up |
| 4 | **TMC5160T** stepper drivers (X, Y, Z, nozzle rotation) | $57.56 for 4 | [BIQU, 4-pack](https://biqu.equipment/products/bigtreetech-tmc5160-v1-0-driver-spi-mode-silent-high-precision-stepstick-stepper-motor-driver-with-heatsink-for-skr-v1-3-gen-v1-4-reprap?variant=40301979500642) |
| 1 | **Raspberry Pi 4**: ours is the **1 GB** model and runs the machine; 2 GB or more makes installs easier ([Known Limitations](../overview/limitations.md#machine)) | est. $45 (ours was salvaged) | [SparkFun, 1 GB](https://www.sparkfun.com/raspberry-pi-4-model-b-1gb.html) |
| 1 | 5" touchscreen, EastRising **ER-TFTV050A3** (capacitive, 800 x 480, MIPI DSI) | $38 | [BuyDisplay](https://www.buydisplay.com/5-inch-capacitive-touch-ips-display-800x480-mipi-dsi-interface-for-raspberry-pi) |
| 1 | 24 V power supply | salvaged (est. $30) | from an Ender 3 |
| 1 | AC power inlet (fits the back panel cutout) | salvaged | from the Ender 3 power supply |
| 3 + 2 | **WAGO 221** lever connectors: 3 x 3-way (mains), 2 x 5-way (5 V) | about $9 and $10.50 per 10-pack | any hardware store, e.g. [3-way](https://www.homedepot.com/p/WAGO-221-Series-Lever-Nuts-3-Conductor-Wire-Splicing-Connector-24-12-AWG-10-Piece-221-413K006-000/334555570), [5-way](https://www.homedepot.com/p/WAGO-221-Series-Lever-Nuts-5-Conductor-Wire-Splicing-Connector-24-12-AWG-10-Piece-221-415K006-000/334555610) (ours were donated) |
| 1 | **Mean Well LRS-50-5** (5 V, 10 A): Raspberry Pi, feeder servos and peel motors, frame LEDs | $18.50 | |
| 1 | **Arduino Uno R3**: second Klipper MCU (feeder servos, lights); powered over USB from the Pi | | |
| 1 | Down camera: **Arducam 12MP USB**, M12 manual-focus lens | $59.99 | [Amazon](https://a.co/d/09Hs0OEY) |
| 1 | Up camera: **InnoMaker U20CAM-720P**, USB 2.0 UVC, 120° | $15.99 | [Amazon](https://a.co/d/0aNI2xKb) |

## Lights

| Qty | Part | Pack | Price | Example source |
|---|---|---|---|---|
| 9 | **WS2812B** single-LED boards (5 V, black PCB): 6 form the up-camera ring, 3 on the toolhead (2 down-camera lights, 1 logo) | 100 | $22.65 (BTF-Lighting) | [BTF-Lighting](https://www.btf-lighting.com/products/ws2812b-led-board-heatsink-led-chips-5-1000pcs-with-black-white-pcb-10mm-3mm-ws2811-ic-built-in-5050-smd-rgb-sk6812rgbw-dc5v?variant=45934440677602) or [Amazon](https://a.co/d/0fQzYmex) (about $16) |
| 1 roll | **BTF-Lighting WS2812B** LED strip, 5 V, 60 LEDs/m (300 LEDs, 16.4 ft), IP30: the frame lights (2 strips, 44 LEDs in all) | 16.4 ft | $30 | [Amazon](https://a.co/d/0bn5wvv9) |

The toolhead LEDs and the up-camera ring run from the Octopus and the Uno ([Lighting](../guides/lighting.md));
the frame strips are optional and sit under the side panel caps.

## Feeders

Three feeders ([Feeder Hardware](feeders.md)). The feeder design is licensed **CC BY-NC 4.0**
(non-commercial), unlike the rest of the machine: see
[Contributing and License](../project/contributing.md#license).

| Qty | Part | Notes |
|---|---|---|
| 3 | **MG90S** metal-gear micro servo, **180°** | not a "360°" continuous-rotation servo; plastic-gear servos strip. $14.88 for a 4-pack ([Amazon](https://a.co/d/0iT9cjeB)): one spare |
| 3 | N20 6 V gear motor, 150 RPM, metal gearbox, 3 mm shaft | cover-tape peel motor; $10 for a 3-pack ([Amazon](https://a.co/d/0hOSZiH4)) |
| 3 | micro limit switch with roller lever (e.g. XSS-5GL13, 1NO/1NC, 20 x 10 x 6 mm) | starts and stops the peel motor. Ours were salvaged; about $9.99 for a 10-pack ([Amazon](https://a.co/d/0cvySQSu)) |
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
tested). The Micro-Latch terminals are crimped with an ordinary ratcheting crimper (see [Tools](#tools)).

## Pneumatics

| Qty | Part | Pack | Price | Example source |
|---|---|---|---|---|
| 1 | Venturi vacuum generator **CV-10HS**, the version with **6 mm push-in connectors** and a silencer | 1 | $9 | [Amazon](https://a.co/d/085N9sIh) |
| 1 | Solenoid valve **3V210-08** (Tailonz), 3/2 normally closed, **12 V DC** 4 W, 1/4 in NPT | 1 | $15.99 | [Amazon](https://a.co/d/0agdVysP) |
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
| 1 | 2020 | ~254 mm | between the two motor mounts (it only has to fit between them; ours was salvaged and sized for 10 in) |
| 2 | 2040 | 400 mm | Y axis (MGN9 rails) |
| 1 | 2020 | 345 mm | X axis (MGN12 rail) |
| 2 | 2040 | 392 mm | staging plate |

**Totals:** 4040 580 mm, 2020 about 600 mm, 2040 1,584 mm (about 2.8 m in all).

**Buying it:** a donor Ender 3 gives most of it. Bought new, extrusion usually comes in fixed lengths
or packs, so you cut it yourself with a saw (or find a seller that cuts to length, which is often
cheaper overall). Examples from Amazon:

| Need | Buy | Price | Notes |
|---|---|---|---|
| 2 x 4040, 290 mm | [4040 V-slot, 2 x 300 mm](https://a.co/d/0idVrjsz) | $31.57 | trim 10 mm off each |
| 2 x 2040, 400 mm + 2 x 2040, 392 mm | [2040 V-slot, 2 x 600 mm](https://a.co/d/0jjAfXOe), **2 packs** | $61.98 | 400 + 392 mm won't fit in one 600 mm piece, so you need 4 pieces |
| 2020, 345 mm + ~254 mm | [2020 V-slot, 4 x 600 mm](https://a.co/d/0dRjZfTN) | $25.99 | 345 + 254 mm plus two saw cuts is just over 600 mm, so use two of the four pieces |

That's about **$120** for all of it new, with plenty left over: a cut-to-length seller is likely
cheaper.

## Fasteners

All metric. SHCS = socket head cap screw, BHCS = button head. Counts are for a machine **without**
the acrylic panel; the differences with it are noted. The [build pages](index.md#order) say where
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
| 1 | M5x25 screw | toolhead Z idler |
| 8 | M5x10 BHCS | motor mounts to the 2020 |
| 4 | M5x10 SHCS | touchscreen arm to the gantry |
| 2 | M4x16 SHCS | touchscreen arm |
| 4 | M4x10 screw | 24 V supply to its mount |
| 2 | M3x40 SHCS | belt tension screws |
| 9 | M3x30 SHCS | XY motors (8), toolhead belt tensioner (1) |
| 4 | M3x25 SHCS | up camera mount |
| 8 (16 with acrylic) | M3x16 SHCS | adjustable plate brackets (and plate corners with acrylic) |
| 19 | M3x12 SHCS | XY joints to carriages (8), plate brackets (8), camera datum (3) |
| 28 (20 with acrylic) | M3x10 SHCS | plate corners (8), PCB mounts (6), toolhead to its block (2), back panels (4), PSU mounts (8) |
| ~109 | M3x8 SHCS | linear rails (~26), toolhead (9), block to the MGN12 carriage (4), panels (44), electronics mounts (26) |
| 27 | M3 screw, short (length not critical) | feeders, 9 each |
| 12 (10 with acrylic) | M3x6 SHCS | double brackets (8), plate spacers (2), toolhead LED mounts (2) |
| 4 | M2.5x16 SHCS | up camera module |
| 8 | M2.5x8 SHCS | touchscreen and Pi |
| 4 | M2.5x4 screw | toolhead rotation motor |
| 5 | M2x8 screw | toolhead Z rail |
| 4 | M2x6 screw | down camera |
| 4 | M2x4 screw | toolhead rotation motor block |
| 10 | M5 hex nut | |
| 2 | M4 hex nut | |
| 21 | M3 hex nut | staging plate 8, up camera 4, feeders 9 |
| 4 | M2.5 hex nut | |
| 29 | M5 washer | (+ a few spare to shim the toolhead Z idler) |
| 2 | M3 washer | |

The two `Belt Retainer`s that clamp the CoreXY belts to the toolhead block need a few small M3
screws of their own; take the length from the part.

| 20 | M5 T-nut, 20-series, spring-loaded (self-aligning) | motor mounts 8, XY joints 8, touchscreen arm 4. About $6.99 for 50 ([Amazon](https://a.co/d/0hFR1k8B)) |
| ~84 | M3 T-nut, 20-series, spring-loaded (self-aligning) | rails ~26, staging plate 26, side and back panels 16, electronics mounts 16. About $16.99 for 100 ([Amazon](https://a.co/d/04vKQjJW)) |
| 3 | T-nut and screw | one per feeder, on the front rail |

Spring-loaded (self-aligning) T-nuts are easier everywhere: they stay put in the slot while you line up the part. The team used them throughout. A metric socket head and button head assortment covers most of the screws; buy the long M5 screws
(M5x60, M5x50, M5x40) separately.

## Filament

Any PLA and PETG work. The team used **matte black PLA** for the look.

| Material | Used for | Price | Example |
|---|---|---|---|
| PLA (matte preferred) | almost every printed part | about $15 to $20 per 1 kg roll with spool, about $14 for a refill | [Polymaker PLA Matte, black](https://a.co/d/07D927Om), $18 |
| PETG (recommended) | the parts that hold motors: XY motor mounts (upper and lower, A and B), toolhead Main Body and Motor Block | about $16 per roll | [Elegoo PETG HF, black](https://a.co/d/03k5rzu0), $16 |
| TPU (optional) | the four feet | | |

How much a full machine uses hasn't been measured. To be safe, buy **at least 3 rolls of PLA**,
**1 roll of PETG** and, if you want the feet, **1 roll of TPU**.

## Tools

Tools you may not already have. Any equivalent tool works; these are the ones the team used.

| Tool | Used for | Price | Example source |
|---|---|---|---|
| Ratcheting crimper for small terminals (generic) | Molex Micro-Latch, JST and Dupont crimps | $17.89 | [Amazon](https://a.co/d/01e0rN5q) |
| Ferrule crimper (any) | wire ferrules for the power supplies and screw terminals | $9.99 | [Amazon](https://a.co/d/0g8e9Vaz) |
| Soldering iron | heat-set inserts | | |
| Rubber mallet | the dovetailed leg parts | | |
| Metric hex keys | all socket and button head screws | | |
