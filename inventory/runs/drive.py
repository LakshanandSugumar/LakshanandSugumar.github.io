"""Let MetaDrive's built-in IDM autopilot drive a car through a straight, a roundabout and a curve with traffic, top-down view.
Usage: python drive.py
Install: pip install metadrive-simulator "imageio[ffmpeg]"
"""
import imageio, numpy as np
from metadrive.envs import MetaDriveEnv
from metadrive.policy.idm_policy import IDMPolicy

env = MetaDriveEnv(dict(map="SOCS", traffic_density=0.08, agent_policy=IDMPolicy, use_render=False,
                        num_scenarios=5, start_seed=0, log_level=50))
for seed in range(0, 5):
    obs, _ = env.reset(seed=seed)
    frames = []
    for i in range(1500):
        obs, r, term, trunc, info = env.step([0, 0])
        if i % 2 == 0:
            frames.append(env.render(mode="topdown", window=False, screen_size=(640, 640),
                                     camera_position=None, target_agent_heading_up=True, film_size=(2000, 2000)))
        if term or trunc:
            break
    ok = bool(info.get("arrive_dest"))
    print(f"seed {seed}: reached destination={ok}, steps={i}")
    if ok:
        imageio.mimwrite("metadrive.mp4", [np.asarray(f) for f in frames], fps=25)
        break
env.close()
