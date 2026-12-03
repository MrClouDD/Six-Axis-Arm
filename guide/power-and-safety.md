---
title: 3. Power-on and safety
parent: Operating guide
nav_order: 3
published: false
---

# 3. Power-on and safety

> **DRAFT: not yet checked on the arm. Do not follow these steps.**
{: .warning }

## Before you start

- Clear the board the arm is mounted on. Nothing should be within the arm's reach (675 mm) except
  what a program is meant to handle.
- Know where the **E-stop** button is, and keep a hand near it whenever the arm moves.
  <!-- CONFIRM: where is the E-stop on this arm, and how is it reset after it is pressed? -->

## Power-on order

<!-- CONFIRM: the exact power-on order (PC and app first or arm power first; which switch; when to plug in USB). -->

1. Start the app (see [Getting the software]({{ '/guide/software/' | relative_url }})).
2. Power the arm.
3. Open the **System Setup** tab. Under **Communication**, choose the Teensy's port in
   **TEENSY COM PORT:** and the Nano's port in **5v IO BOARD COM PORT:**.
   <!-- CONFIRM: which port names the Teensy and the Nano show up as on the lab PC (for example /dev/ttyACM0). -->
4. The status bar reads **SYSTEM READY** when the Teensy is connected.

## What keeps the arm safe while jogging

When you hold a jog button or a controller stick, the app sends a "still holding" message every
100 ms. If the arm hears nothing for 300 ms, it stops by itself. So the arm also stops if the app
freezes, the USB cable is unplugged, or the controller drops out.

**One known exception:** if you switch the Xbox controller **off** while holding a stick, the arm
keeps moving briefly until Bluetooth reports the disconnect. Use E-stop if that happens.

## Powering down

<!-- CONFIRM: the power-down order and the position the arm should be left in (e.g. run Rest.ar4 first?). -->
