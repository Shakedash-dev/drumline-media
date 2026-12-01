# drumline-media
A repo to host photos/images so claude can upload them to Drumline's Instagram profile

## Layout
- `STRATEGY.md` – launch strategy · `SHOT-LIST.md` – footage to record · `publish.md` – publishing runbook
- `profile/` – profile picture, highlight covers, profile fields (`PROFILE.md`)
- `drafts/NN-slug/` – media + `post.json` (status `draft` until the owner approves) · `drafts/stories/`
- `mock/` – review mock of the profile (`index.html` + `data.json`)
- `tools/` – offline audio renderer (real app samples), Playwright video/still renderers, `posts.py` (captions = single source), `publish.py`
- `brand/` – logo crops used by the templates
