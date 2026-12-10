#!/usr/bin/env python3
"""Reel Lumì 1080x1920: foto vere del prodotto + scene disegnate, voce Paola, musica sintetizzata.
Uso: python3 make.py out.mp4 [--frames 0,5,16]   (serve tts_piper.py di tools/ nel PYTHONPATH)"""
import sys, math, subprocess, wave, functools
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os
BASE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(BASE, "..", "tools"))
os.chdir(BASE)
import tts_piper

W, H, FPS = 1080, 1920, 30
INK, CREAM, GOLD, SOFT = (17, 13, 28), (255, 244, 222), (255, 214, 150), (255, 227, 179)

@functools.lru_cache(maxsize=None)
def font(kind, size, w):
    f = ImageFont.truetype("brico.ttf" if kind == "b" else "fig.ttf", size)
    f.set_variation_by_axes([96, w, 100] if kind == "b" else [w])
    return f

# (secondi, tipo, immagine, titolo [parole con * in oro], sottotitolo, voce)
SCENES = [
    (3.4, "torcia", None, "ANCHE TU FRUGHI\n*AL BUIO?*", "", "Anche tu frughi nella borsa al buio?"),
    (3.4, "foto", "borsa-interno", "LE CHIAVI\n*SPARISCONO*", "proprio davanti al portone", "Le chiavi spariscono, proprio davanti al portone."),
    (3.8, "telefono", None, "E IL TELEFONO\n*NON AIUTA*", "hai già le mani piene", "E con il telefono in mano, è ancora peggio."),
    (4.4, "foto", "hero-borsa", "POI APRI LA BORSA\n*E SI ACCENDE*", "da sola", "Ora immagina: apri la borsa, e si accende lei."),
    (4.0, "cta", "palmo-sera", "COMMENTA\n*LUMI*", "per ricevere il link e acquistarlo", "Commenta Lumì, e ricevi il link per acquistarlo."),
    (3.2, "foto", "tavolo", "NIENTE\n*PULSANTI*", "ha il sensore di movimento", "Niente pulsanti: ha il sensore di movimento."),
    (3.6, "foto", "idea-regalo", "MANDALO\n*ALLA TUA AMICA*", "quella che non trova mai niente", "Mandalo all'amica che non trova mai niente."),
    (3.6, "commento", None, "COMMENTA\n*LUMI*", "e ricevi il link per acquistarlo", "Commenta Lumì, e ricevi il link per averlo."),
]

def lerp(a, b, k): return a + (b - a) * k
def ease(t): t = min(1, max(0, t)); return 1 - (1 - t) ** 3

def heart_pts(cx, cy, s):
    return [(cx + s * 16 * math.sin(a) ** 3 / 16,
             cy - s * (13 * math.cos(a) - 5 * math.cos(2*a) - 2 * math.cos(3*a) - math.cos(4*a)) / 16)
            for a in np.linspace(0, 2 * math.pi, 120)]

