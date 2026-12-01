# Publishing runbook (only for posts the owner has approved)

**Nothing has been published.** Every `post.json` says `"status": "draft"`.
Publishing uses `graph.facebook.com` (the proxy injects the token), IG user `17841458873936657`. The script is `tools/publish.py`.

## 0. Approve
In the review mock, approve or reject each post. For each approved post, set `"status": "approved"` in `drafts/NN-slug/post.json` (stories: in `drafts/stories/stories.json`), then commit and push. The script refuses anything that isn't `approved`, and refuses to run without `--owner-approved`.

## 1. Pre-flight (read-only)
```bash
python3 tools/publish.py check
```
This confirms every raw URL serves `image/jpeg` or `video/mp4`, shows the account, and shows the 24-hour quota (100 posts).

## 2. Publish at the planned time (UTC, in each post.json)
If the start day moves, run `python3 tools/posts.py --start YYYY-MM-DD`; every planned date shifts and approvals are kept.
The API can't schedule, so run each command at the time in `planned`, or put it in cron.
```bash
python3 tools/publish.py plan 01-reel-pocket-bateria                    # dry run: shows each request
python3 tools/publish.py publish 01-reel-pocket-bateria --owner-approved
```

### What the script does
**Reel** (01, 03, 05, 06)
1. `POST /{ig-user}/media` with `media_type=REELS`, `video_url=<raw mp4>`, `cover_url=<raw cover.jpg>`, `caption=<caption + hashtags>`, `share_to_feed=true`
2. Poll `GET /{container-id}?fields=status_code` until it returns `FINISHED` (video processing takes 30 s to 2 min).
3. `POST /{ig-user}/media_publish` with `creation_id=<container-id>`
4. If `first_comment` is set: `POST /{media-id}/comments` with `message=…`

**Carousel** (02, 04)
1. For each slide, in order: `POST /{ig-user}/media` with `image_url=<raw jpg>`, `is_carousel_item=true` and `alt_text=…`. If the API version rejects `alt_text`, remove that line and add the alt text in the app (Edit → Accessibility).
2. `POST /{ig-user}/media` with `media_type=CAROUSEL`, `children=<id1,id2,…>`, `caption=…`
3. Poll until `FINISHED`, then `POST /{ig-user}/media_publish` with `creation_id=…`

**Story**
```bash
python3 tools/publish.py story drafts/stories/01-start-1-what.jpg --owner-approved
```
This sends `POST /{ig-user}/media` with `media_type=STORIES` and `image_url=…`, then `media_publish`.

## 3. Manual steps in the Instagram app (about 2 minutes per post; the API can't do these)
- **Pin** posts 01, 02 and 03 (⋯ → Pin to profile), in that order, so that 01 ends up first.
- **Link stickers** on the "Get it" story: post it once with the Play Store link and once with the App Store link.
- **Highlights**: add each story to its highlight (Start, Practice, Bands, Get it) and set the covers from `profile/highlight-covers/`.
- **Share each Reel to your Story** within 10 minutes of posting.
- Reply to comments for the first hour.
- `publish.py` prints a reminder to do the pinning, stickers and Highlights as soon as 3 posts are live.

## Notes
- **MP4 content type:** raw.githubusercontent.com serves `.mp4` as `application/octet-stream`. JPEGs were already tested and work. If a Reel container ends in `ERROR` because of the media type, upload the file directly with Instagram's resumable upload instead of a URL: create the container with `upload_type=resumable`, `POST` the bytes to the `uri` it returns (on `rupload.facebook.com`, with an `offset: 0` header and a `file_size` header), then poll and publish as above.
- **Trial Reels**: the API supports `trial_params` on Reels in recent versions. It isn't used here; see the owner notes in STRATEGY.md for why.
- **Re-rendering media**: `tools/render_audio.py` and `tools/render_video.js` regenerate the Reels; `tools/posts.py` regenerates every `post.json` and `mock/data.json` from one file.
- **Never** call `graph.instagram.com`: this token doesn't work there.
