# Loading Tape

1. Put the reel in the [Reel Holder](../build/reel-holder.md#load-reels) behind the feeder.
2. Cut the tape end square, just before a full pocket.
3. Peel back about 10 cm of the clear cover tape: enough to reach the take-up.
4. Thread the tape into the feeder from the reel side, pockets up, sprocket holes on the lever side,
   until the first full pocket sits just past the pick window.
5. Route the peeled cover tape back over the top to the take-up worm, so it can't fall into the
   pick window. The peel motor then keeps it tight by itself.
6. `FEEDER_TOGGLE SLOT=n COUNT=2` (Mainsail console, `n` = the feeder's
   [slot](index.md#slots)): the tape should advance two pockets cleanly, with the lever catching a
   sprocket hole each time. If it falls short, see
   [Tuning the stroke angle](troubleshooting.md#tuning-the-stroke-angle).
7. Check a part sits in the pick window. If the window is empty, feed once more.

!!! tip "Keep the reel turning freely"
    The servo is weak: a reel that drags or tape that catches on its way in is the most common
    cause of short feeds.

When the tape type or feeder position changed, re-teach the pick spot: [Teaching a Feeder](teaching.md).
0402 tape shows two parts per stroke: see [Two parts per stroke](teaching.md#two-parts-per-stroke-0402).

## Changing the tape

To put a different part in a feeder (or move a tape to another feeder):

1. **Take the old tape out.** Free its cover tape from the take-up, pull the tape back out of the
   feeder towards the reel, and take the reel out of the holder.
2. **Load the new tape** as above (steps 1 to 7).
3. **Fit the right tip** for the new package: **N08** for 0603 and 0805, **N045** for 0402
   ([Nozzle Tips](../guides/nozzle-tips.md)). For example `tip N08 --current`, then **Vision home**.
4. **Re-teach the feeder** with that tip on: feed once (`FEEDER_TOGGLE SLOT=n`), jog the nozzle
   onto the part, then
   `teach-feeder Fn --servo n --package <KiCad footprint>`, for example
   `teach-feeder F2 --servo 2 --package R_0805_2012Metric`
   ([Teaching a Feeder](teaching.md)). This replaces the feeder's old setup.
5. **Check it:** `feeder-cycle Fn --n 5` picks five parts and drops them in the reject bin.
6. Update the machine state table on [Start Here](../start-here.md#machine-state-2026-12-14).