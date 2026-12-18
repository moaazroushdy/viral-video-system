---
name: subtitle-burn-decision
description: Subtitle Burn Decision — viral video system skill 97/110, domain 10-editing. Use in pre-video pipeline stage 10-editing.
---

# 097 — Subtitle Burn Decision

**Domain:** 10-editing · **Pipeline stage:** see PIPELINE.md

## Essence (الزتونة)
Burned captions help muted feed, hurt if messy.

## Rule
Burn clean safe-zone captions or platform captions, decide per lane.

## Gate / Metric
Gate: muted watch

## How to apply
1. Declare this skill's output in the video brief before scripting/rendering.
2. Produce the artefact named in the gate (sheet, test, timestamp, or metric).
3. If the gate fails, fix this variable only — do not compensate elsewhere.

## Failure mode
Skipping this skill silently: the video may still render, but the seed/retention/share mechanism it protects is unmeasured and usually broken.

## Evidence label
(b) Practitioner + platform-source synthesis from research/ (100 videos, 100 books, 100 courses catalogues). Not a controlled experiment; validate on channel data (VVSA, APV, shares/saves per engaged view) and append lessons.
