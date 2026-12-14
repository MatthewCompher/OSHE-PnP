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