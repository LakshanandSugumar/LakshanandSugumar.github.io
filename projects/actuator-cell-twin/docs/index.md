---
title: "Actuator Cell Twin: virtual commissioning of a humanoid joint assembly and test cell"
description: "A digital twin of a cell that assembles and tests rotary joint actuators for a humanoid robot. The Structured Text PLC program runs against a plant simulation, publishes over OPC UA and is operated from a web HMI; 52 automated tests commission it before hardware exists."
hide:
  - navigation
  - toc
---

<div class="hero" markdown>
<p class="eyebrow">Independent project · Industrial automation and virtual commissioning · Dec 2026</p>

# Actuator Cell Twin

<p class="pitch">A cell that builds and tests robot joint actuators, commissioned entirely in simulation. The real PLC program runs scan by scan against a plant model of the robot, presses, camera, nutrunner and end-of-line tester, so sequences, safety functions and fault handling are tested before any hardware is bought.</p>
<p class="meta">Generic equipment and publicly described processes; all numbers are illustrative. Reuses the Structured Text compiler and safety blocks from my <a href="https://lakshanandsugumar.github.io/projects/siemens-production-cell/">production cell</a> and the motor knowledge from my <a href="https://lakshanandsugumar.github.io/projects/actuator-foc-testbed/">actuator testbed</a>.</p>
<p class="tag-row"><span>IEC 61131-3 ST</span><span>PackML</span><span>OPC UA</span><span>Functional safety</span><span>Collaborative SSM</span><span>Machine vision</span><span>Traceability / MES</span><span>Python</span><span>pytest</span></p>

[How it works](how-it-works.md){ .md-button .md-button--primary } [Results](results.md){ .md-button } [GitHub](https://github.com/LakshanandSugumar/humanoid-actuator-cell-twin){ .md-button }
</div>

<div class="lp-media" markdown>
<video controls preload="metadata" poster="img/hmi_poster.jpg" style="max-width:100%"><source src="img/demo.mp4" type="video/mp4"></video>
<p class="cap">3-minute demo on the operator HMI: a production cycle, a person walking up to the robot (speed and separation monitoring), an injected cover-vacuum fault and its recovery, a bad part through the reject and rework lane, a traceability lookup and an E-stop.</p>
</div>

<div class="stat-row">
  <div class="stat"><span class="num">19 s</span><span class="label">Average cycle (18 s ideal, robot-bound), about 190 joints per hour</span></div>
  <div class="stat"><span class="num">52</span><span class="label">Automated commissioning tests: safety, sequences, faults, process checks, OPC UA</span></div>
  <div class="stat"><span class="num">9</span><span class="label">Bugs caught in simulation, including a stall after 40 parts and vision escapes</span></div>
  <div class="stat"><span class="num">~45 h</span><span class="label">Estimated line time saved vs. finding them on site</span></div>
</div>

## The cell

A 6-position rotary dial served by one 6-axis robot with a force/torque sensor. Each joint actuator (brushless motor + 9:1 planetary stage, output bearing, shaft seal, cover with six screws) gets a serial number at the first station and a full record by the last.

| Pos | Station | Checks |
|---|---|---|
| Infeed | Drawer with kitted trays, rework re-entry nest | part present, orientation |
| P1 | Robot loads housing, reads the DMC, checks in with the MES | serial, route |
| P2 | Robot inserts the motor (spiral search), press-fits bearing and seal | force-displacement windows |
| P3 | Camera | bearing offset in mm, seal present / inverted / offset |
| P4 | Cover placer + nutrunner, 6 screws | torque and angle per screw |
| P5 | End-of-line motor test | torque ripple, backlash, current, temperature rise, Kt |
| P6 | Unload | good outfeed or reject / rework lane |

## Architecture

![Plant simulation, soft PLC, OPC UA server, web HMI and MES](img/architecture.svg)

The same PLC program would run on a real controller: only the generated I/O mapping changes. The HMI talks to the cell only over OPC UA and may write only HMI tags, as on a real line.

## Safety

Two E-stops and two interlocked doors (dual channel, restart interlock); a light curtain at the tray opening that only trips the cell when there is a hazard behind it; a laser scanner for collaborative operation, with speed and separation monitoring (warning field: safely limited speed; protective field: protective stop with automatic restart); contactor monitoring; and a plausibility check that the robot really slows down and stops. Every function has its own test.

[How it works](how-it-works.md){ .md-button .md-button--primary } [Results and bugs caught](results.md){ .md-button } [Code on GitHub](https://github.com/LakshanandSugumar/humanoid-actuator-cell-twin){ .md-button }
