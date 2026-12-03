---
title: 2. Getting the software
parent: Operating guide
nav_order: 2
published: false
---

# 2. Getting the software

> **DRAFT: not yet checked on the arm. Do not follow these steps.**
{: .warning }

The modified app (HMI 8.0 with this project's changes) is already installed on the lab PC. The code
is not public yet; for access, ask Dr. Keith Erickson.

## Starting the app

<!-- CONFIRM: is this the folder and command students use on the lab PC, and do they use their own account or a shared one? -->
```bash
cd ~/Documents/AR4/AR4_HMI_8.0
venv/bin/python AR4.py
```

The app opens on the **Main Controls** tab. While it starts, the status bar reads
**SYSTEM STARTING - PLEASE WAIT**.

## The 3D model files

The app's 3D view uses Annin Robotics' STL model files. This project does not host them; they come
from Annin Robotics' official repository,
[Annin-Robotics/ar4-hmi](https://github.com/Annin-Robotics/ar4-hmi). On a new machine, copy the
`.STL` files from that repository into the same folders in the app (for example `Link 1-1.STL` in
the app's main folder and `ARrobots/CAD EOAT/Servo Gripper.STL`). They are already in place on the
lab PC.
