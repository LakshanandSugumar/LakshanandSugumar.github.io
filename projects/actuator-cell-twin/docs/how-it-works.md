---
title: "How it works"
description: "Architecture of the actuator cell twin: Structured Text PLC in lockstep with a plant model, MES traceability, OPC UA server and web HMI."
---

# How it works

![Architecture](img/architecture.svg)

## PLC program

Plain IEC 61131-3 Structured Text: a reduced PackML state machine (Stopped, Starting, Execute, Suspended, Stopping, Aborted), Auto and Manual modes with interlocked jogs, one step chain per station, and an alarm table with first-out display. It runs every 10 ms on my own ST compiler and runtime (about 0.26 ms per scan), in lockstep with the plant model so every test is repeatable.

**Part tracking.** Six nests move; stations stay put. The PLC keeps one record per nest and finds the nest under station *p* with `((p - 1 - DialIdx + 12) MOD 6) + 1`, so an index changes one number and copies no data. Every index is checked against the nest sensors.

**Routes.** The MES gives each serial a route as a bit mask (load, insert, bearing, seal, vision, screw, EOL). A station works only if its bit is set and not done. A NOK result cuts the rest of the route, so the part goes straight to the reject lane; three NOK in a row at one station stop the cell.

**No record, no release.** Each position has its own handshake channel to the MES (check-in, result, final). A station is not done until its result is stored, and a part does not leave until its final record is.

## Plant model

| Model | What it simulates |
|---|---|
| Robot | generic 6-axis arm, DH kinematics and IK, joint speed limits, safely limited speed, stop ramps |
| Press-fit | force-displacement curves for bearing and seal, with cocked or missing parts |
| Insertion | spiral search with the F/T sensor, jams |
| Vision | a synthetic 200 px image of the joint, measured with radial edge search and circle fits |
| Screwdriving | torque-angle curves: good, cross-thread, stripped, missing screw |
| EOL | motor + gearbox: cogging and gear-mesh ripple, backlash, winding temperature, phase imbalance, torque constant |
| Operator | walks to the drawer, loads trays, reworks rejects, refills covers |
| Faults | 15 equipment faults and per-part defects, injected from the test bench |

## Traceability

SQLite: every serial, every operation result with its measured values, rework history, alarms and state changes. The HMI looks up any serial and shows its genealogy. A reworked part re-enters with a reduced route chosen by where it failed.

## OPC UA and HMI

An OPC UA server publishes 247 PLC tags. The web HMI is an OPC UA client in a high-performance HMI style: grey by default, colour only for abnormal states. It shows the cell, state and mode, alarms, cycle time, OEE (A × P × Q), first-pass yield, per-station busy time, the live process curves and the traceability lookup.

## Commissioning tests

52 pytest tests drive the real program through the model: every safety function, start / cycle stop / run-out, reject and rework, tracking mismatch, MES offline, five equipment faults and their recovery, manual interlocks, every process check, and an OPC UA round trip. Each maps to a line of a commissioning sheet.
