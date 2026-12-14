# 3.5 Put It Together

Join the idler side, the motor side and the staging plate, put the gantry on top, then add the up
camera, the board mounts and the touchscreen.

## Parts

| Qty | Part | Notes |
|---|---|---|
| 8 | M5x50 socket head screw | the ones set aside at the start: gantry onto the frame |
| 4 | M2.5x16 socket head screw + M2.5 hex nut | up camera module |
| 4 | M3x25 socket head screw + M3 hex nut | up camera mount to the plate |
| 3 | M3x12 socket head screw | camera datum |
| 6 | M3x10 socket head screw | PCB mounts, 2 each |
| 8 | M2.5x8 socket head screw | touchscreen and Pi |
| 2 | M4x16 socket head screw + M4 hex nut | touchscreen arm |
| 4 | M5x10 socket head screw + M5 T-nut | touchscreen to the gantry |
| 1 each | `CameraMount`, `LightPlate`, `LightDiffuser` | up camera |
| 1 each | `Frame`, `FrameEnd`, `Arm` | touchscreen shell |
| 1 each | camera datum, `DiscardBinV3`, PCB mounts (2 static, 1 dynamic) | |

## Frame

**1. Join the sides.** Bring in the idler side (front) and the motor side (back). Fix each side's
4040 extrusion to its pair of adjustable plate brackets: the T-nuts on the brackets' M3x16 screws
slide into the 4040 slots.

![Idler side and motor side joined through the staging plate brackets](../../assets/frame/join-01-frame-sides.jpg){ width="480" }

**2. Add the gantry.** Set the CoreXY gantry on top so its two 2040 extrusions bridge the tensioner
holders at the front and the motor holders at the back. Fasten with the **8 M5x50** socket head
screws, 2 into each of the four corners.

![The gantry on top of the frame](../../assets/frame/join-02-gantry.jpg){ width="480" }

!!! tip "Square it now"
    Measure both diagonals of the top frame: they must match within about 1 mm. An out-of-square
    frame shows up later as position errors that calibration can only partly hide.

## Belts

!!! warning "Ongoing"
    Belt routing and tensioning photos are still to come. Two GT2 6 mm belts run in the CoreXY
    pattern (each belt goes motor -> idlers -> XY joint, crossing at the back), each end held by a
    copper crimp (4 in all). Tension them with the M3x40 screws in the idler-side tensioners: both
    belts equally tight, firm but not over-tight. Then move the carriage by hand (motors
    unplugged) over the whole area: it must glide without tight spots.

## Up camera

**3. Build the up camera mount.** Fasten the up camera module to `CameraMount` with **4 M2.5x16**
socket head screws and **4 M2.5 hex nuts**. The `LightPlate` (LED ring) goes on top, enclosed by
the `LightDiffuser`. Fasten the whole assembly under the camera hole of the plate with **4 M3x25**
socket head screws and **4 M3 hex nuts**.

<div class="grid" markdown>

![The up camera mount under the plate's camera hole, exploded](../../assets/frame/upcam-01-mount.jpg){ width="320" }

![Underneath: the camera module on its mount](../../assets/frame/upcam-02-underside.jpg){ width="360" }

</div>

## Mounts on the plate

**4. Fit the camera datum, reject bin and PCB mounts** into their heat-set inserts:
- camera datum: **3 M3x12**;
- reject bin: 2 inserts;
- PCB mounts: **2 M3x10** each (at least two static and one dynamic).

![Top view of the finished frame with the datum, PCB mounts and reject bin on the plate](../../assets/frame/join-03-top-view.jpg){ width="420" }

!!! danger "The datum must never move after calibration"
    Visual homing and every camera calibration use datum dot 0 as the origin. If the datum moves,
    redo [Calibration](../../calibration/index.md) from step 2.

!!! note "Coming"
    Optional TPU feet for the four legs will be added with their files.

## Touchscreen

**5. Build the touchscreen shell.**
1. Fix the Raspberry Pi to the back of the touchscreen with **4 M2.5x8** socket head screws.
2. Press **2 M4 hex nuts** into the back left of `FrameEnd`.
3. Fix the `Arm` to the frame with **2 M4x16** socket head screws into those nuts.
4. Fix the touchscreen into `Frame` and `FrameEnd` with **4 M2.5x8** socket head screws.

The upper screw on `FrameEnd` can block the Pi's USB 2.0 ports: leave it out if it does. (A
limitation of this screen and Pi combination.)

<div class="grid" markdown>

![Touchscreen shell, exploded, from the front](../../assets/frame/hmi-01-exploded-front.jpg){ width="360" }

![Touchscreen shell, exploded, from the back with the Pi](../../assets/frame/hmi-02-exploded-back.jpg){ width="360" }

</div>

**6. Mount it.** Fix the arm to the **right** 2040 of the gantry with **4 M5x10** socket head
screws into **4 M5 T-nuts**.

![The touchscreen arm fixed to the right edge of the gantry](../../assets/frame/hmi-03-arm.jpg){ width="400" }

## Toolhead

!!! warning "Ongoing: its own guide is coming"
    The V3 toolhead is based on the LumenPnP design: a holder for Samsung CP40 nozzle tips, turned
    by a NEMA 11 stepper through a rotary pneumatic fitting, plus the down camera and three LEDs.
    Until its guide is ready:

    1. Assemble the nozzle holder and rotation motor.
    2. Mount the down camera (Arducam 12MP USB, M12 lens) so it looks straight down, about
       11.5 mm above a PCB.
    3. Attach the toolhead to the X carriage and the Z stage. Start with the **N08** tip.

Next: [Electronics and wiring](../electronics.md).
