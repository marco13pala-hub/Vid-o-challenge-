#!/usr/bin/env python3
"""MOTORE 4 - Libera di Amare, versione DINAMICA (prova del 10/12/2026, sul modello dei reel Lumi approvati da Marco).
Differenze dal motore 3: i tempi li decide la VOCE (Paola un po' piu' veloce, silenzi tagliati, nessuna pausa tra le frasi);
parole GIGANTI a gruppi di 1-3 che saltano a tempo con la voce (non titoli fermi); colpo di zoom a ogni parola e scossa sulle
parole forti; stacchi con scorrimento + flash + sdoppiamento colore; battito musicale marcato con whoosh e colpi sugli stacchi;
barra di avanzamento in alto. Personaggi, oggetti e copertina della guida vengono dal motore 3.
Uso: python3 tools/motore4.py spec.json out.mp4 [--frames 0,5,16]
Spec: guida, palette, personaggio, speed (1.15), bpm, chiusa, scene:[{art,label,mood,look,reveal,say,words:[..],
      wy (y delle parole, default 1400), svolta, segui, dm, cta}]. Parole con * = colore accento, piu' grandi.
art: choice, lastseen, face, girl, girl_phone, phone (con label = chat/nota), lockscreen, clock, lock, door, heart, cta, dm, segui."""
import sys, os, json, math, subprocess, wave, functools
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageEnhance
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import motore3 as m3, tts_piper
W, H, FPS, S = 1080, 1920, 30, 2
SR = 22050

@functools.lru_cache(maxsize=None)
def FA(size): return ImageFont.truetype(m3.fp("Anton-Regular.ttf"), size)
def ease(t): t = min(1, max(0, t)); return 1 - (1 - t) ** 3

def load(spec_path):
    spec = json.load(open(spec_path)); g = m3.GUIDE[spec["guida"]]; pal = dict(g)
    for k, v in spec.get("palette", {}).items(): pal[k] = tuple(v)
    who = m3.char_cfg(spec); sp = min(1.2, spec.get("speed", 1.15))  # Marco 11/12: veloce ma scandita; tts = tts_piper.load()
    voices = []
    items = spec["scene"] + [{"say": spec.get("say_chiusa", "Scrivimi Lìbera. Ti mando la guida."), "art": "chiusa", "words": []}]
    for s in items:
        a = tts.generate(s["say"], sid=0, speed=sp); x = np.array(a.samples, float)
        if a.sample_rate != SR: x = np.interp(np.linspace(0, len(x) - 1, int(len(x) * SR / a.sample_rate)), np.arange(len(x)), x)
        nz = np.where(np.abs(x) > .012)[0]; voices.append(x[max(0, nz[0] - 200):nz[-1] + 900])
    durs = [len(v) / SR + .06 for v in voices]
    for i, s in enumerate(items):           # durata minima per scene che devono restare leggibili
        durs[i] = max(durs[i], s.get("min", 0))
    durs[-1] += 1.0
    starts = list(np.cumsum([0] + durs)); total = float(starts[-1])
    words = []
    for i, s in enumerate(items):
        ws = s.get("words", [])
        if not ws: continue
        L = np.array([len(w.strip("*")) + 3 for w in ws], float); L /= L.sum(); t = starts[i]
        for w, l in zip(ws, L): words.append((t, i, w)); t += l * (len(voices[i]) / SR)
    return spec, pal, who, items, voices, durs, starts, total, words

