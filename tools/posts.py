#!/usr/bin/env python3
"""Single source of truth for the first content batch.
Writes drafts/NN-slug/post.json, drafts/stories/stories.json and mock/data.json.

    python3 tools/posts.py                    # schedule starts on START below
    python3 tools/posts.py --start 2026-12-03 # shift the whole schedule to a new start day

Planned times are UTC. An owner's "approved"/"published" status in an existing post.json is kept.
"""
import datetime as dt, json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW = "https://raw.githubusercontent.com/Shakedash-dev/drumline-media/main/"
PLAY = "https://play.google.com/store/apps/details?id=dev.drumline.drumline"
APPSTORE = "https://apps.apple.com/us/app/drumline-batucada/id6807770152"
START = "2026-12-01"   # day 0 = the day the owner approves the first posts

def when(day, hhmm):
    d = dt.date.fromisoformat(START) + dt.timedelta(days=day)
    return f"{d.isoformat()}T{hhmm}:00Z"

def slides(folder, n):
    return [f"drafts/{folder}/slide-{i:02d}.jpg" for i in range(1, n + 1)]

def build_posts():
    return [
 {
  "id": "01-reel-pocket-bateria", "type": "REELS", "pin": 1,
  "video": "drafts/01-reel-pocket-bateria/reel.mp4", "cover": "drafts/01-reel-pocket-bateria/cover.jpg",
  "planned": when(0, "18:30"),
  "why": "Hero Reel: the whole app in 18 s with real drum audio from frame 1 (groove, whistle count-in, the 'chicken' break with its triplets). Built to reach non-followers, then pinned as the profile's first impression.",
  "caption": """Your whole bateria, in your pocket 🥁🇧🇷

Drumline is the practice app for batucada and samba-reggae bands. The leader writes the groove and the breaks; everyone practices them on their phone.

🔁 Loop the groove and play along
📣 Fire a break with the whistle count-in
🎚️ Solo your drum to hear exactly what you play

Sound on 🔊 Every hit you hear is the app's own drum sounds.
Write it. Share it. Play it. Link in bio.

🇧🇷 Sua bateria inteira no bolso. O mestre escreve o groove e os breques, e todo mundo ensaia no celular. Link na bio.""",
  "hashtags": ["#batucada", "#sambareggae", "#percussion", "#bateria", "#samba"],
  "alt_text": "Animated step grid of a batucada groove (Repinique, Caixa, Dobrada, Fundu) lighting up in time with the drums, then a whistle count-in 1-2-3-4 and a break with rolls and triplets, ending on the Drumline logo and 'Write it. Share it. Play it.'",
  "first_comment": "Which drum do you play? 👇 Repinique, caixa, surdo, timbal… we'll make the next one for you.",
  "cover_note": "Custom cover (cover.jpg). Headline sits inside the centre 3:4 area so the profile grid crop keeps it."
 },
 {
  "id": "02-carousel-what-is-drumline", "type": "CAROUSEL", "pin": 2,
  "images": slides("02-carousel-what-is-drumline", 7),
  "planned": when(0, "18:45"),
  "why": "Explainer carousel built to be saved and sent. Posted 15 min after the hero Reel, so anyone who taps through to the profile understands the app in one swipe.",
  "caption": """Save this for your next rehearsal 🔖 How Drumline works for a batucada band, in 5 steps:

1️⃣ The leader writes the groove + breaks in a step grid (rolls, flams, ghost notes, triplets)
2️⃣ Share the rhythm with the band as one .drumline file, recorded calls included
3️⃣ Everyone loops the groove and fires breaks with the whistle count-in
4️⃣ Solo your drum to hear only your part, and adjust the tempo
5️⃣ Shuffle fires breaks at random, so you react like on the street

Write it. Share it. Play it. Link in bio.
Send this to your mestre 👀

🇧🇷 Como o Drumline funciona: o mestre escreve o groove e os breques, compartilha com a bateria, e todo mundo ensaia no celular.""",
  "hashtags": ["#batucada", "#sambareggae", "#percussion", "#bateria", "#samba"],
  "alt_text": [
    "Cover: 'Your band's rhythms. On every phone.' above a step grid of a batucada groove.",
    "Step 1: the leader writes the groove and breaks in a step grid for every drum.",
    "Step 2: a band group chat where Ana shares 'Samba Reggae.drumline' and members reply.",
    "Step 3: break buttons (Opening, Break One, Funky, Chicken, Fadida, Closing) with Break One highlighted.",
    "Step 4: mixer with Caixa on Solo; the other drums are dimmed.",
    "Step 5: Shuffle playlist with bars between breaks set to a 2 to 6 range.",
    "Drumline logo: Write it. Share it. Play it. Practice anywhere, anytime."],
  "first_comment": None
 },
 {
  "id": "03-reel-random-breaks", "type": "REELS", "pin": 3,
  "video": "drafts/03-reel-random-breaks/reel.mp4", "cover": "drafts/03-reel-random-breaks/cover.jpg",
  "planned": when(2, "18:30"),
  "why": "Challenge Reel: a 'Next break: ?' card, then the recorded call reveals which break is coming. Viewers rewatch to catch it, and the comments push it to new people. Shows Shuffle mode with real calls.",
  "caption": """Random breaks: did you catch both? 👀🥁

This is Drumline's Shuffle mode. The app picks the next break and when it comes. You hear the call, the whistle counts you in, and you hit it.

Set the breaks, set how many bars between them, press Start, and play along.

Comment 2/2 if you caught both 👇
Link in bio

🇧🇷 Breques aleatórios: você pegou os dois? O modo Shuffle escolhe o próximo breque. Você escuta a chamada e entra.""",
  "hashtags": ["#batucada", "#sambareggae", "#percussionist", "#bateria", "#drumpractice"],
  "alt_text": "A groove plays on an animated step grid under a 'Next break: ?' card. A voice call reveals 'Break 5', the whistle counts in and the band plays it; then the same happens with 'Break 3'.",
  "first_comment": None,
  "cover_note": "Custom cover (cover.jpg)."
 },
 {
  "id": "04-carousel-bahia-rio", "type": "CAROUSEL", "pin": None,
  "images": slides("04-carousel-bahia-rio", 4),
  "planned": when(4, "22:00"),
  "why": "Culture post for Brazil and Europe. 'Fundu or Surdo 1?' invites every bloco to say what they call their drums (comments + shares between members). Posted in Brazil's evening.",
  "caption": """Fundu or Surdo 1? 🤔 Same drums, different names, depending on your bloco.

🥁 Fundu = Surdo 1
🥁 Dobrada 1 = Surdo 2
🥁 Dobrada 2 = Surdo 3

In Drumline you choose Bahia or Rio names for each rhythm. The notes stay the same; only the labels change.

What does your bloco call them? Tell us in the comments, with your bloco and city 👇

🇧🇷 Fundu ou Surdo 1? Como o seu bloco chama os surdos? Conta aqui nos comentários, com o nome do bloco e a cidade 👇""",
  "hashtags": ["#surdo", "#batucada", "#sambareggae", "#bloco", "#percussao"],
  "alt_text": [
    "Cover: 'Fundu or Surdo 1?' with three green and gold surdo drums.",
    "Cheat sheet: Fundu equals Surdo 1, Dobrada 1 equals Surdo 2, Dobrada 2 equals Surdo 3.",
    "In Drumline, pick Bahia or Rio instrument names per rhythm.",
    "What does your bloco call them? Tell us in the comments, with your bloco and city."],
  "first_comment": None
 },
 {
  "id": "05-reel-learn-slow", "type": "REELS", "pin": None,
  "video": "drafts/05-reel-learn-slow/reel.mp4", "cover": "drafts/05-reel-learn-slow/cover.jpg",
  "planned": when(6, "18:30"),
  "why": "Practice tip with a real payoff: a hard 5-bar break (rolls, sextuplets) at 85 BPM, then the same break at 125. Useful even without the app, so it gets saved.",
  "caption": """Learn it at 85. Play it at 125. 🐢➡️🐆

The fastest way to nail a hard break: play it slow until it's boring, then bring it up to tempo. This one has rolls and sextuplets.

In Drumline you pick the BPM, or tap it in. Same break, your speed.

Save this for the break you keep missing 🔖
Link in bio

🇧🇷 Aprende devagar, toca no andamento. No Drumline você escolhe o BPM, ou marca no toque.""",
  "hashtags": ["#batucada", "#samba", "#percussion", "#drumpractice", "#sambareggae"],
  "alt_text": "A complex break with rolls and sextuplets plays on an animated step grid at 85 BPM, then again at 125 BPM, with a tempo slider and a TAP button.",
  "first_comment": None,
  "cover_note": "Custom cover (cover.jpg)."
 },
 {
  "id": "06-reel-solo-your-part", "type": "REELS", "pin": None,
  "video": "drafts/06-reel-solo-your-part/reel.mp4", "cover": "drafts/06-reel-solo-your-part/cover.jpg",
  "planned": when(8, "18:30"),
  "why": "Speaks to caixa players (the biggest section in most bands): full band, then Caixa on Solo so you hear exactly your part, then the band comes back. The learning use case in 14 s.",
  "caption": """Can't hear your part in the full band? Solo it 🥁

Full band, then Caixa on Solo: now you hear exactly what you're supposed to play. Learn it, then bring the band back in and play along.

Drumline's mixer lets you solo any drum, mute one, and set each drum's volume (saved with the rhythm).

Tag your caixa section 👇
Link in bio

🇧🇷 Não escuta a sua parte no meio da bateria? Coloca a caixa no Solo e escuta só o que você tem que tocar.""",
  "hashtags": ["#batucada", "#caixa", "#sambareggae", "#bateria", "#percussion"],
  "alt_text": "A batucada groove plays on an animated step grid; the S button on Caixa turns gold and the other drums dim and go silent, so only the caixa part is heard; then the full band returns.",
  "first_comment": None,
  "cover_note": "Custom cover (cover.jpg)."
 },
 # ---------------- batch 2 ----------------
 {
  "id": "07-reel-name-the-drum", "type": "REELS", "pin": None,
  "video": "drafts/07-reel-name-the-drum/reel.mp4", "cover": "drafts/07-reel-name-the-drum/cover.jpg",
  "planned": when(10, "18:30"),
  "why": "Hard-mode ear quiz, as you asked: three pairs that are easy to mix up (tamborim or repinique, fundu or dobrada, repinique or timbau), each from a different rhythm. People watch to the end to check their score and comment it.",
  "caption": """Ear test, hard mode 👂🥁 Can you tell them apart?

Round 1: tamborim or repinique?
Round 2: fundu or dobrada?
Round 3: repinique or timbau?

One drum plays alone each round. Pick A or B before the answer shows. Three rhythms: escola samba, samba reggae, and samba reggae with timbal.

Comment your score: 3/3? 👇
In Drumline you can Solo any drum to learn exactly what it plays. Link in bio.

🇧🇷 Teste de ouvido, modo difícil: tamborim ou repique? Fundo ou dobra? Repique ou timbal? Comenta quantos acertou 👇""",
  "hashtags": ["#batucada", "#sambareggae", "#percussion", "#bateria", "#eartraining"],
  "alt_text": "A three-round ear quiz. Each round one drum plays alone on a step grid with its name hidden and two options: Tamborim or Repinique, Fundu or Dobrada, Repinique or Timbau. The right answer lights up, then the full band plays.",
  "first_comment": "Be honest: did you get round 3? 😅",
  "cover_note": "Custom cover (cover.jpg)."
 },
 {
  "id": "08-reel-one-drum-at-a-time", "type": "REELS", "pin": None,
  "video": "drafts/08-reel-one-drum-at-a-time/reel.mp4", "cover": "drafts/08-reel-one-drum-at-a-time/cover.jpg",
  "planned": when(12, "18:30"),
  "why": "An escola-style groove (Avenida) built layer by layer: surdos, + caixa, + repinique, + tamborim, then agogô and shaker. Each new drum is a small payoff and the full bateria is the big one. A new rhythm, so the grid looks and sounds different from the earlier posts.",
  "caption": """A samba bateria, one drum at a time 🥁

The surdos. Add the caixa. The repinique. The tamborim. Then agogô and shaker. That's a bateria.

This is the fastest way to understand a groove: hear each part come in, then hear what it does to the whole.

In Drumline you can mute and unmute any drum while the groove plays.

Which drum would you miss most? 👇
Link in bio

🇧🇷 Um groove de batucada, um tambor de cada vez. Qual deles faria mais falta? 👇""",
  "hashtags": ["#batucada", "#samba", "#percussion", "#bateria", "#sambareggae"],
  "alt_text": "A step grid of an escola-style samba starts with only the three surdos playing; caixa, repinique, tamborim, then agogô and shaker are added one after another until the whole bateria plays.",
  "first_comment": "Team fundu, caixa or repinique? 🥁",
  "cover_note": "Custom cover (cover.jpg)."
 },
 {
  "id": "09-reel-ghost-notes", "type": "REELS", "pin": None,
  "video": "drafts/09-reel-ghost-notes/reel.mp4", "cover": "drafts/09-reel-ghost-notes/cover.jpg",
  "planned": when(16, "18:30"),
  "why": "An A/B you can hear in seconds: a samba reggae caixa (Ladeira) without ghost notes, then with them, then with the band and timbal. 'Something's missing' opens a question the sound answers. New rhythm, as you asked.",
  "caption": """Something's missing… hear it? 👻🥁

Same samba reggae caixa groove, twice. First with only the main hits. Then with the ghost notes: the soft notes in between.

They're the quietest notes in the bar, and the groove doesn't swing without them.

In Drumline: long-press an empty step and choose "Fill ghosts to end of bar".

Caixa players, tag the one who plays every note at full volume 😅
Link in bio

🇧🇷 Mesma levada de caixa, com e sem as notas fantasma. Dá pra ouvir a diferença?""",
  "hashtags": ["#caixa", "#batucada", "#ghostnotes", "#sambareggae", "#percussion"],
  "alt_text": "A caixa part plays alone without ghost notes, then the ghost notes appear on the step grid and the part sounds fuller, then the full band joins.",
  "first_comment": "Ghost notes: do you count them or feel them? 👇",
  "cover_note": "Custom cover (cover.jpg)."
 },
 {
  "id": "10-reel-tap-by-tap", "type": "REELS", "pin": None,
  "video": "drafts/10-reel-tap-by-tap/reel.mp4", "cover": "drafts/10-reel-tap-by-tap/cover.jpg",
  "planned": when(18, "18:30"),
  "why": "Shows the 'Write it' part of the slogan: an empty grid fills note by note (each tap sounds) with a unison 3-3-4 bossa for the whole bateria, then the whistle counts in and the break plays. A new rhythm (Avenida) with 8 instruments.",
  "caption": """From an empty grid to a break 🥁✍️

Tap a step, hear the note. One drum at a time, every row gets the same 3-3-4. Then press play: the whistle counts in and the whole bateria hits it together.

Mestres: this is how your break gets from your head to every phone in the band.

Write it. Share it. Play it. Link in bio.

🇧🇷 De uma grade vazia a um breque: toque por toque. Depois é só compartilhar com a bateria.""",
  "hashtags": ["#batucada", "#sambareggae", "#mestredebateria", "#bateria", "#percussion"],
  "alt_text": "An empty eight-row step grid fills in note by note, one instrument row at a time from repinique down to fundu, each tap sounding its drum, until a unison 3-3-4 break is written. A whistle counts 1-2-3-4 and the break plays, followed by the groove.",
  "first_comment": "What's the name of your band's hardest break? 👇",
  "cover_note": "Custom cover (cover.jpg). The writing is sped up; the notes are the 'Bossa da Bateria' break from the Avenida test rhythm."
 },
 {
  "id": "11-carousel-missing-the-break", "type": "CAROUSEL", "pin": None,
  "images": slides("11-carousel-missing-the-break", 7),
  "planned": when(14, "22:00"),
  "why": "Useful to any percussionist, with or without the app: 5 practice mistakes and their fixes. The last slide asks people to send it to 'the one who always misses it', which is the share trigger. Built for saves and sends.",
  "caption": """Still missing that break? It's usually one of these 5 👇

1️⃣ You practice at full speed → slow it down until it's easy
2️⃣ You can't hear your part → solo your drum
3️⃣ You only know the breaks in order → shuffle them
4️⃣ You come in late → practice with the count-in
5️⃣ You only play at rehearsal → five minutes a day

Save this for your next practice 🔖 and send it to the one who always misses it 😅

All five are built into Drumline. Link in bio.

🇧🇷 Ainda errando aquele breque? 5 erros de estudo e como resolver. Salva e manda pra quem sempre erra 😅""",
  "hashtags": ["#batucada", "#drumpractice", "#percussion", "#sambareggae", "#bateria"],
  "alt_text": [
    "Cover: 'Still missing that break?' with a count 1, 2, 3, 4 and a red X: you came in late again.",
    "Mistake 1: practicing at full speed. Fix: slow it down until it's easy; tempo steps from 85 up to the band tempo of 125 BPM.",
    "Mistake 2: you can't hear your own part. Fix: solo your drum in the mixer.",
    "Mistake 3: you only know the breaks in order. Fix: shuffle them, next break unknown.",
    "Mistake 4: you come in a beat late. Fix: practice with the count-in, 1 2 3 4 go.",
    "Mistake 5: you only play at rehearsal. Fix: five minutes every day.",
    "Send this to the one who always misses it, then save it."],
  "first_comment": "Which number is you? Be honest 👇"
 },
 {
  "id": "12-carousel-teach-a-break", "type": "CAROUSEL", "pin": None,
  "images": slides("12-carousel-teach-a-break", 7),
  "planned": when(20, "18:30"),
  "why": "Aimed at band leaders, who bring the whole band with them. Shows the 5 things a leader can send for a new break (pattern, recorded call, words, PDF, one file), ending with 'know a band leader? send them this'.",
  "caption": """Band leaders: teaching a new break this week? 🥁

Send your band everything they need to learn it before rehearsal:

1️⃣ The pattern: every drum, every hit
2️⃣ Your call, recorded in your own voice
3️⃣ The words, shown on screen while it plays
4️⃣ Notation as a PDF, for the ones who like paper
5️⃣ One file to share. Change something, send it again, everyone updates

Less time re-explaining, more time playing.

Know a mestre? Send them this 👀
Write it. Share it. Play it. Link in bio.

🇧🇷 Mestres: vai ensinar um breque novo? Mande pra bateria o padrão, a chamada gravada, a letra e a partitura, num arquivo só.""",
  "hashtags": ["#mestredebateria", "#batucada", "#sambareggae", "#bateria", "#bloco"],
  "alt_text": [
    "Cover: 'Teaching a new break? Send this.' with a list: the pattern, your call, the words, notation, one file.",
    "1. The pattern: a step grid with a row for every drum.",
    "2. Your call, recorded: a record button and a voice waveform labelled 'Break One!'.",
    "3. The words on screen: the break name with its words shown underneath.",
    "4. Notation to print: the app's PDF layout, one bar with beat columns, coloured rows per drum, dots for hits, circles for ghost notes, r for rim and dashes for rests.",
    "5. One file for the whole band: a group chat with a .drumline file shared.",
    "Drumline: Write it. Share it. Play it. Know a band leader? Send them this."],
  "first_comment": None
 },
]

