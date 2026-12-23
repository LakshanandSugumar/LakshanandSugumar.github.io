---
title: "Robot Text Commands: a VLA that only understands its own sentences"
description: "SmolVLA follows 78% of its LIBERO-Goal benchmark commands but 7% of the same commands reworded and 0% of terse ones. A local Qwen3-8B resolver with an agree-or-ask rule runs the right task for 68 of 70 reworded commands and never ran a wrong one in 80 tests."
hide:
  - navigation
  - toc
---

<div class="hero" markdown>
<p class="eyebrow">Independent project · Vision-language-action models · Dec 2026</p>

# Robot Text Commands

<p class="pitch">A vision-language-action model is meant to take plain-language commands. I measured how much it cares about the exact words: ask a robot arm to "turn on the stove" and it does it; ask it to "switch the stove on" and it almost never does. A small language model running on the same laptop now sits in front of it, maps what a person says onto the task the robot was trained for, and asks or refuses instead of guessing.</p>
<p class="tag-row"><span>SmolVLA</span><span>LeRobot</span><span>LIBERO</span><span>MuJoCo</span><span>Qwen3-8B</span><span>Ollama</span><span>Python</span></p>
</div>

<div class="lp-media" markdown>
<video controls autoplay muted loop playsinline preload="metadata" poster="img/demo_grid_poster.jpg" style="max-width:min(100%,520px);display:block;margin:0 auto"><source src="img/demo_grid.mp4" type="video/mp4"></video>
<p class="cap">Same scene, same seed, same words. Left: the command goes through the resolver and the robot runs the trained sentence. Right: the words go straight to the VLA. One episode each, as an illustration; the numbers below are over 100 episodes per wording.</p>
</div>

<div class="stat-row">
  <div class="stat"><span class="num">78%</span><span class="label">Success with the benchmark sentences (100 episodes, 95% CI 69–85%)</span></div>
  <div class="stat"><span class="num">7%</span><span class="label">Same tasks, same scenes, commands reworded (CI 3–14%)</span></div>
  <div class="stat"><span class="num">0%</span><span class="label">Terse commands like "stove on" (CI 0–4%)</span></div>
  <div class="stat"><span class="num">0 / 80</span><span class="label">Test commands where the resolver made the robot do the wrong thing</span></div>
</div>

## The wording study

SmolVLA (LeRobot 0.7.1, the LIBERO checkpoint) in the LIBERO-Goal kitchen: 10 tasks in one scene, so only the instruction says what to do. Every task ran 10 episodes with the same seeds for each wording; only the instruction string changed.

![Per-task success for the three wordings](img/wording_study.png)

Nine of the ten tasks fall to 0 or 1 success out of 10 when reworded. The one that held up best ("place the bowl up on the cabinet", 4/10) shares most of its words with the original. The policy has learned to recognise ten sentences, not to read a command.

## The resolver

Qwen3-8B, served by Ollama on the same 8 GB laptop GPU, reads the command and picks one of the ten trained tasks or says none. The robot then gets the trained sentence, so a resolved command performs like the 78% row, not the 7% one.

Running the wrong task is worse than doing nothing, so the robot only acts when two independent methods agree: the language model's pick and a plain word-overlap match. If they disagree, it asks the person to rephrase. If the model says none, or the command has a reversing word the task lacks (close, off, take out), it refuses.

| 80 test commands | Ran the right task | Asked to rephrase | **Ran the wrong task** |
|---|---|---|---|
| 70 reworded or terse versions of the tasks | 68 | 2 | **0** |
| 10 commands that are not any task ("turn off the stove", "bring me a cup of coffee") | did not run 10 | 1 | **0** |

Neither method is safe alone: word overlap runs "turn off the stove" as "turn on the stove", and the language model on its own mapped "close the middle drawer" to opening it.

## What this does not show

- The reversing-word rule was written after seeing failures on this test set and adjusted once, so 0 wrong runs is tuned on its own test set. A fresh set of commands is the real test.
- The resolver only helps with commands that already are one of the trained tasks. It makes the robot better at saying no, not at doing new things.
- Simulation only, one checkpoint, one task suite.
