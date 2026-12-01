#!/usr/bin/env python3
"""Single source of truth for the first content batch.
Writes drafts/NN-slug/post.json, drafts/stories/stories.json and mock/data.json.
Run: python3 tools/posts.py
"""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW = "https://raw.githubusercontent.com/Shakedash-dev/drumline-media/main/"
PLAY = "https://play.google.com/store/apps/details?id=dev.drumline.drumline"
APPSTORE = "https://apps.apple.com/app/id6807770152"

def slides(folder, n):
    return [f"drafts/{folder}/slide-{i:02d}.jpg" for i in range(1, n + 1)]

POSTS = [
 {
  "id": "01-reel-pocket-bateria", "type": "REELS", "pin": 1,
  "video": "drafts/01-reel-pocket-bateria/reel.mp4", "cover": "drafts/01-reel-pocket-bateria/cover.jpg",
  "planned": "2026-12-03T18:30:00Z",
  "why": "Hero Reel. The whole app in 16 s with real drum audio from frame 1: built to reach non-followers and to be pinned as the profile's first impression.",
  "caption": """Your whole bateria, in your pocket 🥁🇧🇷

Drumline is a practice app for batucada and samba-reggae bands. The leader writes the groove and the breaks; everyone practises them on their phone.

🔁 Loop the groove
📣 Fire a break with the whistle count-in
🎚️ Mute your drum and play your part over the band

Sound on 🔊 Every hit you hear is the app's own drum sounds.
Android & iOS · link in bio

🇧🇷 Sua bateria inteira no bolso. O mestre escreve o groove e os breques, e todo mundo ensaia no celular. Android e iOS, link na bio.""",
  "hashtags": ["#batucada", "#sambareggae", "#percussion", "#bateria", "#samba"],
  "alt_text": "Animated step grid of a batucada groove (Repinique, Caixa, Dobrada, Fundu) lighting up in time with the drums, then a whistle count-in 1-2-3-4 and a break, ending on the Drumline logo.",
  "first_comment": "Which instrument do you play? 👇 Repinique, caixa, surdo, timbal… we'll make the next one for you.",
  "cover_note": "Custom cover (cover.jpg). Headline sits inside the centre 3:4 area so the profile grid crop keeps it."
 },
 {
  "id": "02-carousel-what-is-drumline", "type": "CAROUSEL", "pin": 2,
  "images": slides("02-carousel-what-is-drumline", 7),
  "planned": "2026-12-03T18:45:00Z",
  "why": "Explainer carousel built to be saved and sent. Posted 15 min after the hero Reel, so anyone who taps through to the profile understands the app in one swipe.",
  "caption": """Save this for your next rehearsal 🔖 How Drumline works for a batucada band, in 5 steps:

1️⃣ The leader writes the groove + breaks in a step grid (rolls, flams, ghost notes, triplets)
2️⃣ Send the rhythm on WhatsApp as one .drumline file, with recorded calls included
3️⃣ Everyone loops the groove and fires breaks with the whistle count-in
4️⃣ Mute your drum, solo a part, set any tempo from 60 to 200 BPM
5️⃣ Shuffle mode fires breaks at random so you react like on the street

Works offline. Android & iOS, link in bio.
Send this to your mestre 👀

🇧🇷 Como o Drumline funciona: o mestre escreve o groove e os breques, manda pelo WhatsApp, e a bateria toda ensaia no celular, mesmo sem internet.""",
  "hashtags": ["#batucada", "#sambareggae", "#percussion", "#bateria", "#samba"],
  "alt_text": [
    "Cover: 'Your band's rhythms. On every phone.' above a step grid of a batucada groove.",
    "Step 1: the leader writes the groove and breaks in a step grid for every drum.",
    "Step 2: a WhatsApp message with a 'Samba Reggae.drumline' file and a reply 'Got it. Practising tonight'.",
    "Step 3: break buttons (Opening, Break One, Funky, Chicken, Fadida, Closing) with Break One highlighted.",
    "Step 4: mixer with volume sliders and Mute/Solo buttons; Caixa is muted.",
    "Step 5: Shuffle playlist with bars between breaks set to a 2 to 6 range.",
    "Drumline logo: works offline, Android and iOS, link in bio."],
  "first_comment": None
 },
 {
  "id": "03-reel-random-breaks", "type": "REELS", "pin": 3,
  "video": "drafts/03-reel-random-breaks/reel.mp4", "cover": "drafts/03-reel-random-breaks/cover.jpg",
  "planned": "2026-12-06T18:30:00Z",
  "why": "A challenge Reel ('did you catch both?') that viewers rewatch and answer in the comments, which is what pushes it to new people. It shows Shuffle mode with a real recorded call.",
  "caption": """Random breaks: did you catch both? 👀🥁

This is Drumline's Shuffle mode. Breaks fire in random order with random gaps, so you train your reaction to the call, not your memory of the arrangement.

Set the breaks, set how many bars between them, press Start, and play along.

Comment 2/2 if you caught both 👇
Android & iOS · link in bio

🇧🇷 Breques aleatórios: você pegou os dois? O modo Shuffle dispara os breques em ordem aleatória, como no ensaio de verdade.""",
  "hashtags": ["#batucada", "#sambareggae", "#percussionist", "#bateria", "#drumpractice"],
  "alt_text": "Batucada groove plays on an animated step grid while a row of break names shuffles; a voice call and whistle count-in trigger the 'Explosion' break, then 'Break Four'.",
  "first_comment": None,
  "cover_note": "Custom cover (cover.jpg)."
 },
 {
  "id": "04-carousel-bahia-rio", "type": "CAROUSEL", "pin": None,
  "images": slides("04-carousel-bahia-rio", 6),
  "planned": "2026-12-08T22:00:00Z",
  "why": "A culture post for both Brazil and Europe. 'Fundu or Surdo 1?' starts friendly debates in the comments and gets shared between band members. Posted in Brazil's evening.",
  "caption": """Fundu or Surdo 1? 🤔 Same drums, two names. A quick Bahia vs Rio cheat sheet:

🥁 Fundu = Surdo 1 (primeira / marcação)
🥁 Dobrada 1 = Surdo 2 (segunda / resposta)
🥁 Dobrada 2 = Surdo 3 (terceira / corte)

In Drumline you choose Bahia or Rio names for each rhythm. The notes stay the same; only the labels change.

What does your band say? Comment B for Bahia, R for Rio 👇

🇧🇷 Fundu ou Surdo 1? Mesmos tambores, nomes diferentes. Na sua bateria é Bahia ou Rio? Comenta B ou R 👇""",
  "hashtags": ["#surdo", "#batucada", "#sambareggae", "#escoladesamba", "#percussao"],
  "alt_text": [
    "Cover: 'Fundu or Surdo 1?' with three green and gold surdo drums.",
    "Fundu (Bahia) equals Surdo 1 (Rio): primeira / marcação, holds beats 2 and 4.",
    "Dobrada 1 (Bahia) equals Surdo 2 (Rio): segunda / resposta, answers on 1 and 3.",
    "Dobrada 2 (Bahia) equals Surdo 3 (Rio): terceira / corte.",
    "In Drumline, pick Bahia or Rio instrument names per rhythm.",
    "What does your band say? Comment B for Bahia, R for Rio."],
  "first_comment": None
 },
 {
  "id": "05-reel-learn-slow", "type": "REELS", "pin": None,
  "video": "drafts/05-reel-learn-slow/reel.mp4", "cover": "drafts/05-reel-learn-slow/cover.jpg",
  "planned": "2026-12-10T18:30:00Z",
  "why": "A practice tip people can use with or without the app. The jump from 70 to 112 BPM is a payoff that makes people watch again and save.",
  "caption": """Learn it at 70. Play it at 112. 🐢➡️🐆

The fastest way to nail a break: play it slow until it's boring, then bring it up to tempo.

In Drumline the tempo slider goes from 60 to 200 BPM, or you can tap the beat with the hand button. Same break, your speed.

Save this for the break you keep missing 🔖
Android & iOS · link in bio

🇧🇷 Aprende devagar, toca no andamento. No Drumline o andamento vai de 60 a 200 BPM.""",
  "hashtags": ["#batucada", "#samba", "#percussion", "#drumpractice", "#sambareggae"],
  "alt_text": "The same batucada break plays first at 70 BPM, then at 112 BPM, on an animated step grid with a tempo slider moving from 70 to 112.",
  "first_comment": None,
  "cover_note": "Custom cover (cover.jpg)."
 },
 {
  "id": "06-reel-mute-your-part", "type": "REELS", "pin": None,
  "video": "drafts/06-reel-mute-your-part/reel.mp4", "cover": "drafts/06-reel-mute-your-part/cover.jpg",
  "planned": "2026-12-13T18:30:00Z",
  "why": "Speaks directly to caixa players (the biggest section in most bands). The muted row leaves a gap the viewer wants to fill, and it loops cleanly.",
  "caption": """Caixa players, this one's for you 🥁

Full band, then mute your drum and play your part over everyone else. The groove keeps going; the gap is yours to fill.

Drumline's mixer lets you mute your instrument, solo any part to learn it, and set each drum's volume (saved with the rhythm).

Tag your caixa section 👇
Android & iOS · link in bio

🇧🇷 Caixa, essa é pra você: silencia o seu tambor e toca junto com a bateria inteira.""",
  "hashtags": ["#batucada", "#caixa", "#sambareggae", "#bateria", "#percussion"],
  "alt_text": "A batucada groove plays on an animated step grid; the Caixa row gets muted (its M button turns gold and the row dims) while the other drums keep playing.",
  "first_comment": None,
  "cover_note": "Custom cover (cover.jpg)."
 },
]

