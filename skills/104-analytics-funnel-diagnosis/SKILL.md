---
name: analytics-funnel-diagnosis
description: Analytics Funnel Diagnosis — viral video system skill 104/110, domain 11-publish-measure. Use in pre-video pipeline stage 11-publish-measure.
---

# 104 — Analytics Funnel Diagnosis

**Domain:** 11-publish-measure · **Pipeline stage:** see PIPELINE.md

## Essence (الزتونة)
Earliest broken stage is the fix.

## Rule
Feed->VVSA->engaged->APV->satisfaction->CTR order.

## Gate / Metric
Metric: funnel table

## How to apply
1. Declare this skill's output in the video brief before scripting/rendering.
2. Produce the artefact named in the gate (sheet, test, timestamp, or metric).
3. If the gate fails, fix this variable only — do not compensate elsewhere.

## Failure mode
Skipping this skill silently: the video may still render, but the seed/retention/share mechanism it protects is unmeasured and usually broken.

## Evidence label
(b) Practitioner + platform-source synthesis from research/ (100 videos, 100 books, 100 courses catalogues). Not a controlled experiment; validate on channel data (VVSA, APV, shares/saves per engaged view) and append lessons.

## Existing skill integration (no duplication)
Canonical implementation already lives in `shorts-stuck-diagnosis` — this entry is the pipeline slot/gate that invokes it. Do not fork its rules here.
