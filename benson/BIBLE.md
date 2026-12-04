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
- Paper-folding serial closed (Part 2 made Dec 4).
Sounds: procedural only (sine bed + pops in render.py), no third-party audio.

## Run notes
- 2026-12-04: 5 Shorts uploaded PRIVATE, not scheduled. Scheduling = public post; unattended runs hold it for the owner's yes. Next run: check QUEUE.json, schedule any still-private item only after the owner's yes. Zapier direct youtube_* tools default to the Aqualone channel: use execute_zapier_*_action with the Benson connection_id. New scenes: strip, earth, lemon, shadow, storm; beat key slide=px moves Benson sideways.
