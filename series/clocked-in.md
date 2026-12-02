# CLOCKED IN (Aqualone Studios)

Channel: Aqualone Studios (UCg6Y_jnL17SnT2QLa2fiIRQ). Zapier YouTube, selected_api `YouTubeV4CLIAPI`, **connection_id 02152f78-8088-8c2c-8a0d-5fffe80c6382** on EVERY call. Never use the Benson connection (0286a925-...). First call `find_channel`; confirm the title is "Aqualone Studios"; if not, stop and report.
Folder: `clocked-in/` (BIBLE.md, QUEUE.json, pipeline/). Upload prefix `q/ci-epNN`. category_id 27. Runs Monday, Wednesday, Friday about 6 AM America/Indiana/Indianapolis. Publish slot: today 11:00 local (next full hour if passed). Never publish two episodes the same day.

## Series
Format sentence: "What a single shift as a ___ in ___ was actually like, hour by hour, and why the job disappeared." Audience: history-curious, 18-44. Runtime 11-14 min (1,700-2,100 words at ~150 wpm).
Narrator: the Night Clerk of the Hall of Records, a fictional ink-stained archivist who opens one employment ledger per episode and narrates one invented ordinary worker's shift (different named worker, backstory and stake each time; never a famous person). Opening ritual: ledger opens, stamp lands, job title appears (5 s only). Closing ritual: "Wage Ledger" card converts the historical pay to a modern equivalent, a short "What replaced this job" coda, then the "Archivist's verdict": a written, opinionated ranking that updates the running Worst Jobs Leaderboard in BIBLE.md. End card "Sources consulted: [book/museum/archive]".

## Visual style (code-rendered, pycairo + numpy + ffmpeg, 1920x1080, 30 fps)
Limited-animation comic panels on aged-parchment texture; 2-3 rigged flat paper-cutout figures (circle head, rectangle torso) with swappable era costumes from a parametric costume library; corner clock icon advancing hour by hour; stroke-reveal tool drawing tools and buildings line by line; the clerk's quill writes key numbers. Every episode needs bespoke assets: one custom workplace map and 3-5 custom tool diagrams. Shared assets: ritual intro/outro and character rigs only.

## Voice
One consistent narrator voice: free local Piper (warm male voice, commercial-friendly model-card license). If Piper cannot be installed: Pocket TTS or the FreeTTS connector (`mcp tts`). Tune pacing and pronunciation per script with SSML-like pauses; cache TTS lines by content hash.

## Beat model (rotate; at least 3 structures: chronological shift, reverse-reveal from the job's end, myth-versus-ledger)
0:00 cold open (stakes, wage, what replaced the job, empty modern workplace within 10 s); 0:30 ledger ritual; 1:00 before-dawn tools and clothing with diagram reveal; 3:00 first hour-stamp complication; 5:00 "Myth vs. Ledger" correction card; 6:30 midday money, food, status; 8:30 the most dangerous or disgusting hour (non-graphic); 10:00 payday Wage Ledger; 11:00 why the job died; 12:00 Archivist's verdict, leaderboard update, tease next ledger. Never end three episodes in a row the same way: rotate thriving, quitting, replaced by a machine, promoted, job survives today in modern form.

## Titles and thumbnail
Rotate: A "What a Shift as a [Job] in [Era/Place] Was Actually Like"; B "Why [Job] Had to [Strange Task] (A Full Shift)"; C "A Day as a [Job]: [Shocking Specific Detail]". At most 70 characters. Thumbnail: parchment background, one cut-out worker mid-task, very large, one bold red-ink circled object or arrow, 2-3 hand-lettered words; never reuse the circled object's position on consecutive uploads; no gore. Make 3 variants, upload the best.

## Backlog (verify real search interest with a web search; pick the next unused, or a better same-format idea)
Medieval Gong Farmer; Victorian Knocker-Upper; Roman Fullers (urine); Pyramid Builder paid in bread and beer; Victorian Mudlark; 1880s Lighthouse Keeper; Medieval Scribe; Ice Harvesters; 1910 Telephone Switchboard Operator; Bowling Pinsetters (children); Victorian Rat Catcher; Viking Ship Rower.

## Policy and authenticity (YouTube July 2026)
Not monetizable: templated storylines, same situation with the same outcome, slideshows, generic mass-produced AI templates, disturbing themes without a cohesive narrative. Recurring characters with distinct storylines are allowed. Each episode needs fresh research from named sources (WebSearch + WebFetch, at least 6 sources, 3-5 checkable facts, no invented quotes for real people, no famous real people as speaking characters), its own structure, its own outcome, 5 bespoke diagrams/assets and a written opinion (the verdict). Disease, punishment and child labor non-graphic and educational; no gore in the thumbnail or first seconds. Not made for kids. Compare with the last 5 ledger rows; if job, era or outcome repeats, rewrite. Animated content needs no altered/synthetic label.

## First run only
Create `clocked-in/` (BIBLE.md from this file plus ledger and leaderboard sections, QUEUE.json, pipeline: script JSON beat list with ID-based poses/backgrounds/props/cameras/diagram jobs, renderer, TTS wrapper with hash cache, ffmpeg mux, Pillow thumbnail maker). Create playlist "Clocked In" (POST https://www.googleapis.com/youtube/v3/playlists?part=snippet,status), store its id in BIBLE.md. Then GET `channels?part=brandingSettings&mine=true` and PUT `channels?part=brandingSettings` changing ONLY the description to: "History's ordinary jobs, hour by hour. Clocked In follows one worker through a full shift and shows why the job disappeared. New episodes Monday, Wednesday and Friday." (skip and report if the PUT fails).

## PART A
If QUEUE.json has a private episode ready: schedule it (COMMON.md), add to the playlist, set the thumbnail with the thumbnail action (if phone verification blocks it, report and continue), post a first comment with a two-option question tied to the next episode (never "like and subscribe"). Mark published in QUEUE.json and the ledger.

## PART B
Pick the backlog title, research, choose structure and outcome by ledger rotation, write script and beat list, render, add voice, check (ffprobe 1920x1080, 11-14 min, audio present; contact sheets plus 6 frames of the final video; fix anything broken, never ship a weaker episode to hit the schedule). Package: title; description (first two lines premise and hook, "Sources consulted" list, 3-5 "Facts in this episode", playlist link, "Written, voiced and directed by Aqualone Studios; characters and scripts are original; animation made with custom code and AI-assisted tools", 2-3 hashtags); 5-10 tags; chapters by hour stamp. Upload private (COMMON.md). Record id, title, structure, outcome, worker, era, leaderboard rank, planned slot in QUEUE.json and the ledger (30 days; older rows weekly). Update the Worst Jobs Leaderboard. Commit and push. Clean up temp files after upload is confirmed.

## Summary
Published (title + URL + time); made (title + runtime) and queue status; one thing to watch. Manual steps for the owner, listed when relevant: end screen, pin the question comment, A/B test the 3 thumbnails in Studio Test & Compare.
