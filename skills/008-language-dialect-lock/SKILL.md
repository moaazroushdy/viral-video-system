---
name: language-dialect-lock
description: Language & Dialect Lock — viral video system skill 8/110, domain 01-seed-audience. Use in pre-video pipeline stage 01-seed-audience.
---

# 008 — Language & Dialect Lock

**Domain:** 01-seed-audience · **Pipeline stage:** see PIPELINE.md

## Essence (الزتونة)
Language mixing splits the seed and halves expansion.

## Rule
One language per video/channel lane; captions match speech.

## Gate / Metric
Gate: language declared, no mid-video switch

## How to apply
1. Declare this skill's output in the video brief before scripting/rendering.
2. Produce the artefact named in the gate (sheet, test, timestamp, or metric).
3. If the gate fails, fix this variable only — do not compensate elsewhere.

## Failure mode
Skipping this skill silently: the video may still render, but the seed/retention/share mechanism it protects is unmeasured and usually broken.

## Evidence label
(b) Practitioner + platform-source synthesis from research/ (100 videos, 100 books, 100 courses catalogues). Not a controlled experiment; validate on channel data (VVSA, APV, shares/saves per engaged view) and append lessons.
