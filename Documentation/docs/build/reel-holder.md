# 7. Reel Holder

The reel holder stores the component reels that supply the [tape feeders](feeders.md). It sits on
the table in front of the machine: the reels stand upright on two PVC pipes, separated by printed
ribs, and each tape runs up over a steel rod at the top of the holder and into its feeder. Two
printed end pieces hold the pipes and the rod. It needs **no fasteners**: every joint is a
friction fit.

<figure markdown>
![Reel holder assembly: two end pieces joined by two PVC pipes, two ribs on the pipes and a steel rod across the top](../assets/reel-holder/assembly.jpg){ width="560" }
<figcaption>The assembled reel holder (shown with two ribs).</figcaption>
</figure>

## Parts

| Qty | Part | Notes |
|---|---|---|
| 1 | Stainless steel round rod, **5 mm x 300 mm** | the tape guide across the top; any rod of the same size works |
| 1 | **1-1/4 in PVC pipe** (about **42 mm / 1.66 in outside diameter**), at least **650 mm** long | cut into two 300 mm rollers; any schedule (wall thickness) works, only the outside diameter matters |
| 1 | `LeftEndV2` (printed) | end piece |
| 1 | `RightEndV2` (printed) | end piece, mirror of the left |
| see below | `RibV4` (printed) | separates the reels |

Print files: `CAD/V3-Active/Feeder/Tape Alignment/` (`LeftEndV2`, `RightEndV2`, `RibV4`).

**How many ribs:** two per reel, so each reel has its own pair. To save print time and material,
you can share one rib between neighbouring reels instead: then print **one more rib than you have
reels** (2 reels = 3 ribs).

<div class="grid" markdown>

<figure markdown>
![RibV4: a flat curved truss with a ring at each end that slides over the pipes](../assets/reel-holder/rib.png){ width="300" }
<figcaption>Rib (<code>RibV4</code>): the two rings slide over the pipes.</figcaption>
</figure>

<figure markdown>
![LeftEndV2: angled end piece with two feet](../assets/reel-holder/left-end.png){ width="220" }
<figcaption>Left end (<code>LeftEndV2</code>), outside face.</figcaption>
</figure>

<figure markdown>
![RightEndV2: angled end piece, inside face with two round pipe pockets and a small rod hole at the top](../assets/reel-holder/right-end.png){ width="220" }
<figcaption>Right end (<code>RightEndV2</code>), inside face: the two pipe pockets and the rod hole at the top.</figcaption>
</figure>

</div>

## Print

- **0.2 mm** layer height, **3 walls**, **10 %** gyroid infill

## Cut the pipe

Cut the PVC pipe into **two 300 mm** lengths, the same length as the rod. Square, deburred cuts
seat best in the end pieces.

## Assemble

1. Press one end of each pipe into the two round pockets on the **inside face** of one end piece.
2. Slide **all** the ribs onto the pipes now: they can't go on once the second end piece is fitted.
   Each rib's two rings go over **both** pipes, curved edge upward. Spread them roughly to your
   reel widths; they slide, so you can space them later.
3. Press the second end piece onto the free ends of the pipes, pockets facing in.
4. Press the steel rod into the holes at the top of both end pieces.
5. Check that the holder stands flat on its four feet and that the ribs still slide.

!!! note "Assembly animation"
    An animation of these steps is on its way and will be added here.

## Place it

- Stand the holder on the same table as the machine, **parallel to the front** of the machine,
  with the **tall arms (and the rod) toward the feeders**.
- The exact spot isn't critical; about **21 cm** between the holder's feet and the machine's front
  feet works well.

<figure markdown>
![The reel holder in front of the machine, with a reel between two ribs and tape running over the rod to the feeders](../assets/hero.jpg){ width="560" }
<figcaption>In use: a reel between two ribs; the tape goes up over the rod and into the feeders.</figcaption>
</figure>

## Load reels

1. Stand each reel upright on the two pipes, between its ribs. Slide the ribs in so the reel can't
   wander sideways but still turns freely.
2. Pull the tape off the top of the reel, over the rod, and on to its feeder. Then follow
   [Loading Tape](../feeders/loading-tape.md).

!!! tip "Let the reel turn freely"
    The feeder servo has little spare torque. A reel that rubs on a rib or drags is the most common
    cause of short feeds.

Next: [Software Setup](../software/index.md).
