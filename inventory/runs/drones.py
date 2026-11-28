"""Three Crazyflie quadrotors fly a circle in formation under PID control (gym-pybullet-drones).
Usage: python drones.py
Install: pip install "git+https://github.com/utiasDSL/gym-pybullet-drones" "imageio[ffmpeg]"   (Python 3.12+)
"""
import numpy as np, imageio, pybullet as p
from gym_pybullet_drones.envs.CtrlAviary import CtrlAviary
from gym_pybullet_drones.control.DSLPIDControl import DSLPIDControl
from gym_pybullet_drones.utils.enums import DroneModel

N, HZ, R, PERIOD, SECS = 3, 48, 0.3, 8, 10
start = np.array([[R*np.cos(i/6*2*np.pi+np.pi/2), R*np.sin(i/6*2*np.pi+np.pi/2)-R, 0.4+0.1*i] for i in range(N)])
env = CtrlAviary(drone_model=DroneModel.CF2X, num_drones=N, initial_xyzs=start, ctrl_freq=HZ, gui=False, obstacles=False)
ctrl = [DSLPIDControl(drone_model=DroneModel.CF2X) for _ in range(N)]
cid = env.getPyBulletClient()
view = p.computeViewMatrixFromYawPitchRoll([0, -0.3, 0.45], 1.1, 35, -28, 0, 2, physicsClientId=cid)
proj = p.computeProjectionMatrixFOV(55, 640/480, 0.05, 20, physicsClientId=cid)
nwp = HZ*PERIOD
wp = lambda k, j: np.array([R*np.cos((k+j*nwp/6)/nwp*2*np.pi+np.pi/2), R*np.sin((k+j*nwp/6)/nwp*2*np.pi+np.pi/2)-R, start[j, 2]])
action, frames, err = np.zeros((N, 4)), [], []
obs, _ = env.reset()
for k in range(SECS*HZ):
    obs, *_ = env.step(action)
    for j in range(N):
        target = wp(k, j)
        action[j], _, _ = ctrl[j].computeControlFromState(env.CTRL_TIMESTEP, obs[j], target_pos=target)
        if k > 2*HZ:
            x, y, z = obs[j][:3]  # distance from the circular path, not from the moving waypoint
            err.append(np.hypot(np.hypot(x, y+R)-R, z-start[j, 2]))
    if k % 2 == 0:
        img = p.getCameraImage(640, 480, view, proj, renderer=p.ER_TINY_RENDERER, physicsClientId=cid)[2]
        frames.append(np.reshape(img, (480, 640, 4))[:, :, :3].astype(np.uint8))
env.close()
mean = float(np.mean(err))
print(f"mean distance from the path after takeoff: {mean*100:.1f} cm  ->  {'success' if mean < 0.05 else 'off track'}")
imageio.mimwrite("drones.mp4", frames, fps=24)