# ---------- disegno della scena (motore 3, supercampionato S=2)
def art(spec, pal, who, s, u, t, dur, bgs):
    kind = s.get("bg", "night" if s.get("art") in ("face", "girl", "girl_phone", "lockscreen", "lastseen", "clock") else "spot")
    if s.get("svolta") or s.get("light"): kind = "grad"
    im = bgs[kind].copy(); d = ImageDraw.Draw(im); m3.bg_deco(d, kind, pal, t)
    a = s.get("art"); pop = m3.spring((u + .25) / .45); sc = .7 + .3 * pop
    bob = math.sin(t * 3.1) * 10; cy = 760; mood = s.get("mood2") if (s.get("mood2") and u > dur * .45) else s.get("mood", "worried")
    look = s.get("look", "cam")
    if a == "girl": m3.girl(d, 540, cy + 40 + bob + (1 - sc) * 150, 250 * sc, mood, t, pal, who, look, u=u)
    elif a == "face": m3.girl(d, 540, cy + 120 + bob * .5, 360 * (.9 + .1 * sc) * (1 + .05 * ease(u / dur)), mood, t, pal, who, look, u=u)
    elif a == "girl_phone": m3.girl(d, 470, cy + 60 + bob, 230 * sc, mood, t, pal, who, "phone", phone_up=True, u=u)
    elif a == "choice": m3.art_choice(d, 540, cy + 30, t, u, dur, pal, s.get("label"), s.get("reveal"))
    elif a == "lastseen": m3.art_lastseen(d, 540, cy - 10, t, u, dur, pal, s.get("label"))
    elif a == "lockscreen": m3.art_lockscreen(d, 540, cy - 40, t, u, dur, pal, s.get("label"))
    elif a == "phone": m3.art_phonechat(d, 540, cy - 60, t, u + .4, dur, pal, s.get("label", "~"), s.get("step", .35))
    elif a == "cta": m3.art_cta(d, 540, 1000, t, u, dur, pal, s.get("label"))
    elif a == "dm":
        k = m3.spring(u / .5); m3.cover(d, im, pal, 540, 760 + (1 - k) * 120, 440 * (.8 + .2 * k), 620 * (.8 + .2 * k), t)
        m3.dm_pill(d, s.get("label", "e ti mando la guida"), m3.DM_BIG, 1180, ease((u - .1) / .35), pal, t)
    elif a == "segui": segui(d, pal, who, u, t)
    elif a == "chiusa":
        m3.ctext(d, spec["guida"], 230, m3.F(m3.PB, 84), m3.WHITE)
        m3.cover(d, im, pal, 540, 800, 470, 670, t)
        m3.dm_pill(d, spec.get("chiusa", "e ti mando la guida"), m3.DM_BIG, 1250, ease(u / .35), pal, t)
    else: m3.art_old(d, a or "heart", 540, cy + 40 + (1 - sc) * 120, t, u, pal)
    return im.reduce(S)

def segui(d, pal, who, u, t):
    """Intermezzo SEGUI: la freccia arriva fino alla FINE del nome del profilo (li' c'e' il vero pulsante Segui), sopra y 1600."""
    m3.girl(d, 540, 780 + math.sin(t * 3) * 8, 180, "happy", t, pal, who, "down", u=u)
    pa = m3.spring((u - .1) / .35)
    if pa > 0:
        x0, x1, y0 = 330, 750, 1080 + (1 - pa) * 80; pul = 1 + .04 * math.sin(t * 7)
        m3.RR(d, (x0 + 8, y0 + 14, x1 + 8, y0 + 144), 66, fill=m3.mix(pal["top"], (0, 0, 0), .5))
        m3.RR(d, (x0 - 8 * pul, y0 - 5 * pul, x1 + 8 * pul, y0 + 130 + 5 * pul), 66, fill=pal["accent"])
        m3.ctext(d, "+ Segui", y0 + 18, m3.F(m3.PB, 76), m3.WHITE if sum(pal["accent"]) < 640 else m3.INK, 540, False)
    k = ease((u - .3) / .45)
    if k > 0:
        bob = math.sin(t * 8) * 16 * (k >= 1)
        pts = [(560, 1240), (590, 1330), (620, 1420), (645 + bob * .3, 1500 + bob * .5), (665 + bob * .5, 1585 + bob * .6)]
        n = max(2, int(len(pts) * k + .999))
        m3.LN(d, [(x + 4, y + 5) for x, y in pts[:n]], (0, 0, 0), 30); m3.arrow(d, pts[:n], m3.WHITE, 26, 70)