STORIES = [
 {"file": "drafts/stories/01-start-1-what.jpg", "highlight": "Start", "planned": "2026-12-03T19:00:00Z"},
 {"file": "drafts/stories/02-start-2-how.jpg", "highlight": "Start", "planned": "2026-12-03T19:00:00Z"},
 {"file": "drafts/stories/03-start-3-offline.jpg", "highlight": "Start", "planned": "2026-12-03T19:00:00Z"},
 {"file": "drafts/stories/09-getit-1-download.jpg", "highlight": "Get it", "planned": "2026-12-03T19:05:00Z",
  "note": "Add the Play Store link sticker in the Instagram app (the API can't add link stickers). Post it a second time with the App Store link sticker."},
 {"file": "drafts/stories/04-practice-1-tempo.jpg", "highlight": "Practice", "planned": "2026-12-05T11:00:00Z"},
 {"file": "drafts/stories/05-practice-2-shuffle.jpg", "highlight": "Practice", "planned": "2026-12-05T11:00:00Z"},
 {"file": "drafts/stories/06-practice-3-mixer.jpg", "highlight": "Practice", "planned": "2026-12-05T11:00:00Z"},
 {"file": "drafts/stories/07-bands-1-share.jpg", "highlight": "Bands", "planned": "2026-12-09T18:30:00Z"},
 {"file": "drafts/stories/08-bands-2-update.jpg", "highlight": "Bands", "planned": "2026-12-09T18:30:00Z"},
]
HIGHLIGHTS = [
 {"name": "Start", "cover": "profile/highlight-covers/1-start.jpg"},
 {"name": "Practice", "cover": "profile/highlight-covers/2-practice.jpg"},
 {"name": "Bands", "cover": "profile/highlight-covers/3-bands.jpg"},
 {"name": "Get it", "cover": "profile/highlight-covers/4-get-it.jpg"},
]
PROFILE = {
 "username": "drumline.app",
 "name": "Drumline · Batucada & Samba",
 "category": "App page",
 "bio": "Practice app for batucada & samba bands 🥁🇧🇷\nLoop the groove, fire breaks, mute your part\nAndroid & iOS ⬇️",
 "links": [{"title": "Android · Google Play", "url": PLAY}, {"title": "iPhone · App Store", "url": APPSTORE}],
 "picture": "profile/profile-picture-1080.jpg",
}

