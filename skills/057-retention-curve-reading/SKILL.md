---
name: retention-curve-reading
description: Retention Curve Reading — viral video system skill 57/110, domain 06-retention. Use in pre-video pipeline stage 06-retention.
---

# 057 — Retention Curve Reading

**Domain:** 06-retention · **Pipeline stage:** see PIPELINE.md

## Essence (الزتونة)
Curve shape diagnoses exact broken beat.

## Rule
Read dip timestamp, fix that beat one variable.

## Gate / Metric
Metric: curve archived

## How to apply
1. Declare this skill's output in the video brief before scripting/rendering.
2. Produce the artefact named in the gate (sheet, test, timestamp, or metric).
3. If the gate fails, fix this variable only — do not compensate elsewhere.

## Failure mode
Skipping this skill silently: the video may still render, but the seed/retention/share mechanism it protects is unmeasured and usually broken.

## Evidence label
(b) Practitioner + platform-source synthesis from research/ (100 videos, 100 books, 100 courses catalogues). Not a controlled experiment; validate on channel data (VVSA, APV, shares/saves per engaged view) and append lessons.
