---
title: "Robotics, Embedded and Automation Projects"
description: "Detailed project pages by Lakshanand Sugumar, robotics engineering student at Arizona State University: STM32 FOC actuator, fault-isolation research, Siemens S7-1500 cell, explainable driving planner, PCBs and more."
hide:
  - navigation
  - toc
---

<div class="hero" markdown>
<p class="eyebrow">Lakshanand Sugumar · Robotics Engineering, ASU Polytechnic · May 2027</p>

# Projects

<p class="pitch">Detailed write-ups of everything on my portfolio: firmware, PCBs, control, industrial automation and research.</p>

<p class="tag-row"><span>Embedded C</span><span>PCB design</span><span>Motor control</span><span>PLC / S7-1500</span><span>Robotics</span><span>Research</span></p>

[Portfolio](https://www.lakshanand.dev){ .md-button .md-button--primary } [LinkedIn](https://www.linkedin.com/in/lakshanand-sugumar){ .md-button }
</div>

<div class="grid cards" markdown>

-   :material-factory: **[Actuator Cell Twin](https://lakshanandsugumar.github.io/projects/actuator-cell-twin/)**

    Virtual commissioning of a humanoid joint actuator assembly and test cell: Structured Text PLC, plant sim, OPC UA, web HMI, 52 tests. Dec 2026.

-   :material-expansion-card: **[GPU Humanoid Walk](https://lakshanandsugumar.github.io/projects/gpu-humanoid-walk/)**

    2,048 humanoids learn to walk at once on one RTX 4070 laptop GPU. MuJoCo MJX / Warp, PPO from scratch in JAX, push recovery. Dec 2026.

-   :material-human: **[Humanoid Push Recovery](https://lakshanandsugumar.github.io/projects/humanoid-balance/)**

    58 kg MuJoCo biped that stays up when shoved: whole-body QP every 2 ms and capture-point stepping. 50 N·s push from behind survived; 93% of that kept running on its own IMU + leg-kinematics estimate. Nov–Dec 2026.

-   :material-message-text-outline: **[Robot Text Commands](https://lakshanandsugumar.github.io/projects/vla-text-commands/)**

    A vision-language-action robot policy follows 78% of its benchmark commands but 7% of the same commands reworded. A local LLM resolver that runs, asks or refuses fixes it with 0 wrong runs in 80 tests. Dec 2026.

-   :material-robot-outline: **[Robot Test Lab](https://lakshanandsugumar.github.io/projects/robot-test-lab/)**

    MuJoCo lab with an in-browser [makerspace](https://lakshanandsugumar.github.io/projects/robot-test-lab/makerspace/): build a product and drop, tilt, shake, heat and discharge it. Kitchen robot 1.0 and a door-opening humanoid. Nov 2026 – now.

-   :material-engine-outline: **[Robot-Joint Actuator FOC Testbed](https://lakshanandsugumar.github.io/projects/actuator-foc-testbed/)**

    STM32G4 field-oriented control, model-based fault detection, CAN test stack. Nov 2026 – now.

-   :material-file-document-outline: **[Actuator Fault Isolation Paper](https://lakshanandsugumar.github.io/projects/actuator-fault-isolation/)**

    IEEE paper draft: telling encoder faults apart from collisions and payload changes.

-   :material-human-handsdown: **[Humanoid Fall Hazard Paper](https://lakshanandsugumar.github.io/projects/humanoid-fall-hazard/)**

    IEEE paper under review: how far a falling humanoid reaches, eight robots in MuJoCo and Isaac Sim.

-   :material-factory: **[Siemens S7-1500 Production Cell](https://lakshanandsugumar.github.io/projects/siemens-production-cell/)**

    S7-GRAPH sequences, WinCC HMI and an OPC UA OEE dashboard. Plus a MuJoCo [digital twin](https://lakshanandsugumar.github.io/projects/siemens-production-cell/digital-twin/) that runs the real PLC program. Nov 2026 – now.

-   :material-car-connected: **[ExplainDrive](https://lakshanandsugumar.github.io/projects/explaindrive/)**

    An explainable reasoning planner for automated driving, with faithfulness tests. Nov 2026.

-   :material-robot: **[R6 Recon Amphibot](https://lakshanandsugumar.github.io/projects/r6-recon-amphibot/)**

    EGR 314: three-PCB amphibious scout. Sensor + HMI subsystem lead. Spring 2026.

-   :material-robot-industrial: **[Vision-Guided 3-Axis Pick-and-Place](https://lakshanandsugumar.github.io/projects/vision-pick-and-place/)**

    EGR 456: PSoC 5LP arm with OpenCV and PID. 92.5% success. Spring 2026.

-   :material-door-open: **[IR Motion-Sensing Door Actuator](https://lakshanandsugumar.github.io/projects/ir-door-actuator/)**

    EGR 304: infrared sensing subsystem for a home door opener. Fall 2025.

-   :material-lan: **[SDCF: A Bus With No Master](https://lakshanandsugumar.github.io/projects/sdcf/)**

    Masterless, fault-tolerant RS-485 TDMA bus for industrial control. Research since 2024.

-   :material-solar-panel: **[Array Technologies Capstone](https://lakshanandsugumar.github.io/egr401-2025-f-103.github.io/)**

    EGR 401/402 Team 20: row detection add-on for solar PV trackers. Co-PM. In progress.

-   :material-earbuds-outline: **[Dual-Domain Galvanic Handoff Earbuds](https://lakshanandsugumar.github.io/projects/galvanic-handoff-earbuds/)**

    Simulation-only paper: sub-500 nA standby island and lossless audio path in a 4.2 mm stem.

-   :material-fruit-citrus: **[Orange Juice Vending Machine](https://lakshanandsugumar.github.io/projects/oj-vending-machine/)**

    Automation showcase designed to IEC 60335. Designing.

-   :material-store-search-outline: **[Laksh's Inventory](https://lakshanandsugumar.github.io/inventory/)**

    My inventory of 214 robot simulators, benchmarks, robot models, datasets and policies, including the full NVIDIA Isaac stack, with demos and download links.

-   :material-account-voice: **[Zephy](https://lakshanandsugumar.github.io/projects/zephy/)**

    My self-hosted, Jarvis-style personal assistant. Ninth upgrade.

</div>

The [EGR 314 subsystem datasheet](https://lakshanandsugumar.github.io/) stays at the root of this domain.
