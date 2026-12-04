# CLOCKED IN: series bible (Aqualone Studios)
Rules: `series/COMMON.md` + `series/clocked-in.md` (read-only; this file holds the living state).
Channel UCg6Y_jnL17SnT2QLa2fiIRQ, Zapier YouTube connection 02152f78-8088-8c2c-8a0d-5fffe80c6382. Category 27.
Playlist "Clocked In": **PLYAJ9guc7b9g** (public, made Dec 2). Channel description already set to the series line (Dec 2).

## Format
"What a single shift as a ___ in ___ was actually like, hour by hour, and why the job disappeared." 11-14 min.
Narrator: the Night Clerk of the Hall of Records. One invented worker per ledger. Rituals: ledger opens + CLOCKED IN stamp (5 s);
Wage Ledger card; "what replaced this job" coda; Archivist's verdict + Worst Jobs Leaderboard; Sources consulted end card.

## Pipeline (clocked-in/pipeline)
- `episodes/epNN.py`: EP dict, BEATS (t narration, s scene, hour, cam, figs [(who,pose,x,y,scale,face)], d diagram, ink lines, card, fill, sfx), TITLE, SOURCES.
- `render.py epNN <outdir> [--sheet]`: contact sheet first, then full render (2 processes, nice 10, x264 veryfast) + audio mix -> video.mp4.
- `rig.py` cast + poses (stand walk carry push lantern sit slump kneel shovel haul hang eat sweep give cheer write point). Add costumes to CAST per era.
- `scenes.py` bespoke backgrounds per episode (+ animate/front layers). `diagrams.py` stroke-reveal diagrams (5 per episode).
- `tts.py` Piper en-us-ryan-high, length 1.12, hash cache; FIX list for years/odd words. `audio.py` procedural score + SFX, loudnorm -14 LUFS.
- `thumb.py` 3 thumbnail variants (Pillow-free, cairo). Setup: `pip install pycairo numpy piper-tts`; voice from the rhasspy GitHub release v0.0.2 (see benson/BIBLE.md); `cp fonts/*.ttf ~/.fonts`.
- Timing: ~1,900 words -> ~11.3 min at length 1.12. Aim 2,000-2,100 words for safer 12+ min.

## Ledger (date | ep | job | era/place | worker | structure | outcome | rank | video | slot)
- 2026-12-04 | 01 | Gong farmer | London 1480s | Wat Colley (34), crew Simkin + nephew Hob, daughter Agnes | chronological shift | thriving (returns found ring, pays daughter's apprenticeship) | #1 | not uploaded yet (Zapier throttled Dec 4), files on q/ci-ep01 | awaiting upload, then publish OK

## Worst Jobs Leaderboard
1. Gong Farmer (London, 1480s), EP01: "worst job, best-paid worst job"

## Rotation notes
- Structures used: chronological (01). Next: reverse-reveal or myth-versus-ledger.
- Outcomes used: thriving (01). Next: not thriving (quitting / replaced by machine / promoted / survives today).
- Thumbnail circled object position: 01 = lower-left (bucket). Next: different position.
- Next ledger teased in EP01: Victorian Knocker-Upper (pea shooter). Make it EP02.
