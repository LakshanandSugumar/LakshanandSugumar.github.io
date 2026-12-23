---
title: "Humanoid Push Recovery: whole-body QP and capture-point stepping"
description: "A 1.5 m, 58 kg, 12-joint torque-controlled biped in MuJoCo that stays upright when shoved. Whole-body QP every 2 ms, ankle, hip and capture-point stepping strategies, 512 push episodes and a hardware robustness study."
hide:
  - navigation
  - toc
---

<div class="hero" markdown>
<p class="eyebrow">Independent project · Whole-body control and state estimation · Nov–Dec 2026</p>

# Humanoid Push Recovery

<p class="pitch">A torque-controlled humanoid that stays on its feet when shoved. A whole-body QP balances the robot every 2 ms, and when a push is too big for the ankles, a capture-point planner puts a foot where the robot can stop. A state estimator lets it do this from a simulated IMU, joint encoders and foot contact instead of the simulator's true state.</p>
<p class="meta">The same 1.5 m, 58 kg biped later walks with this controller in my <a href="https://lakshanandsugumar.github.io/projects/robot-test-lab/">robot test lab</a> and learns to walk on a GPU in <a href="https://lakshanandsugumar.github.io/projects/gpu-humanoid-walk/">GPU Humanoid Walk</a>.</p>
<p class="tag-row"><span>MuJoCo</span><span>Whole-body QP</span><span>Floating-base dynamics</span><span>Divergent component of motion</span><span>Capture point</span><span>Kalman filter</span><span>Python</span></p>
</div>

<div class="lp-media" markdown>
<video controls autoplay muted loop playsinline preload="metadata" poster="img/hero_ankle_vs_step_poster.jpg" style="max-width:100%"><source src="img/hero_ankle_vs_step.mp4" type="video/mp4"></video>
<p class="cap">Same robot, same 35 N·s shove from behind. Left: ankle-only balance falls. Right: the stepping controller re-plans one step in flight and stops.</p>
</div>

<div class="stat-row">
  <div class="stat"><span class="num">50 N·s</span><span class="label">Largest push from behind survived with stepping (ankles alone: 15)</span></div>
  <div class="stat"><span class="num">34.4 N·s</span><span class="label">Mean over 8 push directions with stepping (ankle only: 20.0)</span></div>
  <div class="stat"><span class="num">93%</span><span class="label">Of that push tolerance kept on its own sensor estimate (91–96% over 4 noise runs)</span></div>
  <div class="stat"><span class="num">10 ms</span><span class="label">Sensing latency tolerated; 20 ms cuts push tolerance by 60%</span></div>
</div>

## What it does

| | |
|---|---|
| **Robot** | 1.5 m, 58 kg biped, 6-DoF legs, per-joint torque limits of a quasi-direct-drive leg (80–250 Nm) |
| **Controller** | One dense QP per 2 ms tick over joint accelerations and the forces at the four corners of each sole: exact floating-base dynamics, friction pyramids, unilateral contacts, torque limits. Tasks: centre of mass, torso orientation, centroidal angular momentum, swing foot, posture |
| **Strategies** | Joint-PD baseline; ankle (DCM feedback with the CoP kept inside the feet); ankle + hip (upper-body rotation); capture-point stepping with in-flight re-planning, multi-step recovery and a closing step |
| **Test** | A constant force on the chest for 0.1 s. Score = largest impulse survived with every smaller impulse on the 5 N·s grid also survived. A fall = pelvis below 0.55 m, torso past 50°, or anything but a sole touching the floor within 4 s |

## Results

![Largest push survived by direction for each controller](img/push_polar.png)

| Controller | From behind | From front | Sideways (avg L/R) | Mean of 8 directions |
|---|---:|---:|---:|---:|
| Joint PD baseline | 20 | 5 | 20 | 15.6 N·s |
| WBC, ankle | 15 | 15 | 20 | 20.0 N·s |
| WBC, ankle + hip | 20 | 15 | 25 | 24.4 N·s |
| **WBC, capture-point stepping** | **50** | **35** | **30** | **34.4 N·s** |

- **Stepping roughly triples the forward push the ankles alone can take** (50 vs. 15 N·s, a CoM velocity jump of about 0.85 m/s), and it is never worse than the other controllers in any direction.
- **The hip strategy adds about 20%** over ankle-only. The upper body is one rigid block with no waist joint, so it can only pitch by bending both hips. That limit is in the model, not the controller.
- **The PD baseline fails from the front at 5 N·s.** Its stiff standing pose sits near the heels, so it has almost no backward margin. The whole-body controller centres the DCM and gets the same margin both ways.
- **Diagonal pushes from the front are the hardest case for stepping** (25 N·s): the first step must go backward and sideways at once, and the leg's backward reach is short.

### One recovery, step by step

![DCM and footholds during a 40 N·s push](img/step_timeseries.png)

The DCM (capture point) jumps forward during the push. The step trigger fires when it leaves the support polygon. The swing foot is sent to the predicted DCM at touchdown and re-planned every tick; after landing, the DCM is captured over the new foot and the CoM settles.

### What it would take on hardware

The stepping controller was re-run with hardware-like effects between the plant and the controller, which always keeps the nominal model.

![Robustness of the stepping controller](img/robustness.png)

