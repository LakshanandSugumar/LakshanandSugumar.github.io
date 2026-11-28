"""ManiSkill 3: PickCube-v1 on the CPU sim backend, solved by a scripted end-effector controller.
(The official mani_skill.examples.motionplanning solution needs mplib, which has no macOS arm64 build,
so this script plans the same approach -> grasp -> lift-to-goal sequence in Cartesian space instead.)"""
import os, numpy as np, gymnasium as gym, torch
import mani_skill, mani_skill.envs
from mani_skill.utils.wrappers.record import RecordEpisode

OUT = os.path.dirname(os.path.abspath(__file__))
env = gym.make("PickCube-v1", obs_mode="state_dict", control_mode="pd_ee_delta_pos",
               render_mode="rgb_array", sim_backend="cpu", max_episode_steps=200,
               human_render_camera_configs=dict(width=768, height=576))
env = RecordEpisode(env, output_dir=os.path.join(OUT, "rec"), save_trajectory=False, video_fps=30, info_on_video=False)
obs, _ = env.reset(seed=1)
u = env.unwrapped

def vec(t): return t.detach().cpu().numpy().reshape(-1)[:3] if torch.is_tensor(t) else np.asarray(t).reshape(-1)[:3]
def tcp(): return vec(u.agent.tcp.pose.p)
def move(target, grip, tol=0.005, max_steps=60):
    info = None
    for _ in range(max_steps):
        d = target - tcp()
        a = np.concatenate([np.clip(d * 10, -1, 1), [grip]]).astype(np.float32)
        _, _, _, _, info = env.step(a)
        if np.linalg.norm(d) < tol: break
    return info

cube = vec(u.cube.pose.p); goal = vec(u.goal_site.pose.p)
move(cube + [0, 0, 0.08], 1)          # above cube, gripper open
move(cube + [0, 0, 0.0], 1)           # descend
for _ in range(15): env.step(np.array([0, 0, 0, -1], np.float32))   # close
info = move(cube + [0, 0, 0.10], -1)  # lift
info = move(goal, -1, tol=0.003, max_steps=100)  # carry to goal
for _ in range(40): _, _, _, _, info = env.step(np.array([0, 0, 0, -1], np.float32))
success = bool(np.asarray(info["success"]).reshape(-1)[0])
dist = float(np.linalg.norm(vec(u.cube.pose.p) - goal))
env.close()
vids = sorted(f for f in os.listdir(os.path.join(OUT, "rec")) if f.endswith(".mp4"))
os.replace(os.path.join(OUT, "rec", vids[-1]), os.path.join(OUT, "video.mp4"))
line = (f"robot=Franka Panda | task=PickCube-v1 (pick cube, bring to goal) | controller=scripted pd_ee_delta_pos waypoints "
        f"(mplib motion planner unavailable on macOS arm64) | sim=ManiSkill {mani_skill.__version__} CPU backend | "
        f"success={success} (env success flag; cube-to-goal distance {dist:.4f} m, threshold 0.025 m)")
print(line); open(os.path.join(OUT, "result.txt"), "w").write(line + "\n")
