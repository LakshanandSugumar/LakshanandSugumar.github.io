---
title: "Robot models (URDF and MJCF)"
description: "Both robots as URDF and MJCF files, generated from the simulation models and verified by a round-trip check."
---

# Robot models

The `models/` folder of the [repository](https://github.com/LakshanandSugumar/robot-test-lab/tree/main/models) holds both robots as files that open in ROS, Isaac Sim, PyBullet, Drake or MuJoCo.

| File | What |
|---|---|
| `humanoid.urdf`, `humanoid.xml` | humanoid, 18 joints, floating base |
| `humanoid_door_scene.xml` | humanoid with the door, wall and latch |
| `kitchen_robot_1_0.urdf` | Kitchen robot 1.0 arm and gripper; `<mimic>` couples the fingers |
| `kitchen_robot_scene.xml` | the arm in the kitchen with items, sink and drawer |

The URDFs are generated from the MuJoCo models (`python -m robotlab.export`) and checked by loading them back. The mass matches, and the forward kinematics are identical to 1e-15 m over random joint angles. That check is part of the test suite.

URDF allows only one joint per link. A body with several joints, like a 3-axis hip, therefore becomes a chain of 0.1 g links, and capsules become a cylinder plus two spheres.
