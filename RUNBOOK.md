# Aqualone Studios — slot runbook

Every day each series has one slot (America/New_York):

| Series | Slot | Queue file | Playlist | Branch prefix | Thumb file |
|---|---|---|---|---|---|
| LAST STICKMAN (what-if) | 12:00 PM | queue/last-stickman.json | PLZXikf1Eh1As | q/ls-epNN | thumbnail.jpg |
| THE ROUNDS | 3:00 PM | queue/the-rounds.json | PLVhKP7UE59xc | q/tr-epNN | thumbnail.jpg |
| THE WATERLINE | 6:00 PM | queue/the-waterline.json | PLZTSgCp_8Xvc | q/wl-epNN | thumbnail.png |

Channel: Aqualone Studios (UCg6Y_jnL17SnT2QLa2fiIRQ). Uploads go through the Zapier YouTube app
(selected_api `YouTubeV4CLIAPI`). Repo: https://github.com/goldberg98hu-rgb/aqualone-studio (public).

A slot run does two things, in this order: **A. publish one episode, B. make one new episode.**
Work unattended. Never ask questions. Never use computer use / screen control. Never use Topview.

## Setup
```
git clone --depth 1 https://github.com/goldberg98hu-rgb/aqualone-studio /home/claude/aqualone-studio
cd /home/claude/aqualone-studio && bash setup.sh
```

## A. Publish
1. Read the series' queue file.
   - **Double-upload guard:** if any item has `uploaded_at` within the last 20 hours, skip to B.
   - Pick the first item with `status == "ready"`. If none, skip to B (and make B produce first).
2. Check the files exist (HTTP 200):
   - `https://raw.githubusercontent.com/goldberg98hu-rgb/aqualone-studio/<branch>/video.mp4`
   - `https://raw.githubusercontent.com/goldberg98hu-rgb/aqualone-studio/<branch>/<thumb>`
3. Build the description: the item's `description`, then a blank line, then:
   ```
   ▶ Previous episode: https://youtu.be/<last_uploaded_video_id>   (omit if null)
   ▶ Full series: https://www.youtube.com/playlist?list=<playlist_id>
   ```
4. Upload with `execute_zapier_write_action` (action `upload_video`). Params:
   - title, description, tags (list)
   - video = video URL, thumbnail = thumb URL
   - privacy_status `public`, made_for_kids `false`, category_id `1`
   - default_language `en`, default_audio_language `en`
   - notify_subscribers `true`, embeddable `true`, public_stats_viewable `true`, license `youtube`

   Take the new video id from the result. If the upload errors, retry once. If it fails again, set the item's `status` to `"error"` with a short `error` note, commit, and go to B.
5. Add the video to the series playlist with action `add_video_to_playlist`.
6. Post the item's `pinned_comment` as a top-level comment: action `_zap_raw_request` (Make API Mutating Request), POST `https://www.googleapis.com/youtube/v3/commentThreads?part=snippet`, body:
   ```json
   {"snippet":{"videoId":"<id>","topLevelComment":{"snippet":{"textOriginal":"<pinned_comment>"}}}}
   ```
   The API can't pin comments; the owner pins it in Studio.
7. Verify with `find_video` (or GET `videos?part=status,snippet&id=<id>`) that the video exists and is public.
8. Update the queue item:
   - `status: "uploaded"`, `video_id`, `url: https://youtu.be/<id>`, `uploaded_at` (ISO UTC)
   - top-level `last_uploaded_video_id`

   Commit + push to main. Then free the video's space: `tools/tombstone_branch.sh <branch> https://youtu.be/<id>` (branch deletes are refused by the git proxy).

## B. Make the next episode (same series)
Goal: keep at least 3 `ready` items in the queue. Make **one** new episode per run (two if the queue has 0 ready).

House rules for every episode (YouTube inauthentic-content policy is judged channel-wide):
- A new premise, setting, set pieces and outcome every time. Never reuse a previous episode's beat order or jokes.
- Violence implied only; no blood or gore; nothing graphic in the first 7 seconds.
- Hook in the first 10 s that shows what the thumbnail promises.
- Runtime 8–10 min.
- Title of 50 characters or less, hook words first, plus 2 backup titles.
- Thumbnail of 3–5 words in the series' own look (see `series/<series>.md`).
- Description: 2 hook lines + a comments question + series line + `#stickman #animation #<series>`. No chapter timestamps.
- 8–12 tags. A pinned-comment question.

Before writing, read `series/<series>.md` (bible + episode log) and the last 3 episode scripts, so the new one continues the canon and differs from them.

### LAST STICKMAN (`pipeline/last-stickman`)
- Episode script `epNN.py` (copy the structure of the latest one): TITLE, SPEAKERS, VOICES, CLIPS, THUMB.
- Standalone what-if with Zero + Pip; ends on the radio line "Is anyone out there?" in Zero's voice, then a comments question, then "Next time on Last Stickman..." if the next title is known.
- New props/backgrounds go in `gscene.py`; keep the locked look.
- Build steps:
  1. `./fakecheck.sh epNN`, then look at `epNN_out/sheet.png` and fix anything off.
  2. `python3 build.py epNN audio`
  3. `./go.sh epNN`
  4. `./finish.sh epNN` → LastStickman_EPNN.mp4 / _thumbnail.jpg / _upload.txt.
  5. Spot-check 6 frames of the mp4 and the thumbnail.
  6. Re-encode to under 95 MB if larger: `-c:v libx264 -b:v 1000k -c:a aac -b:a 192k`.
- Add the TITLES/DESC entries to `pack.py`.

### THE ROUNDS (`pipeline/the-rounds`) and THE WATERLINE (`pipeline/the-waterline`)
- Follow the series bible's production section. Continue from the latest episode's ending hook in the log.
- Thumbnails:
  - The Rounds: `python3 pipeline/the-rounds/rounds_thumb.py video.mp4 <sec> <round#> "LINE1|LINE2" out.jpg [x_center]` (pick a frame with red-eyed Wardens or the arena).
  - The Waterline: its own thumb style (water split, depth gauge), as in its bible.
- The Rounds also has finished episodes made on the owner's PC in `C:\Users\wills\Videos\Stickman Channel\EPnn - ...`. If one exists whose number isn't in the queue yet and its IN_PROGRESS.txt says "done", import it (stage, make a thumbnail, parse its EPnn_youtube_package.md with `tools/parse_package_md.py`) instead of rendering a new one.

### Queue a finished episode
1. `tools/push_queue_item.sh q/<prefix>-epNN /abs/path/video.mp4 /abs/path/thumbnail.(jpg|png)`
2. Append the item to the queue file. Fields: id, series, ep, title, alt_titles, description, tags, pinned_comment, branch, thumb, status "ready".
3. Commit the episode script/pipeline changes, the queue file and the series bible's episode-log row. Push to main. If the push is rejected, pull --rebase and retry.

## End of run
Write a 3-line summary: what was published (title + URL), what was made (title + runtime), and queue depth.
