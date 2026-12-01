# @drumline.app: launch strategy (first month)

## Positioning
**"Write it. Share it. Play it."** Drumline is the app batucada, samba and samba-reggae bands use to write their rhythms and breaks, share them with the band, and practice them on their phones.
*Why:* Drumline is more than a practice tool. The leader writes, the band gets the file, and everyone plays. Three verbs cover all of it, and they still read in 1 second on a Reel's end card.
Supporting line for Reels: *"Your whole bateria, in your pocket."*

**Audience (in priority order):**
1. Band members (caixa, repinique, surdo/fundu players) in blocos, baterias and community samba bands.
2. Band leaders and mestres, who choose the tool for the whole band. One leader brings 20–60 members.
3. Percussion teachers and workshop leaders.

Markets: Brazil, the UK, DE, NL, FR, ES, PT, and Israel.

**Content pillars (repeat these):**
| Pillar | What | Format | Why |
|---|---|---|---|
| **1. Hear it** | The app playing real grooves and breaks with real drum audio | Reels | Sound-on demos are what stop a percussionist's thumb. |
| **2. Practice better** | Tips that work even without the app (slow then fast, react to calls, solo your part) | Reels and carousels | Useful content gets saved and sent, and those signals drive reach. |
| **3. Bateria culture** | Drum names across blocos, instrument roles, break vocabulary | Carousels | Starts friendly debates in the comments and gets shared between band members. |
| **4. For bands** | Sharing a rhythm with the band, updating it, recorded calls | Carousels and Stories | Convinces the leader, who brings the whole band. |

## Format mix
- **Reels: about 60%.** They are the only format Instagram actively shows to people who don't follow you, and with 0 followers that's all of our reach.
- **Carousels: about 40%.** They get the most saves and shares, and Instagram shows them a second time to people who swiped past slide 1.
- **Single images: none for now.** They give the lowest reach of any format, and a carousel does the same job better.
- **Stories: 3–5 a week.** They only reach existing followers, so they are for keeping people, not finding them. We use them to fill the Highlights, which act as the profile's FAQ.

## Schedule
**Cadence:** a grid post every ~2 days for the first 9 days (6 posts), then 3 a week. *Why:* the account starts empty, so a fuller grid early on converts profile visitors. After that, consistency matters more than volume.

**Times:** **18:30 UTC** by default (19:30 CET, 20:30 Israel, 15:30 Brasília). Brazil-first posts go at **22:00 UTC** (19:00 Brasília). *Why:* 18:30 UTC hits the evening in Europe and Israel, and Brazil after work. Brazil's own prime time needs its own slot.

**First batch.** Day 0 is the day you approve; `python3 tools/posts.py --start YYYY-MM-DD` shifts everything.
| Day | UTC | Post | Pin |
|---|---|---|---|
| 0 | 18:30 | 01 Reel: *Your whole bateria, in your pocket* (hero) | 📌 1 |
| 0 | 18:45 | 02 Carousel: *How Drumline works* | 📌 2 |
| 0 | 19:00 | Stories: Start ×3 + Get it | |
| 1 | 18:30 | Stories: Practice ×3 | |
| 2 | 18:30 | 03 Reel: *Random breaks: did you catch both?* | 📌 3 |
| 3 | 18:30 | Stories: Bands ×2 | |
| 4 | 22:00 | 04 Carousel: *Fundu or Surdo 1?* (Brazil slot) | |
| 6 | 18:30 | 05 Reel: *Learn it at 85, play it at 125* | |
| 8 | 18:30 | 06 Reel: *Can't hear your part? Solo it* | |

Posts 01 and 02 go out together on day 0 so that the first profile visitors see a grid that explains the app, not a single lonely post.
**Next app release:** the next batch is planned around it. This batch builds the audience before it lands.

## Language
**English first, followed by a short Portuguese (pt-BR) paragraph in every caption. On-screen text in English only.**
*Why:* English covers Europe and Israel. The Portuguese reaches Brazil and Portugal and is indexed by Instagram search. Keeping it short means it doesn't push the English hook below "…more".

## Hashtags and keywords
- **5 hashtags maximum per post** (Instagram is rolling out a 5-hashtag cap). All go in the caption, none in a comment.
- **Keywords matter more than hashtags now.** Instagram search reads the Name field ("Drumline · Batucada"), the bio and the first line of each caption. So every caption opens with plain words: *batucada, samba-reggae, bateria, caixa, surdo, breaks*.
- **Sets:**
  - Core: `#batucada #sambareggae #percussion #bateria #samba`
  - Practice: `#drumpractice #percussionist`
  - Brazil and culture: `#surdo #bloco #percussao`
  - Instrument call-outs: `#caixa #repinique`
- **Skip `#drumline` for now.** That hashtag is mostly US marching-band content and pulls the wrong audience for batucada posts.

## What success looks like after 4 weeks
| Metric | Target | Why it matters |
|---|---|---|
| Reach from non-followers | ≥ 70% of total reach | Shows Instagram is pushing us to new people. |
| Reel 3-second hold | ≥ 60% | Shows the hook works. |
| Reel average watch time | ≥ 50% of length | Shows the content works. |
| Shares + saves per post | ≥ 2% of reach | The strongest ranking signals. |
| Profile visits → link taps | ≥ 8% | Shows the profile converts visitors. |
| Followers | 300–1,000 | A realistic range for a niche account. Not the main goal. |
| Store installs | A visible bump in Play Console and App Store Connect | The real goal. |

Check Insights weekly. For each new Reel, compare it with the best one so far, then make more of what won.

## Owner notes
- Reply to every comment within the first hour after posting. Early conversation is the biggest boost a new account can give itself.
- Share each Reel to your Story yourself (Instagram's "share to story" button), and ask band friends to *send* it on. A send counts for far more than a like.
- With 0 followers, every Reel already goes to non-followers, so **Trial Reels** add nothing yet. Start using them after about 500 followers to test two hooks against each other.
- If a post flops, archive it instead of deleting it. Archiving is reversible, and one weak post doesn't hurt the account.
- The API can't add link stickers, music or collabs. Do those in the Instagram app, in the 2 minutes after a post goes out.
- One real clip of a band rehearsing (see `SHOT-LIST.md`) will beat every animation here. Real people win on Instagram.
