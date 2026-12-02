# THE COIN PATH (Aqualone Studios)

Channel: Aqualone Studios. Zapier YouTube, `YouTubeV4CLIAPI`, **connection_id 02152f78-8088-8c2c-8a0d-5fffe80c6382** on EVERY call. Never use 0286a925-... (Benson). First call `find_channel`; confirm the title is "Aqualone Studios"; if not, stop and report. Before the first episode check the channel's YouTube Partner Program standing if the API exposes it; if it has a policy warning or limited-ads notice, pause this series by ending with a report instead of uploading.
Folder: `coin-path/`. Upload prefix `q/cp-epNN`. category_id 27. Runs Thursday and Sunday about 6 AM America/Indiana/Indianapolis. Publish slot: today 18:00 local (next full hour if passed). Never publish two episodes the same day.
START GUARD: if today's date (America/Indiana/Indianapolis) is before 2026-12-31, do nothing, make no tool calls except what you need to read the date, and end with the single line "The Coin Path has not started yet".

## Series
Format sentence: "Follow one $__ from your hand through ___ and see exactly who gets each cent." Audience: practical-money-curious, 18-40. Runtime 10-13 min.
Character: Penny, a dented copper coin with googly eyes, deliberately non-human and NOT an expert. Penny is the traveller, never the advisor: she gets spent and travels through the business (register, bank fees, supplier, landlord, wages, tax, profit), splitting into colour-coded fragments while a running "Coin Bar" at the bottom fills in as each cent is assigned. The narrator is an unnamed omniscient storyteller describing business mechanics and history only. Closing: "Penny's Ledger" season tally. Credit "Sources consulted: [annual reports / industry data]".

## Visual style (code-rendered, pycairo + numpy + ffmpeg, 1920x1080, 30 fps)
Marker/crayon texture on off-white paper; wobbly hand-drawn lines from noise-perturbed cairo paths; stacked-bar Coin Bar, simple isometric store diagrams, stamp-style percentage reveals; coin-split motif and receipt-paper graphics (do NOT copy Crayon Capital's crayon portraits of moguls). At least 5 bespoke diagrams per episode.

## Voice
One consistent narrator voice: free local Supertonic (clear, friendly). If too slow: Piper or the FreeTTS connector (`mcp tts`). Cache TTS lines by content hash.

## Beat model (rotate; at least 3 structures: follow-the-coin, reverse-from-profit, myth-versus-numbers)
0:00 Penny is spent, the finished Coin Bar shown blurred; 0:40 the price everyone knows; 1:30 cent group 1, the obvious cost; 3:30 cent group 2, hidden costs (rent, fees, licensing); 5:00 "Guess the profit" pause card; 6:00 cent group 3, people (wages); 7:30 the twist, where the real profit comes from; 9:30 short business-history flashback on how the model began; 11:00 Coin Bar un-blurs, Penny's Ledger tally; 11:45 tease the next purchase. Outcome variety: some businesses keep most of Penny, some almost nothing, some lose money on the item and profit elsewhere; the "where's the real profit" twist differs every episode.

## Titles and thumbnail
Rotate: A "Where Your $[Price] Really Goes When You Buy [Thing]"; B "Why [Thing] Costs $[Price] (Follow the Money)"; C "How [Business Type] Actually Make Money". At most 70 characters. Thumbnail: oversized receipt or price tag with Penny split into 3-4 coloured slices, one slice circled, 2-3 words ("WHO GETS IT?", "ONLY 4 CENTS?"). 3 variants, upload the best. Company names only factually and nominatively: no logos as hero art, no invented executive quotes.

## Backlog (verify real search interest and public data; pick the next unused)
Costco hot dog; movie theater popcorn; vending machines; a latte; printer ink; gas stations; free mobile games; a streaming subscription; airlines; a dollar store; concert tickets; hotels.

## Policy and authenticity (YouTube July 2026) — highest policy exposure
Not monetizable: templated storylines, same situation with the same outcome, generic mass-produced AI templates, AND AI personas giving advice on sensitive topics such as finance (cartoon personas too). Therefore: NEVER tell viewers what to buy, invest in, save or borrow; never present Penny or the narrator as a financial expert; describe business mechanics and history only; put "Business explainer; not financial advice." in every description; label estimates as estimates; public sources only (annual reports, filings, industry averages; WebSearch + WebFetch; at least 6 sources; 3-5 checkable facts; no invented quotes); avoid scandals or fraud about living people. Each episode: own structure, outcome and twist, bespoke diagrams, a written opinion section (the twist explanation). Compare with the last 5 ledger rows; if business type, twist or outcome repeats, rewrite. Not made for kids.

## First run only
Create `coin-path/` (BIBLE.md from this file plus outcome/twist ledger; QUEUE.json; pipeline: script JSON beat list, Coin Bar renderer, diagram jobs, TTS wrapper with hash cache, ffmpeg mux, Pillow thumbnail maker). May copy generic code from other folders (never modify them). Create playlist "The Coin Path" (POST https://www.googleapis.com/youtube/v3/playlists?part=snippet,status), store its id in BIBLE.md.

## PART A
If QUEUE.json has a private episode ready: schedule it (COMMON.md), add to the playlist, set the thumbnail (if phone verification blocks it, report and continue), post a first comment with a "Guess the profit" style question (never advice, never "like and subscribe"). Mark published.

## PART B
Pick the backlog title, research with public sources, choose structure, outcome and twist by ledger rotation, write script and beat list, render, add voice, check (ffprobe 1920x1080, 10-13 min, audio present; contact sheets plus 6 frames; check every number against its source; never ship a weaker episode to hit the schedule). Package: title; description (first two lines premise and hook, "Sources consulted", 3-5 "Facts in this episode", "Business explainer; not financial advice.", playlist link, "Written, voiced and directed by Aqualone Studios; characters and scripts are original; animation made with custom code and AI-assisted tools", 2-3 hashtags); 5-10 tags; chapters. Upload private (COMMON.md). Record id, title, structure, outcome, twist, planned slot in QUEUE.json and the ledger (30 days; older weekly). Commit and push. Clean up after upload is confirmed.

## Summary
Published (title + URL + time); made (title + runtime) and queue status; one thing to watch. Manual steps when relevant: end screen, pin the question comment, A/B test 3 thumbnails in Studio.
