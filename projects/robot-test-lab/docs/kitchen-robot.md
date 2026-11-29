---
title: "Kitchen robot 1.0"
description: "A counter-mounted 6-DoF arm with a parallel gripper that puts items in the sink and opens drawers, trained by imitation learning from a scripted expert."
---

# Kitchen robot 1.0

<div class="lp-media" markdown>
![Kitchen robot 1.0, learned policy](img/kitchen_pick.gif)
<p class="cap">Learned policy: a random item at a random spot goes into the sink.</p>
</div>

## The robot

- **Arm:** 6 DoF (yaw, shoulder, elbow, roll-pitch-roll wrist), 1.13 m to the tool point, position servos with gravity compensation, mounted at the back of the counter.
- **Gripper:** parallel fingers coupled like a single-actuator gripper. 86 mm opening, 40 N per finger, rubber pads.
- **Kitchen:** counter, sink, a drawer with a bar handle, and four items: mug, apple, can and cereal-style box.

## How it's controlled

A policy commands small tool motions at 25 Hz (dx, dy, dz, yaw, grip). A damped-least-squares IK controller turns them into joint targets. The policy sees positions only (tool, item, goal, gripper), never joint angles, so the same policy could drive a different arm with the same interface.

## Training: imitation learning

1. **Scripted expert.** A state machine over way-points: above the item, down, close, lift, carry, lower into the sink, release. It succeeds on 100% of 100 random setups. An early version folded over its own base when carrying items across. It now crosses in front of the base.
2. **Demonstrations with noise (DART).** On most episodes the robot executes the expert's action plus noise, but the label is the clean action. The policy therefore also learns how to get back on track.
3. **Behaviour cloning.** An MLP maps observation to action. The observation includes the last gripper command, which tells the policy which phase it is in.

| Task | Expert | Learned policy, run 2 (800 demos) | Run 1 (500 demos) |
|---|---|---|---|
| Item into the sink | 100% | **100%** | 73% (box 44%) |
| Open drawer ≥ 15 cm | 100% | **85%** | 98% |

Each number is from 100 unseen random setups. The two runs differ a lot, so a single training run is not a reliable number. Averaging several seeds is next.

Training on a 4-core CPU: about 2.5 min to collect 1 600 demonstrations and 3 min to train.

<div class="lp-media" markdown>
![Drawer opening](img/kitchen_drawer.gif)
<p class="cap">Opening the drawer: grasp the bar handle and pull.</p>
</div>

```bash
robotlab kitchen train-bc --demos 800 --epochs 150
robotlab kitchen demo --policy runs/kitchen_bc/policy.pt --video kitchen.mp4
robotlab rl kitchen-pick --steps 3000000 --envs 8     # SAC, on the GPU
```
