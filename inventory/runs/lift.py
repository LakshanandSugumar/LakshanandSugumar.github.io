"""A Franka Panda lifts a cube in robosuite, driven by a simple scripted controller (no learning).
Usage: python lift.py
Install: pip install robosuite "mujoco==3.3.2" "imageio[ffmpeg]"
"""
import numpy as np, imageio, mujoco, robosuite as suite

env = suite.make("Lift", robots="Panda", has_renderer=False, has_offscreen_renderer=True, use_camera_obs=False,
                 control_freq=20, horizon=400, ignore_done=True)
cam = mujoco.Renderer(env.sim.model._model, 480, 640)
show = mujoco.MjvOption()
show.geomgroup[0] = 0          # hide collision meshes
show.sitegroup[:] = 0          # hide helper markers
view = mujoco.MjvCamera()
view.lookat[:], view.distance, view.azimuth, view.elevation = [0, 0, 0.95], 1.3, 150, -22
for seed in range(5):
    np.random.seed(seed)
    obs = env.reset()
    frames, phase, t0 = [], 0, 0
    for t in range(300):
        cube, eef = obs["cube_pos"], obs["robot0_eef_pos"]
        goal, grip = eef.copy(), -1
        if phase == 0:                      # hover above the cube
            goal = cube + [0, 0, 0.10]
            if np.linalg.norm(goal - eef) < 0.01: phase = 1
        elif phase == 1:                    # go down around it
            goal = cube + [0, 0, -0.005]
            if np.linalg.norm(goal - eef) < 0.008: phase, t0 = 2, t
        elif phase == 2:                    # close the gripper
            goal, grip = cube + [0, 0, -0.005], 1
            if t - t0 > 15: phase = 3
        else:                               # lift
            goal, grip = cube + [0, 0, 0.25], 1
        action = np.zeros(7)
        action[:3] = np.clip((goal - eef) * 12, -1, 1)
        action[-1] = grip
        obs, *_ = env.step(action)
        if t % 2 == 0:
            cam.update_scene(env.sim.data._data, camera=view, scene_option=show)
            frames.append(cam.render())
        if phase == 3 and env._check_success() and t - t0 > 45:
            break
    ok = env._check_success()
    print(f"seed {seed}: cube lifted={ok}, steps={t}")
    if ok:
        imageio.mimwrite("lift.mp4", frames + [frames[-1]] * 12, fps=20)
        break
