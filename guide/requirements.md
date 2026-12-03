---
title: 1. Requirements
parent: Operating guide
nav_order: 1
published: false
---

# 1. Requirements

> **DRAFT: not yet checked on the arm. Do not follow these steps.**
{: .warning }

Written for the modified HMI 8.0, Teensy firmware 8.1.1 and Nano sketch v2.0, on the GGC lab PC
(Linux Mint 22.3). Windows is not covered by this guide.

Before you power the arm, confirm each item below. Every row has a command or a check you can run.

| Requirement | Why | How to check |
|:--|:--|:--|
| Linux (the lab PC runs Linux Mint 22.3) | The app's controller support on this arm is Linux-specific. | `cat /etc/os-release` |
| Python **3.11 or 3.12**, nothing newer | The app's kinematics module ships prebuilt only for these versions. On 3.13 or later it fails to import. | `python3 --version` |
| The app's Python packages | Listed in `requirements.txt`: ttkthemes, matplotlib, vtk, pyserial, opencv-python, opencv-contrib-python, evdev, ttkbootstrap, cadquery, plus numpy and Pillow. | The app starts without an `ImportError`. |
| `wmctrl` | Listed as a Linux requirement in the app's README. <!-- CONFIRM: is wmctrl still needed by this app version? --> | `which wmctrl` |
| Your user is in the `dialout` group | Needed to open the USB serial ports to the Teensy and the Nano. | `groups` lists `dialout` |
| Your user is in the `input` group | Needed to read the Xbox controller. | `groups` lists `input` |
| Teensy 4.1 running **firmware 8.1.1** | The modified firmware with the keep-alive deadman. The app refuses to live-jog on anything older than 8.1. | Check the version the app reports when it connects. <!-- CONFIRM: where does the app show the Teensy firmware version after connecting (log line, status bar, Info tab)? --> |
| Arduino Nano running **sketch v2.0** | Drives the servo gripper and the I/O board. | <!-- CONFIRM: how does a student check the Nano sketch version? --> |
| Xbox controller paired over Bluetooth (optional) | Only for controller jogging. | It shows as connected in the Bluetooth settings. |
| STL files from Annin Robotics' official repo | Needed for the app's 3D view of the robot. | Already installed on the lab PC. See [Getting the software]({{ '/guide/software/' | relative_url }}). |

If the firmware versions don't match, **don't flash anything yourself**. Ask Dr. Keith Erickson.
