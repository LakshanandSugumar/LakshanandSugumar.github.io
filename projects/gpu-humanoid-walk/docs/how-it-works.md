---
title: How it works
description: "How the GPU humanoid walking simulator and trainer work: functional JAX environment, vmapped MuJoCo MJX / Warp physics, gait-clock rewards, and PPO in one jitted function."
---

# How it works

## One program on the GPU

The environment is written as pure functions of a state: `reset(key) -> state` and `step(state, action) -> state`. Because nothing is hidden in Python objects, two JAX transforms turn it into a massively parallel simulator:

- `jax.vmap` runs thousands of independent robots side by side, each with its own physics state, command and random kicks.
- `jax.lax.scan` unrolls 24 control steps of every robot without returning to Python.

PPO is written the same way. One training iteration (rollout, advantage estimation, 5 epochs of minibatch updates, observation-normaliser update) is a single compiled function, so the GPU never waits for the CPU between physics and learning.

```text
for each iteration:                    # one jitted call
    rollout: scan 24 steps over 2,048 robots   (policy -> PD targets -> 5 physics steps)
    GAE with correct bootstrapping on time-outs
    5 epochs x 4 minibatches of clipped-PPO updates
```

## The robot and the task

| Observation (50 numbers) | Action (12) |
|---|---|
| gravity direction in the body frame, body angular and linear velocity, 12 joint angles and 12 joint speeds, previous action, the command (vx, vy, yaw rate), a 0.8 s gait clock (sin, cos) | joint-angle offsets from a crouched standing pose, sent to PD servos with per-joint torque limits, at 50 Hz |

Commands are resampled every 8 s: forward -0.4 to 1.0 m/s, sideways ±0.3 m/s, turning ±0.8 rad/s, and "stand still" 10% of the time. Every 5 s (3 s in the robust run) the pelvis gets a random horizontal kick.

## Rewards

| Term | Why |
|---|---|
| Velocity and yaw-rate tracking | the actual task |
| Gait clock: each foot in stance or swing at the right time, swing foot at the right height | without it PPO finds shuffling and hopping first |
| Foot slip, body tilt, bounce, height | keeps the gait clean and upright |
| Torque, joint speed, action changes | smooth, efficient motion |
| Fall penalty | the episode ends if the pelvis drops below 0.55 m or tilts past ~53° |

## Details that mattered

- **Time-outs are not falls.** Each step stores the observation before the automatic reset, so the value function bootstraps from the real next state when an episode ends on the time limit, and only a real fall zeroes it.
- **Only the soles collide.** MJX allocates contacts statically for every robot, so restricting collisions to sole-vs-floor keeps memory and time per robot small.
- **The PD hold alone falls in 1.5 s.** The ankle servos are softer than the robot's toppling stiffness, so even standing has to be learned.
- **Warp's shared contact buffer.** MuJoCo Warp keeps one contact buffer for all robots. Resetting fallen robots with an element-wise select tried to reset that shared buffer per robot and crashed. Merging resets with MuJoCo's own `Data.where`, and sizing the buffer at 8 contacts per robot, fixed it.
- **Capping exploration noise.** In the 300M-step run the policy's noise on the ankle-roll joints slowly grew after 50M steps and reward flattened. The trainer now caps it.

## Running it on a laptop GPU

The setup script installs the NVIDIA driver from RPM Fusion on Fedora, checks that the G14's GPU is switched on (Hybrid or dGPU mode, not Integrated), installs CUDA JAX and MuJoCo Warp from pip wheels, and fails loudly if JAX cannot see the GPU. Training ran in `tmux` with the laptop plugged in, on the Performance power profile, with the fans at full speed.
