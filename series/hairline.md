# HAIRLINE (Aqualone Studios)

Channel: Aqualone Studios. Zapier YouTube, `YouTubeV4CLIAPI`, **connection_id 02152f78-8088-8c2c-8a0d-5fffe80c6382** on EVERY call. Never use 0286a925-... (Benson). First call `find_channel`; confirm the title is "Aqualone Studios"; if not, stop and report.
Folder: `hairline/`. Upload prefix `q/hl-epNN`. category_id 27. Runs Tuesday and Saturday about 6 AM America/Indiana/Indianapolis. Publish slot: today 15:00 local (next full hour if passed). Never publish two episodes the same day.
START GUARD: if today's date (America/Indiana/Indianapolis) is before 2026-12-15, do nothing, make no tool calls except what you need to read the date, and end with the single line "Hairline has not started yet".

## Series
Format sentence: "The one decision that made ___ fail (or almost fail), rebuilt line by line on a blueprint." Audience: STEM-curious and trades viewers, 18-54. Runtime 12-15 min.
Narrator: the Inspector, a fictional forensic engineer with a clipboard and a red pen, shown only as hands and a silhouette. Every case ends with one stamped verdict: RESONANCE, FATIGUE, UNITS, LOAD PATH, MATERIAL or HUMAN FACTORS. A recurring "Case Board" (wall of pinned files) fills up across the season (tracked in BIBLE.md). Each episode ends with a "Rebuild" (blueprint redrawn correctly) and an "Inspector's Margin Note" (written opinion on what should have been done). Closing credit "Sources consulted: [reports/inquiries]".

## Visual style (code-rendered, pycairo + numpy + ffmpeg, 1920x1080, 30 fps)
Blueprint whiteboard: deep-blue grid, white stroke-reveal line drawings, a single red "failure line" that grows across the structure. Physics visuals in code: oscillation sine waves for resonance, force arrows, stress-colour gradients, unit-conversion counters. People only as small neutral blueprint figures for scale; never show victims. At least 5 bespoke diagrams per episode.

## Voice
One consistent narrator voice: free local Pocket TTS (calm, precise). If too slow: Piper or the FreeTTS connector (`mcp tts`). Cache TTS lines by content hash.

## Beat model (rotate; at least 3 structures: chronological, reverse-reveal from the failure, myth-versus-reality)
0:00 cold open with the red line appearing, unexplained until minute 9; 0:30 case-file stamp; 1:00 the ambition; 3:00 how it was supposed to work (stroke-reveal blueprint); 5:00 first warning sign someone noticed; 6:30 "Try it yourself" kitchen-table analogy animation; 8:00 the day it went wrong (non-graphic timeline); 9:30 the reveal, red line explained, verdict stamped; 11:00 what changed afterward (codes, standards); 12:30 Rebuild plus margin note; 13:30 Case Board update and tease. Rotate outcomes: collapse with lessons, near-miss caught in time, fixed before disaster, survived despite the flaw, lost spacecraft with no casualties. Fewer than half of the episodes may involve fatalities; space fatal cases out.

## Titles and thumbnail
Rotate: A "[Named Event]: Why [Object] [Vivid Verb]"; B "The [Object] That Almost [Failed]: The [Named] Near-Miss"; C "[Named Event]: The $[X] [Small Thing] Mistake". Never a death toll in a title or thumbnail; lead with the mechanism. At most 70 characters. Thumbnail: blueprint-blue structure silhouette with one jagged red crack or red highlighted bolt, large white stencil text of 2-4 words, small red verdict stamp in the corner. Make 3 variants, upload the best.

## Backlog (verify real search interest; pick the next unused, mixing fatal and non-fatal)
Tacoma Narrows Bridge; Citicorp Center near-miss; Mars Climate Orbiter units mistake; London Millennium Bridge wobble; Gimli Glider; Ariane 5 Flight 501; Leaning Tower of Pisa; Hubble mirror flaw; The Vasa; Boston Molasses Flood; de Havilland Comet windows; Hyatt Regency walkway collapse. Events at least 10 years old; never inside a breaking-news window; fatalities off-screen and respectful; "documentary / engineering analysis" in the description.

## Policy and authenticity (YouTube July 2026)
Not monetizable: templated storylines, same situation with the same outcome, slideshows, generic mass-produced AI templates, disturbing themes without a cohesive narrative. Each episode: fresh research from named sources (official inquiry reports, standards bodies, museums; WebSearch + WebFetch; at least 6 sources; 3-5 checkable facts; never invent quotes or dialogue for real people), its own structure, outcome, bespoke diagrams, and a written opinion (the margin note). No gore in the thumbnail or first seconds. Not made for kids. Compare with the last 5 ledger rows; if failure type, verdict or outcome repeats, rewrite.

## First run only
Create `hairline/` (BIBLE.md from this file plus verdict log, Case Board and outcome ledger; QUEUE.json; pipeline: script JSON beat list with ID-based elements, diagram jobs, renderer, TTS wrapper with hash cache, ffmpeg mux, Pillow thumbnail maker). May copy generic code from other folders in the repo (never modify them). Create playlist "Hairline" (POST https://www.googleapis.com/youtube/v3/playlists?part=snippet,status), store its id in BIBLE.md.

## PART A
If QUEUE.json has a private episode ready: schedule it (COMMON.md), add to the playlist, set the thumbnail (if phone verification blocks it, report and continue), post a first comment with a two-option question tied to the next case (never "like and subscribe"). Mark published.

## PART B
Pick the backlog title, research, choose structure, verdict and outcome by ledger rotation, write script and beat list, render, add voice, check (ffprobe 1920x1080, 12-15 min, audio present; contact sheets plus 6 frames; never ship a weaker episode to hit the schedule). Package: title; description (first two lines premise and hook, "Sources consulted", 3-5 "Facts in this case", playlist link, "Documentary and engineering analysis.", "Written, voiced and directed by Aqualone Studios; characters and scripts are original; animation made with custom code and AI-assisted tools", 2-3 hashtags); 5-10 tags; chapters. Upload private (COMMON.md). Record id, title, structure, verdict, outcome, fatal or not, planned slot in QUEUE.json and the ledger (30 days; older weekly). Update the Case Board. Commit and push. Clean up after upload is confirmed.

## Summary
Published (title + URL + time); made (title + runtime) and queue status; one thing to watch. Manual steps when relevant: end screen, pin the question comment, A/B test 3 thumbnails in Studio.
