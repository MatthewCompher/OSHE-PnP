# 6. Pneumatics

The nozzle vacuum comes from compressed air: a tank compressor feeds a solenoid valve, and the
valve switches the air to a venturi vacuum generator, which pulls the vacuum at the nozzle. The
valve only ever switches the **pressure** side, never the vacuum line.

```
tank compressor (its regulator at ~70 psi) -> valve P port -> valve A port (3V210-08, Octopus FAN2 / PD12)
    -> venturi supply port (CV-10HS) -> venturi vacuum port -> tubing -> rotary fitting -> CP40 nozzle tip
```

## Parts

| Part | Notes |
|---|---|
| Air compressor with tank and regulator | cycles by itself; regulator set to about **70 psi** |
| Solenoid valve: **Tailonz 3V210-08**, 12 V DC 4 W coil | 3/2 normally closed, pilot-operated, 1/4" NPT ports (P in, A out, R exhaust) |
| Venturi vacuum generator: **CV-10HS** | the variant with 6 mm push-in connectors and a silencer |
| Push-to-connect fittings, 6 mm × 1/4" NPT male | one per threaded port on the valve and compressor outlet; check whether the valve's box already includes some |
| Muffler for the valve's R (exhaust) port | usually 1/8" NPT, but some valves ship with a 1/4" NPT exhaust: check yours |
| PU tubing, 6 mm OD / 4 mm ID | compressor to valve, valve to venturi, venturi to toolhead |
| Flyback diode, 1N4007 or 1N5819 | across the valve coil (see wiring) |
| PTFE thread tape | on every NPT thread |

## Plumbing

1. Wrap each NPT fitting with PTFE tape, start it by hand and snug it with a wrench.
2. Compressor outlet -> valve **P**. Valve **A** -> venturi supply port. The air must go **into P**:
   the valve is pilot-operated and needs about 25 psi on P to shift. Fed through A, it only
   clicks.
3. Fit the muffler on the valve's **R** port. Don't plug it: the valve can't vent without it.
4. Venturi vacuum port -> tubing -> the toolhead's rotary fitting. Leave a service loop: the
   toolhead travels the whole plate and must not pull the tubing at any corner.
5. Fit the silencer on the venturi's exhaust port.
6. Mount the compressor away from the work area: it vibrates, and the machine must not move with
   it.

## Wiring the valve

The valve runs from the Octopus Pro's **FAN2** header (pin **PD12**).

1. Set that header's voltage jumper to **12 V** (the middle position). On VIN the 12 V coil would
   get 24 V and overheat.
2. Connect the two coil leads to the header's two pins. The header switches the negative side, so
   the valve's negative lead goes only to that header, not to a ground elsewhere.
3. Fit the flyback diode across the two leads, as close to the valve as you can, with the
   **striped end on the + wire**. Backwards, it shorts the output the moment the valve turns on.

In `printer.cfg` the valve is `[output_pin valve]` on PD12, off at start-up and off on any
Klipper fault or power loss (`value: 0`, `shutdown_value: 0`).

## Test

| Step | Check |
|---|---|
| Valve | `VALVE_ON` / `VALVE_OFF` in the Mainsail console click the valve |
| Vacuum | compressor at pressure, `VALVE_ON`, cover the tip with a finger: you should feel suction; a 0603 should jump to the tip |

pnpvision switches the valve itself: vacuum on 400 ms before lifting at the pick, off 400 ms
before lifting at the place (`config.toml [run] vac_ms / release_ms`).

!!! warning "Noise"
    Mount the compressor away from where the operator stands (on a soft pad to cut vibration) and
    keep the **silencer** on the venturi's exhaust port. Even so, wear hearing protection during
    long runs: see [Safety](../overview/safety.md#hazards-and-how-they-are-handled).

Links, prices and what to look for in a compressor are in the [Bill of Materials](bom.md#pneumatics).

!!! tip "Before disconnecting any tubing"
    Switch the compressor off and open the valve (`VALVE_ON`) to bleed the pressure.

Next: [Panels](panels.md).
