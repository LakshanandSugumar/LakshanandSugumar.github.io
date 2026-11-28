"""Run a pretrained TQC policy on a panda-gym task and save a video of a successful episode.
Usage: python panda.py PandaPickAndPlace     (also PandaPush, PandaSlide, PandaStack, PandaReach)
Install: pip install panda-gym sb3-contrib huggingface_hub "imageio[ffmpeg]"
"""
import sys, imageio, numpy as np, gymnasium as gym, panda_gym  # noqa: F401
from huggingface_hub import hf_hub_download
from sb3_contrib import TQC
from sb3_contrib.common.wrappers import TimeFeatureWrapper

task = sys.argv[1] if len(sys.argv) > 1 else "PandaPickAndPlace"
path = hf_hub_download(f"sb3/tqc-{task}-v1", f"tqc-{task}-v1.zip")
env = gym.make(f"{task}-v3", render_mode="rgb_array", renderer="Tiny", render_width=640, render_height=480,
               render_target_position=[0.0, 0.0, 0.0], render_distance=1.1, render_yaw=60, render_pitch=-25)
env = TimeFeatureWrapper(env)  # the policy was trained with a time feature appended
model = TQC.load(path, device="cpu", custom_objects={"learning_rate": 0.0, "lr_schedule": lambda _: 0.0,
                                                    "replay_buffer_class": None, "replay_buffer_kwargs": {},
                                                    "observation_space": env.observation_space, "action_space": env.action_space})
clip, wins = [], 0
for ep in range(8):
    obs, _ = env.reset(seed=ep)
    frames = [env.render()]
    for _ in range(100):
        action, _ = model.predict(obs, deterministic=True)
        obs, _, terminated, truncated, info = env.step(action)
        frames.append(env.render())
        if terminated or truncated:
            break
    ok = bool(info.get("is_success"))
    wins += ok
    print(f"episode {ep}: success={ok}")
    if ok:
        clip += frames + [frames[-1]] * 10
    if len([1 for _ in clip]) > 240:
        break
imageio.mimwrite(f"{task.lower()}.mp4", clip, fps=25)
print(f"{wins} successes. Saved {task.lower()}.mp4")
