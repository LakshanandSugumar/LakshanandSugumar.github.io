---
title: "Getting started"
description: "Install the lab and run product tests, robot demos and training."
---

# Getting started

```bash
git clone https://github.com/LakshanandSugumar/robot-test-lab
cd robot-test-lab
pip install -e ".[train,dev]"      # Python 3.10+: MuJoCo, numpy, torch, Stable-Baselines3
pytest                              # 13 tests, about 15 s
```

| Command | What it does |
|---|---|
| `robotlab test all` | every product in `products/`, HTML reports in `reports/` |
| `robotlab test products/smartphone.yaml --only drop,thermal` | a subset of tests |
| `robotlab kitchen train-bc` | imitation learning for Kitchen robot 1.0 |
| `robotlab kitchen demo --task open_drawer --video k.mp4` | watch the expert or a policy |
| `robotlab humanoid walk --distance 3 --video w.mp4` | walking |
| `robotlab humanoid door --video d.mp4` | door opening |
| `robotlab rl humanoid-walk --steps 50000000 --envs 16` | PPO on the GPU |
| `python -m robotlab.export` | regenerate the URDF/MJCF files |

Designed something in the [makerspace](makerspace/)? Its **Export YAML** button writes a product file in the same format. Drop it into `products/` and run `robotlab test products/my_product.yaml`.

## Adding things

- **A product:** copy a file in `products/`, change the shape, mass and limits, and list the tests you want.
- **A test fixture:** write `run(product) -> TestResult` in `robotlab/products/` and register it in `runner.FIXTURES`.
- **A robot task:** add a Gymnasium env next to the robot, an expert if you want imitation learning, and a reward for RL. Register it in `rl.TASKS`.
