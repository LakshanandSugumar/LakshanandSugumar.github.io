"""A Duckiebot follows its lane around a Duckietown loop with a pure-pursuit controller.
Usage: xvfb-run -a python duckie.py      (needs a display; xvfb-run gives it a virtual one)
Install (Python 3.8): pip install duckietown-gym-daffy "pyglet==1.5.27" "numpy==1.23.5" "imageio[ffmpeg]"
"""
import numpy as np, imageio
from gym_duckietown.envs import DuckietownEnv
from gym_duckietown.simulator import get_right_vec

env = DuckietownEnv(map_name="loop_empty", domain_rand=False, camera_width=640, camera_height=480, max_steps=100000, seed=3)
env.reset()
frames, dist = [], 0.0
for t in range(900):
    p, tangent = env.closest_curve_point(env.cur_pos, env.cur_angle)
    look, _ = env.closest_curve_point(p + tangent * 0.3, env.cur_angle)
    v = (look - env.cur_pos) / np.linalg.norm(look - env.cur_pos)
    steer = -10 * np.dot(get_right_vec(env.cur_angle), v)
    before = env.cur_pos.copy()
    obs, r, done, info = env.step(np.array([0.6, steer]))
    dist += np.linalg.norm(env.cur_pos - before)
    if t % 2 == 0:
        frames.append(obs)
    if done:
        break
lane = env.get_lane_pos2(env.cur_pos, env.cur_angle)
print(f"steps={t+1} distance={dist:.1f} m crashed={done} final lane offset={lane.dist:.3f} m")
imageio.mimwrite("duckie.mp4", frames, fps=15)