def glow(img, cx, cy, r, color, k):
    yy, xx = np.ogrid[0:H // 6, 0:W // 6]
    m = np.clip(1 - np.sqrt((xx - cx / 6) ** 2 + (yy - cy / 6) ** 2) / (r / 6), 0, 1) ** 2 * 255 * k
    m = Image.fromarray(m.astype(np.uint8)).resize((W, H), Image.BILINEAR)
    img.paste(Image.new("RGB", (W, H), color), (0, 0), m)

PHOTOS = {}
SHADE = None
def photo(name, p, t):
    """Foto a tutta larghezza fino ai bordi, zoom lento, sfuma nel fondo scuro dove sta il testo."""
    global SHADE
    if name not in PHOTOS:
        PHOTOS[name] = Image.open(f"img/{name}.webp").convert("RGB")
    src = PHOTOS[name]
    ph = 1500
    z = lerp(1.0, 1.10, p) * (1 + 0.08 * (1 - ease(t / 0.35)))
    sc = max(W / src.width, ph / src.height) * z
    bw, bh = W / sc, ph / sc
    x0, y0 = (src.width - bw) / 2, (src.height - bh) * 0.45
    img = Image.new("RGB", (W, H), INK)
    up = {"tavolo": 230, "idea-regalo": 250}.get(name, 0)
    img.paste(src.resize((W, ph), Image.LANCZOS, box=(x0, y0, x0 + bw, y0 + bh)), (0, -up))
    if SHADE is None:
        a = np.zeros(H)
        a[:300] = np.linspace(120, 0, 300)
        a[1000:1500] = np.linspace(0, 1, 500) ** 1.1 * 255
        a[1500:] = 255
        SHADE = Image.fromarray(np.repeat(a[:, None], W, 1).astype(np.uint8))
    ink = Image.new("RGB", (W, H), INK)
    if up:
        sh = Image.new("L", (W, H), 255); sh.paste(SHADE.crop((0, up, W, H)), (0, 0)); img.paste(ink, (0, 0), sh)
    else:
        img.paste(ink, (0, 0), SHADE)
    return img

def sparks(img, T):
    d = ImageDraw.Draw(img, "RGBA")
    for i in range(38):
        x = (i * 283 + 60) % W + 30 * math.sin(T * .8 + i)
        y = (i * 517 - T * (25 + i % 5 * 9)) % H
        r = 2 + i % 4
        d.ellipse((x - r, y - r, x + r, y + r), fill=GOLD + (int(60 + 60 * math.sin(T * 3 + i)),))

def scene_torch(t, p):
    img = Image.new("RGB", (W, H), (6, 5, 12))
    lx = 540 + 300 * math.sin(t * 2.1 + .6); ly = 820 + 190 * math.sin(t * 3.3)
    things = Image.new("RGB", (W, H), (46, 36, 52)); d = ImageDraw.Draw(things)
    c = (150, 132, 150)
    d.rounded_rectangle((120, 520, 420, 700), 30, outline=c, width=10)          # portafoglio
    d.line((130, 580, 410, 580), fill=c, width=8)
    d.rounded_rectangle((640, 430, 760, 760), 55, outline=c, width=10)          # rossetto
    d.line((642, 600, 758, 600), fill=c, width=8)
    d.ellipse((760, 900, 900, 1040), outline=GOLD, width=14)                    # chiavi (nascoste)
    d.line((800, 1020, 690, 1180), fill=GOLD, width=18); d.line((720, 1138, 755, 1165), fill=GOLD, width=16)
    d.arc((130, 860, 470, 1200), 20, 320, fill=c, width=9)                       # auricolari
    d.rounded_rectangle((420, 1010, 610, 1090), 18, outline=c, width=9)
    mask = Image.new("L", (W, H), 0)
    ImageDraw.Draw(mask).ellipse((lx - 390, ly - 390, lx + 390, ly + 390), fill=255)
    things = things.resize((int(W * 1.35), int(H * 1.35)), Image.LANCZOS).crop((189, 400, 189 + W, 400 + H))
    img.paste(things, (0, 0), mask.filter(ImageFilter.GaussianBlur(45)))
    d = ImageDraw.Draw(img, "RGBA")
    d.arc((40, 190, 1040, 1520), 180, 360, fill=(255, 214, 150, 150), width=14)      # apertura della borsa
    for a in range(182, 360, 6):
        x = 540 + 468 * math.cos(math.radians(a)); y = 855 + 632 * math.sin(math.radians(a))
        d.ellipse((x - 7, y - 7, x + 7, y + 7), fill=(255, 227, 179, 170))
    d.line((40, 855, 90, 1200), fill=(255, 214, 150, 90), width=12)
    d.line((1040, 855, 990, 1200), fill=(255, 214, 150, 90), width=12)
    return img

def scene_phone(t, p):
    img = Image.new("RGB", (W, H), (9, 8, 18)); d = ImageDraw.Draw(img, "RGBA")
    sh = 14 * math.sin(t * 17)
    d.polygon([(470 + sh, 640), (610 + sh, 640), (940, 1240), (140, 1240)], fill=(235, 240, 255, int(38 + 12 * math.sin(t * 11))))
    d.rounded_rectangle((380 + sh, 230, 700 + sh, 700), 55, fill=(48, 44, 66), outline=(190, 180, 210), width=7)
    d.rounded_rectangle((420 + sh, 270, 560 + sh, 380), 34, fill=(20, 18, 30))
    d.ellipse((445 + sh, 295, 505 + sh, 355), fill=(240, 245, 255))
    for i, (x, y) in enumerate([(300, 1030), (560, 1120), (790, 1010)]):
        yy = y + 22 * math.sin(t * 4 + i * 2)
        d.text((x, yy), "?", font=font("b", 130, 800), fill=GOLD + (230,), anchor="mm")
    return img

def scene_comment(t, p):
    img = Image.new("RGB", (W, H), INK)
    glow(img, 540, 560, 640, (190, 120, 60), .55 + .15 * math.sin(t * 4))
    d = ImageDraw.Draw(img, "RGBA")
    for k, y in enumerate((170, 235, 300)):
        d.ellipse((540 - (38 if k % 2 == 0 else 18), y, 540 + (38 if k % 2 == 0 else 18), y + 82), outline=(205, 205, 215), width=11)
    s = 270 * (1 + .04 * math.sin(t * 6))
    d.polygon(heart_pts(540, 540, s), fill=(255, 240, 214))
    d.rounded_rectangle((90, 920, 990, 1070), 75, fill=(255, 255, 255, 245))
    d.ellipse((112, 940, 222, 1050), fill=GOLD)
    n = int(max(0, t - .5) / .22)
    txt = "LUMI"[:min(4, n)]
    f = font("f", 62, 800)
    d.text((255, 995), txt if txt else "Aggiungi un commento…", font=f if txt else font("f", 46, 500),
           fill=INK if txt else (140, 135, 150), anchor="lm")
    if txt and int(t * 2.5) % 2 == 0:
        x = 262 + d.textlength(txt, font=f); d.line((x, 962, x, 1028), fill=INK, width=5)
    pop = 1.12 if 1.45 < t < 1.7 else 1.0
    d.ellipse((900 - 55 * pop, 995 - 55 * pop, 900 + 55 * pop, 995 + 55 * pop), fill=(222, 120, 70))
    d.line((900, 1022, 900, 970), fill="white", width=12)
    d.line((874, 996, 900, 970, 926, 996), fill="white", width=12, joint="curve")
    return img

def rich_line(layer, line, cy, size):
    on = line.startswith("*"); line = line.strip("*")
    d = ImageDraw.Draw(layer)
    while d.textlength(line, font=font("b", size, 800)) > 950: size -= 4
    f = font("b", size, 800)
    d.text((543, cy + 5), line, font=f, fill=(0, 0, 0, 170), anchor="mm")
    d.text((540, cy), line, font=f, fill=GOLD if on else CREAM, anchor="mm")

def caption(img, title, sub, t, kind):
    big = kind in ("cta", "commento")
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    a, b = title.split("\n")
    if big:
        rich_line(layer, a, 1240, 112); rich_line(layer, b, 1400, 220); ys = 1545
    else:
        rich_line(layer, a, 1340, 88); rich_line(layer, b, 1450, 108); ys = 1560
    if sub:
        d = ImageDraw.Draw(layer); size = 46
        while d.textlength(sub, font=font("f", size, 700)) > 860: size -= 2
        f = font("f", size, 700); w = d.textlength(sub, font=f)
        d.rounded_rectangle((540 - w / 2 - 34, ys - 40, 540 + w / 2 + 34, ys + 40), 40,
                            fill=(222, 120, 70, 255) if big else (255, 255, 255, 38))
        d.text((540, ys), sub, font=f, fill="white", anchor="mm")
    k = ease(t / .28)
    if t < .28:
        layer.putalpha(layer.getchannel("A").point(lambda v: int(v * (.35 + .65 * k))))
    img.paste(layer, (0, int(60 * (1 - k))), layer)

def frame(T):
    acc = 0
    for dur, kind, name, title, sub, _ in SCENES:
        if T < acc + dur: break
        acc += dur
    t = min(T - acc, dur); p = t / dur
    if kind == "torcia": img = scene_torch(t, p)
    elif kind == "telefono": img = scene_phone(t, p)
    elif kind == "commento": img = scene_comment(t, p)
    else:
        img = photo(name, p, t)
        if name == "hero-borsa" and t < .8:
            glow(img, 540, 760, 900, (255, 235, 200), .75 * (1 - t / .8))
    sparks(img, T)
    caption(img, title, sub, t + (.28 if T < .1 else 0), kind)
    return img

def audio(total, path):
    sr = 22050; n = int(total * sr); voice = np.zeros(n); acc = 0
    for i, s in enumerate(SCENES):
        x, vsr, L = tts_piper.speak(s[5], s[0] - .2, maxspeed=1.15)
        assert vsr == sr
        print(f"scena {i+1}: inizio {acc:.1f}s voce {L:.2f}s / {s[0]}s", "ATTENZIONE voce" if L > s[0] - .05 else "")
        a = int((acc + .08) * sr); x = x[:n - a]; voice[a:a + len(x)] += x; acc += s[0]
    voice *= .9 / max(1e-9, np.abs(voice).max())
    t = np.arange(n) / sr; music = np.zeros(n)
    chords = [[220, 261.6, 329.6], [174.6, 220, 261.6], [261.6, 329.6, 392], [196, 246.9, 293.7]]
    beat = 60 / 92
    for i in range(int(total / (beat / 2)) + 1):
        a = int(i * beat / 2 * sr)
        if a >= n: break
        ch = chords[(i // 8) % 4]; f = ch[[0, 1, 2, 1][i % 4]] * 2
        u = t[:min(n - a, int(.7 * sr))]
        music[a:a + len(u)] += (np.sin(2*np.pi*f*u) + .25*np.sin(4*np.pi*f*u)) * np.exp(-6*u) * np.minimum(1, u/.008)
        if i % 8 == 0:
            u = t[:min(n - a, int(beat * 4 * sr))]
            env = np.minimum(1, u / .4) * np.minimum(1, (u[-1] - u) / .4)
            for g in ch: music[a:a + len(u)] += .18 * np.sin(2*np.pi*g*u) * env
    music *= .11 / np.abs(music).max()
    acc = 0
    for s in SCENES[:-1]:                      # piccolo campanello agli stacchi
        acc += s[0]; a = int(acc * sr); u = t[:int(.35 * sr)]
        music[a:a + len(u)] += .06 * np.sin(2*np.pi*1568*u) * np.exp(-14*u)
    mix = np.clip(voice + music, -1, 1) * np.minimum(1, (total - t) / .5)
    with wave.open(path, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((mix * 32000).astype(np.int16).tobytes())

if __name__ == "__main__":
    total = sum(s[0] for s in SCENES)
    if "--frames" in sys.argv:
        for v in sys.argv[sys.argv.index("--frames") + 1].split(","):
            frame(float(v)).save(f"f_{float(v):05.1f}.png")
        sys.exit()
    out = sys.argv[1]; audio(total, "audio.wav")
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
        "-r", str(FPS), "-i", "-", "-i", "audio.wav", "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p",
        "-af", "loudnorm=I=-15:TP=-1.5", "-ar", "44100", "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart", out],
        stdin=subprocess.PIPE)
    for i in range(int(total * FPS)):
        ff.stdin.write(frame(i / FPS).tobytes())
    ff.stdin.close(); ff.wait(); print("durata", round(total, 1))
