---
title: "Results"
description: "Cycle time, OEE, bugs caught in simulation and an estimate of the commissioning time saved by the actuator cell twin."
---

# Results

## Production

40 simulated minutes with about 10 % of parts given a process defect, and the operator agent loading trays and reworking rejects:

| KPI | Value |
|---|---|
| Ideal cycle | 18.0 s (robot-bound) |
| Average cycle | 18.9–19.1 s, about 190 parts/h |
| Availability / performance | 0.966 / 0.906 |
| OEE | about 0.79 |
| First-pass yield | about 0.90 (set by the injected defects) |

The HMI's busy bars show the robot as the bottleneck (about 17 s of each 18 s dwell); the screw and EOL stations have slack.

## Bugs caught in simulation

| Bug | How it showed up | Fix |
|---|---|---|
| Tracking arrays indexed with 0 on the first scan | PLC stopped at power-up | initialise indexes |
| Fault reset needed two presses | a fault was re-evaluated before the stations cleared it | hold the reset 300 ms |
| Screw result codes collided with alarm codes | a cross-threaded screw showed as "cover magazine empty" | separate code ranges |
| Cell stalled after 40 parts | cover magazine empty with no alarm; performance fell from 0.90 to 0.48 | starved state, alarm, operator refill |
| Alarm flood | info alarms latched until acknowledged | alarm classes, self-clearing info |
| Vision under-reported bearing offsets by ~30 % | bad parts measured in tolerance (escapes) | wider edge search, corrected bore radius; now ±0.015 mm |
| Cycle time 28 s instead of 18 s | busy bars showed the robot at 26 s | robot moves re-tuned |
| OEE performance read low after a start | dial fill counted as lost time | counters reset after fill |
| Missing seal not detected | threshold tuned on the wrong grey level | threshold from image statistics |

## Estimated time saved

An estimate, with its assumptions: 2–6 h of line time per logic bug found on site (find, fix, re-test with the line waiting), about a day per measurement bug (gauge parts, re-teach), and a day of first-pass safety function tests.

| | On site | In simulation |
|---|---|---|
| 7 logic bugs | ~25 h | fixed in the twin |
| 2 measurement bugs | ~12 h | fixed in the twin |
| Safety function first pass | ~8 h | ~5 min per test run, repeatable |
| **Total** | **~45 h** | **~1.5 h** |

The test suite does not replace witnessed safety validation on the real machine, but it means that validation confirms a working design instead of debugging one.

[Code and docs on GitHub](https://github.com/LakshanandSugumar/humanoid-actuator-cell-twin){ .md-button .md-button--primary }
