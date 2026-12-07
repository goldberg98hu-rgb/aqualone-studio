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
- EP02 additions: title/myth/wage/board/next-ledger cards read from the EP dict (keys shift, myth, wage, board, board_new, next_ledger, noclock); beat keys win (window index, who), win_at, lit, hl_clock; scenes terrace, terrace_day, backs, mill, kitchen, shop, today; cast ada, tom, nellie, baker, bobby, shopman; poses tap, knock, run; props pole, stick. A figure tapping window i stands at x = HX[i] + 20. thumb.py takes `<outdir> ep02`.
- Timing: ~1,900 words -> ~11.3 min at length 1.12. Aim 2,000-2,100 words for safer 12+ min.

## Ledger (date | ep | job | era/place | worker | structure | outcome | rank | video | slot)
- 2026-12-04 | 01 | Gong farmer | London 1480s | Wat Colley (34), crew Simkin + nephew Hob, daughter Agnes | chronological shift | thriving (returns found ring, pays daughter's apprenticeship) | #1 | tCMt2Uau-Kc (private, uploaded Dec 7) | planned Mon Dec 7 11:00, waits on owner OK to publish
- 2026-12-07 | 02 | Knocker-up | Lancashire 1899 | Ada Pilling (52, widow), clients baker Joe Hartley, Nellie + Tom Duckworth, Constable Riley | reverse-reveal (cold open on the last window, ends on who woke her) | replaced by a machine (alarm clocks; she takes in washing) | #2 | upload pending (Zapier throttled Dec 7), files on q/ci-ep02 | planned Wed Dec 9 11:00, waits on owner OK

## Worst Jobs Leaderboard
1. Gong Farmer (London, 1480s), EP01: "worst job, best-paid worst job"
2. Knocker-Up (Lancashire, 1899), EP02: "pennies a house, and the clock won"

## Rotation notes
- Structures used: chronological (01), reverse-reveal (02). Next: myth-versus-ledger.
- Outcomes used: thriving (01), replaced by a machine (02). Next: quitting, promoted or job survives today.
- Thumbnail circled object position: 01 = lower-left (bucket), 02 = upper-right (window). Next: centre or lower-right.
- Next ledger teased in EP02: the Roman fuller. Make it EP03.
