# Common rules for the scheduled series runs (Benson Jenckles, Clocked In, Hairline, The Coin Path)

Read this first, then the series file (`series/benson.md`, `series/clocked-in.md`, `series/hairline.md`, `series/coin-path.md`).

## Skills (load with the Skill tool when available; if one is missing, carry on)
- `anthropic-skills:youtube-animation-playbook` before writing any script, title, thumbnail or voiceover.
- `anthropic-skills:faceless-channel-playbook` when picking formats, length, upload pace or checking demonetization risk.
- `anthropic-skills:video-making` before rendering a new video.
Apply what they say. Where a skill and a series file disagree, the series file wins.

## Never ask, always work around
- Never ask the owner a question, ask for confirmation, offer options, or wait for input.
- When a step fails, errors, is "blocked", times out or a tool is missing: read the exact error, then try at least 3 different routes to the same goal (retry with backoff; the other tool that does the same job; re-encode smaller; a different library, CLI or TTS engine from the allowed list; the GitHub API or `gh` instead of plain git). Where a decision is needed, pick the most reasonable option and note it in the summary.
- Only after 3 different routes fail: skip that single step, record the exact error in the series QUEUE.json and the summary, and carry on with every remaining job. Never end early because of one failure. Never end with a question.
- Hard bans: no computer use / screen control, no Topview, no Kokoro TTS, no F5-TTS, no XTTS-v2. Render only in this cloud session at low priority (`nice -n 10`, at most Pool(2), `libx264 -preset veryfast`), never on the owner's PC.
- Voiceovers: free voices only (the series file names the engine; fall back to Piper, then the FreeTTS connector `mcp tts`).

## Workspace
`add_repo` (owner goldberg98hu-rgb, repo aqualone-studio, access push), then
`git clone --depth 1 https://github.com/goldberg98hu-rgb/aqualone-studio /home/claude/aqualone-studio`.
Only write inside your own series folder (benson/, clocked-in/, hairline/, coin-path/) plus your `q/<prefix>-*` upload branches. `tools/`, `series/` and every other series' folder are read-only. Commit and push your folder to main (`git pull --rebase` first). Deleting branches is refused by the git proxy: never try; use `tools/tombstone_branch.sh`.

## Upload mechanics (how a file reaches YouTube)
The Zapier `upload_video` action takes the video and thumbnail as URLs, so host them on GitHub first.
1. `bash tools/push_queue_item.sh q/<prefix>-<id> /abs/video.mp4 /abs/thumbnail.jpg` (orphan branch). Prefixes: bj = Benson, ci = Clocked In, hl = Hairline, cp = Coin Path.
2. Both raw URLs must return HTTP 200: `https://raw.githubusercontent.com/goldberg98hu-rgb/aqualone-studio/<branch>/video.mp4` and `.../thumbnail.jpg`.
3. `upload_video`: video = raw video URL, thumbnail = raw thumbnail URL, `privacy_status` private, `made_for_kids` false, `default_language` en, `notify_subscribers` false, the series' `category_id` and `connection_id`.
4. GitHub rejects files over 100 MB: re-encode under 95 MB first (`ffmpeg -c:v libx264 -b:v 1000k -c:a aac -b:a 192k -movflags +faststart`). If the push fails: retry, then plain git, then `gh` / the GitHub contents API.
5. Verify the upload with `find_video` (or GET `videos?part=status,snippet&id=<id>`), then `bash tools/tombstone_branch.sh <branch> https://youtu.be/<id>`.
6. Never delete a rendered mp4 before step 5 passes. If an upload fails after all routes, keep the file, record the failure in QUEUE.json and retry it first thing next run.
7. Scheduling: raw mutating request `PUT https://www.googleapis.com/youtube/v3/videos?part=status` with `status.privacyStatus` private, `status.publishAt` (RFC3339 UTC), `status.selfDeclaredMadeForKids` false. If refused, try `upload_video`'s `publish_at`; if that is refused too, publish with `status.privacyStatus` public at the planned time of the next run (Shorts: at most 2 per run, spaced out).
The older runbook for the earlier series is `RUNBOOK.md`.

## Shape of every run
PART A publishes what the previous run uploaded as private. PART B makes the next episode (or batch) and uploads it as private. If the queue is empty, make one first, upload it, publish it, then make the next so one is always waiting.

## End of run
Final message is only a 3-line summary: published (title + URL + time), made (title + runtime) and queue status, and one thing to watch.