def main():
    for p in POSTS:
        d = {k: v for k, v in p.items() if k not in ("id",)}
        prev = os.path.join(ROOT, "drafts", p["id"], "post.json")
        d["status"] = json.load(open(prev)).get("status", "draft") if os.path.exists(prev) else "draft"  # keep owner's approval
        d["media_urls"] = {k: (RAW + v if isinstance(v, str) else [RAW + x for x in v])
                           for k, v in p.items() if k in ("video", "cover", "images")}
        d["full_caption"] = p["caption"] + "\n\n" + " ".join(p["hashtags"])
        assert len(p["hashtags"]) <= 5, p["id"]
        assert len(d["full_caption"]) <= 2200, p["id"]
        for bad in ("free", "subscription", "marching", " pro ", "price", "€", "$"):
            assert bad not in d["full_caption"].lower(), (p["id"], bad)
        json.dump(d, open(os.path.join(ROOT, "drafts", p["id"], "post.json"), "w"), indent=2, ensure_ascii=False)
    json.dump({"status": "draft", "stories": STORIES, "highlights": HIGHLIGHTS},
              open(os.path.join(ROOT, "drafts", "stories", "stories.json"), "w"), indent=2, ensure_ascii=False)
    os.makedirs(os.path.join(ROOT, "mock"), exist_ok=True)
    json.dump({"raw": RAW, "profile": PROFILE, "posts": POSTS, "stories": STORIES, "highlights": HIGHLIGHTS},
              open(os.path.join(ROOT, "mock", "data.json"), "w"), indent=2, ensure_ascii=False)
    print("ok", len(PROFILE["bio"]), "bio chars;", len(PROFILE["name"]), "name chars")

if __name__ == "__main__":
    main()
