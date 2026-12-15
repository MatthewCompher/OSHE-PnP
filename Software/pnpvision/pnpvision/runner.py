"""Job runner: place an oshe-pnp-job/1 file on the aligned board, parts from the feeders.

Per placement:
  tip change?  -> park, ask you to fit the tip, re-centre the new tip over the up camera
  pick         -> feeder ready (servo stroke done / you advanced the manual track), lower onto the
                  part at the feeder's pick XY, vacuum, lift; start the next stroke right away
  inspect      -> up camera: empty = feed again and retry (up to `retries`); wrong size = reject
  turn         -> to job rot + board rotation (chips: shortest way mod 180; parts with a pin 1:
                  coarse turn from the feeder's tape angle, camera only fine-corrects), re-inspect
  place        -> board XY + down_cam_offset - part offset on the nozzle, Z from the tip and
                  the part height, release, slow lift
  verify       -> (optional) up camera again: the nozzle must be empty

Timing: every placement record gets "t" = machine seconds per phase (tip, feed_wait, pick,
inspect, turn, place, verify, reject); time spent waiting for you at a prompt is left out and
counted as operator time. Pass a dict as `stats` to get the job totals (seconds per placed part,
CPH, mean seconds per phase), so the first real run shows where the time goes.

Hardware is injected (callables) so the whole job runs against a simulator in the tests. All
positions are toolhead XY; board points are "down camera centred" (BoardPose), feeder pick
positions are "nozzle over the part" (taught with the nozzle; the down camera can't reach them).
"""
import time
from contextlib import contextmanager

import numpy as np

from .moonraker import lift
from .parts import MAX_FINE_DEG, PackageError, feeder_part_top_z, package_info, tip_for
from .rotation import rotate_xy, shortest_turn

PHASES = ("tip", "feed_wait", "pick", "inspect", "turn", "place", "verify", "reject")

# Z feedrates (mm/min) for the runner's moves; override with config.toml [run] z_feeds.
# Must stay under printer.cfg max_z_velocity (50 mm/s = F3000). The nozzle is spring-loaded,
# which is what lets the final touch be 5 mm/s instead of 1.
Z_FEEDS = {
    "approach": 1800,    # down to approach_mm above the part / board (30 mm/s)
    "touch": 300,        # the last approach_mm onto the part / board (5 mm/s)
    "release_lift": 120, # first 0.5 mm up after letting go of a part (2 mm/s)
    "lift": 2400,        # back up to safe travel Z (40 mm/s)
    "inspect": 1800,     # down to the up camera's focus height (30 mm/s)
}


class JobError(RuntimeError):
    pass


EMPTY_TIP_FRAC = 0.75     # a blob whose long side is under this share of the part's is the bare tip


ODD_FILL = 0.55          # a non-rectangular blob filling more than this is SOMETHING (a part on
                         # its side / tilted), not the empty nozzle's rings (fill ~0.40): reject bin


EMPTY_MATCH_MM = 0.15    # a failed inspection this close (each side) to the bare tip's own blob is the bare tip
EMPTY_MATCH_FILL = 0.08  # ... or, with no rectangle found, a fill this close to the bare tip's
EMPTY_MATCH_DARK = 0.4   # ... and its middle about as dark (bare tip: dark bore ~1.0; a part stuck
                         # on its END shows a bright metal face ~0.0 at the same size, 2026-12-11)


def _dark_matches(ins, bare):
    a, b = ins.get("centre_dark"), bare.get("centre_dark")
    return a is None or b is None or abs(a - b) <= EMPTY_MATCH_DARK


