---
title: "Robot Test Lab: product testing and robot training in MuJoCo"
description: "A virtual robotics lab in MuJoCo: drop, tilt, vibration, thermal, battery and robot-handling tests for products, Kitchen robot 1.0 trained by imitation learning, and a humanoid that walks and opens doors. URDF/MJCF models and RL pipelines included."
hide:
  - navigation
  - toc
---

<div class="hero" markdown>
<p class="eyebrow">Independent project · Simulation and robot learning · Nov 2026 – now</p>

# Robot Test Lab

<p class="pitch">A virtual lab with two jobs: put products through the tests a real lab would run, and train robots. The first two robots are Kitchen robot 1.0, which clears items into the sink and opens drawers, and a humanoid that walks up to a latched door, presses the handle, pushes it open and walks through.</p>
<p class="meta">One physics engine (MuJoCo) for everything. Every product test is checked against a hand calculation, and every robot has a working controller before any learning starts.</p>
<p class="tag-row"><span>MuJoCo</span><span>Python</span><span>Whole-body QP</span><span>DCM walking</span><span>Imitation learning</span><span>PPO / SAC</span><span>URDF</span></p>

[Open the makerspace](makerspace/){ .md-button .md-button--primary } [Product tests](products.md){ .md-button } [Kitchen robot](kitchen-robot.md){ .md-button } [Humanoid](humanoid.md){ .md-button } [:fontawesome-brands-github: Source](https://github.com/LakshanandSugumar/robot-test-lab){ .md-button }
</div>

<div class="lp-media" markdown>
![The humanoid presses the lever, pushes the latched door open and walks through.](img/humanoid_door.gif)
<p class="cap">The humanoid presses the lever (the latch only lets go past 26°), pushes the door ajar, then walks through pushing it with both hands.</p>
</div>

<div class="stat-row">
  <div class="stat"><span class="num">6</span><span class="label">Product tests from one YAML spec</span></div>
  <div class="stat"><span class="num">100%</span><span class="label">Learned kitchen policy, pick-to-sink, 100 new setups</span></div>
  <div class="stat"><span class="num">15 s</span><span class="label">Humanoid: closed, latched door to the other side</span></div>
  <div class="stat"><span class="num">13</span><span class="label">Tests, including URDF round-trip checks</span></div>
</div>

!!! tip "Makerspace: a blocky lab you can walk around"
    Walk around a block-built lab in your browser. Pick a product at the workbench, or build your own, then walk up to a station and run it through the [drop tower, tilt table, shaker, thermal chamber, battery cycler and Kitchen robot 1.0's gripper](makerspace/). Change the size, mass, case, heat source or battery and retest. Then export the YAML and run the full MuJoCo tests with `robotlab test`.

## What it is

| Part | What it does |
|---|---|
| **Product tests** | A product (phone, power bank, motor-driver board, cup, ...) is one YAML file: shape, mass, materials, limits. The lab runs drop, tilt, vibration, thermal, battery and robot-handling tests and writes an HTML pass/fail report. |
| **Kitchen robot 1.0** | A 6-DoF arm with a parallel gripper on a kitchen counter. It puts a mug, apple, can or box into the sink and opens a drawer. Trained by imitation learning from a scripted expert. |
| **Humanoid** | 58 kg, 1.5 m, 18 torque-controlled joints. Walks with a DCM planner on a whole-body QP, and opens push doors with its hands. |
| **Training** | Gymnasium environments for every robot task, behaviour cloning on the CPU, PPO and SAC pipelines for the GPU. |
| **Robot models** | Both robots as URDF and MJCF files, generated and checked by loading them back. |

The two halves meet in the **handling test**: Kitchen robot 1.0 picks up the product being tested, shakes it, and reports slip and grip margin. A product spec becomes a robot task.

<div class="grid cards" markdown>

-   ![Kitchen robot 1.0 putting items in the sink](img/kitchen_pick.gif)

    **Kitchen robot 1.0**, learned policy: random item, random spot, into the sink.

-   ![Humanoid walking](img/humanoid_walk.gif)

    **Humanoid walking**: footstep plan, DCM reference, whole-body QP. 0.2 m steps every 0.6 s.

</div>

## Results so far

- **Products:** the four sample products found three real problems. The phone's battery reaches 46 °C under a sustained 5 W load (limit 45 °C). The motor-driver board's 1 m drop goes past its 300 g packaging spec (safe to 0.38 m), and the board is too wide for the gripper. The espresso cup's drop on tile exceeds its limit above 0.82 m. [Details](products.md)
- **Kitchen robot 1.0:** the learned policy succeeds on 100% of 100 unseen pick-to-sink setups and 85% of drawer openings. A second training run got 73% and 98%, so I report both. [Details](kitchen-robot.md)
- **Humanoid:** walks 4 m straight with under 1 mm of lateral drift, and goes through the latched door in 15 s. Steps longer than 0.2 m still make it fall. [Details](humanoid.md)
- **Reinforcement learning:** the pipelines train end to end. A short PPO run on a 4-core CPU raised the time before a fall from 1.6 s to 9.5 s. Learning to walk needs the long GPU runs these pipelines are set up for. [Details](training.md)

## Sample reports

Self-contained HTML reports, straight from `robotlab test all`:
[smartphone](reports/smartphone.html) · [power bank](reports/power_bank.html) · [motor-driver board](reports/motor_driver_board.html) · [espresso cup](reports/espresso_cup.html)
