# Running Jobs

Everyday use, once the machine is built, set up and calibrated. A normal day needs only the
touchscreen.

![One part, real time: feed, pick, up-camera check, place](../assets/media/one-part-realtime.gif){ .oshe-gif }

*One part in real time (about 7 s): feed, pick, check over the up camera, turn, place.*

1. [Daily startup](startup.md): power on, Vision home, lights.
2. [Make a job](make-a-job.md): KiCad board -> pnpslice -> job file.
3. [Load jobs from SD / USB](load-jobs.md): get the job onto the machine without a network.
4. [Run a job](run-a-job.md): board on the plate, Start, watch.
5. [After the job](after-the-job.md): check the board, read the report.
6. [Shutdown](shutdown.md).

!!! tip "Your first job"
    Run a small job with **Dry run** on first: the camera visits every placement and nothing is
    picked. Then run it for real. On our machine, `Test PCB-top-demo.job.json` uses feeders F2
    (0805) and F3 (0603).
