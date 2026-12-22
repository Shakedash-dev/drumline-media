#!/usr/bin/env python3
"""Offline Drumline rhythm renderer.

Mixes the app's real WAV samples according to a .drumline file, mirroring the
app's engine closely enough for marketing clips: onset trimming (3% of peak,
150 ms scan), articulation gain x instrument volume x note velocity, rolls
(N hits per slot), flams (50% grace, 15 ms before), per-beat subdivisions,
calling bar + whistle count-in before regular breaks.

Usage: render_audio.py SPEC.json OUT.wav OUT_timeline.json
SPEC = {"rhythm": "...drumline", "tempo": 100, "sections": [
   {"type":"groove","bars":2}, {"type":"break","name":"break one","calling":true,"countin":true},
   {"type":"groove","bars":1, "mute":["snare"]} ], "tail": 1.5}
"""
import json, os, subprocess, sys
import numpy as np

APP = os.environ.get("DRUMLINE_APP", "/home/user/Drumline")
SR = 48000

# instrumentId -> articulationId -> (samplePath, gain); from instrument_repository.dart
INST = {
 "fundu": {"default": ("audio/samples/Fundu.wav", 1.0), "closed": ("audio/samples/Fundu_Closed.wav", 1.0)},
 "dobrada1": {"default": ("audio/samples/Dobrada1.wav", 1.0), "flat": ("audio/samples/Dobrada_Flat.wav", 1.0), "closed": ("audio/samples/Dobrada_Closed.wav", 1.0)},
 "dobrada2": {"default": ("audio/samples/Dobrada2.wav", 1.0), "flat": ("audio/samples/Dobrada_Flat.wav", 1.0), "closed": ("audio/samples/Dobrada_Closed.wav", 1.0)},
 "snare": {"default": ("audio/samples/Snare.wav", 1.3), "ghost": ("audio/samples/Snare_Ghost.wav", 1.3), "rim": ("audio/samples/Snare_Rim.wav", 1.3)},
 "repiki": {"default": ("audio/new_samples/Repinique1.wav", .5), "ghost": ("audio/samples/Repiki_ghost.wav", 1.0), "rim": ("audio/new_samples/RepiniqueRim.wav", .5),
            "rim2": ("audio/samples/Repiki_Rim2.wav", .35), "hand": ("audio/samples/Repiki_Hand.wav", .45), "buzz": ("audio/samples/Repiki_Buzz.wav", .4),
            "slap": ("audio/samples/Repiki_Slap.wav", .45), "outside": ("audio/samples/Repiki_Outside.wav", .3), "blocked": ("audio/samples/Repiki_Blocked.wav", .55)},
 "tamborim": {"default": ("audio/samples/Tamborim_Open.wav", .35), "open2": ("audio/new_samples/Tamborim1.wav", .7), "dry": ("audio/new_samples/TamborimDry.wav", .55), "ghost": ("audio/samples/Tamborim_Open.wav", .14)},
 "agogo1": {"default": ("audio/samples/Agogo1_High.wav", 1.0), "low": ("audio/samples/Agogo1_Low.wav", 1.0)},
 "agogo2": {"default": ("audio/samples/Agogo2_High.wav", 1.0), "low": ("audio/samples/Agogo2_Low.wav", 1.0)},
 "pandeiro": {"default": ("audio/samples/Pandeiro.wav", 1.0), "slap": ("audio/samples/Pandeiro_Slap.wav", 1.0)},
 "shaker": {"default": ("audio/samples/shaker1.wav", 1.0), "shake2": ("audio/samples/shaker2.wav", 1.0)},
 "timbao": {"default": ("audio/new_samples/Timbao1.wav", 1.0), "slap": ("audio/new_samples/TimbaoSlap1.wav", 1.0), "ghost": ("audio/new_samples/Timbao1.wav", .25), "ghost_slap": ("audio/new_samples/TimbaoSlap1.wav", .25)},
 "repiki2": {"default": ("audio/new_samples/RepiniqueLow.wav", .5), "ghost": ("audio/samples/Repiki_ghost.wav", 1.0), "rim": ("audio/samples/Repiki_Rim.wav", 1.0),
             "rim2": ("audio/samples/Repiki_Rim2.wav", .35), "hand": ("audio/samples/Repiki_Hand.wav", .45), "buzz": ("audio/samples/Repiki_Buzz.wav", .4),
             "slap": ("audio/samples/Repiki_Slap.wav", .45), "outside": ("audio/samples/Repiki_Outside.wav", .3), "blocked": ("audio/samples/Repiki_Blocked.wav", .55)},
 "agogo4": {"default": ("audio/new_samples/Agogo4_Lowest.wav", 1.0), "mid1": ("audio/new_samples/Agogo4_Mid1.wav", 1.0), "mid2": ("audio/new_samples/Agogo4_Mid2.wav", 1.0), "highest": ("audio/new_samples/Agogo4_Highest.wav", 1.0)},
 "whistle": {"default": ("audio/samples/Whistle.wav", 1.0)},
}
# Marketing mix (owner feedback: repinique too loud). Multiplies the app's own gains.
DEFAULT_MIX = {"repiki": 0.55, "snare": 1.15, "fundu": 1.25, "dobrada1": 1.0, "tamborim": 1.8}
DEFAULT_CALLING_GAIN = 1.6
_cache = {}

