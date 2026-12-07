# Benson Shorts
Character: cyan orb "Benson". Renderer: benson/pipeline/render.py + scripts.py (pycairo -> ffmpeg, Piper voice). Upload: Zapier upload_video WITHOUT thumbnail (channel lacks custom-thumbnail permission -> error). One upload at a time; parallel calls get throttled.

## Voice
Piper `en-us-ryan-high` (the same Ryan voice as the Dec 2 batch). HuggingFace is blocked from cloud sessions; get it from the GitHub release:
`curl -sL -o v.tgz https://github.com/rhasspy/piper/releases/download/v0.0.2/voice-en-us-ryan-high.tar.gz && tar xzf v.tgz -C /tmp/voice` (render.py reads /tmp/voice/en-us-ryan-high.onnx). Needs `pip install pycairo numpy piper-tts`.

## Ledger (premise | format | ending | URL)
- 2026-12-02 Venus day > year | fact | twist | https://youtu.be/qadcu9ycvos
- 2026-12-02 Goldfish memory | myth test | myth busted | https://youtu.be/9aa7u_d8fko
- 2026-12-02 Radioactive banana | vs object | joke | https://youtu.be/glGQT91QEC8
- 2026-12-02 Fall through the Earth | what-if | twist | https://youtu.be/K4-a-KDNsUM
- 2026-12-02 Count to a million | challenge | joke fail | https://youtu.be/FbVL_FhFL8U
- 2026-12-03 Mars with no suit (<1% air, out in ~15 s) | survive challenge | fail + joke | https://youtu.be/gxqfJzYwv8Q
- 2026-12-03 Hum with nose pinched | rule-breaking challenge | technicality win (no nose) | https://youtu.be/dbh67BLiTRc
- 2026-12-03 Octopus 3 hearts, body heart stops when swimming | 15-second fact | twist + joke | https://youtu.be/Sz6JuJ9YZiY
- 2026-12-03 5-second rule (Rutgers 2016) | myth gag | joke twist | https://youtu.be/OirCHMzMCfU
- 2026-12-03 Fold paper 8 times, Part 1 | mini-serial | cliffhanger | https://youtu.be/ynWFefbSh8Q
- 2026-12-04 Lemon battery (~0.9 V, thousands of lemons for a phone) | vs object | joke | https://youtu.be/C-TBpQadIWo
- 2026-12-04 Earth stops spinning (equator ~1,670 km/h) | what-if | fail + joke | https://youtu.be/n5S4YNRgGRw
- 2026-12-04 Lightning twice (Empire State ~20 hits/yr) | myth test | busted + zap joke | https://youtu.be/m1C5FbYI4gE
- 2026-12-04 Fold paper Part 2 (1.2 km strip, 11 of 12, Gallivan 2002) | mini-serial part 2 | partial win | https://youtu.be/W9Z7wCupeGQ
- 2026-12-04 Race own shadow (Lahaina Noon) | quick gag | twist win | https://youtu.be/kMrTFXU8Lu0
- 2026-12-05 Challenger Deep (~11 km, >1,000x pressure) | survive challenge | twist joke (floats) | https://youtu.be/hkvONr1LSUY
- 2026-12-05 Wombat cube poop (~100/night, uneven gut walls, marks turf) | 15-second fact | twist + joke | https://youtu.be/lLAHM0W1BTw
- 2026-12-05 Egg even squeeze, Part 1 (arch/dome shell) | mini-serial | cliffhanger | https://youtu.be/MSXXv84BZaA
- 2026-12-05 10% brain myth (2% weight, ~20% energy) | myth test | busted + joke | https://youtu.be/HA2BsBqRHC0
- 2026-12-05 Ice on metal vs wood (conduction) | vs object | partial fail (lost bet) | https://youtu.be/vsJLF8DzpOE
- 2026-12-06 Egg carton Part 2 (weight shared over 18 domes; a hop lands on one spot) | mini-serial part 2 | partial win (17/18) | https://youtu.be/TK9IV3Z6sJQ
- 2026-12-06 Sneeze with eyes open (reflex; eyes don't pop out) | rule-breaking challenge | fail + joke | https://youtu.be/WrgtyhLQsYg
- 2026-12-06 Moon vanishes (tides ~1/3 from Sun alone, darker nights, tilt wobble) | what-if | twist joke | https://youtu.be/9MghEmu5sCY
- 2026-12-06 Honey never spoils (Egyptian tomb honey; low water, acidic, glucose oxidase -> H2O2) | 15-second fact | joke | https://youtu.be/aLKgY99sNfI
- 2026-12-06 Dollar drop (top half falls ~7.8 cm in ~0.13 s vs ~0.2-0.25 s reaction) | quick gag | twist win ($9) | https://youtu.be/C9YfLeTEcU0
- Paper-folding serial closed (Part 2 made Dec 4).
- Egg serial Part 2 made Dec 6 (TK9IV3Z6sJQ). Publish it the day after Part 1 (MSXXv84BZaA) goes public. No serial owed.
- 2026-12-07 Vostok -89.2 C (1983); emperor penguin huddles >20 C inside, take turns on edge | survive challenge | win + joke | https://youtu.be/Nc_NP9CZFmk
- 2026-12-07 Bulls hate red (red-green colorblind; movement triggers charge) | myth test | busted + joke | https://youtu.be/4gDTQD7Octk
- 2026-12-07 Boil water on Everest, Part 1 (~1/3 pressure, boils ~70 C) | mini-serial part 1 | cliffhanger | https://youtu.be/gYKjrt-uWv0
- 2026-12-07 Skewer through balloon (low-stretch top/knot ends, oil, polymer chains seal) | vs object | win | https://youtu.be/h3V_6ewLHoU
- 2026-12-07 Can't tickle yourself (brain predicts own touch; Blakemore robot, ~0.2 s delay tickles more) | quick gag | twist joke | upload pending (throttled)
- (Cancelled) Everest Part 2 (boil water at room temperature in a vacuum: at very low pressure water boils near 20 C; tea still cold). Publish the day after Part 1 (gYKjrt-uWv0) goes public.
Sounds: procedural only (sine bed + pops in render.py), no third-party audio.

## Run notes
- 2026-12-04: 5 Shorts uploaded PRIVATE, not scheduled. Scheduling = public post; unattended runs hold it for the owner's yes. Next run: check QUEUE.json, schedule any still-private item only after the owner's yes. Zapier direct youtube_* tools default to the Aqualone channel: use execute_zapier_*_action with the Benson connection_id. New scenes: strip, earth, lemon, shadow, storm; beat key slide=px moves Benson sideways.
- 2026-12-05: Dec 4 batch still private and unscheduled (no owner yes seen in the project chat). Made 5 more (above) and uploaded PRIVATE; 10 Shorts now wait. Unattended runs may upload private but not schedule or publish. Durations now 30-36 s: render.py has BJ_LEN (piper length scale, default 1.08) and BJ_GAP (0.34) and 7-9 beats per script. New scenes: deep, wombat, egg (spot=, pfrom=, carton=), brain (lit=, tiny=), ice (melt=, prev=). Render at most 2 at once (xargs -P 2).
- 2026-12-06: Still no owner yes to schedule; 15 Shorts now wait private (Dec 4, 5, 6 batches). Made 5 (31-38 s) and uploaded PRIVATE. New scenes: carton (h=, hfrom=, hop, cracked, share), sneeze (eye=0 closes Benson's eyes, build=, blast, tally=, shake), moon (moon=, mfrom=, tide=, tfrom=, crab, tilt, carry), honey (tomb, germs, bee, crystal), dollar (bill=, hand, drop, miss, timer=, stack=). Badges for new scenes sit at y 1430-1440 (above captions). Run on Dec 6 was a thread hand-off (routine push refused). Anton font: copy fonts/Anton-Regular.ttf to ~/.fonts and fc-cache, or text falls back.
- 2026-12-07: Still no owner yes; 19 Shorts now wait private (Dec 4-7). Made 5 (30-41 s), uploaded 4 PRIVATE; tickle upload throttled by Zapier 3x (other sessions uploading at the same time), left on q/bj-20261207-5 for retry. New scenes: polar (temp=, tfrom=, breath, frost=, penguins, warm, shuffle), bull (cape=red|blue, wave, charge, swatch), summit (temp=, tfrom=, tl=, pressure=, bubbles, tea), balloon (skewer=side|top, depth=, dfrom=, oil, seal, spots, tight, popped), tickle (feather, predict, robot, go, delay=, haha). New beat keys bx= and by= set Benson's position. draw_text now ends with new_path() (fixed a wedge artifact when an arc followed text).
- 2026-12-07 2:45 PM: owner cancelled YouTube videos permanently. Schedule nothing, upload nothing, leave all 19 Shorts private. Benson routine switched off.
