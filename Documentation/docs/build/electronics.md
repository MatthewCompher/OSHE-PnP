# 5. Electronics and Wiring

The power supplies and both control boards hang under the staging plate, on its two 2040
extrusions. Mains comes in through the AC inlet on the back panel.

!!! danger "Mains wiring"
    The AC inlet and the power supplies carry mains voltage. Wire them only if you are competent
    with mains (or have someone check your work): live, neutral and earth on the right terminals,
    earth connected to both supplies, no bare copper. **Unplug the machine before touching any of
    it.** See [Safety](../overview/safety.md).

## Parts

**Printed** (`CAD/V3-Active/Electrical/Electronic Mounts/`)

| Qty | Part |
|---|---|
| 1 + 2 | `24V PSU Mount 1`, `24V PSU Mount 2 x2` |
| 1 each | `5V PSU Mount 1`, `5V PSU Mount 2` |
| 1 | `Arduino Mount` |
| 1 | `Control Board Mount` (Octopus Pro) |

**Purchased** (links in the [Bill of Materials](bom.md)): the boards and supplies below,
WAGO 221 lever connectors (**3 x 3-way** for mains, **2 x 5-way** for 5 V), **18 AWG** wire for
mains and 24 V, thinner wire for signals, ferrules.

**Inserts and fasteners**

| Qty | Part | Where |
|---|---|---|
| 16 | M3x8 screw + M3 spring T-nut | 4 per mount into the staging plate 2040s |
| 8 | M3x10 screw + 8 M3 heat-set inserts | join the two pieces of each PSU mount (4 each) |
| 2 | M3x8 screw | 5 V supply to its mount |
| 4 | M4x10 screw | 24 V supply to its mount |
| 8 | M3x8 screw + 8 M3 heat-set inserts | Arduino and Octopus to their mounts (4 each) |

## Mount the electronics

1. Press the heat-set inserts into the PSU mounts and the two board mounts.
2. Join each PSU mount's pieces with **4 M3x10** screws.
3. Fix each mount to the **staging plate's 2040 extrusions** with **4 M3x8** screws into M3 spring
   T-nuts.
4. Fix the 5 V supply to its mount with **2 M3x8**, and the 24 V supply with **4 M4x10**.
5. Fix the Arduino and the Octopus Pro to their mounts, **4 M3x8** each.

## Wiring

![The wired electronics under the staging plate](../assets/wiring/wiring-02.jpg){ width="560" }

**1. Mains to the supplies.** Connect live, neutral and earth from the AC inlet to a distribution
block (three 3-way WAGOs, one each for live, neutral and earth), then from there to the 24 V
supply and the 5 V supply. Use **18 AWG** wire, and double-check every terminal.

![Mains from the inlet to the WAGOs and on to both supplies](../assets/wiring/wiring-03.jpg){ width="560" }

**2. 24 V to the Octopus.** Connect the 24 V supply to the Octopus Pro's power input, in **18 AWG**.

![24 V from the supply to the Octopus](../assets/wiring/wiring-04.jpg){ width="560" }

**3. 5 V distribution.** Connect the 5 V supply to two 5-way WAGOs, and from there to the
Raspberry Pi, the feeder servos (and peel motors) and the frame LEDs. Join this 5 V ground to an
Uno GND pin (see the rules below).

![5 V from the supply to the WAGOs and on to the Pi, servos and frame LEDs](../assets/wiring/wiring-05.jpg){ width="560" }