def looks_empty(ins, body, bare=None):
    """True if the up camera saw nothing, or only the bare tip end: since 2026-11-17 (nozzle
    refitted) the empty N08 tip reads as a ~0.85 x 0.8 mm blob, which is not an 0603/0805.
    2026-11-18: a blob with fill 0.71 ("not a rectangle") was a part picked badly; calling it
    empty dropped it over the up camera. Such blobs now go to the reject bin.
    bare: what the up camera saw for this tip and package with the nozzle known empty (run_job
    looks once per tip and package). Each tip's bare face reads differently, so a failed
    inspection that matches it is the bare tip, whatever the part size. Size alone is not enough:
    an 0402 standing on its end is as big as the N045's face; the dark bore tells them apart."""
    if ins.get("ok"):
        return False
    if bare is not None and not bare.get("ok"):
        if bare.get("size_mm") and not ins.get("size_mm"):
            # the bare tip always shows up (it did when the nozzle was known empty): seeing NOTHING
            # (or no rectangle) is a bad frame or something in the way, not proof of an empty
            # nozzle. Let go over the reject bin, not over the up camera (2026-12-11: a picked
            # 0402 read 'no part found' and was dropped on the camera)
            return False
        if ins.get("size_mm") and bare.get("size_mm"):
            # both measured a blob: the bare tip's own reading decides (the size rule below would
            # call a part standing on its end 'empty' and drop it over the up camera)
            return all(abs(a - b) <= EMPTY_MATCH_MM for a, b in zip(ins["size_mm"], bare["size_mm"])) \
                and _dark_matches(ins, bare)
        if ("offset_mm" not in ins and "offset_mm" not in bare and ins.get("fill") is not None
                and bare.get("fill") is not None and abs(ins["fill"] - bare["fill"]) <= EMPTY_MATCH_FILL
                and _dark_matches(ins, bare)):
            return True
    if "offset_mm" not in ins:
        return not (ins.get("fill") is not None and ins["fill"] >= ODD_FILL)
    if not ins.get("size_mm") or not body:
        return False
    return max(ins["size_mm"]) < EMPTY_TIP_FRAC * max(body)


def wrap180(a):
    return (float(a) + 180.0) % 360.0 - 180.0


def plan_job(job, feeders, tips, packages=None, only=None, need_feeders=True):
    """Resolve package, tip and feeder for every placement, grouped by tip (stable, in the order
    the tips first appear, so each tip goes on once). Returns (steps, problems)."""
    steps, problems = [], []
    for p in job["placements"]:
        if p.get("skip") or (only and p["ref"] not in only):
            continue
        try:
            pkg = package_info(p["package"], packages)
        except PackageError as e:
            problems.append(f"{p['ref']}: {e}")
            continue
        tip = tip_for(p, pkg)
        fd = feeders.for_placement(p) if feeders is not None else None
        if need_feeders:
            if not tip:
                problems.append(f"{p['ref']}: no nozzle tip for package {p['package']}")
            elif tip not in tips or not {"board_touch_z", "inspect_z"} <= set(tips[tip]):
                problems.append(f"{p['ref']}: tip {tip} not measured (needs board_touch_z, inspect_z)")
            if fd is None:
                problems.append(f"{p['ref']}: no feeder holds {p['package']} {p.get('value', '')}")
            elif not pkg["symmetric"] and "tape_angle_deg" not in fd.d:
                problems.append(f"{p['ref']}: feeder {fd.id} needs tape_angle_deg ({p['package']} has a pin 1)")
        steps.append(dict(p=p, pkg=pkg, tip=tip, feeder=fd))
    order = []
    for s in steps:
        if s["tip"] not in order:
            order.append(s["tip"])
    steps.sort(key=lambda s: order.index(s["tip"]))
    return steps, problems


def timing_summary(results, machine_s, operator_s):
    """Job totals from the per-placement "t" dicts."""
    placed = [r for r in results if r.get("status") == "placed"]
    n = len(placed)
    out = {"placed": n, "attempted": len(results), "machine_s": round(machine_s, 2),
           "operator_s": round(operator_s, 2),
           "s_per_part": round(machine_s / n, 2) if n else None,
           "cph": round(3600.0 * n / machine_s, 1) if n and machine_s > 0 else None,
           "mean_phase_s": {}}
    for ph in PHASES:
        vals = [float(r.get("t", {}).get(ph, 0.0)) for r in results]
        if any(vals):
            out["mean_phase_s"][ph] = round(sum(vals) / len(results), 2)
    return out


