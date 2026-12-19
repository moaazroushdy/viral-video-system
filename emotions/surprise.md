# Emotion Skill — Surprise
- **Lighting:** sudden practical flash
- **Background music/sound:** sting, then silence (duck under dialogue; silence is a tool)
- **Facial:** brows/eyes wide, mouth O
- **Body:** jump back, hands up
- **Voice:** gasp, pitch spike
- **Camera:** snap zoom / whip to subject
- **Color:** contrast pop
- **Prompt add-on:** "emotion surprise: brows/eyes wide, mouth O; jump back, hands up; lighting sudden practical flash; color contrast pop; camera snap zoom / whip to subject; sound sting, then silence; voice gasp, pitch spike"
- **Gate:** emotion readable muted in still frame + audible in voice-only; peak+end engineered.

<!-- bounded-hill-climbing:v1 -->
## Bounded Hill-Climb Contract

Core mechanics: [skills/bounded-hill-climbing/SKILL.md](../skills/bounded-hill-climbing/SKILL.md). Apply them to **Emotion Skill — Surprise** — Emotion Skill — Surprise - Lighting: sudden practical flash - Background music/sound: sting, then silence duck under dialogue; silence is a tool - Facial: brows/eyes wide, mouth O - Body: jump back, hands up - Voice: gas
- **Candidates:** generate diverse voice/audio candidates differing by performer/voice, emotion direction, pace, pause map, music/SFX, and mix; screen cheaply before expensive production/judging.
- **Objective (frozen before scoring):** intelligibility 30, emotion fit 25, dialect/pronunciation 20, rhythm 15, mix/loudness 10.
- **Hard gates:** Egyptian dialect where required; no meaning-changing pronunciation error; gender/character match; no music unless ordered/appropriate.
- **Evidence:** hardest-line audition, transcribe-back, loudness/true-peak, first-3s and closing listen; proposer and judge stay separate where feasible, with blind randomised pairwise finalists for subjective choices.
- **Budget:** micro = 3 candidates, beam 2, 1 refinement + 1 final round; standard = 5–8 screened to beam 3, max 2 refinement rounds here + max 3 final-whole rounds; deep only by explicit owner order with a written cap.
- **Refinement:** keep a diverse beam/Pareto set, change one lever at a time (declare coupled surfaces), accept only improvement above evaluator noise with no hard-gate/guardrail regression, and revert losers.
- **Stop:** target reached, 2 no-keep rounds, marginal gain inside noise/below threshold, evaluator disagreement dominates, or time/cost/render cap reached; one bounded bold jump only if budget remains.
- **Final whole:** check voice against picture beats, captions, emotion arc, and ending; then run the repo final-whole climb before ship/publish.
- **Ledger:** record candidate, lever, evidence, score, gates, cost, keep/revert/beam decision, and next hypothesis in the repo hill-climb ledger.
- **Viral Front Gate:** before production, this skill inherits Stage 0 seed/persona, demand, one promise, packaging/opening, retention, share/save, emotion, and score/gate; no script/render before pass or logged owner override.
