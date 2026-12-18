# Cinema Ready Prompt Templates

## Master clip prompt
[CHARACTER ref: name, outfit, age] + [ACTION one verb, emotion] in [LOCATION plate, time, weather], [LIGHT: key direction, practicals, palette], camera [size, angle, movement, speed], style [cinematic realism/animation, lens feel], continuity [same outfit/props/light as ref], duration [Xs], aspect [9:16/16:9].
Negative: extra fingers, face change, outfit change, text, watermark, morphing, jump cut, oversaturated.

## Establishing (2s proof, delete if drags)
Wide [LOCATION], [time/light], slow push-in, no dialogue, prove geography/light. Generate 2s, cut in edit if hook drags.

## Character sheet prompt
Character sheet, [name/description/outfit], front/side/back + 6 expressions, neutral background, consistent face, turnaround.

## Location plate prompt
Empty [LOCATION] plate, [time], [light direction], set dressing [list], no people, cinematic, consistent geography.

## Continuity chain prompt
Start from attached last frame exactly; continue [action]; same character/outfit/location/light; camera [move]; end on [pose for next clip].

## Dialogue close-up
Close-up [CHARACTER ref], says: "[line]" emotion [x], lip-sync, shallow depth, [location bokeh], light [direction].

## Action beat
[CHARACTER] [action verb] [object], cause-effect visible, camera tracks [direction], impact frame held 0.3s.

## Reveal / twist
Camera [orbit/push] reveals [hidden info] at second [t]; character reaction [emotion]; information order: tension before reveal.

## Clip splitting rule
One action per clip (5-10s), split on movement peak, save last frame -> next clip start ref, 0.5s overlap handles, edit while generating.
