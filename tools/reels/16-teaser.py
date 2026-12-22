"""Audio for the teaser: Selva groove + whistle count-in, hard cut where the break should land, then lone surdo hits.
Usage: DRUMLINE_APP=... 16-teaser.py OUT.wav OUT_timeline.json [LUFS]"""
import sys, os, json, subprocess, re, wave
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import render_audio as R
SR = R.SR; ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
b = 60 / 110; bar = 4 * b
src = "/tmp/_teaser_src"
json.dump({"rhythm": os.path.join(ROOT, "rhythms/Selva.drumline"), "sections": [{"type": "groove", "bars": 1}, {"type": "break", "name": "Bass Wobble", "countin": True}]}, open(src + ".json", "w"))
subprocess.run([sys.executable, os.path.join(ROOT, "render_audio.py"), src + ".json", src + ".wav", src + "_tl.json"], check=True)
w = wave.open(src + ".wav"); x = np.frombuffer(w.readframes(w.getnframes()), np.int16).reshape(-1, 2).astype(np.float32) / 32768
tl = json.load(open(src + "_tl.json"))
DROP = 3 * bar; END = DROP + 12 * b              # start on bar 2 of the groove: 2 bars groove, 1 bar whistle, 3 bars after the cut
out = np.zeros((int(round(END * SR)), 2), np.float32)
seg = x[int(bar * SR):int((bar + DROP) * SR)].copy()
f = int(.012 * SR); seg[-f:] *= np.linspace(1, 0, f)[:, None]
out[:len(seg)] = seg
hits = [dict(t=h["t"] - bar, inst=h["inst"], vel=h["vel"]) for h in tl["hits"] if bar - 1e-3 <= h["t"] < bar + DROP - 1e-3]
lows = [DROP + 4 * b, DROP + 6 * b, DROP + 8 * b]
for t in lows:
    for p, g in (("audio/samples/Fundu.wav", .85), ("audio/samples/Dobrada1.wav", .35)):
        s = R.load(p) * g; i = int(t * SR); n = min(len(s), len(out) - i); s = s[:n].copy()
        out[i:i + n] += s
    hits.append(dict(t=t, inst="fundu", vel=1.6))
out[-f:] *= np.linspace(1, 0, f)[:, None]
def write(y): 
    o = wave.open(sys.argv[1], "wb"); o.setnchannels(2); o.setsampwidth(2); o.setframerate(SR); o.writeframes((np.clip(y, -1, 1) * 32767).astype(np.int16).tobytes()); o.close()
out /= max(1, np.abs(out).max()); write(out)
e = subprocess.run(["ffmpeg", "-hide_banner", "-i", sys.argv[1], "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
i = float(re.findall(r"I:\s+(-?[\d.]+) LUFS", e)[-1]); target = float(sys.argv[3]) if len(sys.argv) > 3 else -20
write(out * 10 ** ((target - i) / 20))            # one fixed gain, so the silence stays silent
json.dump(dict(duration=END, beat=b, drop=DROP, lows=lows, hits=sorted(hits, key=lambda h: h["t"])), open(sys.argv[2], "w"))
print("drop", round(DROP, 2), "end", round(END, 2), "from", i, "LUFS to", target)
