---
title: "Digital twin for virtual commissioning"
description: "A MuJoCo physics twin of the three-station cell, driven by the cell's real Structured Text PLC program over Modbus TCP. 37 commissioning tests pass; the twin found three sequence bugs before any hardware existed."
---

# Digital twin for virtual commissioning

A physics twin of this three-station cell, built in MuJoCo and driven by the cell's real PLC program over Modbus TCP, so the control logic can be commissioned before any hardware exists. The twin is the plant (Modbus TCP server) and the PLC is a client, exactly as with remote I/O. The I/O map is the cell's shared I/O list: 26 digital inputs, 17 coils and 1 input register. The IEC 61131-3 Structured Text program is loaded and scanned unchanged every 10 ms.

<div class="lp-media" markdown>
<video controls preload="metadata" poster="img/digital_twin_poster.jpg" style="max-width:100%"><source src="img/digital_twin_demo.mp4" type="video/mp4"></video>
<p class="cap">150 s real-time run over Modbus with the ST program in the loop: production, a pusher jam (alarm 103) and recovery, an E-stop and recovery, then a stop with guard-door access.</p>
</div>

<div class="stat-row">
  <div class="stat"><span class="num">37 / 37</span><span class="label">Commissioning tests pass on the current ST program</span></div>
  <div class="stat"><span class="num">~5×</span><span class="label">Real time: PLC scan and physics in lockstep on one clock</span></div>
  <div class="stat"><span class="num">3</span><span class="label">Sequence bugs found and fixed before hardware</span></div>
  <div class="stat"><span class="num">44</span><span class="label">Signals on the shared I/O list</span></div>
</div>

## The physics is real, not scripted

Parts are free rigid bodies. Belts move them by friction-limited traction, cylinders are force-limited with a pressure-dependent force, photo-eyes are ray casts, and the vacuum gripper only grips when the cup is actually on a lid. Conveyors and valves only work when the K1/K2 safety contactors are energised, and without air the cylinders go limp. Monostable valves spring back when power drops; the pick-and-place X axis holds on a closed-centre valve.

## What the tests check

| Area | What is checked |
| --- | --- |
| Start-up | No motion before the safety reset; 2 s warning horn before motion |
| Production | 150 s of mixed parts: every good part leaves with a lid, every wrong part is rejected, and PLC counters match the parts physically counted in the bins |
| E-stop | K1/K2 request drops within one scan and the contactors within 50 ms; tested at 3 points of the cycle; releasing the button alone never restarts |
| Safety faults | E-stop channel discrepancy; welded contactor caught by feedback monitoring; guard door locked while running |
| Supervision | Pusher jam, dead vision sensor, clamp jam, Z jam, vacuum leak, empty lid feeder, stuck part: each raises its own alarm and stops the belts |
| Comms | Watchdog drops all outputs 0.5 s after the PLC stops writing |

## What the twin found

1. **Uninspected parts.** Station 1's transfer step ran the infeed belt for the whole 3 s transfer, so the next part rode straight past the vision sensor uninspected, stalled at the belt joint and deadlocked the cell.
2. **Stranded part.** The first fix stopped the infeed when the vision eye cleared, but a real diffuse sensor clears after 8 cm of travel, leaving the part 25 cm short of the transfer belt (alarm 105). The final fix holds the infeed 1 s after the eye clears.
3. **Recovery after an E-stop.** A base stranded on the transfer belt later followed the next base through station 2 without a lid, and one part left uncounted (PLC counted 11, the bins held 12). Stations now remember their step through a safety stop.

It also caught a mechanical issue: an E-stop mid-place let the pick-and-place X axis spring back while Z was down, a collision. The spec now puts X on a closed-centre valve so it holds position.
