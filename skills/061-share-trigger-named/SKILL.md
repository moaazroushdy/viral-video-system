---
name: share-trigger-named
description: Named Share Trigger — viral video system skill 61/110, domain 07-psychology. Use in pre-video pipeline stage 07-psychology.
---

# 061 — Named Share Trigger

**Domain:** 07-psychology · **Pipeline stage:** see PIPELINE.md

## Essence (الزتونة)
People share to a specific person, not to everyone.

## Rule
Name recipient: send to your father who...

## Gate / Metric
Metric: shares per engaged

## How to apply
1. Declare this skill's output in the video brief before scripting/rendering.
2. Produce the artefact named in the gate (sheet, test, timestamp, or metric).
3. If the gate fails, fix this variable only — do not compensate elsewhere.

## Failure mode
Skipping this skill silently: the video may still render, but the seed/retention/share mechanism it protects is unmeasured and usually broken.

## Evidence label
(b) Practitioner + platform-source synthesis from research/ (100 videos, 100 books, 100 courses catalogues). Not a controlled experiment; validate on channel data (VVSA, APV, shares/saves per engaged view) and append lessons.

## V2 Upgrade (2026-12-18, second 100/100/100)
STEPPS score (Berger/Wharton): Social currency, Triggers, Emotion, Public, Practical value, Stories. Duhigg cue-routine-reward + Fogg B=MAP for returning habit. Nomination/imitation act designed (Ice Bucket).

**Gate add: STEPPS >=3 present; copy/nominate act explicit.**

Sources: research/videos-100-v2.md, books-100-v2.md, courses-100-v2.md (catalogue/essence level, evidence b).

<!-- bounded-hill-climbing:v1 -->
## Bounded Hill-Climb Contract

Core mechanics: [skills/bounded-hill-climbing/SKILL.md](../bounded-hill-climbing/SKILL.md). Apply them to **share-trigger-named** — Named Share Trigger — viral video system skill 61/110, domain 07-psychology. Use in pre-video pipeline stage 07-psychology.
- **Candidates:** generate diverse share/save/comment candidates differing by named recipient, identity signal, utility, tension, and ending trigger; screen cheaply before expensive production/judging.
- **Objective (frozen before scoring):** named-recipient shareability 35, save utility 25, comment tension 20, brand/fingerprint fit 20.
- **Hard gates:** natural language; no engagement bait that breaks trust; trigger earned by content; Arabic correct where used.
- **Evidence:** ending frame/script, named-recipient test, comment prompt read, blind pairwise; proposer and judge stay separate where feasible, with blind randomised pairwise finalists for subjective choices.
- **Budget:** micro = 3 candidates, beam 2, 1 refinement + 1 final round; standard = 5–8 screened to beam 3, max 2 refinement rounds here + max 3 final-whole rounds; deep only by explicit owner order with a written cap.
- **Refinement:** keep a diverse beam/Pareto set, change one lever at a time (declare coupled surfaces), accept only improvement above evaluator noise with no hard-gate/guardrail regression, and revert losers.
- **Stop:** target reached, 2 no-keep rounds, marginal gain inside noise/below threshold, evaluator disagreement dominates, or time/cost/render cap reached; one bounded bold jump only if budget remains.
- **Final whole:** check trigger against payoff, ending/loop, and measured share/save/comment rates; then run the repo final-whole climb before ship/publish.
- **Ledger:** record candidate, lever, evidence, score, gates, cost, keep/revert/beam decision, and next hypothesis in the repo hill-climb ledger.
- **Viral Front Gate:** before production, this skill inherits Stage 0 seed/persona, demand, one promise, packaging/opening, retention, share/save, emotion, and score/gate; no script/render before pass or logged owner override.
