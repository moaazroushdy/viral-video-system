---
name: typography-safe-zones
description: Typography & Safe Zones — viral video system skill 76/110, domain 08-visual. Use in pre-video pipeline stage 08-visual.
---

# 076 — Typography & Safe Zones

**Domain:** 08-visual · **Pipeline stage:** see PIPELINE.md

## Essence (الزتونة)
Broken/misplaced text vetoes regardless of score.

## Rule
Safe box x120-888 y288-1248, captions y990-1240, word-split Arabic.

## Gate / Metric
Gate: overlay check

## How to apply
1. Declare this skill's output in the video brief before scripting/rendering.
2. Produce the artefact named in the gate (sheet, test, timestamp, or metric).
3. If the gate fails, fix this variable only — do not compensate elsewhere.

## Failure mode
Skipping this skill silently: the video may still render, but the seed/retention/share mechanism it protects is unmeasured and usually broken.

## Evidence label
(b) Practitioner + platform-source synthesis from research/ (100 videos, 100 books, 100 courses catalogues). Not a controlled experiment; validate on channel data (VVSA, APV, shares/saves per engaged view) and append lessons.

## Existing skill integration (no duplication)
Canonical implementation already lives in `platform-text-safe-zones + arabic-video-typography` — this entry is the pipeline slot/gate that invokes it. Do not fork its rules here.
