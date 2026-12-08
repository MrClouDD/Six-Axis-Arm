---
title: Home
layout: showcase
full_width: true
nav_order: 1
description: >-
  A six-axis robot arm built by hand from Annin Robotics' open-source AR4 MK5 design,
  as a research platform for Georgia Gwinnett College.
---

<section class="hero">
  <div class="showcase-wrap hero-grid">
    {% include hero.html %}
    <div>
      <p class="hero-kicker">Robotics project · Georgia Gwinnett College</p>
      <h1>A low-cost six-axis robot arm for GGC</h1>
      <p class="hero-lede">I built a six-axis robot arm by hand from Annin Robotics' open-source AR4 MK5
      design, as a shared research platform for Georgia Gwinnett College. Then I made its controller
      jogging on Linux safer, with a keep-alive deadman.</p>
      <div class="hero-actions">
        <a class="btn btn-primary" href="{{ '/story/' | relative_url }}">Engineering story</a>
        <a class="btn btn-ghost" href="{{ '/guide/' | relative_url }}">Operating guide</a>
      </div>
    </div>
  </div>
</section>

<section class="stat-strip">
  <div class="showcase-wrap stats">
    <div><strong>~$2,000</strong><span>per arm, vs $25,000–$35,000 for a new FANUC LR Mate 200iD/4S (dealer estimate)</span></div>
    <div><strong>~100 hours</strong><span>of hand assembly</span></div>
    <div><strong>6 axes</strong><span>plus a servo gripper</span></div>
    <div><strong>167</strong><span>automated tests on the control software</span></div>
  </div>
</section>

<section class="showcase-wrap home-section">
  <h2>What I did</h2>
  <div class="cards">
    <article class="card">
      <img src="{{ '/assets/images/build-3.jpg' | relative_url }}" alt="The arm standing on the lab bench mid-build, with its belt drive exposed">
      <div class="card-body">
        <h3>Built it by hand</h3>
        <p>I assembled and commissioned all six joints, the motors, the sensors and the wiring
        harness, one joint at a time, in about 100 hours. It was my first robot build.</p>
        <a class="card-link" href="{{ '/story/' | relative_url }}#the-build">The build →</a>
      </div>
    </article>
    <article class="card">
      <img src="{{ '/assets/images/fault-j2.jpg' | relative_url }}" alt="The J2 shoulder joint">
      <div class="card-body">
        <h3>Traced faults to their hardware causes</h3>
        <p>Four faults, from a shoulder tension ring installed backwards to a wrist limit switch that
        wouldn't trigger. When five joints wouldn't calibrate, a pointer from Chris Annin led to one
        unplugged jumper that every later motor driver depends on.</p>
        <a class="card-link" href="{{ '/story/' | relative_url }}#four-hardware-faults">The four faults →</a>
      </div>
    </article>
    <article class="card">
      <img src="{{ '/assets/images/electronics-1.jpg' | relative_url }}" alt="The arm's controller board: the Teensy 4.1 and its wiring">
      <div class="card-body">
        <h3>Made controller jogging on Linux safer</h3>
        <p>I brought smooth Xbox-controller jogging to Linux, then found a timing race that let the
        arm keep turning about 40° on its own. I replaced the protocol with a keep-alive "deadman":
        the arm moves only while it keeps hearing that the stick is held.</p>
        <a class="card-link" href="{{ '/story/' | relative_url }}#the-runaway-jog">The runaway jog →</a>
      </div>
    </article>
  </div>
</section>

<section class="showcase-wrap home-section">
  <h2>About</h2>
  <div class="about">
    <img src="{{ '/assets/images/arm-side.jpg' | relative_url }}" alt="The finished arm, seen from the side">
    <div>
      <p>Ajitesh Sandhu, Department of Mathematics, Georgia Gwinnett College. Advisor: Dr. Keith
      Erickson. Presented at the 27th CREATES Conference. Funded by the STEC x500 minigrant and the
      STEC 4500 grant.</p>
      <p><a href="https://github.com/MrClouDD">GitHub</a></p>
    </div>
  </div>
</section>