def format_timing(st):
    if not st.get("placed"):
        return f"timing: nothing placed ({st['machine_s']:.0f} s machine time)"
    phases = ", ".join(f"{k} {v:.1f}" for k, v in st["mean_phase_s"].items())
    return (f"timing: {st['s_per_part']:.1f} s per placed part = {st['cph']:.0f} CPH (spec 500 = 7.2 s); "
            f"machine {st['machine_s']:.0f} s, waiting for you {st['operator_s']:.0f} s\n"
            f"  mean s per part: {phases}")


def run_job(job, pose, ms, mr, up_inspect, rotator, feeders, tips, packages=None, only=None,
            current_tip=None, recentre=None, reject_xy=None, ask=input, say=print, log=None,
            pick_press=0.4, place_press=0.3, approach_mm=0.8, vac_ms=300, release_ms=500,
            retries=3, angle_tol_deg=1.0, verify_empty=True, clock=time.monotonic, stats=None,
            stop_requested=None, z_feeds=None, show_pick=False, progress=None):
    """Returns a list of per-placement result dicts. ms: machine state (down_cam_offset_mm,
    up_cam_xy_mm; recentre(tip) may update them in place). up_inspect(body_mm) -> UpCam result.
    stats: a dict, filled with timing_summary(). stop_requested(): checked before each part
    (the HMI stop button); True = stop cleanly there.
    show_pick (debug, hand-loaded parts only): before each feed prompt, park the DOWN camera over
    the pick spot so the part can be put under the crosshair in the camera view. Real feeders sit
    outside the down camera's reach. The detour is not counted as machine time."""
    log = log or (lambda event, ok=None, **d: None)
    zf = {**Z_FEEDS, **(z_feeds or {})}
    steps, problems = plan_job(job, feeders, tips, packages, only)
    if problems:
        raise JobError("job can't run:\n  " + "\n  ".join(problems))
    for s in steps:
        z = tips[s["tip"]]["board_touch_z"] - s["p"]["height_mm"] + place_press
        zp = feeder_part_top_z(s["feeder"].d, s["tip"], tips) + pick_press
        for name, v in (("place", z), ("pick", zp), ("inspect", tips[s["tip"]]["inspect_z"])):
            if not (mr.safe_travel_z < v <= 40.0):
                raise JobError(f"{s['p']['ref']}: {name} Z {v:.2f} outside Z{mr.safe_travel_z}..40")

    # --- operator time: prompts (ours and the manual feeders') don't count as machine time ---
    waited = [0.0]

    def timed_prompt(f):
        def wrapped(prompt):
            settle()                               # don't ask while the head is still moving
            t0 = clock()
            try:
                return f(prompt)
            finally:
                waited[0] += clock() - t0
        return wrapped

    user_ask = timed_prompt(ask)
    saved_asks = {}
    for s in steps:
        fd = s["feeder"]
        if id(fd) not in saved_asks:
            saved_asks[id(fd)] = (fd, fd.ask)
            fd.ask = timed_prompt(fd.ask)

    @contextmanager
    def timed(rec, name):
        t0, w0 = clock(), waited[0]
        try:
            yield
        finally:
            rec["t"][name] = rec["t"].get(name, 0.0) + (clock() - t0) - (waited[0] - w0)

    def lower_and(valve, z, wait_ms, slow_lift=False):
        mr.move_abs(z=z - approach_mm, feedrate=zf["approach"])
        mr.move_abs(z=z, feedrate=zf["touch"])
        mr.gcode(f"{valve}\nG4 P{int(wait_ms)}")
        if slow_lift:
            mr.move_abs(z=z - 0.5, feedrate=zf["release_lift"])
        lift(mr, feedrate=zf["lift"])

    def settle():
        """Streaming moves (Moonraker.set_stream): wait until the machine is really there."""
        w = getattr(mr, "wait", None)
        if w is not None and getattr(mr, "stream", False):
            w()

    def look_up(tip, body, flip=False):
        while True:
            up = np.asarray(ms["up_cam_xy_mm"], float)
            mr.move_abs(x=float(up[0]), y=float(up[1]))
            mr.move_abs(z=tips[tip]["inspect_z"], feedrate=zf["inspect"])
            settle()                               # the frame must be taken over the camera
            ins = up_inspect(body, flip_check=True) if flip else up_inspect(body)
            if not ins.get("no_frame"):
                return ins
            # camera dropped out (2026-12-11: 'NO SIGNAL' read as an empty nozzle and the part was
            # dropped on the camera). Keep the vacuum on and wait for the operator.
            lift(mr, feedrate=zf["lift"])
            a = user_ask("  UP CAMERA GIVES NO PICTURE (NO SIGNAL). Any part stays on the nozzle. A dropped "
                         "camera usually only comes back with a full restart (Shutdown, switch off at "
                         "the back, on again): q to stop the job, or Enter to look once more: ")
            if str(a).strip().lower() == "q":
                raise JobError("stopped: the up camera gave no picture. A part may still be on the "
                               "nozzle with the vacuum on: hold a hand under it and run VALVE_OFF")

    def reject(rec, why):
        with timed(rec, "reject"):
            lift(mr, feedrate=zf["lift"])
            if reject_xy is not None:
                mr.move_abs(x=float(reject_xy[0]), y=float(reject_xy[1]))
                mr.gcode(f"VALVE_OFF\nG4 P{int(release_ms)}")
            else:
                # don't just let go: the nozzle may be over the up camera's lens
                user_ask(f"  ({why}) no reject bin taught: hold a hand under the nozzle and press "
                         f"Enter to release the part... ")
                mr.gcode("VALVE_OFF")
        log("reject", ok=True, reason=why)

    bare_seen = {}                                 # (tip, package) -> up camera result, nozzle empty

    def bare_tip(rec, tip, pkg_name, body):
        """Look at the EMPTY nozzle once per tip and package (same size search as the real
        inspections). If the bare tip already passes as this part, an empty pick would be
        'placed': stop and ask (wrong tip, or something stuck on the nozzle). None = stop."""
        key = (tip, pkg_name)
        while key not in bare_seen:
            with timed(rec, "tip"):
                b = look_up(tip, body)
            if not b.get("ok"):
                bare_seen[key] = b
                say(f"  empty tip {tip} for {pkg_name}: " + (
                    f"{b['size_mm'][0]:.2f}x{b['size_mm'][1]:.2f} mm blob" if b.get("size_mm")
                    else (b.get("reason") or "nothing")))
                break
            lift(mr, feedrate=zf["lift"])
            a = user_ask(f"  tip {tip} with NO part reads {b['size_mm'][0]:.2f}x{b['size_mm'][1]:.2f} mm and "
                         f"passes as a {pkg_name}: empty pick-ups could not be told apart. Clean the "
                         f"nozzle / fit a smaller tip for this package, then Enter to look again, or q to stop: ")
            if str(a).strip().lower() == "q":
                return None
        return bare_seen[key]

    rotator.zero()
    results = []
    t_start = clock()
    try:
        for n, s in enumerate(steps, 1):
            if stop_requested is not None and stop_requested():
                say(f"\nstop requested: stopping before part {n}/{len(steps)}")
                break
            p, pkg, tip, fd = s["p"], s["pkg"], s["tip"], s["feeder"]
            rec = {"ref": p["ref"], "package": p["package"], "tip": tip, "feeder": fd.id, "t": {}}
            results.append(rec)
            say(f"\n[{n}/{len(steps)}] {p['ref']} {p.get('value', '')} ({p['package']}) from {fd.id}, tip {tip}")
            if progress is not None:          # touchscreen job page: part n of total
                done = sum(r.get("status") == "placed" for r in results[:-1])
                progress(n, len(steps), p["ref"], done, len(results) - 1 - done)
            if tip != current_tip:
                with timed(rec, "tip"):
                    lift(mr, feedrate=zf["lift"])
                    user_ask(f"Fit nozzle tip {tip} (now: {current_tip or 'unknown'}), then press Enter... ")
                    if recentre is not None:
                        say(f"  re-centring tip {tip} over the up camera: {recentre(tip)}")
                current_tip = tip
            bare = bare_tip(rec, tip, p["package"], pkg["body_mm"])
            if bare is None:
                rec["status"] = f"stopped: empty tip {tip} passes as {p['package']}"
                break
            off = np.asarray(ms["down_cam_offset_mm"], float)
            pick_z = feeder_part_top_z(fd.d, tip, tips) + pick_press
            ins = None
            for attempt in range(1, retries + 1):
                if show_pick:
                    t0 = clock()
                    cam_xy = np.asarray(fd.pick_xy(), float) - off     # camera over the nozzle's pick spot
                    lift(mr, feedrate=zf["lift"])
                    mr.move_abs(x=float(cam_xy[0]), y=float(cam_xy[1]))
                    mr.gcode("VISION_LIGHT_ON")
                    say(f"  down camera over {fd.id}'s pick spot: put the part under the crosshair")
                    waited[0] += clock() - t0
                with timed(rec, "feed_wait"):
                    fd.ready()
                with timed(rec, "pick"):
                    xy = fd.pick_xy()
                    mr.move_abs(x=float(xy[0]), y=float(xy[1]))
                    lower_and("VALVE_ON", pick_z, vac_ms)
                    fd.after_pick()
                with timed(rec, "inspect"):
                    ins = look_up(tip, pkg["body_mm"], pkg.get("flip_check", False))
                pk = f" (pocket {fd.picked + 1})" if fd.n_pockets > 1 else ""
                if looks_empty(ins, pkg["body_mm"], bare):
                    say(f"  pick {attempt}{pk}: nozzle empty ({ins.get('reason') or 'only the tip'})")
                    with timed(rec, "pick"):
                        lift(mr, feedrate=zf["lift"])
                        mr.gcode("VALVE_OFF")
                    log("pick", ok=False, ref=p["ref"], feeder=fd.id, attempt=attempt, pocket=fd.picked + 1)
                    ins = None
                    continue
                if not ins["ok"]:
                    say(f"  pick {attempt}{pk}: {ins['reason']} -> reject")
                    reject(rec, ins["reason"])
                    ins = None
                    continue
                fd.learn(ins["offset_mm"])
                log("pick", ok=True, ref=p["ref"], feeder=fd.id, attempt=attempt, pocket=fd.picked + 1,
                    offset_mm=ins["offset_mm"])
                if pk:
                    say(f"  pick {attempt}{pk}: ok")
                rec["attempts"] = attempt
                break
            if ins is None:
                rec["status"] = f"no good part after {retries} picks"
                lift(mr, feedrate=zf["lift"])
                a = user_ask(f"  {p['ref']}: feeder {fd.id} gave no good part {retries} times. Fix it and "
                             f"press Enter to go on with the next part, or type q to stop: ")
                if str(a).strip().lower() == "q":
                    rec["status"] += " (stopped)"
                    break
                continue
            u = np.asarray(ins["offset_mm"], float)
            say(f"  on nozzle: offset {np.round(u, 3).tolist()} mm, angle {ins['angle_deg']:.1f}")
            # turn
            target = pose.part_angle(p["rot"]) + pkg["axis_deg"]        # long-axis machine angle
            rec["target_angle_deg"] = target
            lost = False
            with timed(rec, "turn"):
                if not pkg["symmetric"]:
                    coarse = wrap180(pose.part_angle(p["rot"]) - fd.d["tape_angle_deg"])
                    rotator.turn_part(coarse)
                    u = rotate_xy(u, coarse)
                    ins = look_up(tip, pkg["body_mm"], pkg.get("flip_check", False))
                    if "offset_mm" not in ins:
                        rec["status"] = "part lost while turning"
                    else:
                        fine = shortest_turn(target, ins["angle_deg"], 180.0)
                        if abs(fine) > MAX_FINE_DEG:
                            rec["status"] = f"part sits {fine:.0f} deg off its tape angle -> rejected"
                            say("  " + rec["status"])
                        else:
                            u = np.asarray(ins["offset_mm"], float)
                if "status" not in rec:
                    rec["turns"] = 0
                    for _ in range(2):
                        d = shortest_turn(target, ins["angle_deg"], 180.0)
                        if abs(d) <= angle_tol_deg:
                            break
                        rotator.turn_part(d)
                        rec["turns"] += 1
                        ins = look_up(tip, pkg["body_mm"], pkg.get("flip_check", False))
                        if "offset_mm" not in ins:
                            lost = True
                            break
                        u = np.asarray(ins["offset_mm"], float)
            if lost:
                rec["status"] = "part lost while turning"
            if "status" in rec:
                reject(rec, rec["status"])
                continue
            rec["placed_angle_deg"] = ins["angle_deg"]
            # place
            b = pose.to_machine([p["x"], p["y"]])
            nz = b + off - u
            place_z = tips[tip]["board_touch_z"] - p["height_mm"] + place_press
            with timed(rec, "place"):
                lift(mr, feedrate=zf["lift"])
                mr.move_abs(x=float(nz[0]), y=float(nz[1]))
                lower_and("VALVE_OFF", place_z, release_ms, slow_lift=True)
            rec.update(status="placed", board_xy=b.tolist(), nozzle_xy=nz.tolist(), part_offset_mm=u.tolist(),
                       place_z=place_z)
            log("place", ok=True, ref=p["ref"], xy=b.tolist(), angle=rec["placed_angle_deg"])
            say(f"  placed at {np.round(b, 3).tolist()}, angle {rec['placed_angle_deg']:.1f} (target "
                f"{target % 180:.1f} mod 180)")
            if verify_empty:
                with timed(rec, "verify"):
                    # look for THIS part's size: with no size the 6 mm search found the round
                    # 7.4 mm tip collar (a circle fills 0.785 of its box) and called it a part (2026-11-14)
                    chk = look_up(tip, pkg["body_mm"])
                    lift(mr, feedrate=zf["lift"])
                if not looks_empty(chk, pkg["body_mm"], bare):
                    rec["status"] = "still on the nozzle after placing"
                    say(f"  {p['ref']}: part came back on the nozzle!")
                    reject(rec, rec["status"])
            rec["t"] = {k: round(v, 3) for k, v in rec["t"].items()}
            rec["cycle_s"] = round(sum(rec["t"].values()), 3)
            say(f"  cycle {rec['cycle_s']:.1f} s (" +
                ", ".join(f"{k} {v:.1f}" for k, v in rec["t"].items()) + ")")
    finally:
        for fd, f in saved_asks.values():
            fd.ask = f
        try:
            settle()                               # count the last part's queued moves too
        except Exception:
            pass
    done = sum(r.get("status") == "placed" for r in results)
    lift(mr, feedrate=zf["lift"])
    total = clock() - t_start
    st = timing_summary(results, total - waited[0], waited[0])
    if stats is not None:
        stats.update(st)
    say(f"\njob done: {done}/{len(steps)} placed in {total:.0f} s\n" + format_timing(st))
    return results


def dry_run(job, pose, look, packages=None, only=None, say=print, stop_requested=None,
            progress=None):
    """No parts: centre the down camera over every placement (look(xy, name) takes a photo).
    stop_requested(): checked before each placement (PNP_STOP on the touchscreen)."""
    steps, _ = plan_job(job, None, {}, packages, only, need_feeders=False)
    for n, s in enumerate(steps, 1):
        if stop_requested is not None and stop_requested():
            say(f"stop requested: dry run ended before {n}/{len(steps)}")
            break
        p = s["p"]
        if progress is not None:
            progress(n, len(steps), p["ref"])
        xy = pose.to_machine([p["x"], p["y"]])
        say(f"[{n}/{len(steps)}] {p['ref']} ({p['package']}, rot {p['rot']}, tip {s['tip']}): "
            f"{np.round(xy, 3).tolist()}, machine angle {pose.part_angle(p['rot']):.1f}")
        look(xy, f"{n:03d}_{p['ref']}")
    return steps
