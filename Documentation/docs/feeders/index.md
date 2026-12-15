# Feeders

Each feeder holds one reel of 8 mm component tape. A servo pushes a lever that pulls the tape
forward by one pocket, so the next part sits under the pick spot.

![The tape feeders](../assets/media/feeders.jpg)

## Hardware at a glance

- **Mechanism:** the 0816 tape feeder by mgrl, via a low-profile worm-gear remix, modified by us.
  Licensed CC BY-NC 4.0, see [Contributing and License](../project/contributing.md#third-party-work).
- **Servo:** one MG90S-type metal-gear micro servo (180°) per feeder, pulse range 650–2350 µs.
- **Peel motor:** one N20 6 V gear motor per feeder winds up the cover tape. Its limit switch
  starts and stops it by itself, so Klipper doesn't control it.
- **Power:** a separate 5 V supply for the servos and peel motors, with its ground joined to the Uno
  ([wiring rules](../build/electronics.md#wiring-rules-we-learned)).

Building one: [8. Feeder Hardware](../build/feeders.md).

These pages document the feeder **we** built. Its weak points (claws that sometimes miss the
sprocket hole, unreliable 0402 feeding) come from this design, not from the machine. The reels sit in the
[Reel Holder](../build/reel-holder.md).

## How the software drives them

```
pnpvision run-job -> Moonraker -> FEEDER_TOGGLE SLOT=n -> Klipper -> Arduino Uno pin -> servo
```

- The servos are Klipper `[servo feeder_N]` objects on the Arduino Uno, the second Klipper MCU
  ([flashing the Uno](../software/install.md#4-flash-klipper-onto-the-arduino-uno)). Their
  settings are in `pnp_feeders.cfg` ([Configuration Files](../software/config-files.md)). The
  older Arduino Nano firmware (`Archive/feeder_nano`) is not used any more.
- One feed: servo 0° -> stroke angle -> 0° (400 ms out, 400 ms back), then the servo goes limp so
  it doesn't buzz or heat up at rest. An optional smooth
  [S-curve stroke](troubleshooting.md#stroke-shape-plain-or-s-curve) can be set per slot.
- The servos also stay limp at power-up, so they don't jump until the first feed.
- pnpvision knows which feeder holds which package from `calibration/feeders.json`
  ([Teaching a Feeder](teaching.md)). The Job page shows it for every job.
- If a pick comes up empty, pnpvision feeds again and retries (up to 3 picks per part).
- Parts that aren't on a feeder can be placed by hand with the job's **No feeders** option
  ([Run a Job](../operate/run-a-job.md#start)).

| Macro | Use |
|---|---|
| `FEEDER_TOGGLE SLOT=1 [COUNT=3]` | feed 1 (or 3) parts |
| `FEEDER_SET SLOT=1 ANGLE=45` / `OFF=1` | move a servo to an angle / let it go limp (setup) |

All machine macros: [Macro Reference](../guides/macros.md).

## Slots

Slots are counted left to right from the front; slot 1 is the feeder against the
[datum](../calibration/motion-homing.md#5-datum-reference).

| Slot | Uno pin | Stroke | State |
|---|---|---|---|
| F1 | D3 (`uno:PD3`) | 105° | **out of service on our machine** (servo failed, unplugged 2026-12-14); it was linked to the [camera drops](../start-here.md#1-cameras-disconnect-while-f1-is-working) |
| F2 | D6 (`uno:PD6`) | 105° | works with 0805; claw needs help with 0402 tape, see [Start Here](../start-here.md#2-0402-placing-works-feeding-isnt-reliable) |
| F3 | D5 (`uno:PD5`) | 90° | works with 0603 |

## More feeders, or a different feeder

The machine isn't tied to three feeders or to this feeder design.

- **More feeders of this kind:** each one needs a free PWM-capable pin on the Uno and its own
  `[servo feeder_N]` section in `pnp_feeders.cfg`, and the slot check in the `FEEDER_TOGGLE` macro
  (now 1 to 3) raised to match. Then teach it like any other feeder. Each needs room on the front
  rail and in the reel holder.
- **A different feeder design:** pnpvision only sends Klipper one command per feed,
  `<macro> SLOT=n` (`config.toml [feeders] macro`, `FEEDER_TOGGLE` by default). Any feeder that
  Klipper can drive from a macro works: write a macro for it, point `macro` at it, and teach the
  pick spot as usual. A hand-loaded track with no motor is also supported
  (`teach-feeder ... --manual`).

Open feeder problems: [Start Here](../start-here.md#open-problems) and
[Known Limitations](../overview/limitations.md#feeders).

Pages: [Loading Tape](loading-tape.md) · [Teaching a Feeder](teaching.md) ·
[Testing and Troubleshooting](troubleshooting.md)