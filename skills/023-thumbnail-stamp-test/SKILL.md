---
name: thumbnail-stamp-test
description: Thumbnail Stamp Test — viral video system skill 23/110, domain 03-packaging. Use in pre-video pipeline stage 03-packaging.
---

# 023 — Thumbnail Stamp Test

**Domain:** 03-packaging · **Pipeline stage:** see PIPELINE.md

## Essence (الزتونة)
If unreadable at 120px it does not exist in feed.

## Rule
Test 168px, grayscale, 120px stamp; <=3 elements, 0-4 words.

## Gate / Metric
Gate: all three tests pass

## How to apply
1. Declare this skill's output in the video brief before scripting/rendering.
2. Produce the artefact named in the gate (sheet, test, timestamp, or metric).
3. If the gate fails, fix this variable only — do not compensate elsewhere.

## Failure mode
Skipping this skill silently: the video may still render, but the seed/retention/share mechanism it protects is unmeasured and usually broken.

## Evidence label
(b) Practitioner + platform-source synthesis from research/ (100 videos, 100 books, 100 courses catalogues). Not a controlled experiment; validate on channel data (VVSA, APV, shares/saves per engaged view) and append lessons.

## Existing skill integration (no duplication)
Canonical implementation already lives in `viral-thumbnails` — this entry is the pipeline slot/gate that invokes it. Do not fork its rules here.