def load(path):
    if path in _cache: return _cache[path]
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", os.path.join(APP, path), "-f", "f32le", "-ac", "2", "-ar", str(SR), "-"],
                         capture_output=True, check=True).stdout
    x = np.frombuffer(raw, dtype=np.float32).reshape(-1, 2).copy()
    peak = np.abs(x).max() if len(x) else 0
    start = 0
    if peak > 0:
        scan = np.abs(x[: int(.150 * SR)]).max(axis=1)
        idx = np.nonzero(scan >= .03 * peak)[0]
        start = int(idx[0]) if len(idx) else 0
    _cache[path] = x[start:]
    return _cache[path]

def subs_for(p, bar, beat):
    for o in p.get("subdivisionOverrides", []):
        if o["bar"] == bar and o["beat"] == beat and "instrumentId" not in o:
            return o["subdivisions"]
    return p.get("defaultSubdivisionsPerBeat", 4)

def pattern_hits(p, t0, beat_dur, label, mute=(), drop_arts=()):
    """Return list of hits (time, inst, art, vel) and the pattern duration."""
    num = p["timeSignature"]["numerator"]
    hits = []
    for e in p["events"]:
        if e["instrumentId"] in mute: continue
        if e.get("articulationId", "default") in drop_arts: continue
        n = subs_for(p, e["bar"], e["beat"])
        slot = beat_dur / n
        t = t0 + (e["bar"] * num + e["beat"]) * beat_dur + e["subdivisionIndex"] * slot
        ev = dict(t=t, inst=e["instrumentId"], art=e.get("articulationId", "default"), vel=e.get("velocity", 1.0),
                  bar=e["bar"], beat=e["beat"], sub=e["subdivisionIndex"], subs=n, section=label)
        if e.get("isRoll"):
            k = e.get("rollNotesPerStep", 2)
            for i in range(k):
                hits.append({**ev, "t": t + i * slot / k, "roll": i > 0})
        else:
            if e.get("isFlam"):
                hits.append({**ev, "t": t - e.get("flamGapMs", 15) / 1000, "vel": ev["vel"] * .5, "grace": True})
            hits.append(ev)
    return hits, p["bars"] * num * beat_dur

def _load_rhythm(path, spec):
    rh = json.load(open(path))
    vols = dict(rh.get("instrumentVolumes", {})); vols.update(spec.get("volumes", {}))
    return rh, vols, {b["name"].strip().lower(): b for b in rh["breaks"]}, rh["basePattern"]

