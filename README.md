# Viral Video System — نظام الفيديو الفيرال

<p align="center"><img src="tools/virality-analyzer/assets/hero.png" alt="Virality Analyzer — design and measure" width="820"></p>
<p align="center"><img src="tools/virality-analyzer/assets/pipeline.svg" alt="Animated pipeline: before gate, production, after gate" width="820"></p>

128 skills (110 viral + 10 cinema + 8 cinematography) + 14 emotion skills + complete pre-video pipeline, built from catalogues of **200 videos, 200 books, 200 courses** (v1+v2, zero overlap, verified) on making videos viral (see `research/`, with honest coverage notes — catalogue/essence level, not full watch/read/enrolment of all 600).

## Start here
1. **[PIPELINE.md](PIPELINE.md)** — 11 stages, use before every video.
2. **[SKILLS_INDEX.md](SKILLS_INDEX.md)** — all 110 skills in 11 domains.
3. **[templates/VIDEO_BRIEF.md](templates/VIDEO_BRIEF.md)** — copy per video; empty field = gate fail.

## Domains (10 skills each)
Seed/Audience · Idea/Trend · Packaging · Hook · Story · Retention · Psychology · Visual · Audio · Editing · Publish/Measure

## Core laws
- Audience is the algorithm: seed first, waves expand on stayed + completed + satisfied.
- Packaging before render; one promise, three surfaces, zero duplication.
- Process-first opening: show making/effort, result is end reward.
- No guaranteed virality: score + calibrated interval, measure, iterate one variable.
- Garbled Arabic / broken text vetoes regardless of score.

## Integration, no duplication
Where a canonical skill already exists in the owner's custom-skills (youtube-seed-audience, viral-thumbnails, retention-by-action, viral-probability-gate, arabic pronunciation, etc.), the entry here is the pipeline slot/gate invoking it — rules are not forked.

## Honesty
Evidence label (b): practitioner + platform sources. Validate on channel data: VVSA, APV, shares/saves per engaged view. Append lessons; never fake scores.

## Explainer video
`Viral_System_Explainer_AR.mp4` — Arabic explainer of this system (script/storyboard beside it).

<!-- bounded-hill-climbing:v1 -->
## Bounded Hill Climbing — every stage + final whole

Core: [skills/bounded-hill-climbing/SKILL.md](skills/bounded-hill-climbing/SKILL.md). This repo uses bounded
candidate tournaments at every meaningful stage and again on the final whole:
diverse candidates → frozen objective + hard gates → cheap screening → diverse
beam/Pareto → one-lever refinement → keep only measured improvement above noise →
ledger → final-whole climb. Micro budget = 3 candidates/beam 2/1+1 rounds.
Standard = 5–8 screened to beam 3, max 2 refinement rounds/stage + max 3 final
rounds. Deep only by explicit owner order. Stop on target, 2 no-keep rounds,
marginal gain/noise, evaluator disagreement, or cap — never very long loops.

- **Domain:** video
- **Stage map:** Stage 0 Viral Front Gate → seed/persona → demand → packaging → opening/hook → retention/story → visual/audio/edit → score → final whole → publish/measure
- **Every existing skill** carries a skill-specific Bounded Hill-Climb Contract.
- **Ledger:** `docs/hill-climb-ledger.md`.

**Stage 0 Viral Front Gate is mandatory before script/render:** seed viewer/persona,
demand evidence, one promise, packaging candidates, presentation/process opening,
hook, retention architecture, share/save/comment triggers, emotion arc, and
calibrated score/gate. No production before pass or logged owner override.

## First-Time-Right Art (owner order 2026-12-19)
Mandatory before any art/visual production in this repo: read and apply
`docs/FIRST_TIME_RIGHT_ART.md` — style bible + proof frame, 5–8 art-direction
candidates screened to beam 3, blind pairwise finalists, beauty rubric
avg>=8/no axis<7, Docker-terminal golden anchor, no full render/build before
proof frame passes, predicted-vs-owner-verdict ledger. Openings: 5–8 candidates,
muted first-2s topic+stakes+open question. Every transition declares intentional
SFX or deliberate silence with reason in the SFX ledger; QC fails missing declarations.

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

<!-- virality-analyzer-measure:v1 -->
## 🎯 Design AND Measure — يصمّم ويقيس (owner order 2026-12-19)

This repo designs the video (128 skills, 11 stages) **and measures it**
with the embedded [Virality Analyzer](tools/virality-analyzer/SKILL.md):

| Gate | When | Command | Decision |
|---|---|---|---|
| **BEFORE** (advice) | Stage 3–4, script+title ready, before render spend | `python3 -m virality analyze --script script.txt --title "..." --thumb-text "..."` | ranked fixes, one lever at a time, re-score to ≥75 |
| **AFTER** (final test) | Stage 8–9, final mp4 | `python3 -m virality analyze final.mp4 --title "..." --thumbnail thumb.png --transcript captions.srt` | ≥75 publish · 60–74 fix one lever · <60 reject · Arabic garble veto |
| **CALIBRATION** | Stage 10, 48h/7d after publish | log in `templates/CALIBRATION_LOG.md` | predicted vs real; weights change only above 500-view floor |

Proof on a real published film: BEFORE **64.1** (advice) → AFTER **74.4**
(verdict) — `tools/virality-analyzer/examples/before-after-youssef/`.
Standalone analyzer repo (with vendor sources):
https://github.com/moaazroushdy/virality-analyzer-pipeline

### بالعربي
الريبو ده مش بيصمم بس، بيقيس كمان: قبل عمايل الفيديو المحلّل يدي نصايح
مرتبة على السكربت والعنوان (رافعة واحدة كل مرة)، وبعد الرندر يختبر
الملف النهائي ويدي حكم نشر/إصلاح/رفض، وبعد النشر بنقارن التوقع
بالأرقام الحقيقية في سجل المعايرة.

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

<!-- text-placement-reel-2026-12-21 -->
## Text Placement — أماكن الكتابة (owner order 2026-12-21, reel عبدالرحمن خالد)
Mandatory at plan + QC via `skills/platform-text-safe-zones/SKILL.md` (all video repos EXCEPT explainer;
reel gave positions qualitatively, pixels = measured MASTER 1080x1920):
- TEXT HOOK at TOP: pill/banner x140-760, y300-420; 2-line hook may extend
  to y560 only if pill zone insufficient — declare which; never below eye line.
- EYE-LINE LOCK: eyes y≈640 (band y600-700, face y560-900), eye y within
  ±20px across cuts AND zoom/punch-in; zoom scales around the eye line.
- CAPTIONS lower-middle: x140-760, y990-1240, word-by-word synced.
- GREEN SAFE ZONE: MASTER x120-888, y288-1248 (below y840 x120-780).
- RED ERROR ZONE = HARD VETO / QC hard fail: top y<288, bottom y1248-1920,
  right rail x780-1080 below y840 — no text, no eyes/face-critical, no
  product-critical content there under any circumstances.
Source: https://www.facebook.com/reel/1546305397326050/ (2026-12-14 as shown).
