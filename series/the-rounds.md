# The Rounds — Stickman Series Bible

Channel: dark survival / what-if stickman stories, 16:9. Each episode about 8-12 min (target 11:15, 675 s), 1280x720, 30 fps.

## Locked visual style (from the Round 13 reference frames)
- Side-view silhouettes for character beats; top-down shots for crowds and ring beats.
- Solid-black round-headed stickmen. Heroes: thin gold rim light (#FFC84A). Enemies: red rim plus glowing red eyes (#FF2A2A).
- Backgrounds: purple dusk skylines, green-grey arch tunnels, red-lit halls, stone arena seen from above with orange braziers.
- Red digital timers; golden counters. Captions: small gold speaker label over bold white text.
- Eliminations never bleed: ink drains to grey and fades.

## Recurring cast
- Ash: hero. Average build, slight hunch, bent wooden whistle on a cord. Never lands a closed-fist hit. Promised to come home to his little sister Pip.
- Rook: smallest, two white ring glasses, counts everything, the brain.
- Mara: thin, curved ponytail, fastest, guarded, comes back when it counts.
- Bull: twice as wide, looks scary, is scared. Now fiercely loyal.
- Pip: Ash's little sister, matching whistle, small with a warm-gold rim (#FFDB8C). Grey in flashbacks. Joined the group in Ep 2. Whistle call with Ash: short-long = "I'm here. Where are you?"
- The Host: never seen. Polite loudspeaker voice. Its eye is a golden lens. Knows Ash by name since Ep 2 and builds rounds around him.
- Wardens: tall, thin, red eyes, white numbers on their backs. They are past winners converted by the light. Ep 2: the fog tide converts too, and a strong enough shared light turns Wardens back.
- The tide: golden fog that climbs the hill. Lantern light punches holes in it. Lanterns are small iron cages with gold glass.

## Episode log
| Ep | Title | Plot | Ending hook |
| --- | --- | --- | --- |
| 1 | Round 13: Only One Can Leave | 100 stickmen, one door. Ash learns the winners become Wardens. The four break the lens; the 12 Wardens are freed; 16 walk out at dawn. | A golden beam switches on over a new ring on a distant hill. Counter 100. Plate: ROUND 14. |
| 2 | Round 14: Fifty Lanterns | The four walk to the hill ring to warn whoever is inside and become players 97-100. 50 lanterns, 100 people, a golden fog tide that turns anyone alone without light into a Warden. "Lanterns cannot be shared" is a lie: one light covers two, three if they squeeze. Pip is in the ring (the Host took her as payback for Round 13). Whistle calls gather everyone; Bull holds all ten remaining lanterns up as one dome; the fog breaks and the new Wardens turn back. Counter climbs 30 to 100. | At dawn the Host says "the next one is built for you." Stairs open into a green-grey arch tunnel. Plate: ROUND 15. Counter: 1. |

## Rules for new episodes
- Each episode continues from the last ending hook. Same cast unless the story removes someone.
- New concept each time: a new arena rule, a new trap, a twist about the Host.
- Foreshadow every twist at least twice. End every episode on a hook.
- Keep it monetization-safe: no blood, no gore, no real brands.
- Append a row to the Episode log after each episode.

## Production pipeline (pipeline/ folder)
- render.py: drawing primitives (fig, td, bighead helpers, backgrounds, flame, spotlight, counter, text).
- full.py: Episode 1 shot list. 12 scenes, 87 shots, subtitles from cues.json. Template for new episodes.
- cues.py: writes cues.json (subtitles) and the voiceover .srt.
- audio_full.py: synthesized score and sound effects keyed to scene start times.
- ep02_shots.py / ep02_cues.py / ep02_audio.py: Episode 2 (12 scenes, 91 shots). Adds the lantern, lens, fog-with-holes, hill_bg, wide_slope, hill_td + a 100-person top-down model, and camc (clamped camera, never shows the frame edge). Imports full.py, so run cues.py first to create cues.json. Run: python3 ep02_cues.py; python3 ep02_shots.py stills 0..11 (or all); python3 ep02_audio.py.
- Needs: python3, pycairo (pip install pycairo), numpy, Pillow, ffmpeg.
