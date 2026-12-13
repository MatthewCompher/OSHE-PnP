# 5. Pneumatics

The nozzle vacuum comes from compressed air: a small compressor feeds a solenoid valve, and the
valve drives a venturi vacuum generator connected to the toolhead's rotary fitting.

```
compressor (auto-cycling, ~70 psi) -> solenoid valve (Octopus FAN2, PD12)
    -> venturi vacuum generator -> tubing -> rotary fitting -> CP40 nozzle tip
```

| Step | Check |
|---|---|
| Mount the compressor away from the work area | it vibrates; the machine must not move with it |
| Run tubing to the toolhead with a service loop | the toolhead travels the whole plate: no pulling at any corner |
| Set the **FAN2** voltage jumper to **12 V**, then wire the valve to FAN2 | the valve coil is 12 V: on the default 24 V it overheats. `VALVE_ON` / `VALVE_OFF` in the Mainsail console click the valve |
| Test the vacuum | `VALVE_ON`, cover the tip with a finger: you should feel suction; a 0603 should jump to the tip |

pnpvision switches the valve itself: vacuum on 150 ms before lifting at the pick, off 200 ms
before lifting at the place (`config.toml [run] vac_ms / release_ms`).

!!! warning "Noise"
    Mount the compressor away from where the operator stands (on a soft pad to cut vibration) and
    fit a **silencer** on the venturi's exhaust port. Even so, wear hearing protection during long
    runs: see [Safety](../overview/safety.md#hazards-and-how-they-are-handled).

Parts (venturi, valve, flow control, tubing and fittings) and what to look for in a compressor
are in the [Bill of Materials](bom.md#pneumatics).

!!! tip "Before disconnecting any tubing"
    Switch the compressor off and open the valve (`VALVE_ON`) to bleed the pressure.
