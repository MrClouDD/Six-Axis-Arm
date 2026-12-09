---
title: Earlier robots
nav_order: 2.5
layout: showcase
permalink: /earlier-robots/
---

# Earlier robots

I always wanted to get into robotics. Two robots came before the arm.

## Runt Rover

My first robot was a Whippersnapper Runt Rover kit. I built it over about two weeks in summer 2025,
with my own additions (motor drivers, an Arduino Nano and a Raspberry Pi), and coded it to move with
my controller. That was more of a toy. I realized it had limited movement and limited feasibility.

<figure>
  <img src="{{ '/assets/images/rover.jpg' | relative_url }}" alt="The Runt Rover on a desk, with a Raspberry Pi, motor drivers and a camera mounted on top">
</figure>

## Self-balancing robot

In the spring 2026 semester, under Dr. Erickson, I built a self-balancing robot from a
[Makeblock mBot Ultimate](https://www.makeblock.com/pages/mbot-ultimate-robotics-kit) kit and wrote
its PID controller myself in C++. I didn't understand the physics, and the student who worked on it the
semester before me couldn't get it to work. I had to learn by feel how each PID constant affected
the robot. Eventually I made the built-in filter stronger and overvolted the motors so it would catch
itself fast enough. It took months of work to get it balancing.

<figure>
  <video src="{{ '/assets/video/balancer-1.mp4' | relative_url }}" poster="{{ '/assets/video/balancer-1-poster.jpg' | relative_url }}" controls muted playsinline loop preload="none" aria-label="The self-balancing robot holding itself upright on two wheels"></video>
  <figcaption>Holding itself upright.</figcaption>
</figure>

<figure>
  <video src="{{ '/assets/video/balancer-2.mp4' | relative_url }}" poster="{{ '/assets/video/balancer-2-poster.jpg' | relative_url }}" controls muted playsinline loop preload="none" aria-label="The self-balancing robot driving across a carpet while staying upright"></video>
  <figcaption>Perfectly balancing on its own.</figcaption>
</figure>

## Then the arm

After the balancing robot, Dr. Erickson and I set up a STEC 4500 undergraduate research project for
me to build a six-axis robot arm. [Read about the arm →]({{ '/arm/' | relative_url }})
