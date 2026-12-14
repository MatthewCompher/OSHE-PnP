# Building Feeders

The full build instructions are in the Build section:
**[6. Feeder Hardware](../build/feeders.md)**. That page has the parts list, print settings,
assembly steps, wiring and first test.

In short:

1. Print one set of feeder parts per feeder ([Print the Parts: Feeders](../build/printing.md#feeders)).
2. Assemble it like a standard 0816 feeder, fitting the servo arm at 0°.
3. Wire the servo signal to the Uno (slot 1 = D3, slot 2 = D6, slot 3 = D5), and the servo and
   peel motor power to the 5 V rail, with its ground joined to the Uno.
4. Mount it on the front rail with a T-nut. Slots are counted left to right from the front; slot 1
   is the feeder against the datum.
5. [Load tape](loading-tape.md), [tune the stroke angle](troubleshooting.md#tuning-the-stroke-angle)
   if needed, and [teach the pick spot](teaching.md).

The feeder design is licensed **CC BY-NC 4.0**, not CERN-OHL-S like the rest of the hardware:
see [Contributing and License](../project/contributing.md#third-party-work).

The reels sit in the [Reel Holder](../build/reel-holder.md).