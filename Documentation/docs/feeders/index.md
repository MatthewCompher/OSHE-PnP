# Feeders

Each feeder holds one reel of 8 mm component tape. A hobby servo pushes a lever that pulls the
tape forward by one pocket, so the next part sits under the pick spot.

## How the software drives them

```
pnpvision run-job -> Moonraker -> FEEDER_TOGGLE SLOT=1 -> Klipper -> Arduino Uno D5 -> servo
```

- The servos are Klipper `[servo feeder_N]` objects on the Uno (`pnp_feeders.cfg`). The older
  Arduino Nano firmware (`Archive/feeder_nano`) is not used any more.
- One feed: servo 0° -> stroke angle -> 0° (400 ms out, 400 ms back), then the servo goes limp so
  it doesn't buzz at rest.
- pnpvision knows which feeder holds which package from `calibration/feeders.json`
  (`teach-feeder`). The Job page shows it for every job.
- If a pick comes up empty, pnpvision feeds again and retries (up to 3 picks per part).

| Macro | Use |
|---|---|
| `FEEDER_TOGGLE SLOT=1 [COUNT=3]` | feed 1 (or 3) parts |
| `FEEDER_SET SLOT=1 ANGLE=45` / `OFF=1` | move a servo to an angle / let it go limp (setup) |

| Slot | Uno pin | Stroke | State |
|---|---|---|---|
| F1 | D3 (`uno:PD3`) | 105° | works with 0805; linked to camera drops, see [Start Here](../start-here.md#1-cameras-disconnect-while-f1-is-working) |
| F2 | D6 (`uno:PD6`) | 105° | works with 0805; claw needs help with 0402 tape |
| F3 | D5 (`uno:PD5`) | 90° | works with 0603 |

All three feeders were rebuilt with new servos in late November; slots 1 and 3 were swapped on
2026-12-07 to match the wiring. State as of December 2026: [Start Here](../start-here.md).

Pages: [Loading Tape](loading-tape.md) · [Teaching a Feeder](teaching.md) ·
[Testing and Troubleshooting](troubleshooting.md)