| Condition | Largest forward push survived |
|---|---:|
| Nominal | 50 N·s |
| Plant 20% heavier (upper body) / 20% lighter | 50 / 35 |
| 5 / 10 / 20 ms state latency | 55 / 45 / 20 |
| 2 / 5 / 10 ms actuator torque lag | 45 / 50 / 45 |
| IMU-grade noise / 3× noise | 50 / 40 |

- **Latency is the hard limit.** 10 ms is fine; 20 ms cuts push tolerance by 60%. That sets the budget for state estimation plus the control loop on a real robot.
- **Torque lag up to 10 ms costs little**, so a current-controlled joint with a few hundred Hz of torque bandwidth is enough. That is the job of my [actuator FOC testbed](https://lakshanandsugumar.github.io/projects/actuator-foc-testbed/).
- Scores sit on a 5 N·s grid and success is not perfectly monotone in impulse, so a one-step difference (55 vs. 50) is within resolution.

## Running on sensors, not simulator truth

A real robot does not know its pelvis position and velocity. It has an IMU, joint encoders and a contact signal per foot. `balance/estimator.py` turns those into the floating-base state the whole-body controller needs: a Mahony attitude filter plus a 12-state Kalman filter (base position and velocity, both foot positions), fed by an IMU with noise and constant bias, noisy encoders and a 30 N contact threshold. In the study below the controller sees only that estimate.

<div class="lp-media" markdown>
<video controls muted loop playsinline preload="metadata" poster="img/estimator_closed_loop_poster.jpg" style="max-width:100%"><source src="img/estimator_closed_loop.mp4" type="video/mp4"></video>
<p class="cap">Same 40 N·s push from behind. Left: controller on simulator truth. Right: controller on its own IMU + leg-kinematics estimate. Both recover with one step.</p>
</div>

| Controller | State it sees | Behind | Front | Sideways (avg) | Mean of 8 |
|---|---|---:|---:|---:|---:|
| WBC, ankle | truth | 15 | 15 | 20 | 20.0 |
| WBC, ankle | estimate (1 run) | 15 | 10 | 20 | 19.4 |
| Capture-point stepping | truth | 50 | 35 | 30 | 34.4 |
| Capture-point stepping | estimate (mean of 4 runs) | 51 | 24 | 33 | 32.0 |

- **93% of the true-state push tolerance on average, 91% to 96% across four sensor-noise runs.** Pushes from behind and from the side are as good as with the true state.
- **Pushes from the front are the weak spot:** 20 N·s on three of the four runs, against 35 with the true state. That is the next thing to fix.
- **The bug that mattered.** The first version trusted the accelerometer for attitude whenever its magnitude was close to gravity. A sideways push of 4.6 m/s² changes the magnitude by only 0.9 m/s², so the push leaked in as "gravity": the attitude estimate tilted by about 1° and the velocity estimate lagged by up to 18 cm/s. Gating on the full predicted gravity vector cut that to 6 cm/s, and the closed-loop score went from 85% to 93%.
- **A unit test kept it honest.** A stricter gate scored 97%, but then a large attitude error could never recover. The final filter also accepts the accelerometer when its magnitude is within 0.25 m/s² of g, and the 93% is that final version.

![Estimator against truth during a 35 N·s push with stepping](img/estimator_eval.png)

Open loop (controller on the true state, estimator alongside), the velocity error stays under 1.5 cm/s RMS and the tilt error under 0.6° RMS in all four test episodes. Absolute x/y position and yaw drift slowly, as on any robot without vision; balance does not need them. All sensing here is simulated: nothing has run on hardware.

## More clips

<div class="grid" markdown>
<figure markdown>
<video controls muted loop playsinline preload="none" poster="img/lateral_step_poster.jpg" style="max-width:100%"><source src="img/lateral_step.mp4" type="video/mp4"></video>
<figcaption>Side push, side step</figcaption>
</figure>
<figure markdown>
<video controls muted loop playsinline preload="none" poster="img/backward_step_poster.jpg" style="max-width:100%"><source src="img/backward_step.mp4" type="video/mp4"></video>
<figcaption>Push from the front, backward step</figcaption>
</figure>
<figure markdown>
<video controls muted loop playsinline preload="none" poster="img/multi_step_poster.jpg" style="max-width:100%"><source src="img/multi_step.mp4" type="video/mp4"></video>
<figcaption>45 N·s from behind, two steps</figcaption>
</figure>
<figure markdown>
<video controls muted loop playsinline preload="none" poster="img/pd_baseline_poster.jpg" style="max-width:100%"><source src="img/pd_baseline.mp4" type="video/mp4"></video>
<figcaption>Joint-PD baseline, 25 N·s: falls</figcaption>
</figure>
</div>

## How it was built

- `balance/model.py`: the MJCF biped. `balance/wbc.py`: the QP (quadprog) over joint accelerations and four contact forces per sole. `balance/controller.py`: the four strategies, the DCM law and capture-point stepping. `balance/sim.py`: episodes, pushes and the imperfection models. `balance/estimator.py`: the state estimator and the sensor model.
- 11 unit tests (3 for the estimator); the full push grid and robustness study run in about 5 minutes on 4 CPU cores, and every figure and video on this page is regenerated from the saved results by script.
