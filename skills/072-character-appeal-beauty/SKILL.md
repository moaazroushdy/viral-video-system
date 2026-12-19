---
name: character-appeal-beauty
description: Character Appeal & Beauty — viral video system skill 72/110, domain 08-visual. Use in pre-video pipeline stage 08-visual.
---

# 072 — Character Appeal & Beauty

**Domain:** 08-visual · **Pipeline stage:** see PIPELINE.md

## Essence (الزتونة)
Crude characters kill trust and stop-rate.

## Rule
Beauty avg>=8 no axis<7; generated/painted art, no kindergarten figure.

## Gate / Metric
Gate: beauty rubric

## How to apply
1. Declare this skill's output in the video brief before scripting/rendering.
2. Produce the artefact named in the gate (sheet, test, timestamp, or metric).
3. If the gate fails, fix this variable only — do not compensate elsewhere.

## Failure mode
Skipping this skill silently: the video may still render, but the seed/retention/share mechanism it protects is unmeasured and usually broken.

## Evidence label
(b) Practitioner + platform-source synthesis from research/ (100 videos, 100 books, 100 courses catalogues). Not a controlled experiment; validate on channel data (VVSA, APV, shares/saves per engaged view) and append lessons.

## Existing skill integration (no duplication)
Canonical implementation already lives in `fine-arts-character-drawing` — this entry is the pipeline slot/gate that invokes it. Do not fork its rules here.

## V2 Upgrade (2026-12-18, second 100/100/100)
Pose/silhouette reads muted before motion (CalArts/Gobelins/StoryboardArt). Format legible in 1s (Zach King/Khaby fixed shape).

**Gate add: silhouette test muted; fixed format shape recognisable 1s.**

Sources: research/videos-100-v2.md, books-100-v2.md, courses-100-v2.md (catalogue/essence level, evidence b).

## Higgsfield Workshop (owner 2026-12-18)
Story first; Elements refs + character sheet; location ~70%; shot list + motion map/previs before generation; 2s establishing then delete if drags; edit while generating; information order planned. See research/higgsfield-workshop.md.

<!-- bounded-hill-climbing:v1 -->
## Bounded Hill-Climb Contract

Core mechanics: [skills/bounded-hill-climbing/SKILL.md](../bounded-hill-climbing/SKILL.md). Apply them to **character-appeal-beauty** — Character Appeal & Beauty — viral video system skill 72/110, domain 08-visual. Use in pre-video pipeline stage 08-visual.
- **Candidates:** generate diverse art/visual candidates differing by silhouette, composition, palette, lighting, camera, pose, and motion language; screen cheaply before expensive production/judging.
- **Objective (frozen before scoring):** beauty/appeal 25, story clarity 25, character consistency 20, motion readability 15, production feasibility 15.
- **Hard gates:** no crude placeholder as final; character/style locks preserved; anatomy/hands/text checked; safe zones respected.
- **Evidence:** contact sheet, character/style lock comparison, motion strip, mobile-size review, blind pairwise; proposer and judge stay separate where feasible, with blind randomised pairwise finalists for subjective choices.
- **Budget:** micro = 3 candidates, beam 2, 1 refinement + 1 final round; standard = 5–8 screened to beam 3, max 2 refinement rounds here + max 3 final-whole rounds; deep only by explicit owner order with a written cap.
- **Refinement:** keep a diverse beam/Pareto set, change one lever at a time (declare coupled surfaces), accept only improvement above evaluator noise with no hard-gate/guardrail regression, and revert losers.
- **Stop:** target reached, 2 no-keep rounds, marginal gain inside noise/below threshold, evaluator disagreement dominates, or time/cost/render cap reached; one bounded bold jump only if budget remains.
- **Final whole:** judge art inside the timed sequence with voice, captions, and platform UI; then run the repo final-whole climb before ship/publish.
- **Ledger:** record candidate, lever, evidence, score, gates, cost, keep/revert/beam decision, and next hypothesis in the repo hill-climb ledger.
- **Viral Front Gate:** before production, this skill inherits Stage 0 seed/persona, demand, one promise, packaging/opening, retention, share/save, emotion, and score/gate; no script/render before pass or logged owner override.
