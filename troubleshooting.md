---
title: Troubleshooting
nav_order: 4
published: false
---

# Troubleshooting

> **DRAFT: not yet checked on the arm. Do not follow these steps.**
{: .warning }

Each entry runs from what you see, to the likely cause, to what to check and how to fix it.
If the arm ever moves when you didn't ask it to, press **E-stop** first.

## Joints J2 to J6 won't calibrate, but J1 does
- **Likely cause:** the OPTO jumper on the stepper drivers is unplugged. It carries the 3.3 V
  reference to every driver after the first.
- **Check:** with the arm powered off, look at the jumper wire between the drivers.
- **Fix:** reconnect it, then calibrate again.

## A limit switch doesn't trigger at the far end of a joint's travel (J5)
- **Likely cause:** the joint isn't reaching the switch. J5's belt is tight by design.
- **Check:** watch the joint during calibration to see whether it reaches the switch.
  <!-- CONFIRM: is this the right check? -->
- **Fix:** <!-- CONFIRM: the exact fix students should apply (the build log says: let the motor skip steps safely so the switch activates). -->

## "XBOX CONTROLLER NOT RESPONDING - XBOX CONTROL OFF"
- **Likely cause:** the controller isn't paired or has gone to sleep, or your user can't read it.
- **Check:** the controller shows as connected in Bluetooth settings, and `groups` lists `input`.
- **Fix:** wake it or re-pair it, then click the Xbox button again. The controller tests in the
  app folder (`controller_tests/README.txt`) check pairing and the button map without moving the arm.

## The app can't open the serial port, or the status never says SYSTEM READY
- **Likely cause:** the wrong port is selected, your user isn't in the `dialout` group, or the arm
  isn't powered or plugged in.
- **Check:** `groups` lists `dialout`; on **System Setup**, under **Communication**, the right ports
  are chosen.
- **Fix:** pick the right port. If you were just added to `dialout`, log out and back in.

## "JOG: firmware … does not support live jog (needs 8.1)"
- **Likely cause:** the Teensy is running older firmware.
- **Fix:** don't flash it yourself; ask Dr. Keith Erickson. The arm needs firmware 8.1.1.

## False collision or limit errors right after calibrating
- **Likely cause:** stale encoder counts. Firmware 8.1.1 fixes this by re-syncing the encoders.
- **Check:** the firmware version (see [Requirements]({{ '/guide/requirements/' | relative_url }})).
- **Fix:** if it happens on 8.1.1, calibrate again and tell Dr. Keith Erickson.

## The arm keeps moving briefly after the controller is switched off
- **Cause:** a known limitation. The app only learns that the controller is gone when Bluetooth
  reports the disconnect.
- **Fix:** press E-stop. Release sticks before switching the controller off.