# ---------- parole giganti (stile Lumi)
def big(img, word, age, idx, pal, y):
    hl = word.startswith("*"); txt = word.strip("*").upper(); size = 200 if hl else 140
    m = ImageDraw.Draw(img)
    while m.textlength(txt, font=FA(size)) > 940: size -= 6
    f = FA(size); w = int(m.textlength(txt, font=f)) + 120; h = int(size * 1.45)
    lay = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.text((w / 2, h / 2), txt, font=f, anchor="mm", fill=pal["accent"] if hl else (255, 255, 255), stroke_width=10, stroke_fill=(20, 10, 18))
    k = min(1, age / .14); sc = 1 + .5 * (1 - ease(k)); ang = (3 if idx % 2 else -3) * (1 if hl else .5)
    lay = lay.rotate(ang + 9 * (1 - ease(k)), Image.BICUBIC, expand=True)
    lay = lay.resize((int(lay.width * sc), int(lay.height * sc)), Image.BILINEAR)
    img.paste(lay, (540 - lay.width // 2, int(y - lay.height / 2)), lay)

def render(T, C):
    spec, pal, who, items, voices, durs, starts, total, words, bgs = C
    i = min(len(items) - 1, max(0, int(np.searchsorted(starts, T, "right")) - 1)); t = T - starts[i]; s = items[i]
    img = art(spec, pal, who, s, t, T, durs[i], bgs)
    if i == 0 and T < .3: img = ImageEnhance.Brightness(img).enhance(.35 if T < .1 else 1.12)
    cand = [k for k, w in enumerate(words) if w[0] <= T + 1e-6 and w[1] == i]
    wi = cand[-1] if cand else -1; age = T - words[wi][0] if cand else 9; strong = cand and words[wi][2].startswith("*")
    calm = s.get("art") in ("cta", "chiusa", "segui", "dm")
    punch = (0 if calm else (.11 if strong else .05)) * (1 - ease(age / .3))
    z = 1 + punch + (.04 * t / durs[i] if not calm else 0) + (.03 if (wi % 2 and not calm) else 0)
    sh = 0 if calm else (1 - min(1, age / .22)) * (22 if strong else 7)
    dx, dy = sh * math.sin(T * 95), sh * math.cos(T * 83)
    cw, ch = W / z, H / z; cx = min(max(W / 2 + dx, cw / 2), W - cw / 2); cy = min(max(H / 2 + dy, ch / 2), H - ch / 2)
    if z != 1 or dx or dy: img = img.resize((W, H), Image.BILINEAR, box=(cx - cw / 2, cy - ch / 2, cx + cw / 2, cy + ch / 2))
    if i > 0 and t < .16:   # scorrimento + sdoppiamento colore + flash
        off = int((1 - ease(t / .16)) * W * .5) * (1 if i % 2 else -1)
        base = Image.new("RGB", (W, H), tuple(int(c * .4) for c in pal["top"])); base.paste(img, (off, 0)); img = base
        r, g, b = img.split(); k = int(26 * (1 - t / .16)) + 1
        r = r.transform(r.size, Image.AFFINE, (1, 0, k, 0, 1, 0)); b = b.transform(b.size, Image.AFFINE, (1, 0, -k, 0, 1, 0)); img = Image.merge("RGB", (r, g, b))
    if i > 0 and t < .09: img = Image.blend(img, Image.new("RGB", (W, H), pal["light"]), .6 * (1 - t / .09))
    if cand: big(img, words[wi][2], age, wi, pal, s.get("wy", 1400))
    if s.get("sub"):   # frase fissa e completa (es. la promessa Segui), sempre leggibile per tutta la scena
        d = ImageDraw.Draw(img); f = m3.ImageFont.truetype(m3.PB, 50); lines = []; cur = ""
        for wd in s["sub"].split():
            if d.textlength((cur + " " + wd).strip(), font=f) > 900: lines.append(cur); cur = wd
            else: cur = (cur + " " + wd).strip()
        lines.append(cur)
        for k, l in enumerate(lines):
            d.text((540, 420 + k * 64), l, font=f, anchor="mm", fill=pal["light"], stroke_width=6, stroke_fill=(20, 10, 18))
    d = ImageDraw.Draw(img); d.rectangle((0, 0, int(W * T / total), 12), fill=pal["accent"])
    return img

def audio(C, path):
    spec, pal, who, items, voices, durs, starts, total, words, bgs = C
    n = int(total * SR); voice = np.zeros(n); music = np.zeros(n); rng = np.random.default_rng(1)
    for st, v in zip(starts, voices):
        a = int(st * SR); v = v[:n - a]; voice[a:a + len(v)] += v
    voice *= .92 / np.abs(voice).max()
    def add(at, sig):
        a = int(at * SR)
        if 0 <= a < n: sig = sig[:n - a]; music[a:a + len(sig)] += sig
    def u(L): return np.arange(int(L * SR)) / SR
    sv = next((starts[k] for k, s in enumerate(items) if s.get("svolta")), total * .5)
    beat = 60 / spec.get("bpm", 112)
    for k in range(int(total / (beat / 2)) + 1):
        at = k * beat / 2; bright = at >= sv
        roots = [110, 130.8, 98, 123.5] if bright else [110, 87.3, 98, 82.4]
        r = roots[(k // 16) % 4]
        if k % 2 == 0:
            x = u(.22); add(at, .85 * np.sin(2 * np.pi * (55 * x + 60 * (1 - np.exp(-x * 30)) / 30)) * np.exp(-14 * x))
        else:
            x = u(.05); add(at, .18 * np.diff(rng.standard_normal(len(x) + 1)) * np.exp(-60 * x))
        if k % 4 == 2 and bright: x = u(.14); add(at, .24 * rng.standard_normal(len(x)) * np.exp(-28 * x))
        x = u(beat / 2 * .9); add(at, .22 * np.sin(2 * np.pi * r * x) * np.exp(-6 * x) * (k % 2))
        x = u(.3); f = r * 4 * [1, 1.2 if not bright else 1.26, 1.5, 1.2][k % 4]; add(at, .16 * np.sin(2 * np.pi * f * x) * np.exp(-9 * x))
    for st in starts[1:-1]:
        x = u(.22); add(st - .2, .45 * rng.standard_normal(len(x)) * (x / x[-1]) ** 3)
        x = u(.35); add(st, .7 * np.sin(2 * np.pi * 50 * x) * np.exp(-9 * x))
    for t, i, w in words:
        if w.startswith("*"): x = u(.09); add(t, .32 * np.sin(2 * np.pi * (500 + 2600 * x) * x) * np.exp(-30 * x))
    music *= .16 / np.abs(music).max()
    for k, s in enumerate(items):       # musica piu' bassa nell'intermezzo Segui
        if s.get("art") == "segui":
            a, b = int(starts[k] * SR), int((starts[k] + durs[k]) * SR); music[a:b] *= .45
    e = np.convolve(np.abs(voice), np.ones(2205) / 2205, 'same'); music *= 1 - .5 * np.minimum(1, e / .05)  # Marco 10/12: voce pulita sopra la musica
    mix = np.clip(voice + music, -1, 1)
    with wave.open(path, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32000).astype(np.int16).tobytes())

def main():
    a = [x for x in sys.argv[1:] if not x.startswith("--")]
    fr = None
    if "--frames" in sys.argv:
        v = sys.argv[sys.argv.index("--frames") + 1]; fr = [float(x) for x in v.split(",")]; a = [x for x in a if x != v]
    spec, pal, who, items, voices, durs, starts, total, words = load(a[0])
    bgs = {k: m3.bg_make(k, pal) for k in ("night", "spot", "grad")}
    C = (spec, pal, who, items, voices, durs, starts, total, words, bgs)
    print("durata", round(total, 1), "| inizio scene", [round(float(x), 1) for x in starts[:-1]])
    if fr:
        base = os.path.splitext(a[1])[0]
        for ts in fr: render(ts, C).save(f"{base}_{ts:05.1f}.png")
        return
    wav = os.path.splitext(a[1])[0] + ".wav"; audio(C, wav)
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", wav,
        "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-af", "loudnorm=I=-14:TP=-1.5", "-ar", "44100", "-c:a", "aac", "-b:a", "160k",
        "-shortest", "-movflags", "+faststart", a[1]], stdin=subprocess.PIPE)
    for k in range(int(total * FPS)): ff.stdin.write(render(k / FPS, C).tobytes())
    ff.stdin.close(); ff.wait(); os.remove(wav); print("ok", a[1])

if __name__ == "__main__": main()
