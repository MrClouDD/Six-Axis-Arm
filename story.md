---
title: Engineering story
nav_order: 2
layout: showcase
permalink: /story/
---

# Engineering story
{: .no_toc }

The AR4 MK5 is an open-source, desktop-sized six-axis robot arm designed by Chris Annin of Annin
Robotics. I built one for Georgia Gwinnett College from its parts, commissioned it, and then
rebuilt part of its control software. This page tells that story in detail.

<details open markdown="block">
  <summary>Contents</summary>
  {: .text-delta }
- TOC
{:toc}
</details>

## Why this arm

The goal was a shared research platform for GGC students, plus hands-on experience building a
robot from its components. An industrial arm costs more than ten times as much.

| | FANUC LR Mate 200iD/4S (industrial) | AR4 MK5 (this project) | PAROL6 (open-source kit) |
|:--|:--|:--|:--|
| Cost | $25,000 to $35,000 new\* | About $2,000 per arm | €2,378.81 kit† |
| Reach | 550 mm | 675 mm (26.5 in) | 400 mm |
| Payload | 4 kg | 1.9 kg (4.15 lb) | 1 kg |
| Repeatability | Not listed | 0.25 mm | 0.2 mm |
| Weight | Not listed | 12.25 kg (27 lb) | 5.5 kg |

The AR4's reach, payload, repeatability and weight are Annin's published specs, not my
measurements. \*Dealer estimates; FANUC does not publish prices. †Excludes 3D-printed parts and
power supply. Sources: Annin Robotics *AR4 MK5 Robot Manual*; Source Robotics PAROL6 kit page;
Grab A Robot FANUC price guide (2026).

**Cost to GGC:** about $2,000 per arm. The kits came to about $2,750, which includes most of a
second arm. Tools and supplies are reusable and not counted.

### Six axes, like a human arm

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

## The build

The arm has an aluminum frame, with printed covers, spacers and mounts from the GGC Media Lab. Each
joint is driven by a stepper motor with a gearbox and an encoder, and Hall-effect sensors and limit
switches give each joint a known home position. Assembly took about 100 hours by hand, and it was my
first robot build.

<div class="photo-row">
  <img src="{{ '/assets/images/build-1.jpg' | relative_url }}" alt="The arm's base and electronics box on the lab bench early in the build">
  <img src="{{ '/assets/images/build-2.jpg' | relative_url }}" alt="The lower arm assembled, surrounded by tools">
  <img src="{{ '/assets/images/build-3.jpg' | relative_url }}" alt="The arm standing with its upper links and belt drive installed">
</div>

I followed the manual's build process. For each joint I repeated the same ten-step loop:

<figure>
  <img src="{{ '/assets/images/diagram-assembly-loop.png' | relative_url }}" alt="Assembly loop: seat bearings, mount structure, preload set screws, install sensors, mount motor and pulley, tension belt (J1, J2, J5), solder encoder, extend wires, dress cables, land on terminals">
  <figcaption>The assembly loop. After step 10, the loop restarts on the next joint.</figcaption>
</figure>

Then each joint was commissioned using the checks in Chapter 8 of the manual:

<figure>
  <img src="{{ '/assets/images/diagram-commissioning.png' | relative_url }}" alt="Commissioning loop: test limit switches, test encoders, jog each joint, calibrate; if not at zero, enter an offset and recalibrate">
  <figcaption>The commissioning loop, repeated until every joint reads zero at its home position.</figcaption>
</figure>

## How the arm is controlled

Commands flow from a PC app to the arm's controllers over USB:

1. **PC app**: Annin's Python app, about 20,000 lines. It sends each move to the Teensy over USB.
2. **Teensy 4.1**: the brain. Its C++ firmware, about 7,500 lines, works out each motor's steps.
3. **Six stepper drivers**: the muscles. Each one turns step pulses into power for one motor.
4. **Six stepper motors**: a gearbox adds torque, and the encoder confirms each move.

An **Arduino Nano** on its own USB link drives the servo gripper. Encoders and homing sensors report
back to the Teensy.

<div class="photo-row">
  <img src="{{ '/assets/images/electronics-1.jpg' | relative_url }}" alt="Inside the electronics box: the Teensy 4.1 on its carrier board and terminal blocks">
  <img src="{{ '/assets/images/electronics-2.jpg' | relative_url }}" alt="Inside the electronics box: the stepper drivers and the Arduino Nano">
