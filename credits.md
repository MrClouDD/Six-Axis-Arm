---
title: Credits & license
nav_order: 5
layout: showcase
permalink: /credits/
---

# Credits & license

## Design and software

The arm is built from the **AR4 MK5**, an open-source robot arm designed by Chris Annin of
[Annin Robotics](https://www.anninrobotics.com). Its mechanical design, control app and firmware
are Annin Robotics' work, used under the
[Annin Robotics Open Source Non-Commercial License](https://github.com/Annin-Robotics/ar4-hmi/blob/main/LICENSE.txt)
(© 2019–present Chris Annin). This project is not affiliated with or endorsed by Annin Robotics.

This site does not host any Annin Robotics design files, CAD models, manual figures or logos. Where
the guide needs them, it links to Annin Robotics' own pages.

**What I changed.** I modified Annin's control app and firmware (app 8.0, firmware 8.0 → 8.1.1):

- a new serial communication layer, so each reply reaches the command that asked for it, with real
  timeouts;
- a keep-alive "deadman" for live jogging, so the arm stops whenever input stops reaching it;
- a Linux stand-in for the Windows Xbox-controller driver, so smooth controller jogging works on
  Linux;
- fixes to three firmware bugs found during hardware testing (jog speed ignored, stale encoder
  counts after calibration, and an inverted positive soft-limit check).

Chris Annin pointed to the unplugged OPTO jumper that stopped five joints from calibrating, as described in the
[engineering story]({{ '/story/' | relative_url }}#four-hardware-faults).

## Acknowledgments

- Dr. Keith Erickson, research advisor
- Dr. Jennell M. Talley and Dr. Misael Romero-Reyes, for lab space
- Ms. Gonzales and the GGC Media Lab, for printing parts
- The STEC x500 minigrant and STEC 4500 grant, for funding

## Tools

I built the software changes with Claude Code, an AI coding assistant, working from a written
design to a step-by-step plan to test-driven code. I ran every hardware test on the arm myself.

## References

1. Annin Robotics, *AR4 MK5 Robot Manual*, version 1.1. [anninrobotics.com](https://www.anninrobotics.com)
2. Source Robotics, "PAROL6 Robotic Arm Kit," product page, accessed November 2026.
3. Grab A Robot, "FANUC Robot Price Guide 2026," dealer price estimates.

## This site

© 2026 Ajitesh Sandhu. Text and photos are licensed
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/): you may reuse them with credit. All
photos and diagrams on these pages are my own.
