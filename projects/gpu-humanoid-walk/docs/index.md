---
title: "GPU Humanoid Walk: thousands of robots learning to walk on one laptop GPU"
description: "A 58 kg humanoid learns velocity-commanded walking and push recovery with 2,048 copies simulated in parallel on an RTX 4070 laptop GPU. MuJoCo MJX and MuJoCo Warp physics, PPO written from scratch in JAX."
hide:
  - navigation
  - toc
---

<div class="hero" markdown>
<p class="eyebrow">Independent project · GPU simulation and reinforcement learning · Dec 2026</p>

# GPU Humanoid Walk

<p class="pitch">Thousands of copies of my humanoid learn to walk at the same time on one NVIDIA laptop GPU. The physics, the rewards, the neural network and the optimiser all run inside one compiled GPU program, so a walking gait that took an hour of CPU time to start emerging is learned in 8 minutes.</p>
<p class="meta">Same 1.5 m, 58 kg, 12-joint biped as my <a href="https://lakshanandsugumar.github.io/projects/robot-test-lab/">robot lab</a> and humanoid-balance work. There it walked with a hand-built whole-body controller; here it learns a gait end to end from a velocity command.</p>
<p class="tag-row"><span>MuJoCo MJX</span><span>MuJoCo Warp</span><span>JAX</span><span>CUDA</span><span>PPO (from scratch)</span><span>Domain randomisation</span><span>Fedora Linux</span></p>

[How it works](how-it-works.md){ .md-button .md-button--primary } [Results](results.md){ .md-button } [GitHub](https://github.com/LakshanandSugumar/gpu-humanoid-walk){ .md-button }
</div>

<div class="lp-media" markdown>
![2,048 humanoid robots on a 32 by 64 grid standing, then walking forward together, then each following its own random command.](img/crowd_2048.webp)
<p class="cap">2,048 independent simulations of the same trained policy, rendered together; each robot gets its own command. They stand for 6 s, all walk forward at 0.8 m/s, then each follows its own random speed, sidestep and turn. 4 of 2,048 fell (shown in red). Simulated in 26 s on the laptop GPU. Full video: <a href="img/crowd_2048.mp4">1080p</a>.</p>
</div>

<div class="stat-row">
  <div class="stat"><span class="num">700k</span><span class="label">Robot control steps per second on an RTX 4070 laptop (14,000x real time)</span></div>
  <div class="stat"><span class="num">7.8 min</span><span class="label">To train walking: 100M steps, 2,048 robots at once</span></div>
  <div class="stat"><span class="num">1.3%</span><span class="label">Falls under 1.0 m/s pushes after push training (was ~30%)</span></div>
  <div class="stat"><span class="num">0</span><span class="label">Falls in 10 s walking tests: forward, backward, turning, sidestep</span></div>
</div>

## What it does

The policy gets a command (walk forward up to 1 m/s, backward, sideways, turn) and the robot's own sensing: body tilt, angular and linear velocity, joint angles and speeds, its last action and a gait clock. Every 20 ms it outputs 12 joint-angle targets for PD servos on the hips, knees and ankles. Nothing about walking is scripted; the gait comes from the reward.

| | |
|---|---|
| **Robot** | 58 kg, 1.5 m biped, 12 torque-limited joints (hip yaw/roll/pitch, knee, ankle pitch/roll) |
| **Physics** | MuJoCo MJX (JAX) or MuJoCo Warp (NVIDIA Warp kernels), 250 Hz, one copy of the robot per parallel environment |
| **Learning** | PPO I wrote from scratch in JAX: rollouts, GAE, minibatch updates and observation normalisation all on the GPU |
| **Robustness** | Random kicks to the pelvis, sensor noise, randomised starting pose |
| **Hardware** | ASUS ROG Zephyrus G14, RTX 4070 Laptop GPU (8 GB), Fedora Linux |

<div class="lp-media" markdown>
![The robust policy following a scripted sequence of commands: stand, walk, run, turn, sidestep, walk backward.](img/walk.gif)
<p class="cap">One robot up close: the push-trained policy following a sequence of commands. Full tour: <a href="img/gpu2_robust_tour.mp4">video</a>.</p>
</div>

## Results

- **Speed.** One laptop GPU simulates 700,000 robot control steps (3.5 million physics steps) per second with the Warp backend, 5-7x faster than the JAX backend at large batch sizes and about 280x faster than the same code on a 4-core CPU.
- **Walking.** After 100M steps the robot tracks speed commands with a score of 0.84 out of 1, walks forward at 0.92 m/s when asked for 1.0, walks backward, turns and sidesteps, and did not fall in any 10 s test.
- **Repeatable.** A second training run with a different random seed reached the same 0.84.
- **Push recovery.** Training 3x longer against kicks up to 1.0 m/s every 3 s cut falls under those kicks from about 30% to 1.3%, and it stays up through 85% of 1.5 m/s kicks it never saw in training.
- **Debugging the Warp backend.** It crashed at first. The cause was resetting fallen robots one by one, which also tried to reset a contact buffer that Warp shares across all robots. The fix made training 2.7x faster end to end.

[All numbers, curves and the four training runs](results.md){ .md-button } [Code on GitHub](https://github.com/LakshanandSugumar/gpu-humanoid-walk){ .md-button }
