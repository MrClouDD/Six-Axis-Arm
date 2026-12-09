---
title: 5. Jog the arm
parent: Operating guide
nav_order: 5
published: false
---

# 5. Jog the arm

> **DRAFT: not yet checked on the arm. Do not follow these steps.**
{: .warning }

"Jogging" means moving the arm by hand. Start with a low speed.

## The six joints

| Joint | Human analogue | Motion |
|:--|:--|:--|
| J1 | Turning at the waist | Swings the arm |
| J2 | Shoulder | Raises the arm |
| J3 | Elbow | Extends or retracts the reach |
| J4 | Forearm roll | Rolls the forearm |
| J5 | Wrist bend, up and down | Tilts the gripper |
| J6 | Wrist twist | Spins the gripper on its own axis |

Roughly, J1 to J3 position the wrist and J4 to J6 orient the gripper. A human arm has only one
twisting joint, the forearm, so J6 has no exact match. The AR4 MK5 manual on
[Annin Robotics' site](https://www.anninrobotics.com) has a diagram of each joint's jog direction.

## Speed

On the **Main Controls** tab, the **Motion** panel has the **Speed** setting in percent. Start at
25 % or below until you're used to the arm. Jogs start slowly and ramp up to the set speed.
<!-- CONFIRM: is 25 % the right starting speed for new students? -->

## On-screen buttons

- **Joint Control (J1-J6)**: hold **+** or **−** next to a joint to move it; release to stop.
- **Cartesian Control (X Y Z Rz Ry Rx)**: moves the gripper in straight lines and rotations instead
  of joint by joint.
- **Inc Jog**: when ticked, each click moves a fixed increment instead of moving while held.

<!-- CONFIRM: where the Inc Jog increment is entered, and whether students should use Inc Jog first. -->

## Xbox controller

1. Pair the controller over Bluetooth.
2. On the **Main Controls** tab, click the Xbox picture button in the **Motion** panel.
3. Controls:

| Control | Action |
|:--|:--|
| A | Joint mode |
| B | Cartesian mode |
| Sticks and D-pad | Jog while held |
| LB / RB | Tool Z |
| LT / RT | Speed down / up |
| X | Teach (record the current position) |
| Y | Open or close the servo gripper |
| Menu | Pneumatic gripper |

If the status bar shows **XBOX CONTROLLER NOT RESPONDING - XBOX CONTROL OFF**, the app has lost the
controller and stopped controller jogging. See [Troubleshooting]({{ '/troubleshooting/' | relative_url }}).
