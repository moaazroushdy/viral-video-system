---
name: packaging-before-render
description: Packaging Before Render — viral video system skill 21/110, domain 03-packaging. Use in pre-video pipeline stage 03-packaging.
---

# 021 — Packaging Before Render

**Domain:** 03-packaging · **Pipeline stage:** see PIPELINE.md

## Essence (الزتونة)
Title/thumbnail/Frame0 decide the click/stay before craft matters.

## Rule
Lock packaging before rendering; render serves packaging.

## Gate / Metric
Gate: packaging sheet approved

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