</div>

## Four hardware faults

Every fault below was traced back from a symptom to its physical cause.

<div class="photo-row">
  <img src="{{ '/assets/images/fault-j2.jpg' | relative_url }}" alt="The J2 shoulder joint">
  <img src="{{ '/assets/images/fault-j5.jpg' | relative_url }}" alt="The J5 wrist with its belt exposed">
  <img src="{{ '/assets/images/fault-j6.jpg' | relative_url }}" alt="The J6 wrist shaft and the servo gripper mount">
  <img src="{{ '/assets/images/fault-opto.jpg' | relative_url }}" alt="Stepper driver wiring with the OPTO jumper circled">
</div>

| Where | Problem | Fix |
|:--|:--|:--|
| **J2, shoulder** | The tension ring was in the wrong orientation. | Disassembled the joint and reinstalled it with the ring flipped. |
| **J5, wrist bend** | The belt was very hard to install (tight by design). Then the limit switch did not trigger at the joint's far end. | Fitted the belt with steady force. Let the motor skip steps safely so the limit switch activates correctly. |
| **J6, wrist rotation** | The shaft key was too large for the servo gripper. | Filed the key down by hand until the gripper fit. |
| **Drivers, OPTO jumper** | J1 calibrated, but J2 through J6 would not. | Chris Annin pointed to the unplugged OPTO jumper. It carries the 3.3 V reference to every later driver. Once it was reconnected, all six axes calibrated. |

**Lesson:** when many joints fail at once, look first for the one part they all share.

## Smooth controller jogging on Linux

"Jogging" means moving the arm by hand, joint by joint, with buttons or a game controller. Annin's
Windows app reads an Xbox controller through the Windows XInput driver, so holding a stick moves the
arm smoothly. Annin's older Linux code could only send one fixed step per button press.

I wrote a small conversion layer (`xinput_linux.py`, about 160 lines) that reads the controller
through Linux's `evdev`, rescales the sticks, flips up and down, maps the buttons, and stands in for
the XInput driver. Annin's Windows code then runs unchanged on Linux, with all 24 controls mapped.
The layer also reconnects automatically.

<figure>
  <img src="{{ '/assets/images/diagram-xbox-linux.png' | relative_url }}" alt="Three versions of controller input: Annin's older Linux code sends one finite step per press; Annin's Windows code jogs smoothly but only on Windows; my conversion layer lets the Windows code run unchanged on Linux">
  <figcaption>How each version reads the Xbox controller.</figcaption>
</figure>

**The key difference:** the older Linux code sent one finite step per press. The Windows code sends
an open-ended jog: a start when you press and a stop when you release. That pair made smooth
jogging possible, and it also set up the next bug.

## The runaway jog

While I was jogging J1 with rapid taps on the controller, the arm kept turning on its own: about
40° in about 2.8 seconds, until an unrelated command happened to end the motion. E-stop cleared it.

The serial trace mode I had added the day before logs every line sent to and received from the
arm, with timestamps and the name of the thread that read it. The trace showed what happened at 18:06:20.890 on
2026-10-28: a J1 jog **start** was written to the robot **after** its own **stop**. The firmware got
"start" with nothing left to stop it, and J1 drove from −27° to −67°.

<figure>
  <img src="{{ '/assets/images/diagram-two-paths.png' | relative_url }}" alt="START goes through a worker thread, a serial lock and a wait for the GUI thread; STOP takes a direct shortcut from the GUI thread, so under rapid input STOP reaches the robot before its own START">
  <figcaption>START and STOP reach the robot by different routes, and only START can be delayed.
  Under rapid input, the STOP overtakes its own START.</figcaption>
</figure>

**Lesson:** a protocol that keeps moving until someone tells it to stop fails dangerously when a
message gets lost or arrives out of order.

## The fix: a keep-alive deadman

I changed the protocol so that the arm moves only while it keeps hearing "still holding."

- While you hold a jog, the app sends a keep-alive every **100 ms**.
- If the firmware hears no keep-alive for **300 ms**, it stops the arm by itself. Any other message
  also stops it.