**4. Main control board (Octopus Pro).** Connect the X, Y, Z and rotation motors, the solenoid
valve, the toolhead LEDs and the USB cable to the Pi, as shown and as listed in the
[pin map](#pin-map). The valve needs the FAN2 jumper on 12 V first ([Pneumatics](pneumatics.md#wiring-the-valve)).

![Octopus Pro connections](../assets/wiring/wiring-06.jpg){ width="520" }

**5. Secondary control board (Arduino Uno).** Connect the feeder servo signals and the frame LED
data to the Uno's pins (all PWM pins: see the [pin map](#pin-map)), and its USB cable to the Pi.
The Uno is powered over that USB cable.

![Arduino Uno connections](../assets/wiring/wiring-07.jpg){ width="400" }

**6. Cameras.** Plug both camera USB cables into the Pi.

## Components

| Part | Role | Connects to |
|---|---|---|
| BTT Octopus Pro V1.1 (STM32H723) | Klipper main MCU: steppers, valve, toolhead LEDs, fan | Pi (USB) |
| 4 x TMC5160 drivers | Stepper drivers (SPI), sensorless homing, current limits | Octopus driver slots |
| Arduino Uno R3 | Second Klipper MCU: **feeder servos**, up-camera ring, frame lights | Pi (USB) |
| Raspberry Pi 4 (1 GB) | Host: MainsailOS, Klipper, Moonraker, cameras, pnpvision, touchscreen | USB to Octopus, Uno and both cameras (all four ports) |
| 5" touchscreen (EastRising ER-TFTV050A3) | KlipperScreen | Pi (display + touch) |
| Steppers | 2 x NEMA 17 (CoreXY), 1 x NEMA 17 (Z), 1 x NEMA 11 (rotation) | Octopus |
| Down / up camera | Arducam 12MP USB / InnoMaker 720P USB | Pi |
| Feeder servos and peel motors | one MG90S-type servo and one N20 peel motor per feeder ([Feeder Hardware](feeders.md)) | servo signal to the Uno; power from the **separate 5 V supply** |
| Solenoid valve (TAILONZ 3V210-08, **12 V**) | vacuum on/off | Octopus **FAN2**, header jumper set to **12 V** |
| 24 V supply | power for the Octopus | Octopus power input |
| Fuses | mains: the fuse in the AC inlet; 24 V: the **15 A** blade fuses on the Octopus Pro's power inputs | AC inlet; Octopus |
| 5 V supply (Mean Well LRS-50-5) | Raspberry Pi, feeder servos and peel motors, frame LEDs | Pi 5 V input, servo 5 V rail, LED strips (the Uno is powered over USB from the Pi) |

## Pin map

From `Software/Klipper/printer.cfg`, `pnp_feeders.cfg` and `LEDS.cfg`.

| Klipper name | Device | Pin | Notes |
|---|---|---|---|
| `stepper_x` | CoreXY motor, **rear left** (seen from the front) | step PF13, dir PF12, en PF14, CS PC4 (MOTOR0) | 1.0 A, diag PG6 |
| `stepper_y` | CoreXY motor, **rear right** | step PG0, dir PG1, en PF15, CS PD11 (MOTOR1) | 1.0 A, diag PG9 |
| `stepper_z` | Z | step PF11, dir PG3, en PG5, CS PC6 | 0.5 A (homes at 0.8), diag PG10 |
| `manual_stepper stepper_r` | nozzle rotation | step PG4, dir PC1, en PA2, CS PC7 | 0.5 A |
| `output_pin valve` | solenoid valve | PD12 (FAN2) | off at power loss; FAN2 jumper on 12 V |
| `fan` | electronics fan | PA8 (FAN0) | |
| `neopixel leds` | toolhead: LED 1 status, LEDs 2-3 down light | PB10 | |
| `neopixel up_light` | up-camera ring (6 LEDs) | `uno:PB3` (Uno D11) | |
| `neopixel frame` | frame strip (44 LEDs) | `uno:PB2` (Uno D10) | |
| `servo feeder_1` | feeder slot 1 (F1) | `uno:PD3` (Uno D3) | |
| `servo feeder_2` | feeder slot 2 (F2) | `uno:PD6` (Uno D6) | |
| `servo feeder_3` | feeder slot 3 (F3) | `uno:PD5` (Uno D5) | |

All TMC5160s share software SPI: SCLK PA5, MOSI PA7, MISO PA6.

!!! tip "Which CoreXY motor is which"
    In Klipper's CoreXY, `stepper_x` drives the X+Y belt and `stepper_y` the X-Y belt. With the
    Voron-style belt path and both motors at the back, that puts `stepper_x` (Octopus **MOTOR0**) on
    the **rear left** and `stepper_y` (**MOTOR1**) on the **rear right**, which matches this machine
    homing to the front left with neither direction inverted. If the two plugs are swapped, X still
    moves correctly but Y runs backwards and homing ends at the back left: swap MOTOR0 and MOTOR1
    back. To check a motor directly (machine homed, nozzle up): `FORCE_MOVE STEPPER=stepper_x
    DISTANCE=5 VELOCITY=10` turns only that motor (the head moves diagonally).

## Wiring rules we learned

!!! danger "Servos need their own 5 V supply"
    Power the servos from a separate 5 V supply and join its ground to an Uno GND pin. Never power
    servos from the Uno's 5 V pin. Never use Uno D0/D1 (the USB link to the Pi).

!!! warning "No LED data on the Octopus endstop (STOP) ports"
    They are filtered inputs and did not pass the LED signal. That is why the lights run from the
    Uno.

- **Stepper cables:** many NEMA 17s have a 6-pin connector (2.00 mm) while the board is 4-pin
  (2.54 mm). Wire board -> motor as 1->1, 2->4, 3->3, 4->6. If a motor buzzes and doesn't turn,
  check this first. Label each cable with its axis: they are identical and easy to swap.
- **LED noise:** an LED data line next to stepper wires picked up noise and made the down light
  flicker purple, which darkens white features for the camera. Twist a ground wire with the data
  wire, add a 220 - 470 Ω series resistor and a 100 - 1000 µF capacitor across the LED supply.
- **USB:** the Pi's four ports are all in use: both cameras, the Uno and the Octopus. To
  [load a job from an SD card](../operate/load-jobs.md) you need a USB card reader, and so a USB hub:
  temporarily move one **camera** onto the hub with the reader, never the Octopus or the Uno, so a
  hub problem can't drop the Klipper link. Loading jobs is safe even if a camera drops out, but no
  job can run without both cameras: if one drops, do a
  [full restart](../help/troubleshooting.md#a-camera-shows-no-signal) before starting a job.
  Cameras are found by ID, so they can move ports.
- **Power:** mains is fused at the AC inlet, and the 24 V inputs by the Octopus Pro's plug-in blade fuses (our board came with them fitted; the BIQU listing says the H723 version may ship without, so check yours). Don't split leads with tape: use a lever connector, ferrules or
  a proper splice.

Next: [Pneumatics](pneumatics.md).
