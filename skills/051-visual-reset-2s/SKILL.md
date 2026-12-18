---
name: visual-reset-2s
description: Visual Reset ~2s — viral video system skill 51/110, domain 06-retention. Use in pre-video pipeline stage 06-retention.
---

# 051 — Visual Reset ~2s

**Domain:** 06-retention · **Pipeline stage:** see PIPELINE.md

## Essence (الزتونة)
State change every ~2s prevents habituation.

## Rule
Meaning/state change, not random cuts; longest still <=3s.

## Gate / Metric
Metric: measure_video cuts/stills

## How to apply
1. Declare this skill's output in the video brief before scripting/rendering.
2. Produce the artefact named in the gate (sheet, test, timestamp, or metric).
3. If the gate fails, fix this variable only — do not compensate elsewhere.

## Failure mode
Skipping this skill silently: the video may still render, but the seed/retention/share mechanism it protects is unmeasured and usually broken.

## Evidence label
(b) Practitioner + platform-source synthesis from research/ (100 videos, 100 books, 100 courses catalogues). Not a controlled experiment; validate on channel data (VVSA, APV, shares/saves per engaged view) and append lessons.
