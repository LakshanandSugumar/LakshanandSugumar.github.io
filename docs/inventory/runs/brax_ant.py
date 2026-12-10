"""Train a Brax Ant to run with PPO on the GPU, then record a video of the trained policy.

    python brax_ant.py                         # 1024 envs, 30M steps, video to brax-ant.mp4
    python brax_ant.py --steps 2e5 --envs 8    # quick check

Physics is MuJoCo MJX (Brax's 'mjx' backend). Hyperparameters follow Brax's published
Ant settings, with fewer parallel environments to fit a laptop GPU. Training stops early,
keeping the latest policy, if the GPU goes above --max-temp.
"""
from __future__ import annotations

import argparse
import functools
import json
import os
import subprocess
import time

os.environ.setdefault("MUJOCO_GL", "egl")

import jax  # noqa: E402
import jax.numpy as jnp  # noqa: E402
import numpy as np  # noqa: E402
from brax import envs  # noqa: E402
from brax.training.agents.ppo import networks as ppo_networks  # noqa: E402
from brax.training.agents.ppo import train as ppo  # noqa: E402


class TooHot(Exception):
    pass


def gpu_temp() -> float:
    try:
        out = subprocess.run(["nvidia-smi", "--query-gpu=temperature.gpu", "--format=csv,noheader"],
                             capture_output=True, text=True, timeout=10).stdout
        return float(out.split()[0])
    except Exception:
        return 0.0


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--envs", type=int, default=1024)
    p.add_argument("--steps", type=float, default=30e6)
    p.add_argument("--max-temp", type=float, default=85.0)
    p.add_argument("--video", default="brax-ant.mp4")
    p.add_argument("--out", default="brax-ant-results.json")
    p.add_argument("--video-seconds", type=float, default=12.0,
                   help="length of the video (the Ant runs off the rendered floor after ~15 s)")
    a = p.parse_args()

    env = envs.get_environment("ant", backend="mjx")
    print(f"JAX {jax.__version__} on {jax.devices()[0]}  envs={a.envs}  steps={a.steps:.3g}", flush=True)

    log, latest = [], {}
    t0 = time.time()

    def progress(step, metrics):
        temp = gpu_temp()
        r = float(metrics["eval/episode_reward"])
        log.append(dict(step=int(step), reward=r, temp=temp, wall_s=time.time() - t0))
        print(f"step {int(step):>11,}  eval reward {r:9.1f}  gpu {temp:.0f} C  {time.time() - t0:6.0f} s", flush=True)
        if temp > a.max_temp:
            raise TooHot(f"GPU at {temp:.0f} C")

    def keep(_step, make_policy, params):
        latest["make_policy"], latest["params"] = make_policy, params

    train_fn = functools.partial(
        ppo.train, num_timesteps=int(a.steps), num_evals=20, reward_scaling=10, episode_length=1000,
        normalize_observations=True, action_repeat=1, unroll_length=5, num_minibatches=32,
        num_updates_per_batch=4, discounting=0.97, learning_rate=3e-4, entropy_cost=1e-2,
        num_envs=a.envs, batch_size=min(2048, a.envs * 2), seed=1,
        network_factory=ppo_networks.make_ppo_networks,
        progress_fn=progress, policy_params_fn=keep)

    stopped = None
    try:
        make_inference_fn, params, _ = train_fn(environment=env)
    except TooHot as e:
        stopped = str(e)
        print("Stopped early:", stopped, flush=True)
        make_inference_fn, params = latest["make_policy"], latest["params"]
    train_s = time.time() - t0

    # Roll out the trained policy for 500 control steps (25 s) and render it
    policy = jax.jit(make_inference_fn(params, deterministic=True))
    reset, step = jax.jit(env.reset), jax.jit(env.step)
    rng = jax.random.PRNGKey(0)
    s = reset(rng)
    states, start = [s.pipeline_state], np.asarray(s.pipeline_state.qpos[:2])
    total, fell = 0.0, False
    for _ in range(500):
        rng, k = jax.random.split(rng)
        act, _ = policy(s.obs, k)
        s = step(s, act)
        total += float(s.reward)
        states.append(s.pipeline_state)
        if float(s.done) > 0:
            fell = True
            break
    dist = float(np.linalg.norm(np.asarray(s.pipeline_state.qpos[:2]) - start))
    seconds = (len(states) - 1) * float(env.dt)

    n_video = int(a.video_seconds / float(env.dt)) + 1
    frames = env.render(states[:n_video], height=480, width=640, camera="track")  # every step: 20 fps, real time
    import imageio
    imageio.mimsave(a.video, frames, fps=int(round(1 / float(env.dt))), quality=7)
    dist_video = float(np.linalg.norm(np.asarray(states[min(n_video, len(states)) - 1].qpos[:2]) - start))
    import pickle
    with open(os.path.splitext(a.out)[0] + "-params.pkl", "wb") as f:
        pickle.dump(jax.device_get(params), f)

    res = dict(train_minutes=round(train_s / 60, 2), env_steps=log[-1]["step"] if log else 0,
               final_eval_reward=log[-1]["reward"] if log else None, max_gpu_temp=max((x["temp"] for x in log), default=None),
               stopped_early=stopped, rollout_seconds=seconds, rollout_return=total,
               distance_m=round(dist, 2), video_seconds=a.video_seconds, distance_in_video_m=round(dist_video, 2), terminated=fell, num_envs=a.envs, evals=log)
    with open(a.out, "w") as f:
        json.dump(res, f, indent=2)
    print(json.dumps({k: v for k, v in res.items() if k != "evals"}, indent=2), flush=True)


if __name__ == "__main__":
    main()
