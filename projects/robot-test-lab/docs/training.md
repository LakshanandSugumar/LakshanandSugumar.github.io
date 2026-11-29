---
title: "Training"
description: "Gymnasium environments, imitation learning and PPO/SAC reinforcement-learning pipelines for the lab's robots."
---

# Training

Every robot task is a Gymnasium environment that passes Gymnasium's environment checker.

| Task | Env | Method | Where |
|---|---|---|---|
| `kitchen-pick`, `kitchen-drawer` | Cartesian actions at 25 Hz | behaviour cloning (DART), or SAC | BC on any CPU in minutes; SAC on the GPU |
| `humanoid-walk` | joint-position offsets → PD at 500 Hz, policy at 50 Hz; velocity-command reward | PPO | GPU PC, many envs |
| `humanoid-door` | same body in the door scene; reward for progress, lever contact, door angle | PPO | GPU PC |

```bash
robotlab rl humanoid-walk --steps 50000000 --envs 16
robotlab rl kitchen-pick  --steps 3000000  --envs 8
tensorboard --logdir runs
```

Physics runs in one CPU worker process per environment, and the networks train on CUDA when it's there. My RTX 4070 PC is the machine for the long runs.

## A first CPU run

A 377k-step PPO run on a 4-core CPU raised the average time before the humanoid falls from 1.6 s to 9.5 s. It is learning to stay up, not to walk yet. Walking policies usually need tens of millions of steps, which is the next run.

![PPO learning curve](img/ppo_walk_cpu_curve.png)

## Why controllers first

Each robot already has a model-based controller that works: the kitchen expert and the walking/door controller. That gives demonstrations for imitation learning, a baseline every learned policy has to beat, and a check that the task is solvable in this simulator before spending GPU hours on it.
