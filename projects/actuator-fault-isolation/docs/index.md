---
title: "Fault Detection and Isolation for PMSM Robot Joint Actuators"
description: "IEEE paper draft by Lakshanand Sugumar: isolating encoder faults from collisions and payload changes in PMSM robot joint actuators using a back-EMF voltage residual and a generalized-momentum observer. 299 of 300 faults isolated in simulation."
hide:
  - navigation
  - toc
---

<div class="hero" markdown>
<p class="eyebrow">IEEE conference paper · under review · Robot actuators · Dec 2026</p>

# Isolating Sensor Faults from Mechanical Events in Robot Joint Actuators

<p class="pitch">A model-based fault detection and isolation scheme for PMSM robot joint actuators that tells sensor faults apart from collisions and payload changes, using only signals the FOC loop already computes.</p>
<p class="meta">Lakshanand Sugumar · Arizona State University · Under review (simulation and firmware-in-the-loop results; hardware validation next)</p>
<p class="tag-row"><span>PMSM</span><span>FOC</span><span>Fault detection & isolation</span><span>Momentum observer</span><span>Back-EMF residual</span></p>

[Read the method](method.md){ .md-button .md-button--primary } [PDF draft](https://github.com/LakshanandSugumar/actuator-fdi-paper/blob/arso-2027/main.pdf){ .md-button } [:fontawesome-brands-github: View source files](https://github.com/LakshanandSugumar/actuator-fdi-paper){ .md-button }
</div>

<div class="lp-media" markdown>
![Simulated silent encoder freeze: the back-EMF residual alarms in 0.60 ms.](img/sim_encoder_freeze.png)
<p class="cap">Simulated silent encoder freeze: the back-EMF residual alarms in 0.60 ms.</p>
</div>

<div class="stat-row">
  <div class="stat"><span class="num">299 / 300</span><span class="label">Injected faults isolated correctly (sim)</span></div>
  <div class="stat"><span class="num">≤ 0.51 ms</span><span class="label">Encoder-fault detection</span></div>
  <div class="stat"><span class="num">160 / 160</span><span class="label">Faults isolated by the real firmware in the loop</span></div>
  <div class="stat"><span class="num">~3×</span><span class="label">Faster collision detection than following error</span></div>
</div>

## Abstract

Humanoid and service robots are moving into homes and workplaces, where a faulty joint is a hazard to the people around it. Safety standards prescribe safe states, but which one is safe depends on the fault: a collision with a person calls for compliance, while a failed position sensor makes any angle-based reaction, including compliance, unpredictable. A joint must therefore tell a sensor fault from a mechanical event before it reacts. The paper presents a model-based fault detection and isolation scheme for PMSM joint actuators that separates the two classes using only signals the FOC loop already computes. A back-EMF voltage residual responds to encoder faults but is structurally insensitive to load torque. A generalized-momentum observer responds to external torque but is trusted only while the voltage residual certifies the encoder. With a short angle-free voltage-pulse test, the residuals isolate encoder faults, phase open circuits, collisions and load changes, and select a class-specific reaction.

In a simulation study with up to 30% model error, the scheme isolated 299 of 300 faults with no false alarms in an hour of normal motion; encoder faults raised an alarm within 0.51 ms, and collisions were detected in a median of 2.3 ms against 7.0 ms for a following-error check. The same logic, compiled from the actuator's embedded firmware and run in the loop with a simulated drive, isolated 160 of 160 injected faults, with 12 false collision alarms and no false sensor alarms in 1 hour of normal motion. All 12 came from two fast moves outside the range used to calibrate the thresholds, which points to an acceleration-scaled threshold as the next fix. Hardware validation is the next step.

## The idea in one picture

```mermaid
flowchart TB
  F[FOC loop signals: commanded dq voltages, measured currents, encoder speed] --> RV[Back-EMF voltage residual r_v]
  F --> RM[Generalized-momentum observer r_m]
  RV -->|fires| ENC[Encoder fault → safe state]
  RV -->|quiet: encoder certified| TRUST[Trust r_m]
  TRUST --> RM
  RM -->|fires| MECH[Mechanical event]
  MECH --> PT[Short angle-free voltage-pulse test]
  PT --> C1[Collision → reflex]
  PT --> C2[Load change → adapt]
  PT --> C3[Phase open → safe state]
```

The back-EMF residual responds to encoder faults but is structurally insensitive to load torque. The momentum observer responds to external torque, but is trusted only while the voltage residual certifies the encoder. A joint that stops on every anomaly is safe but unusable; this scheme lets it pick a reaction that fits the fault.

## Contents

<div class="grid cards" markdown>

-   :material-function-variant: **[Method](method.md)**

    System model, the two residuals, discrete implementation, and fault isolation and reaction.

-   :material-chart-bell-curve: **[Simulation study](results.md)**

    Encoder freeze, collision, speed sweep, 300-trial Monte Carlo, ROC and robustness.

-   :material-scale-balance: **[Discussion](discussion.md)**

    Limitations, next steps, and how to reproduce every number.

-   :material-engine-outline: **[The testbed](https://lakshanandsugumar.github.io/projects/actuator-foc-testbed/)**

    The robot-joint FOC testbed this paper builds on.

</div>

<div class="lp-cta" markdown>
## Want to go deeper?

<p>Read the full write-up, browse the source, or see the rest of my work.</p>

[:fontawesome-brands-github: View source files](https://github.com/LakshanandSugumar/actuator-fdi-paper){ .md-button .md-button--primary } [All projects](https://lakshanandsugumar.github.io/projects/){ .md-button } [Portfolio](https://www.lakshanand.dev){ .md-button }
</div>
