---
title: Home
layout: home
nav_order: 1
description: >-
  A six-axis robot arm built by hand from Annin Robotics' open-source AR4 MK5 design,
  as a research platform for Georgia Gwinnett College.
---

{% include hero.html %}

# A low-cost six-axis robot arm for GGC
{: .fs-8 }

I built a six-axis robot arm by hand from Annin Robotics' open-source AR4 MK5 design, as a shared
research platform for Georgia Gwinnett College. Then I made its controller jogging on Linux safer, with a keep-alive deadman.
{: .fs-5 .fw-300 }

<div class="stats">
  <div><strong>~$2,000</strong><span>per arm, vs $25,000–$35,000 for a new FANUC LR Mate 200iD/4S (dealer estimate)</span></div>
  <div><strong>~100 hours</strong><span>of hand assembly</span></div>
  <div><strong>6 axes</strong><span>plus a servo gripper</span></div>
  <div><strong>167</strong><span>automated tests on the control software</span></div>
</div>

[Engineering story]({{ '/story/' | relative_url }}){: .btn .btn-primary .mr-2 }
[Operating guide]({{ '/guide/' | relative_url }}){: .btn }

## What I did

- **Built it by hand.** I assembled and commissioned all six joints, the motors, the sensors and
  the wiring harness, one joint at a time, in about 100 hours. It was my first robot build.
- **Traced faults to their hardware causes.** Four faults, from a shoulder tension ring installed
  backwards to a wrist limit switch that wouldn't trigger. When five joints wouldn't calibrate, a
  pointer from Chris Annin led to one unplugged jumper that every later motor driver depends on.
  [The four faults]({{ '/story/' | relative_url }}#four-hardware-faults)
- **Made controller jogging on Linux safer.** I brought smooth Xbox-controller jogging to Linux, then
  found a timing race that let the arm keep turning about 40° on its own. I replaced the protocol
  with a keep-alive "deadman": the arm moves only while it keeps hearing that the stick is held.
  [The runaway jog]({{ '/story/' | relative_url }}#the-runaway-jog)

## About

Ajitesh Sandhu, Department of Mathematics, Georgia Gwinnett College. Advisor: Dr. Keith Erickson.
Presented at the 27th CREATES Conference. Funded by the STEC x500 minigrant and the STEC 4500 grant.

[GitHub](https://github.com/MrClouDD)
