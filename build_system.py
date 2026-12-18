import os
from skills_data import SKILLS
from skills_data2 import SKILLS2
ALL=SKILLS+SKILLS2
ROOT=os.path.expanduser("~/workspace/viral-video-system")
assert 100<=len(ALL)<=120, len(ALL)
# existing skill mapping to avoid duplication
EXISTING={
 "seed-viewer-definition":"youtube-seed-audience","wave-expansion-design":"wave-expansion-packaging",
 "seed-poisoning-prevention":"seed-poisoning-audit","trend-brief-before-script":"trend-idea-mining",
 "process-first-idea":"retention-by-action (Gate G7)","packaging-before-render":"viral-thumbnails",
 "thumbnail-stamp-test":"viral-thumbnails","frame0-thumbnail-unity":"viral-thumbnails",
 "retention-by-action":"retention-by-action","satisfaction-signals":"retention-satisfaction-signals",
 "arabic-pronunciation-gate":"arabic-ai-voice-pronunciation","golden-announcer-voice":"egyptian-golden-announcer-voice",
 "typography-safe-zones":"platform-text-safe-zones + arabic-video-typography",
 "character-appeal-beauty":"fine-arts-character-drawing","viral-probability-interval":"viral-probability-gate",
 "persona-before-script":"audience-persona-per-video","symptom-cause-fix":"symptom-cause-fix-diagnostics",
 "analytics-funnel-diagnosis":"shorts-stuck-diagnosis","voice-emotion-direction":"emotional-voice-storytelling",
 "sfx-transition-design":"transition-sounds-sound-design","edit-on-beat":"beat-sync-editing + closa-sync",
}
index=[]
for i,(dom,slug,title,ess,rule,gate) in enumerate(ALL,1):
    d=os.path.join(ROOT,"skills",f"{i:03d}-{slug}"); os.makedirs(d,exist_ok=True)
    ext=EXISTING.get(slug)
    body=f"""---
name: {slug}
description: {title} — viral video system skill {i}/110, domain {dom}. Use in pre-video pipeline stage {dom}.
---

# {i:03d} — {title}

**Domain:** {dom} · **Pipeline stage:** see PIPELINE.md

## Essence (الزتونة)
{ess}

## Rule
{rule}

## Gate / Metric
{gate}

## How to apply
1. Declare this skill's output in the video brief before scripting/rendering.
2. Produce the artefact named in the gate (sheet, test, timestamp, or metric).
3. If the gate fails, fix this variable only — do not compensate elsewhere.

## Failure mode
Skipping this skill silently: the video may still render, but the seed/retention/share mechanism it protects is unmeasured and usually broken.

## Evidence label
(b) Practitioner + platform-source synthesis from research/ (100 videos, 100 books, 100 courses catalogues). Not a controlled experiment; validate on channel data (VVSA, APV, shares/saves per engaged view) and append lessons.
"""
    if ext: body+=f"\n## Existing skill integration (no duplication)\nCanonical implementation already lives in `{ext}` — this entry is the pipeline slot/gate that invokes it. Do not fork its rules here.\n"
    open(os.path.join(d,"SKILL.md"),"w").write(body)
    index.append((i,dom,slug,title,ess,ext or ""))
# INDEX
with open(os.path.join(ROOT,"SKILLS_INDEX.md"),"w") as f:
    f.write(f"# Viral Video System — {len(ALL)} Skills Index\n\n")
    cur=None
    for i,dom,slug,title,ess,ext in index:
        if dom!=cur: f.write(f"\n## {dom}\n\n"); cur=dom
        f.write(f"{i}. **[{title}](skills/{i:03d}-{slug}/SKILL.md)** — {ess}"+(f" _(canonical: {ext})_" if ext else "")+"\n")
print("skills",len(ALL))