def build_stories():
    return [
 {"file": "drafts/stories/01-start-1-what.jpg", "highlight": "Start", "planned": when(0, "19:00")},
 {"file": "drafts/stories/02-start-2-how.jpg", "highlight": "Start", "planned": when(0, "19:00")},
 {"file": "drafts/stories/03-start-3-anywhere.jpg", "highlight": "Start", "planned": when(0, "19:00")},
 {"file": "drafts/stories/09-getit-1-android.jpg", "highlight": "Download", "planned": when(0, "19:05"),
  "note": "Owner posts this from the app with the Play Store link sticker next to the icon (the API can't add link stickers)."},
 {"file": "drafts/stories/10-getit-2-iphone.jpg", "highlight": "Download", "planned": when(0, "19:05"),
  "note": "Owner posts this from the app with the App Store link sticker next to the icon."},
 {"file": "drafts/stories/04-practice-1-tempo.jpg", "highlight": "Practice", "planned": when(1, "18:30")},
 {"file": "drafts/stories/05-practice-2-shuffle.jpg", "highlight": "Practice", "planned": when(1, "18:30")},
 {"file": "drafts/stories/06-practice-3-mixer.jpg", "highlight": "Practice", "planned": when(1, "18:30")},
 {"file": "drafts/stories/07-bands-1-share.jpg", "highlight": "Bands", "planned": when(3, "18:30")},
 {"file": "drafts/stories/08-bands-2-update.jpg", "highlight": "Bands", "planned": when(3, "18:30")},
    ]

