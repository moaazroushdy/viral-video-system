# Emotion Skill — Anger
- **Lighting:** hard top/side, red practical
- **Background music/sound:** percussive hits, distorted low strings (duck under dialogue; silence is a tool)
- **Facial:** brows down, jaw clench, stare
- **Body:** fists, forward lean, sharp gestures
- **Voice:** loud clipped, pitch down then spike
- **Camera:** low angle push fast, whip
- **Color:** red/orange contrast, crushed blacks
- **Prompt add-on:** "emotion anger: brows down, jaw clench, stare; fists, forward lean, sharp gestures; lighting hard top/side, red practical; color red/orange contrast, crushed blacks; camera low angle push fast, whip; sound percussive hits, distorted low strings; voice loud clipped, pitch down then spike"
- **Gate:** emotion readable muted in still frame + audible in voice-only; peak+end engineered.

<!-- bounded-hill-climbing:v1 -->
## Bounded Hill-Climb Contract

Core mechanics: [skills/bounded-hill-climbing/SKILL.md](../skills/bounded-hill-climbing/SKILL.md). Apply them to **Emotion Skill — Anger** — Emotion Skill — Anger - Lighting: hard top/side, red practical - Background music/sound: percussive hits, distorted low strings duck under dialogue; silence is a tool - Facial: brows down, jaw clench, stare - Body: fists
- **Candidates:** generate diverse edit/transition candidates differing by cut point, motion direction, sound bridge, rhythm, and information reveal; screen cheaply before expensive production/judging.
- **Objective (frozen before scoring):** comprehension 25, retention/state change 25, continuity 20, emotion 15, technical cleanliness 15.
- **Hard gates:** no still/dead gap beyond format limit; cuts on meaning/beat; no confusing camera chaos; captions/audio stay synced.
- **Evidence:** frame strip around cuts, motion QA, loudness/sync checks, muted and sound-on review; proposer and judge stay separate where feasible, with blind randomised pairwise finalists for subjective choices.
- **Budget:** micro = 3 candidates, beam 2, 1 refinement + 1 final round; standard = 5–8 screened to beam 3, max 2 refinement rounds here + max 3 final-whole rounds; deep only by explicit owner order with a written cap.
- **Refinement:** keep a diverse beam/Pareto set, change one lever at a time (declare coupled surfaces), accept only improvement above evaluator noise with no hard-gate/guardrail regression, and revert losers.
- **Stop:** target reached, 2 no-keep rounds, marginal gain inside noise/below threshold, evaluator disagreement dominates, or time/cost/render cap reached; one bounded bold jump only if budget remains.
- **Final whole:** watch the full sequence for rhythm, fatigue, and payoff timing; then run the repo final-whole climb before ship/publish.
- **Ledger:** record candidate, lever, evidence, score, gates, cost, keep/revert/beam decision, and next hypothesis in the repo hill-climb ledger.
- **Viral Front Gate:** before production, this skill inherits Stage 0 seed/persona, demand, one promise, packaging/opening, retention, share/save, emotion, and score/gate; no script/render before pass or logged owner override.
