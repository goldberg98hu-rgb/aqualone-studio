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
- OWED: Part 2 of paper folding in the next batch (Benson gets a 1.2 km strip; Britney Gallivan folded paper 12 times in 2002).
Sounds: procedural only (sine bed + pops in render.py), no third-party audio.
