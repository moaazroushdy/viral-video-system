---
name: caption-rhythm
description: Caption Rhythm — viral video system skill 88/110, domain 09-audio. Use in pre-video pipeline stage 09-audio.
---

# 088 — Caption Rhythm

**Domain:** 09-audio · **Pipeline stage:** see PIPELINE.md

## Essence (الزتونة)
Captions pace reading and retention.

## Rule
<=17 chars/sec, word-synced, max 2 lines.

## Gate / Metric
Gate: caption audit

## How to apply
1. Declare this skill's output in the video brief before scripting/rendering.
2. Produce the artefact named in the gate (sheet, test, timestamp, or metric).
3. If the gate fails, fix this variable only — do not compensate elsewhere.

## Failure mode
Skipping this skill silently: the video may still render, but the seed/retention/share mechanism it protects is unmeasured and usually broken.

## Evidence label
(b) Practitioner + platform-source synthesis from research/ (100 videos, 100 books, 100 courses catalogues). Not a controlled experiment; validate on channel data (VVSA, APV, shares/saves per engaged view) and append lessons.
