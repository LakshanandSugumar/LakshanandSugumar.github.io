---
title: "When the Humanoid Falls: The Bystander Hazard Zone"
description: "Research by Lakshanand Sugumar: simulated crash tests of humanoid robot falls from the bystander's point of view. Eight humanoid models, six scenarios, MuJoCo and NVIDIA Isaac Sim. 94% of falls reach beyond the robot's height."
hide:
  - navigation
  - toc
---

<div class="hero" markdown>
<p class="eyebrow">IEEE conference paper · under review · Humanoid safety · Dec 2026</p>

# When a Humanoid Falls, How Far Away Is Safe?

<p class="pitch">Simulated crash tests of humanoid robot falls, measured from the point of view of the person standing next to the robot: how far the body reaches, how much warning there is, and how hard the head hits.</p>
<p class="meta">Lakshanand Sugumar · Arizona State University · Under review (simulation study; the paper PDF follows after review)</p>
<p class="tag-row"><span>Humanoid robots</span><span>Fall safety</span><span>Human–robot coexistence</span><span>MuJoCo</span><span>NVIDIA Isaac Sim</span><span>Safety standards</span></p>
</div>

<div class="lp-media" markdown>
<video src="img/slip_8robots.mp4" controls muted loop playsinline style="width:100%"></video>
<p class="cap">Eight humanoid models on a slippery floor after the same size-scaled push. Amber ring: radius equal to the robot's height. Red ring: 1.5 times the height.</p>
</div>

<div class="stat-row">
  <div class="stat"><span class="num">94 %</span><span class="label">Falls that reach beyond the robot's own height (8 robots, 6 scenarios)</span></div>
  <div class="stat"><span class="num">0.67 s</span><span class="label">Median time from disturbance to first head/torso impact</span></div>
  <div class="stat"><span class="num">1.63 √(gH)</span><span class="label">Head speed at impact across robots (4–7 m/s)</span></div>
  <div class="stat"><span class="num">48 / 48</span><span class="label">Fall outcomes matched between MuJoCo and Isaac Sim</span></div>
</div>

## Abstract

Humanoid robots are moving into homes, shops and warehouses, where they share floor space with people who did not choose to stand next to a 30–90 kg machine that can fall over. Fall research has mostly asked how to protect the robot. This work asks the bystander's question: when a humanoid falls, how far does its body reach, how much warning does a person get, and how hard does it hit?

A crash-test protocol with four bystander metrics (farthest body reach, time to first upper-body impact, head speed and kinetic energy at that impact) is applied in two studies. The first uses a 58 kg, 1.5 m biped under four balance controllers and four post-fall responses (1,664 MuJoCo episodes), cross-checked in NVIDIA Isaac Sim. The second uses eight open humanoid models from 0.8 to 1.8 m, including the Unitree G1 and H1, Booster T1, Fourier N1, Apptronik Apollo and PAL TALOS, in six scenarios: push, slip, carried load, trip while walking, step edge and power loss (1,072 episodes).

Better balance raises the push a robot survives but widens the area at risk: with capture-point stepping, the 95th-percentile reach is 2.2 times the robot's height, against 1.2–1.3 times without stepping, and slips carry falls up to 2.6 times the height. A fall zone with a radius equal to the robot's height, as recently proposed for humanoid standards, was exceeded in 79% of the biped's falls and 94% of falls across the eight robots. The head reaches the floor at 4–7 m/s about two thirds of a second after the disturbance. That is the speed and timing of human falls known to injure, and less time than people need to react.

## Results

<div class="lp-media" markdown>
![Reach by scenario and head speed across eight robots](img/fig_multirobot.png)
<p class="cap">(a) Farthest reach over robot height for every fall, by scenario. (b) Head speed at impact grows with the square root of robot height across all eight models; the band is the range measured for crash-test dummies falling from standing.</p>
</div>

<div class="lp-media" markdown>
![Hazard exceedance by balance controller](img/fig_hazard_exceed.png)
<p class="cap">Probability that some part of the robot reaches beyond a given distance. A person 2 m away is outside every fall of a stiff robot but inside 72% of the falls of a robot that steps to recover.</p>
</div>

## Cross-check in NVIDIA Isaac Sim

The same push protocol was repeated in Isaac Sim 6.2 (PhysX). Both engines agreed on whether the robot fell in all 48 conditions. Mean differences were 15 ms in warning time, 0.07 m/s in head speed and 3.5 cm in reach.

<div class="lp-media" markdown>
<video src="img/isaac_fall.mp4" controls muted loop playsinline style="width:100%"></video>
<p class="cap">Isaac Sim RTX render of a 60 N·s push from behind, next to a person-sized mannequin.</p>
</div>

## Takeaways

- **Size the fall zone by the controller and the floor, not only by height.** About 1.5 times the height covers a non-stepping robot on a dry floor. A robot that steps to recover, or one on a slippery floor, needs up to 2.5 times.
- **Bystanders cannot be expected to dodge.** About 0.7 s from disturbance to impact leaves less than half a second after a person starts to react.
- **E-stop style reactions barely help.** Cutting torque, freezing or crouching lowered head speed by at most 6%. Real reductions need planned falling motions, soft covers or lighter upper bodies.

*Tools: MuJoCo 3, NVIDIA Isaac Sim 6.2, MuJoCo Menagerie robot models, Python. Comparison data from published human-fall, injury-biomechanics, proxemics and real-robot fall studies.*
