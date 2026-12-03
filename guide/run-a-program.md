---
title: 6. Run the demo program
parent: Operating guide
nav_order: 6
published: false
---

# 6. Run the demo program

> **DRAFT: not yet checked on the arm. Do not follow these steps.**
{: .warning }

`PickV3.ar4` picks up a block and carries it to the end of the board the arm is mounted on. The pick
and drop-off spots are marked on the board.

<!-- CONFIRM: board-marks photo goes here (assets/images/board-marks.jpg, from Ajitesh). -->

## Before you run it

- The arm is calibrated ([step 4]({{ '/guide/calibrate/' | relative_url }})).
- The block is on the marked pick spot.
- The whole length of the board is clear.
- Your hand is near E-stop.

## Running it

1. On the **Main Controls** tab, type `PickV3.ar4` in **Program:** and click **Load**.
   <!-- CONFIRM: is Load the right way to open PickV3.ar4 (or a file dialog)? -->
2. Click **▶** to run. <!-- CONFIRM: are the run/stop/FWD/REV controls shown as these symbols or as icons on the lab PC? -->
   The program first moves the arm to its home position, then runs every move
   at speed 40.
3. Click **⬛** to stop. **FWD** and **REV** step through the program one line at a time, which is a
   safe way to watch each move.

<!-- CONFIRM: after a run, does the block need to be put back by hand, or does the program return it? -->

## Teaching your own program

This guide only covers running the demo program. To record your own positions and build programs,
follow the programming chapter of the AR4 MK5 manual on
[Annin Robotics' site](https://www.anninrobotics.com).
