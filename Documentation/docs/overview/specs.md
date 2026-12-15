# Specifications

## Machine

| | V3 |
|---|---|
| Motion | CoreXY (Voron-inspired), sensorless homing, refined by visual homing on a datum dot |
| Travel | X 0 - 235 mm, Y 0 - 343 mm, Z 0 - 51 mm |
| Staging area | about 210 x 210 mm |
| Largest PCB | about 210 x 90 mm (the up camera, datum, reject bin and mounts take the rest of the plate) |
| Limits | Klipper max 600 mm/s and 7500 mm/s²; jobs run at 400 mm/s and 5000 mm/s²; Z capped at 50 mm/s |
| Repeatability | about 0.01 mm measured with the down camera |
| Nozzle | one nozzle, Samsung CP40 tips (N08 for 0603/0805) |
| Rotation | NEMA 11, 360 °/s, 3000 °/s² |
| Parts tested | 0603 resistors (acceptance), 0805 ferrite beads (place tests), 0402 placed with the N045 tip (feeding not reliable yet) |
| Feeders | 8 mm paper tape, servo-driven; 3 slots (on our machine F2 and F3 in use, F1 out of service: see [Start Here](../start-here.md#machine-state-2026-12-14)) |
| Host | Raspberry Pi 4, 1 GB, MainsailOS |
| Controller | BTT Octopus Pro V1.1 (STM32H723), 4 x TMC5160T drivers; Arduino Uno as second Klipper MCU |
| Interface | 5" touchscreen (KlipperScreen), Mainsail in a browser |
| Identification | OSHE logo and open-source hardware logo on the machine; project and files at [oshe.io](https://oshe.io) and [GitHub](https://github.com/OSHE-Github/OSHE-PnP) |
| Job input | KiCad `.kicad_pcb` -> pnpslice -> `.job.json`, loaded over the network or from SD card / USB stick |

| Power | 24 V supply (from the Ender 3) for the Octopus; Mean Well LRS-50-5 (5 V, 10 A) for the Pi, servos and frame LEDs; mains in through a fused AC inlet |

!!! warning "Ongoing"
    The machine's footprint (width x depth x height) is still to be measured and added.

## Performance (acceptance runs, 2026-11-18)

| Requirement | Target | Result |
|---|---|---|
| Throughput | 500 parts/hour | 491 / 519 / 499 / 527 CPH (average ~511) |
| Picks from tape | 95 % | 97.9 % (92/94) |
| Vision pass/fail correct | 95 % | 100 % of 193 up-camera and 138 board-check decisions |
| Placement error | - | mean 0.075 - 0.094 mm, worst 0.229 mm |
| Operation without a laptop | yes | job loaded from SD/USB and run from the touchscreen |

Details: [Results](../testing/results.md).
