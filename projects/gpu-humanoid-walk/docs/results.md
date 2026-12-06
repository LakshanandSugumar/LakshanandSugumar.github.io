---
title: Results
description: "Benchmarks and training results for the GPU humanoid walker on an RTX 4070 laptop: JAX vs MuJoCo Warp throughput, four training runs, walking tests and push-recovery statistics."
---

# Results

All runs on an ASUS ROG Zephyrus G14 with an RTX 4070 Laptop GPU (8 GB) on Fedora Linux.

## Simulation speed

Env steps per second (one env step = 20 ms of robot time = 5 physics steps):

| Parallel robots | JAX backend | Warp backend | Warp speedup |
|---|---|---|---|
| 256 | 37,726 | 104,044 | 2.8x |
| 1,024 | 97,709 | 321,287 | 3.3x |
| 4,096 | 119,765 | 629,504 | 5.3x |
| 8,192 | 104,988 | 699,469 | 6.7x |

For comparison, the same code on a 4-core cloud CPU ran about 2,500 env steps per second.

## Four training runs

| Run | Setup | Steps | Time | Velocity tracking (0-1) |
|---|---|---|---|---|
| 1 | baseline, JAX, kicks up to 0.5 m/s every 5 s | 100M | 21.0 min | 0.84 |
| 2 | robust, JAX, kicks up to 1.0 m/s every 3 s | 300M | 54.4 min | 0.77 (under the harder kicks) |
| 3 | baseline repeated with another seed | 100M | 20.3 min | 0.84 |
| 4 | baseline on the Warp backend | 100M | 7.8 min | 0.84 |

![Learning curves of the baseline run](img/gpu_curves.png)

Learning curves for the other runs: [robust](img/gpu2_robust_curves.png) · [second seed](img/gpu3_seed1_curves.png) · [Warp](img/gpu4_warp_curves.png)

## Walking tests

10 s per command, pushes off, final policies:

| Command | Measured | Falls |
|---|---|---|
| forward 1.0 m/s | 0.92 m/s, 9.1 m | 0 |
| backward 0.3 m/s | -0.31 m/s | 0 |
| walk 0.5 m/s while turning 0.6 rad/s | 0.53-0.55 rad/s | 0 of 256 robots |
| sidestep 0.25 m/s | 0.23 m/s | 0-1 of 256 robots |

Runs 2-4 also had no falls in the same tests with pushes switched on.

## Push recovery

Share of robots that fell within 10 s while kicked every 3 s (5 commands x 256 robots per cell):

| Max kick | Run 1 | Run 2 (robust) | Run 3 | Run 4 |
|---|---|---|---|---|
| 0.5 m/s | 0% | 0.1% | 1.7% | 1.6% |
| 1.0 m/s | 27.3% | **1.3%** | 29.8% | 35.3% |
| 1.5 m/s | 73.7% | **15.5%** | 74.5% | 79.6% |

Videos: [robust policy tour](img/gpu2_robust_tour.mp4) · [baseline tour](img/gpu_tour.mp4)

### Single-kick benchmark

Each robot gets one horizontal kick after 2 s of standing or walking at 0.5 m/s, then is watched for 4 s:
8 directions x 10 kick sizes (0.25-3 m/s), 32 robots per cell, 5,120 episodes per policy.

| Policy | Mean largest kick survived (standing) | Walking 0.5 m/s | Fall rate at 1.5 m/s (walking) |
|---|---:|---:|---:|
| Run 1 (standard pushes) | 0.84 m/s | 0.84 m/s | 65% |
| Run 2 (robust pushes) | **1.59 m/s** | **1.66 m/s** | **1%** |

![Largest kick survived by direction](img/push_polar.png)

<video src="img/push_side_by_side.mp4" controls muted playsinline width="100%"></video>
<p class="cap">Same start, same 0.5 m/s walk, same 1.5 m/s sideways kick at t = 2 s. Left: Run 1 falls (frame held and dimmed). Right: Run 2 keeps walking. One trial, the first seed where the outcomes differed; the table above is the real comparison.</p>

## Limits

- Pushes and the robot model are the only randomisation; there is no terrain, friction or mass randomisation yet, and no real robot to transfer to.
- The policy sees its own body velocity, which a real robot would have to estimate.
- In the long run the policy's exploration noise grew after 50M steps, so the best checkpoint came at 214M of 300M steps. That noise is now capped.
