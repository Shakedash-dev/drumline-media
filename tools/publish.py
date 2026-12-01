#!/usr/bin/env python3
"""Publish APPROVED Drumline drafts to Instagram via graph.facebook.com.

    python3 tools/publish.py check                     # read-only: media reachable, quota, account
    python3 tools/publish.py plan  01-reel-pocket-bateria   # dry run: print every request, send nothing
    python3 tools/publish.py publish 01-reel-pocket-bateria --owner-approved
    python3 tools/publish.py story drafts/stories/01-start-1-what.jpg --owner-approved

Safety: `publish`/`story` refuse unless post.json has "status": "approved" (stories: stories.json entry
has "status": "approved") AND --owner-approved is passed. Auth is injected by the network proxy, so
no token is ever passed here. Never use graph.instagram.com (the token doesn't work there).
"""
import json, os, sys, time, urllib.parse, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
API = "https://graph.facebook.com/v21.0"
IG_USER = "17841458873936657"

def call(method, path, params=None, dry=False):
    url = f"{API}/{path}"
    data = urllib.parse.urlencode(params or {}).encode()
    if dry:
        print(f"  {method} {url}\n     " + json.dumps(params or {}, ensure_ascii=False)[:600]); return {"id": "<dry-run-id>"}
    if method == "GET":
        req = urllib.request.Request(url + ("?" + data.decode() if params else ""))
    else:
        req = urllib.request.Request(url, data=data, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=120) as r: return json.load(r)
    except urllib.error.HTTPError as e:
        body = e.read().decode(); raise SystemExit(f"HTTP {e.code} on {method} {path}: {body}")

def wait_ready(cid, dry):
    if dry: print("  (poll GET /{cid}?fields=status_code until FINISHED)"); return
    for _ in range(60):
        s = call("GET", cid, {"fields": "status_code,status"})
        print("   container", cid, s.get("status_code"))
        if s.get("status_code") == "FINISHED": return
        if s.get("status_code") in ("ERROR", "EXPIRED"): raise SystemExit(f"container failed: {s}")
        time.sleep(10)
    raise SystemExit("container not ready after 10 min")

def image_container(url, alt, dry, carousel=False):
    p = {"image_url": url}
    if carousel: p["is_carousel_item"] = "true"
    if alt: p["alt_text"] = alt   # supported for feed images on recent API versions; drop if rejected
    return call("POST", f"{IG_USER}/media", p, dry)["id"]

def publish_post(pid, dry):
    post = json.load(open(os.path.join(ROOT, "drafts", pid, "post.json")))
    if not dry and post.get("status") != "approved":
        raise SystemExit(f"{pid}: status is {post.get('status')!r}, not 'approved'. Owner must approve first.")
    cap, mu = post["full_caption"], post["media_urls"]
    print(f"== {pid} ({post['type']})")
    if post["type"] == "REELS":
        cid = call("POST", f"{IG_USER}/media", {"media_type": "REELS", "video_url": mu["video"], "cover_url": mu["cover"],
                                                 "caption": cap, "share_to_feed": "true"}, dry)["id"]
        wait_ready(cid, dry)
    elif post["type"] == "CAROUSEL":
        alts = post.get("alt_text") or [None] * len(mu["images"])
        kids = [image_container(u, a, dry, carousel=True) for u, a in zip(mu["images"], alts)]
        for k in kids: wait_ready(k, dry)
        cid = call("POST", f"{IG_USER}/media", {"media_type": "CAROUSEL", "children": ",".join(kids), "caption": cap}, dry)["id"]
        wait_ready(cid, dry)
    else:
        raise SystemExit("unknown type")
    media = call("POST", f"{IG_USER}/media_publish", {"creation_id": cid}, dry)["id"]
    print("  published media id:", media)
    if post.get("first_comment"):
        call("POST", f"{media}/comments", {"message": post["first_comment"]}, dry)
    if not dry:
        post["status"] = "published"; post["media_id"] = media
        json.dump(post, open(os.path.join(ROOT, "drafts", pid, "post.json"), "w"), indent=2, ensure_ascii=False)
        print("  permalink:", call("GET", media, {"fields": "permalink"}).get("permalink"))
    print("  manual: pin it if post.json says pin; add link sticker / share to story in the app.")
    published = [d for d in sorted(os.listdir(os.path.join(ROOT, "drafts"))) if os.path.exists(os.path.join(ROOT, "drafts", d, "post.json"))
                 and json.load(open(os.path.join(ROOT, "drafts", d, "post.json"))).get("status") == "published"]
    if len(published) >= 3 and not dry:
        print("\n  *** REMINDER for the owner: 3+ posts are live. Do the manual setup now (see publish.md section 3):")
        print("      pin 01, 02, 03 · link stickers on the 'Get it' story · create the 4 Highlights with their covers ***")

def publish_story(path, dry):
    st = json.load(open(os.path.join(ROOT, "drafts", "stories", "stories.json")))
    entry = next((s for s in st["stories"] if s["file"] == path), None)
    if not entry: raise SystemExit("story not in stories.json")
    if not dry and entry.get("status") != "approved": raise SystemExit("story not approved")
    url = "https://raw.githubusercontent.com/Shakedash-dev/drumline-media/main/" + path
    cid = call("POST", f"{IG_USER}/media", {"media_type": "STORIES", "image_url": url}, dry)["id"]
    wait_ready(cid, dry)
    sid = call("POST", f"{IG_USER}/media_publish", {"creation_id": cid}, dry)["id"]
    print("  story id:", sid)
    if not dry:
        entry["status"] = "published"; entry["media_id"] = sid
        json.dump(st, open(os.path.join(ROOT, "drafts", "stories", "stories.json"), "w"), indent=2, ensure_ascii=False)
    print("  manual: add it to highlight", entry["highlight"], entry.get("note", ""))

def check():
    print("account:", call("GET", IG_USER, {"fields": "username,media_count,followers_count"}))
    print("quota:", call("GET", f"{IG_USER}/content_publishing_limit", {"fields": "config,quota_usage"}))
    data = json.load(open(os.path.join(ROOT, "mock", "data.json")))
    urls = []
    for p in data["posts"]:
        for k in ("video", "cover"):
            if p.get(k): urls.append(data["raw"] + p[k])
        urls += [data["raw"] + i for i in p.get("images", [])]
    urls += [data["raw"] + s["file"] for s in data["stories"]]
    bad = 0
    for u in urls:
        req = urllib.request.Request(u, method="HEAD")
        try:
            with urllib.request.urlopen(req, timeout=30) as r: ct = r.headers.get("Content-Type")
        except Exception as e: ct = f"ERR {e}"
        ok = ct and (ct.startswith("image/jpeg") or ct.startswith("video/mp4") or ct.startswith("application/octet-stream"))
        bad += not ok; print(("ok  " if ok else "BAD ") + str(ct).ljust(26) + u)
    print("all media reachable" if not bad else f"{bad} problem(s)")

if __name__ == "__main__":
    a = sys.argv[1:]
    if not a: print(__doc__); sys.exit()
    cmd = a[0]
    if cmd == "check": check()
    elif cmd == "plan": publish_post(a[1], dry=True)
    elif cmd == "publish":
        if "--owner-approved" not in a: raise SystemExit("refusing: pass --owner-approved (and set status=approved)")
        publish_post(a[1], dry=False)
    elif cmd == "story":
        if "--owner-approved" not in a: raise SystemExit("refusing: pass --owner-approved")
        publish_story(a[1], dry=False)
    else: print(__doc__)
