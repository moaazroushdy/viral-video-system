# Emotion Prompt Template (auto-cover all details)
Fill: EMOTION=[ ] INTENSITY=[1-10] CHARACTER=[ref] ACTION=[ ] LOCATION=[plate]
Auto-expand from emotions/[emotion].md:
"[CHARACTER ref] [ACTION], emotion [EMOTION] intensity [x]: facial [from sheet], body [from sheet], voice [from sheet, line: '...'], lighting [sheet], color palette [sheet], camera [sheet, size/angle/move], background music/sound [sheet, ducked], location [plate, continuity], information order [tension->context->payoff], duration [s], aspect [ ], negative: face change, outfit change, text, watermark, emotion mismatch."
Pipeline: declare emotion per beat in brief -> load emotion sheet -> prompt auto-filled -> muted still test -> voice-only test -> peak/end check.