- Each jog ends with exactly one reply, and a tap always moves a small minimum distance.
- On the app side, one thread owns all jog traffic. It sends keep-alives only while the latest
  input is less than **0.25 s** old, so a frozen app or a dropped controller stops the arm too.
- The app checks the firmware version and refuses to live-jog on firmware older than 8.1.

<figure>
  <img src="{{ '/assets/images/diagram-deadman.png' | relative_url }}" alt="Timeline: during a normal hold, keep-alives arrive every 100 ms and the arm stops 300 ms after they end; if the program freezes or the cable is unplugged, the arm stops 300 ms later even though the stick is still held">
  <figcaption>Motion now needs continuous confirmation. Silence means stop, so message order and
  delays can't cause a runaway.</figcaption>
</figure>

On the arm, the new jog passed these checks: on-screen buttons; Xbox joint, Cartesian and tool jogs;
a stress test; E-stop in the middle of a jog; and unplugging USB or going offline during a jog.
N taps forward and N taps back return a joint to within one motor step.

**Known limitation:** when the Xbox controller is switched off, the arm keeps moving briefly, until
Bluetooth reports the disconnect.

## Three firmware bugs found on the arm

Hardware testing turned up three older bugs in the original firmware. All three are fixed, and the
fixed firmware (8.1.1) is flashed and tested on the arm.

1. **Jog speed was ignored.** The firmware's JSON library (ArduinoJson 7) silently dropped decimal
   speed values, so every jog ran at a default speed. Now speed follows the setting: about 13°/s at
   25 %, 21–25°/s at 50 % and 30–41°/s at 100 %.
2. **Stale encoders after calibration.** After calibrating, every jog reported a false collision. The
   app "corrected" its position from stale encoder counts (J2 jumped from 4.5° to 52.3°), which
   set off constant limit errors. Now the encoders are re-synced after calibration and at the start
   of every jog.
3. **Inverted positive soft-limit check.** In all 76 places it appears, a move in the positive
   direction checked the wrong position, so it could pass a soft limit. Negative limits were
   correct. Fixed in firmware 8.1.1, with a test.

I also added a speed ramp: each jog starts at no more than 10 % speed and reaches full speed over
its first eight jog slices (short motion segments). Without it, J1 stalled and lost 13.4° of steps when it started at 100 %.

## How it was tested

- **No automated test touches the real arm.** All 167 automated tests pass; the serial tests run
  against fake firmware on a pseudo-terminal.
- **Characterization tests first.** Before changing anything, I recorded exactly what the old code
  sent and returned. The new serial layer had to reproduce it byte for byte.
- **The runaway jog is now a test.** It replays the bad message ordering against the fake firmware.
- **The serial trace** logs every line with timestamps and the thread that read it. It became the
  main debugging tool.
- **A powered hardware checklist**, which I ran on the arm myself, with the results logged.

**Where hardware beat the tests:** the fake firmware could not reveal the speed bug, the stale
encoders or the stall at 100 %. Testing on the arm found all three, and the serial trace made each
one diagnosable.

I built the software changes with Claude Code, an AI coding assistant, working from a written
design to a step-by-step plan to test-driven code. I ran every hardware test on the arm myself.

## Results and future work

<figure>
  <img src="{{ '/assets/images/pick-and-place.jpg' | relative_url }}" alt="The arm on a lab bench, running its pick-and-place program" style="max-height: 480px;">
  <figcaption>The arm running its pick-and-place program.</figcaption>
</figure>

**Results**

1. Assembled all six joints, motors, sensors and the wiring harness by hand in about 100 hours.
2. Traced the J2 to J6 calibration failure, with a pointer from Chris Annin, to one unplugged OPTO
   jumper. All six axes now calibrate.
3. Replaced stepwise jogging with smooth Xbox control on Linux, guarded by a deadman timer.
4. Checked the control software with 167 automated tests and a hardware checklist on the arm.
5. Ran a full pick-and-place program.

**Future work**

- A repeatability test against Annin's 0.25 mm spec, using a simplified ISO 9283 method: five
  poses, 30 cycles, then one added variable (speed).
- Adoption by Physics or Pre-engineering, or for automating repetitive experiments.
- Vision teleoperation.
- A second arm from the spare parts on hand.

**Main lesson:** the hard part was not any single fix. It was learning to trace a symptom back to its
physical cause.
