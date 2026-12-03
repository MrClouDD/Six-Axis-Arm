---
title: 4. Calibrate
parent: Operating guide
nav_order: 4
published: false
---

# 4. Calibrate

> **DRAFT: not yet checked on the arm. Do not follow these steps.**
{: .warning }

Calibration moves each joint to its limit switch so the app knows where every joint is. Do it every
time the arm is powered on, before jogging or running a program.
<!-- CONFIRM: calibrate at every power-on? -->

1. Open the **System Setup** tab.
2. Under **Robot Calibration**, click **Auto Calibrate**. The arm moves each joint to its switch and
   back. Keep a hand near E-stop.
   <!-- CONFIRM: does the arm need to be in a particular position before Auto Calibrate? -->
3. When it finishes, check that each joint reads zero at its home position.
   <!-- CONFIRM: where students read the joint angles after calibrating, and what "at zero" should look like. -->

If one joint needs it, the same panel has **Calibrate J1 Only** through **Calibrate J6 Only**. The
**Calibration Offsets** fields hold a small correction per joint. Change them only if a joint is
consistently off after calibrating, and ask first.

If joints J2 to J6 won't calibrate but J1 does, see
[Troubleshooting]({{ '/troubleshooting/' | relative_url }}).
