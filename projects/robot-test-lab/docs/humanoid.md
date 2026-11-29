---
title: "Humanoid: walking and opening doors"
description: "A 58 kg, 18-joint humanoid that walks with a DCM planner on a whole-body QP, and opens a latched push door with its hands."
---

# Humanoid: walking and opening doors

<div class="lp-media" markdown>
![Humanoid opening a door](img/humanoid_door.gif)
</div>

## The robot

58 kg, 1.5 m, 18 torque-controlled joints: 6 per leg (hip yaw, roll, pitch, knee, ankle pitch, roll) and 3 per arm (shoulder pitch, roll, elbow). The legs and body come from my humanoid push-recovery project. The arms are new.

## Walking

1. **Footsteps.** A plan of alternating foot placements. 0.2 m steps, 0.6 s each.
2. **DCM reference.** Each step has a target point on the stance foot. The divergent component of motion (the point the robot would fall towards) is planned backwards from the last step, so it ends at rest between the feet.
3. **Tracking.** The centre-of-pressure command follows the plan, with feedback on the DCM error, kept inside the feet.
4. **Whole-body QP.** At every 2 ms tick, one quadratic program finds joint torques for the CoM, torso, swing foot, hands and posture tasks, within torque, friction and contact limits.

| Behaviour | Result |
|---|---|
| Walk 4 m straight | 21 steps, < 1 mm lateral drift, DCM error < 7.5 cm |
| Feedback gain 2.5 instead of 5 | sideways error grows every step, falls after 7 steps |
| 0.3 m steps | falls after 7 steps (needs faster steps or step adjustment) |

![Walking](img/humanoid_walk.gif)

## Opening a door

The door is 0.88 m wide and opens away from the robot. It has a weak closer and a lever handle with a return spring. The latch only releases once the lever is pressed past 26°, and it re-engages when the door shuts.

1. **Approach**: walk to 0.30 m from the door, 12 cm right of centre, away from the swinging panel.
2. **Reach**: right hand above the lever tip.
3. **Press**: push the lever down until the latch lets go.
4. **Push**: keep the lever down and push the door ajar.
5. **Through**: walk forward with both hands on the panel, the left hand nearer the hinge so the door swings away faster than the body advances. Arms come back down once the door passes 83°.

Result: latched door to the other side in 15 s, door opened to 78°.

### What made it work

- **Cap the hand's pull.** If the hand target is far away and the hand is blocked by the door, the controller asks for unlimited acceleration. The arm then pushes with full torque and the reaction knocks the robot over backwards. Capping the target error limits the push force.
- **Keep targets reachable.** Hand targets are clamped to a 0.48 m sphere around the shoulder. Otherwise the whole body leans after an out-of-reach hand.
- **Mind the lever.** At 75° the lever on the door sits exactly where the left arm passes. Walking 12 cm off-centre and pushing the door further before releasing it clears it.

```bash
robotlab humanoid walk --distance 3 --video walk.mp4
robotlab humanoid door --video door.mp4
```