HIGHLIGHTS = [
 {"name": "Start", "cover": "profile/highlight-covers/1-start.jpg"},
 {"name": "Practice", "cover": "profile/highlight-covers/2-practice.jpg"},
 {"name": "Bands", "cover": "profile/highlight-covers/3-bands.jpg"},
 {"name": "Download", "cover": "profile/highlight-covers/4-get-it.jpg"},
]
BIOS = {
 "A": "Practice app for batucada & samba bands 🥁🇧🇷\nWrite breaks, practice with playlists,\nshare with your band ⬇️",
 "B": "Write it. Share it. Play it. 🥁🇧🇷\nThe practice app for batucada & samba bands:\nbreaks, playlists, the whole bateria on every phone",
 "C": "Practice app for batucada & samba bands 🥁🇧🇷\nEdit breaks, practice with playlists, share with your band",
}
PROFILE = {
 "username": "drumline.app",
 "name": "Drumline · Batucada",
 "category": "App page",
 "bio": BIOS["A"], "bios": BIOS, "bio_recommended": "A",
 "links": [{"title": "Get Drumline", "url": "https://drumline-app.github.io/"}],
 "picture": "profile/profile-picture-1080.jpg",
}

def main():
    global START
    if "--start" in sys.argv: START = sys.argv[sys.argv.index("--start") + 1]
    posts, stories = build_posts(), build_stories()
    for b in BIOS.values(): assert len(b) <= 150, (len(b), b)
    assert len(PROFILE["name"]) <= 30
    for p in posts:
        d = {k: v for k, v in p.items() if k not in ("id",)}
        prev = os.path.join(ROOT, "drafts", p["id"], "post.json")
        old = json.load(open(prev)) if os.path.exists(prev) else {}
        d["status"] = old.get("status", "draft")  # keep owner's approval / published state
        for k in ("media_id", "permalink"):
            if k in old: d[k] = old[k]
        d["media_urls"] = {k: (RAW + v if isinstance(v, str) else [RAW + x for x in v])
                           for k, v in p.items() if k in ("video", "cover", "images")}
        d["full_caption"] = p["caption"] + "\n\n" + " ".join(p["hashtags"])
        assert len(p["hashtags"]) <= 5, p["id"]
        assert len(d["full_caption"]) <= 2200, p["id"]
        assert "whatsapp" not in d["full_caption"].lower(), p["id"]
        json.dump(d, open(prev, "w"), indent=2, ensure_ascii=False)
    prev_st = os.path.join(ROOT, "drafts", "stories", "stories.json")
    old = {s["file"]: s.get("status") for s in json.load(open(prev_st))["stories"]} if os.path.exists(prev_st) else {}
    olds = {s["file"]: s for s in json.load(open(prev_st))["stories"]} if os.path.exists(prev_st) else {}
    for s in stories:
        s["status"] = old.get(s["file"]) or "draft"
        if "media_id" in olds.get(s["file"], {}): s["media_id"] = olds[s["file"]]["media_id"]
    json.dump({"stories": stories, "highlights": HIGHLIGHTS}, open(prev_st, "w"), indent=2, ensure_ascii=False)
    for p in posts: p["status"] = json.load(open(os.path.join(ROOT, "drafts", p["id"], "post.json")))["status"]
    json.dump({"raw": RAW, "profile": PROFILE, "posts": posts, "stories": stories, "highlights": HIGHLIGHTS},
              open(os.path.join(ROOT, "mock", "data.json"), "w"), indent=2, ensure_ascii=False)
    print("ok · start", START, "· bios", {k: len(v) for k, v in BIOS.items()}, "· name", len(PROFILE["name"]))

if __name__ == "__main__":
    main()
