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
rebuilt part of its control software.

I always wanted to get into robotics. My first robot was a Whippersnapper Runt Rover kit, which I
built with my own additions (motor drivers, an Arduino Nano and a Raspberry Pi) and coded over a few
days. That was more of a toy. In the spring 2026 semester, under Dr. Erickson, I built a
self-balancing robot from a [Makeblock mBot Ultimate](https://www.makeblock.com/pages/mbot-ultimate-robotics-kit)
kit and wrote its PID controller myself. I didn't know anything about controllers going in, and it
took months of work to get it balancing. After that, Dr. Erickson and I set up
a STEC 4500 undergraduate research project for me to build this arm.

<div class="photo-row">
  <img src="{{ '/assets/images/rover.jpg' | relative_url }}" alt="The Runt Rover on a desk, with a Raspberry Pi, motor drivers and a camera mounted on top">
  <video src="{{ '/assets/video/balancer-1.mp4' | relative_url }}" poster="{{ '/assets/video/balancer-1-poster.jpg' | relative_url }}" controls muted playsinline loop preload="none" aria-label="The self-balancing robot holding itself upright on two wheels"></video>
</div>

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

GGC paid about $2,000 per arm. The kits came to about $2,750, which covers most of a second arm.
Tools and supplies can be reused, so I didn't count them.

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
switches give each joint a known home position. Assembly took about 100 hours by hand.

A lot of the build was pushing through the fear that the arm wouldn't work. The J2 joint and the J5
timing belt were the hardest parts, and after those it was one problem after another.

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
2. **Teensy 4.1**: the main controller. Its C++ firmware, about 7,500 lines, works out each motor's steps.
3. **Six stepper drivers**: each one turns step pulses into power for one motor.
4. **Six stepper motors**: a gearbox adds torque, and the encoder confirms each move.

An **Arduino Nano** on its own USB link drives the servo gripper. Encoders and homing sensors report
back to the Teensy.

<div class="photo-row">
  <img src="{{ '/assets/images/electronics-1.jpg' | relative_url }}" alt="Inside the electronics box: the Teensy 4.1 on its carrier board and terminal blocks">
  <img src="{{ '/assets/images/electronics-2.jpg' | relative_url }}" alt="Inside the electronics box: the stepper drivers and the Arduino Nano">
</div>

## Four hardware faults

<div class="photo-row">
  <img src="{{ '/assets/images/fault-j2.jpg' | relative_url }}" alt="The J2 shoulder joint">
  <img src="{{ '/assets/images/fault-j5.jpg' | relative_url }}" alt="The J5 wrist with its belt exposed">
  <img src="{{ '/assets/images/fault-j6.jpg' | relative_url }}" alt="The J6 wrist shaft and the servo gripper mount">
  <img src="{{ '/assets/images/fault-opto.jpg' | relative_url }}" alt="Stepper driver wiring with the OPTO jumper circled">
</div>

| Where | Problem | Fix |
|:--|:--|:--|
| **J2, shoulder** | The J2 Hall-effect sensor had no way to reach its magnet. The tension ring was in the wrong orientation. | Disassembled the joint and reinstalled it with the ring flipped. |
| **J5, wrist bend** | The belt was very hard to install (tight by design). Then the limit switch did not trigger at the joint's far end. | Fitted the belt with steady force. Let the motor skip steps safely so the limit switch activates correctly. |
| **J6, wrist rotation** | The shaft key was too large for the servo gripper. | Filed the key down by hand until the gripper fit. |
| **Drivers, OPTO jumper** | J1 calibrated, but J2 through J6 would not. | Chris Annin pointed to the unplugged OPTO jumper. It carries the 3.3 V reference to every later driver. Once it was reconnected, all six axes calibrated. |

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

The Windows code sends an open-ended jog instead: a start when you press and a stop when you
release. That made smooth jogging possible. It also caused the next bug.

## The runaway jog

While I was jogging J1 with rapid taps on the controller, the arm kept turning on its own: about
40° in about 2.8 seconds, until an unrelated command happened to end the motion. E-stop cleared it.

It was scary the first time I watched it keep going in one direction. I thought the arm would tear
itself apart. On some joints it stopped on its own at the joint limit set in the firmware, but I only
let it get that far once or twice, to see whether it would. After that I slowly started triggering the runaway on purpose so I could
diagnose it.

The serial trace mode I had added the day before logs every line sent to and received from the
arm, with timestamps and the name of the thread that read it. The trace showed what happened at 18:06:20.890 on
2026-10-28: a J1 jog **start** was written to the robot **after** its own **stop**. The firmware got
"start" with nothing left to stop it, and J1 drove from −27° to −67°.

<figure>
  <img src="{{ '/assets/images/diagram-two-paths.png' | relative_url }}" alt="START goes through a worker thread, a serial lock and a wait for the GUI thread; STOP takes a direct shortcut from the GUI thread, so under rapid input STOP reaches the robot before its own START">
  <figcaption>START and STOP reach the robot by different routes, and only START can be delayed.
  Under rapid input, the STOP overtakes its own START.</figcaption>
</figure>

## The fix: a keep-alive deadman

The old protocol kept moving until something told it to stop, so one lost or late message could
leave the arm running. I changed it so the arm moves only while it keeps hearing "still holding."

- While you hold a jog, the app sends a keep-alive every **100 ms**.
- If the firmware hears no keep-alive for **300 ms**, it stops the arm by itself. Any other message
  also stops it.
- Each jog ends with exactly one reply, and a tap always moves a small minimum distance.
- On the app side, one thread owns all jog traffic. It sends keep-alives only while the latest
  input is less than **0.25 s** old, so a frozen app or a dropped controller stops the arm too.
- The app checks the firmware version and refuses to live-jog on firmware older than 8.1.

<figure>
  <img src="{{ '/assets/images/diagram-deadman.png' | relative_url }}" alt="Timeline: during a normal hold, keep-alives arrive every 100 ms and the arm stops 300 ms after they end; if the program freezes or the cable is unplugged, the arm stops 300 ms later even though the stick is still held">
  <figcaption>The arm stops 300 ms after the keep-alives stop, whatever the reason.</figcaption>
</figure>

On the arm, the new jog passed these checks: on-screen buttons; Xbox joint, Cartesian and tool jogs;
a stress test; E-stop in the middle of a jog; and unplugging USB or going offline during a jog.
N taps forward and N taps back return a joint to within one motor step.

One gap remains: if the Xbox controller is switched off mid-jog, the arm keeps moving briefly
until Bluetooth reports the disconnect.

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

None of the 167 automated tests touch the real arm. The serial tests run against fake firmware on
a pseudo-terminal. Before changing anything, I recorded exactly what the old code sent and
received, and the new serial layer had to match it byte for byte. The runaway jog is one of the
tests now: it replays the bad message order against the fake firmware.

Once the tests passed, I worked through a checklist on the powered arm and logged the results. The
arm still found things the fake firmware couldn't: the speed bug, the stale encoders and the stall
at 100 %. The serial trace, which logs every line with timestamps and the thread that read it, is
how I tracked down each one.

I built the software changes with Claude Code, an AI coding assistant, working from a written
design to a step-by-step plan to test-driven code. I ran every hardware test on the arm myself.

## Where it stands

<figure>
  <img src="{{ '/assets/images/pick-and-place.jpg' | relative_url }}" alt="The arm on a lab bench, running its pick-and-place program" style="max-height: 480px;">
  <figcaption>The arm running its pick-and-place program.</figcaption>
</figure>

The arm now calibrates on all six axes, jogs smoothly from an Xbox controller on Linux, and runs a
full pick-and-place program.

If I did it again, I'd break the manual into sections and organize everything before starting. I
think that would have saved me 10+ hours.

I want students to take the arm further, by adding features or measuring its pose repeatability.
Planned next steps:

- A repeatability test against Annin's 0.25 mm spec, using a simplified ISO 9283 method: five
  poses, 30 cycles, then one added variable (speed).
- Adoption by Physics or Pre-engineering, or for automating repetitive experiments.
- Vision teleoperation.
- A second arm from the spare parts on hand.
