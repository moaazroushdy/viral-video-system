---
name: color-script
description: Color Script — viral video system skill 74/110, domain 08-visual. Use in pre-video pipeline stage 08-visual.
---

# 074 — Color Script

**Domain:** 08-visual · **Pipeline stage:** see PIPELINE.md

## Essence (الزتونة)
Color per beat carries emotion before words.

## Rule
60-30-10, harmony, warm near/cool far, emotion palette.

## Gate / Metric
Gate: color script

## How to apply
1. Declare this skill's output in the video brief before scripting/rendering.
2. Produce the artefact named in the gate (sheet, test, timestamp, or metric).
3. If the gate fails, fix this variable only — do not compensate elsewhere.

## Failure mode
Skipping this skill silently: the video may still render, but the seed/retention/share mechanism it protects is unmeasured and usually broken.

## Evidence label
(b) Practitioner + platform-source synthesis from research/ (100 videos, 100 books, 100 courses catalogues). Not a controlled experiment; validate on channel data (VVSA, APV, shares/saves per engaged view) and append lessons.

## V2 Upgrade (2026-12-18, second 100/100/100)
Pose/silhouette reads muted before motion (CalArts/Gobelins/StoryboardArt). Format legible in 1s (Zach King/Khaby fixed shape).

**Gate add: silhouette test muted; fixed format shape recognisable 1s.**

Sources: research/videos-100-v2.md, books-100-v2.md, courses-100-v2.md (catalogue/essence level, evidence b).

## Higgsfield Workshop (owner 2026-12-18)
Story first; Elements refs + character sheet; location ~70%; shot list + motion map/previs before generation; 2s establishing then delete if drags; edit while generating; information order planned. See research/higgsfield-workshop.md.

## Owner correction 2026-12-18 — Bright appetizing explainer + channel-grade voice (HARD GATE)
Owner rejected an explainer whose frames were all black/dark: «الألوان كلها سودة مش تفتح النفس». This overrides any dark default:
- **Explainer default is bright and appetizing (تفتح النفس):** warm cream `#FFF8EC` or sky-mist `#EAF6FF` background (60%), white/pastel cards, one saturated hero + one support colour (30/10), dark ink `#14213D` text. Saturated colours are fills/icons; text uses the deep variant of the same hue (contrast >=4.5:1, large >=3:1).
- **Black/near-black background is banned as explainer identity.** Dark is allowed only for one declared peak/night beat, never the whole video, and never `#0B0B10`-style stickman identity imported into an explainer. Stickman dark identity does not transfer to explainers.
- **Measured brightness gate before delivery:** extract a contact sheet (one frame per scene); every scene background must read light (mean frame luminance clearly light, no scene dominated by near-black), grayscale still reads, 168px thumbnail hero visible, mobile 390px readable. A dark contact sheet = FAIL, re-render, do not deliver.
- **Voice = channel-grade golden announcer:** deep warm resonant male Egyptian delivery (egyptian-golden-announcer-voice + arabic-ai-voice-pronunciation + emotional-voice-storytelling), audition hardest line, selective tashkeel, numbers as spoken words, pause before verdict, pitch falls at close, -16 LUFS, no music unless ordered. Generic/default TTS (e.g. gTTS) or a flat/female default voice is a FAIL for channel explainers when golden male was the house voice. Transcribe-back + listen first 3s, peak and close.
- Proof frame in final palette + voice audition are approved/checked before full render; colour script and voice choice are declared in the brief.

<!-- bounded-hill-climbing:v1 -->
## Bounded Hill-Climb Contract

Core mechanics: [skills/bounded-hill-climbing/SKILL.md](../bounded-hill-climbing/SKILL.md). Apply them to **color-script** — Color Script — viral video system skill 74/110, domain 08-visual. Use in pre-video pipeline stage 08-visual.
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

<!-- incomplete-list-open-loop:v1 -->
## Incomplete-List Open Loop (owner order 2026-12-19)
Where a list/table/checklist genuinely fits, consider the empty-table
retention pattern (`skills/incomplete-list-open-loop/SKILL.md`): Frame 0
shows a titled incomplete table/list/scale with named rows, muted-readable
(topic + stakes + open question in 2s, presentation-opening and
process-first compatible); rows fill one by one on beats, strongest/verdict
row last, completed table held at the end. Adaptation here: verdict/evidence table fills on story beats; strongest row last.
Declare row count + fill times in the brief/plan; every promised row paid
off, no fake/padded rows, safe-zone/168px readability, SFX or deliberate
silence per row fill. Bounded hill-climb tournament on list title, row
order, fill timing; measure stayed/VVSA, APV/completion, rewatch, share/save
vs comparable work, one variable per test. Evidence: Logan Forsyth breakdown
(8.3M -> 43.9M creator-reported repost example, not controlled proof).

<!-- hook-taxonomy-mandatory:v1 -->
## Hooks Mandatory (owner order 2026-12-20)
Every video/output here MUST pass the hook gate
(`skills/hook-taxonomy-mandatory/SKILL.md`, 36 hook types:
anticipation, fake-out, danger, curiosity gap, incomplete list,
process-first, before/after, impossible number, villain, confession,
wrong-answer, countdown, comparison, shock, question, pattern
interrupt, audio/text hooks, and more). No script/render without
declared hook: types, source scene, Frame 0, 0-4 word text, first
line, first sound, open question, stakes, partial/full payoff times.
STORY LAW: open at the MOST EXCITING scene (cold open / in medias
res), withhold its outcome, then rewind/continue and return to that
scene for payoff; never setup/greeting/logo/title/definition first.
Muted 2s: topic+stakes+question. Hill-climb 5-8 hook TYPES -> beam 3
-> blind pairwise; partial payoff ~25%, re-hook 40-60%, full payoff +
callback. Adaptation here: most-exciting-scene cold open for stories; anticipation/fake-out/danger where they fit; wisdom/verdict as payoff. Truth/Arabic veto;
measure VVSA/stayed + APV/completion, predicted vs realised logged.
Evidence: Sam Foundation reel anticipation/fake-out/danger (creator
claim, lead-magnet engagement, not proof); no hook guarantees virality.