def render(spec):
    rh0, vols0, breaks0, base0 = _load_rhythm(spec["rhythm"], spec)
    tempo = spec.get("tempo", rh0["tempo"])
    beat = 60.0 / tempo
    t = spec.get("lead", 0.0)
    hits, markers, extra = [], [], []
    used = list(rh0["instrumentIds"])
    for s in spec["sections"]:
        # a section may switch to another rhythm file (its own instruments, volumes and tempo)
        if s.get("rhythm"):
            rh, vols, breaks, base = _load_rhythm(s["rhythm"], spec)
            used += [i for i in rh["instrumentIds"] if i not in used]
        else:
            rh, vols, breaks, base = rh0, vols0, breaks0, base0
        sec_hits_start = len(hits)
        mute = s.get("mute", [])
        beat = 60.0 / s.get("tempo", rh["tempo"] if s.get("rhythm") else tempo)
        if s.get("only"):
            mute = [i for i in INST if i not in s["only"]]
        if s["type"] == "groove" and s.get("barFilter") is not None:
            # play chosen bars of the base pattern, one after another (each counts as one bar)
            num = base["timeSignature"]["numerator"]
            for bi in s["barFilter"]:
                h, _ = pattern_hits(dict(base, events=[dict(e, bar=0) for e in base["events"] if e["bar"] == bi], bars=1),
                                    t, beat, "groove", mute, s.get("dropArts", ()))
                d = num * beat
                markers.append(dict(type="groove", t=t, dur=d, bd=beat, label=s.get("label"))); hits += h; t += d
        elif s["type"] == "groove":
            for _ in range(s["bars"]):
                h, d = pattern_hits(base, t, beat, "groove", mute, s.get("dropArts", ()))
                markers.append(dict(type="groove", t=t, dur=d, bd=beat, label=s.get("label"))); hits += h; t += d
        elif s["type"] == "break":
            b = breaks[s["name"].strip().lower()]
            if s.get("calling") and b.get("callingAudioPath"):
                h, d = pattern_hits(base, t, beat, "calling", mute)
                markers.append(dict(type="calling", t=t, dur=d, name=b["name"], bd=beat)); hits += h
                extra.append((t, b["callingAudioPath"], s.get("callingGain", DEFAULT_CALLING_GAIN))); t += d
            if s.get("countin", b["breakType"] == "regular"):
                h, d = pattern_hits(base, t, beat, "countin", mute)
                if s.get("callingInCountin") and b.get("callingAudioPath"):  # 2-bar base: voice on bar 1, whistle on bar 2 (as in the app)
                    extra.append((t, b["callingAudioPath"], s.get("callingGain", DEFAULT_CALLING_GAIN)))
                markers.append(dict(type="countin", t=t, dur=d, name=b["name"], bd=beat)); hits += h
                if not b.get("muteWhistle"):
                    for i in range(4):
                        hits.append(dict(t=t + d - (4 - i) * beat, inst="whistle", art="default", vel=1.0, section="countin", whistle=i + 1, bd=beat))
                t += d
            h, d = pattern_hits(b["pattern"], t, beat, "break", mute)
            markers.append(dict(type="break", t=t, dur=d, name=b["name"], bd=beat)); hits += h; t += d
        elif s["type"] == "place":
            # "Writing" a 1-bar pattern: each note is tapped in, one after another (row by row), and sounds as it lands.
            p = breaks[s["name"].strip().lower()]["pattern"] if s.get("name") else base
            order = s.get("order", ["fundu", "dobrada1", "snare", "repiki"])
            pb = s.get("bar", 0)
            key = (lambda e: (e["beat"], e["subdivisionIndex"], order.index(e["instrumentId"]))) if s.get("byTime") else \
                  (lambda e: (order.index(e["instrumentId"]), e["beat"], e["subdivisionIndex"]))
            evs = sorted([e for e in p["events"] if e["bar"] == pb and e["instrumentId"] in order], key=key)
            dur, n = s["duration"], len(evs); placed = []
            for k, e in enumerate(evs):
                tp = t + dur * (k + 0.5) / n
                sub_n = subs_for(p, 0, e["beat"])
                placed.append(dict(inst=e["instrumentId"], art=e.get("articulationId", "default"), vel=e.get("velocity", 1.0),
                                   beat=e["beat"], sub=e["subdivisionIndex"], subs=sub_n, roll=bool(e.get("isRoll")), tp=tp))
                hits.append(dict(t=tp, inst=e["instrumentId"], art=e.get("articulationId", "default"),
                                 vel=e.get("velocity", 1.0) * s.get("gain", 0.7), section="place", placed=True))
            markers.append(dict(type="place", t=t, dur=dur + s.get("hold", 0), bd=beat, events=placed, name=s.get("name")))
            t += dur + s.get("hold", 0)
        elif s["type"] == "silence":
            t += s["beats"] * beat
        for h in hits[sec_hits_start:]:
            h["vol"] = vols.get(h["inst"], 1.0)
    total = t + spec.get("tail", 1.5)
    out = np.zeros((int(total * SR) + SR, 2), np.float32)
    for hgt in hits:
        path, gain = INST[hgt["inst"]].get(hgt["art"], INST[hgt["inst"]]["default"])
        x = load(path); g = gain * hgt.get("vol", 1.0) * hgt["vel"] * {**DEFAULT_MIX, **spec.get("instGain", {})}.get(hgt["inst"], 1.0)
        i = max(0, int(round(hgt["t"] * SR)))
        n = min(len(x), len(out) - i)
        out[i:i + n] += x[:n] * g
    for (ct, path, g) in extra:
        x = load(path); i = int(ct * SR); n = min(len(x), len(out) - i); out[i:i + n] += x[:n] * g
    out = out[: int(total * SR)]
    # gentle soft-clip + normalise to -1 dBFS
    if spec.get("raw"):
        return out, None
    out = np.tanh(out * 0.9)
    out *= (10 ** (-1 / 20)) / max(1e-9, np.abs(out).max())
    fade = int(spec.get("fadeOut", 0.6) * SR)
    out[-fade:] *= np.linspace(1, 0, fade)[:, None]
    return out, dict(tempo=tempo, beat=60.0 / tempo, duration=total, markers=markers,
                     hits=sorted([{k: v for k, v in h.items()} for h in hits], key=lambda h: h["t"]),
                     instruments=used)

if __name__ == "__main__":
    spec = json.load(open(sys.argv[1]))
    audio, tl = render(spec)
    pcm = (audio * 32767).astype("<i2").tobytes()
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "s16le", "-ar", str(SR), "-ac", "2", "-i", "-", sys.argv[2]], input=pcm, check=True)
    json.dump(tl, open(sys.argv[3], "w"))
    print(f"{sys.argv[2]}: {tl['duration']:.2f}s, {len(tl['hits'])} hits")
