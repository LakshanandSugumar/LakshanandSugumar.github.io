"""Genesis: Franka Panda picks up a cube using IK + gripper control (Metal backend, offscreen camera)."""
import os, sys
import numpy as np
import genesis as gs

OUT = os.path.dirname(os.path.abspath(__file__))
gs.init(backend=gs.metal, logging_level="warning")

scene = gs.Scene(
    sim_options=gs.options.SimOptions(dt=0.01, substeps=4),
    rigid_options=gs.options.RigidOptions(box_box_detection=True),
    show_viewer=False,
)
scene.add_entity(gs.morphs.Plane())
cube = scene.add_entity(gs.morphs.Box(size=(0.04, 0.04, 0.04), pos=(0.65, 0.0, 0.02)))
franka = scene.add_entity(gs.morphs.MJCF(file="xml/franka_emika_panda/panda.xml"))
cam = scene.add_camera(res=(960, 640), pos=(2.0, -1.2, 1.2), lookat=(0.6, 0.0, 0.25), fov=35, GUI=False)
scene.build()

motors = np.arange(7); fingers = np.arange(7, 9)
franka.set_dofs_kp(np.array([4500, 4500, 3500, 3500, 2000, 2000, 2000, 100, 100]))
franka.set_dofs_kv(np.array([450, 450, 350, 350, 200, 200, 200, 10, 10]))
franka.set_dofs_force_range(np.array([-87]*4 + [-12]*3 + [-100]*2), np.array([87]*4 + [12]*3 + [100]*2))
ee = franka.get_link("hand")

def step(n):
    for _ in range(n):
        scene.step()

cam.start_recording(save_to_filename=os.path.join(OUT, "video.mp4"), fps=60)
franka.set_qpos(np.array([0, -0.4, 0, -2.2, 0, 1.8, 0.78, 0.04, 0.04]))
step(30)
# pre-grasp
q = franka.inverse_kinematics(link=ee, pos=np.array([0.65, 0.0, 0.25]), quat=np.array([0, 1, 0, 0]))
q[-2:] = 0.04
path = franka.plan_path(qpos_goal=q, num_waypoints=150) if hasattr(franka, "plan_path") else None
if path is not None:
    for wp in path:
        franka.control_dofs_position(wp); step(1)
else:
    franka.control_dofs_position(q); step(150)
step(40)
# reach
q = franka.inverse_kinematics(link=ee, pos=np.array([0.65, 0.0, 0.135]), quat=np.array([0, 1, 0, 0]))
franka.control_dofs_position(q[:-2], motors); step(80)
# grasp
franka.control_dofs_position(q[:-2], motors); franka.control_dofs_force(np.array([-0.6, -0.6]), fingers); step(80)
# lift
q = franka.inverse_kinematics(link=ee, pos=np.array([0.65, 0.0, 0.40]), quat=np.array([0, 1, 0, 0]))
franka.control_dofs_position(q[:-2], motors); step(180)

z = float(np.asarray(cube.get_pos().cpu() if hasattr(cube.get_pos(), "cpu") else cube.get_pos()).reshape(-1)[2])
cam.stop_recording()
success = z > 0.15
line = (f"robot=Franka Panda | task=pick and lift 4cm cube | controller=IK + PD position control, force gripper | "
        f"sim=Genesis {gs.__version__} (Metal) | success={success} (final cube height {z:.3f} m, start 0.020 m, threshold 0.15 m)")
print(line)
open(os.path.join(OUT, "result.txt"), "w").write(line + "\n")
sys.exit(0 if success else 1)
