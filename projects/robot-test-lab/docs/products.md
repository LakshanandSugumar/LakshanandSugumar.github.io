---
title: "Product tests"
description: "Drop, tilt, vibration, thermal, battery and robot-handling tests for products, each checked against a hand calculation."
---

# Product tests

A product is described in one YAML file. The tests listed under `tests:` run, and their limits come from `limits:`.

```yaml
name: Power bank 10 000 mAh
category: electronics
geometry: {shape: box, size: [0.142, 0.068, 0.016]}   # m
mass: 0.215
material: {friction: 0.5, case_stiffness: 3.0e+5}
limits: {max_shock_g: 1200}
tests:
  drop: {heights: [0.5, 1.0, 1.5], surfaces: [concrete, wood, carpet], required: {height: 1.2, surface: concrete}}
  thermal:  {...}   # heat network: nodes (C, power, max temp) and links (K/W)
  battery:  {...}   # cell model, S x P, load profile, required runtime
  handling: {}      # Kitchen robot 1.0 picks it up and shakes it
```

```bash
robotlab test products/power_bank.yaml     # -> reports/power_bank/report.html
robotlab test all --only drop,tilt
```

## The tests

| Test | Model | Checked against | Good for | Not for |
|---|---|---|---|---|
| **Drop** | rigid body; impact spring = floor and case in series; face, edge and corner first | a = v·√(k/m) for a face drop | ranking heights, floors, orientations; safe drop height | cracks, plastic deformation, local corner stress |
| **Tilt** | support tilted at 4°/s until the product slides or tips, four directions | slide at atan(μ), tip at atan(d/h) | shelf, tray and vehicle stability | rolling shapes, liquids |
| **Vibration** | product on its mount on a 2 t shaker, components (capacitor, camera) as their own spring-mass, sine dwell per frequency | 1-DOF transmissibility | resonances, keeping a band clear, component g-levels | fatigue life |
| **Thermal** | lumped heat network, implicit integration | linear steady state | junction and skin temperature, time to limit, hottest usable room | airflow, 3-D gradients |
| **Battery** | Thevenin cell, S × P pack, current or constant-power load | delivered energy vs nameplate | runtime on a duty cycle, voltage sag, brown-outs | ageing, cold |
| **Handling** | Kitchen robot 1.0, 40 N coupled gripper, rubber pads | 2μF / m(g + a) | can a robot hold it, and with what margin | soft or sticky items |

Every hand check is also a unit test, so a change that breaks the physics fails the test suite.

## Results for the sample products

| Product | Drop | Tilt | Vibration | Thermal | Battery | Handling |
|---|---|---|---|---|---|---|
| Smartphone | ✅ 702 g worst at 1.5 m (limit 1500 g) | ✅ slides at 25.6° | ✅ mount at 168 Hz, clear of 10–60 Hz | ❌ battery 46.4 °C, limit 45 °C | ✅ 8.8 h | ✅ 0.4 mm slip |
| Power bank | ✅ 537 g (limit 1200 g) | ✅ 27.9° | | ✅ usable to 31.8 °C room | ✅ 1.71 h at 18 W out | ✅ |
| Motor-driver board | ❌ 485 g at 1 m, packaging spec 300 g | | ✅ 162 Hz, capacitor ×9.5 | ✅ gate driver 79 °C in a 40 °C leg | | ❌ 80 mm, too wide |
| Espresso cup | ❌ 940 g at 0.9 m on tile, limit 900 g | ✅ 30° | | | | ✅ 2.1 mm slip |

Each failure tells you what to change: a heat spreader for the phone battery, more foam in the board's box, a wider gripper or a grab point on the board.

<div class="grid" markdown>

![Drop test of the smartphone](img/phone_drop.png)

![Thermal transient of the smartphone](img/phone_thermal.png)

![Vibration sweep of the motor-driver board](img/board_vibration.png)

![Kitchen robot handling the smartphone](img/phone_handling.png)

</div>

## What building it taught me

- **Tilt the gravity, not the table.** Tilting a platform body made a cylinder slide 3° early, an artefact of box-to-cylinder contacts. Rotating the gravity vector over a fixed floor gives the same physics with exact contacts, and lands within 1° of atan(μ).
- **A kinematic shaker doesn't shake.** A shaker table moved by setting its position passes no inertial load to what sits on it. The table is a 2 t body driven by computed force instead.
- **Two independent fingers let parts drift.** Two force-limited fingers can slide sideways together, so a held part crept 15–25 mm during the shake. Coupling them like a real single-actuator gripper brought slip under 1 mm.
