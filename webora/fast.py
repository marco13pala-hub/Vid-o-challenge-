#!/usr/bin/env python3
"""Reel WEBORA versione VELOCE (dal 10/12/2026 sera, richiesta di Marco: "piu' veloce e dinamico, vedi Lumi").
Stesso schema del modello Lumi approvato (lumi/fast.py): parole giganti a tempo con la voce, stacchi con
scorrimento + flash + sdoppiamento colore, colpo di zoom e scossa a ogni parola, cassa a 128 bpm, barra di avanzamento.
Voce: Nicola (Kokoro im_nicola, tools/tts.py). Palette WEBORA (indigo/viola/lavanda + giallo/verde come accenti), logo ufficiale.

Uso: python3 webora/fast.py webora/specs/NNN-nome.json webora/videos/NNN-nome.mp4 [--stills cartella]
Spec (art phone: campo opzionale "msg": [titolo, testo] della notifica): {"id":..., "scenes":[{"art":"plane","say":"testo parlato","words":["*PAROLA","ALTRE PAROLE"],"cta":false}, ...]}
- art: slip | clap | photos | cart | shelf | backpack | card | truffle | blocks | dog | whistle | calendar | bill | mail | cap | house | stroller | plane | coins | phone | box | piggy | receipt | clock | comment | follow | save | check | warn
- words: gruppi da 1-3 parole che compaiono a tempo con la voce; "*" = parola gigante gialla.
- "cta": true colora le parole "*" in verde (scene COMMENTA ANTEPRIMA / SEGUI / SALVA).
- "speed": velocita' della voce per tutto il video (facoltativo); art calendar: campi facoltativi "day" e "month"; art dog: "cross": false toglie la croce del veterinario.
Stampa i secondi di inizio di ogni scena: servono per controllare i tre ganci (0-2, ~7, ~11 s) e ANTEPRIMA a meta'.
"""
import sys, os, math, json, subprocess, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, '..')
sys.path.insert(0, os.path.join(ROOT, 'tools'))
import tts

W, H, FPS = 1080, 1920, 30
INK, V2, V1, LAV, WH = (31, 21, 128), (68, 48, 230), (123, 108, 255), (214, 208, 255), (255, 255, 255)
YEL, GRN, RED, NIGHT = (255, 210, 63), (31, 174, 107), (229, 72, 77), (14, 9, 56)
SR = 24000
_F = {}
def font(kind, size):
    key = (kind, size)
    if key not in _F:
        name = {'a': 'Anton-Regular.ttf', 'b': 'Poppins-Bold.ttf', 'x': 'Poppins-ExtraBold.ttf'}[kind]
        p = os.path.join(ROOT, 'fonts', name)
        if not os.path.exists(p): p = os.path.join(ROOT, 'fonts', 'Poppins-Bold.ttf')
        _F[key] = ImageFont.truetype(p, size)
    return _F[key]
def ease(t): t = min(1, max(0, t)); return 1 - (1 - t) ** 3
def back(t): t = min(1, max(0, t)); c = 1.7; return 1 + (c + 1) * (t - 1) ** 3 + c * (t - 1) ** 2

BGS = [((14, 9, 56), (68, 48, 230)), ((40, 22, 150), (123, 108, 255)), ((22, 12, 80), (90, 60, 240)), ((10, 6, 40), (52, 34, 190))]
_bgcache = {}
def background(k):
    if k not in _bgcache:
        top, bot = BGS[k % len(BGS)]
        y = np.linspace(0, 1, H)[:, None, None]
        a = np.array(top, float); b = np.array(bot, float)
        arr = np.repeat(a + (b - a) * y ** 1.2, W, axis=1)
        yy, xx = np.mgrid[0:H, 0:W]
        g = np.clip(1 - np.sqrt((xx - W / 2) ** 2 + (yy - 760) ** 2) / 700, 0, 1) ** 2
        arr = arr + g[..., None] * np.array([90, 80, 120])
        _bgcache[k] = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8))
    return _bgcache[k].copy()

# ---------------- disegni (oggetti-simbolo) centrati intorno a y=740 ----------------
def shadowed(d, fn, off=14):
    fn(d, INK, off); fn(d, None, 0)
def r_rect(d, box, rad, fill, outline=INK, w=8, off=0):
    x0, y0, x1, y1 = box
    if off: d.rounded_rectangle((x0 + off, y0 + off, x1 + off, y1 + off), rad, fill=INK); return
    d.rounded_rectangle(box, rad, fill=fill, outline=outline, width=w)
def card(d, box, rad, fill, w=8):
    r_rect(d, box, rad, fill, off=16); r_rect(d, box, rad, fill, w=w)
def coin(d, cx, cy, r):
    d.ellipse((cx - r + 8, cy - r + 10, cx + r + 8, cy + r + 10), fill=INK)
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=YEL, outline=INK, width=8)
    d.ellipse((cx - r * .72, cy - r * .72, cx + r * .72, cy + r * .72), outline=(230, 170, 30), width=6)
    d.text((cx, cy + 4), '€', font=font('a', int(r * 1.15)), fill=INK, anchor='mm')

def art_plane(img, t, p):
    d = ImageDraw.Draw(img); q = (t / 1.8) % 1; x = -200 + 1480 * q; y = 820 - 160 * q
    lay = Image.new('RGBA', (560, 300), (0, 0, 0, 0)); l = ImageDraw.Draw(lay)
    l.rounded_rectangle((40, 120, 520, 190), 35, fill=WH, outline=INK, width=8)
    l.polygon([(220, 130), (330, 130), (210, 20), (150, 20)], fill=V1, outline=INK)
    l.polygon([(220, 180), (330, 180), (210, 290), (150, 290)], fill=V1, outline=INK)
    l.polygon([(60, 130), (110, 130), (60, 60), (30, 60)], fill=V1, outline=INK)
    for k in range(5): l.ellipse((330 + k * 34, 140, 352 + k * 34, 162), fill=LAV)
    lay = lay.rotate(12, Image.BICUBIC, expand=True)
    img.paste(lay, (int(x - lay.width / 2), int(y - lay.height / 2)), lay)
    # tabellone ritardo
    k = back(min(1, max(0, (t - .3) / .35)))
    if k > 0:
        b = Image.new('RGBA', (520, 170), (0, 0, 0, 0)); bd = ImageDraw.Draw(b)
        bd.rounded_rectangle((10, 10, 510, 160), 30, fill=(20, 14, 60), outline=YEL, width=8)
        bd.text((260, 88), 'RITARDO +3h', font=font('a', 86), fill=YEL, anchor='mm')
        b = b.resize((max(1, int(520 * k)), max(1, int(170 * k))))
        img.paste(b, (540 - b.width // 2, 470 - b.height // 2), b)

def art_coins(img, t, p):
    d = ImageDraw.Draw(img)
    for k in range(7):
        fall = ease(min(1, max(0, (t - k * .12) / .45)))
        cx = 300 + (k % 4) * 160 + (40 if k > 3 else 0); cy = -100 + (900 - (k // 4) * 120) * fall
        if fall > 0: coin(d, cx, cy, 78)
def art_piggy(img, t, p):
    d = ImageDraw.Draw(img); s = 1 + .04 * math.sin(t * 9)
    cx, cy = 540, 780
    d.ellipse((cx - 250 * s + 14, cy - 190 * s + 16, cx + 250 * s + 14, cy + 190 * s + 16), fill=INK)
    d.ellipse((cx - 250 * s, cy - 190 * s, cx + 250 * s, cy + 190 * s), fill=(255, 150, 190), outline=INK, width=9)
    d.ellipse((cx + 190, cy - 40, cx + 300, cy + 60), fill=(255, 120, 170), outline=INK, width=8)
    d.ellipse((cx + 225, cy - 5, cx + 245, cy + 15), fill=INK); d.ellipse((cx + 255, cy - 5, cx + 275, cy + 15), fill=INK)
    d.ellipse((cx + 90, cy - 90, cx + 120, cy - 60), fill=INK)
    d.rounded_rectangle((cx - 80, cy - 200, cx + 80, cy - 175), 10, fill=INK)
    for lx in (-150, -40, 60, 160): d.rounded_rectangle((cx + lx - 30, cy + 150, cx + lx + 30, cy + 240), 18, fill=(255, 150, 190), outline=INK, width=8)
    fall = ease((t % 1.1) / .6); coin(d, cx, cy - 420 + 230 * fall, 62)
def phone_frame(img, x0, y0, w, h, screen=WH):
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((x0 + 18, y0 + 22, x0 + w + 18, y0 + h + 22), 60, fill=INK)
    d.rounded_rectangle((x0, y0, x0 + w, y0 + h), 60, fill=INK)
    d.rounded_rectangle((x0 + 16, y0 + 16, x0 + w - 16, y0 + h - 16), 48, fill=screen)
    return d
def art_phone(img, t, p, msg=('Notifica', 'Ti spetta un rimborso?')):
    x0, y0 = 310, 360; d = phone_frame(img, x0, y0, 460, 780, (40, 28, 140))
    d.text((x0 + 230, y0 + 120), '09:41', font=font('a', 110), fill=WH, anchor='mm')
    k = back(min(1, max(0, (t - .2) / .3)))
    if k > 0:
        b = Image.new('RGBA', (420, 190), (0, 0, 0, 0)); bd = ImageDraw.Draw(b)
        bd.rounded_rectangle((0, 0, 419, 189), 34, fill=WH)
        bd.text((26, 22), msg[0], font=font('b', 32), fill=(98, 105, 117))
        fs = 44
        while bd.textlength(msg[1], font=font('b', fs)) > 370: fs -= 2
        bd.text((26, 84), msg[1], font=font('b', fs), fill=INK)
        b = b.resize((max(1, int(420 * k)), max(1, int(190 * k)))); img.paste(b, (x0 + 230 - b.width // 2, y0 + 300), b)
def art_box(img, t, p):
    d = ImageDraw.Draw(img); bob = 14 * math.sin(t * 8); cx, cy = 540, 780 + bob
    card(d, (cx - 260, cy - 170, cx + 260, cy + 220), 20, (214, 160, 100))
    d.rectangle((cx - 40, cy - 170, cx + 40, cy + 220), fill=(240, 200, 140), outline=INK, width=6)
    k = back(min(1, max(0, (t - .25) / .3)))
    if k > 0: d.rounded_rectangle((cx + 120, cy - 260, cx + 120 + 230 * k, cy - 160), 30, fill=GRN, outline=INK, width=7); d.text((cx + 120 + 115 * k, cy - 210), 'VENDUTO' if k > .9 else '', font=font('a', 58), fill=WH, anchor='mm')
def art_receipt(img, t, p):
    d = ImageDraw.Draw(img); x0, y0 = 330, 380; h = 120 + 640 * ease(min(1, t / .8))
    d.rectangle((x0 + 16, y0 + 16, x0 + 436, y0 + h + 16), fill=INK); d.rectangle((x0, y0, x0 + 420, y0 + h), fill=WH, outline=INK, width=7)
    for k in range(int((h - 80) / 70)):
        d.rounded_rectangle((x0 + 40, y0 + 50 + k * 70, x0 + 260, y0 + 72 + k * 70), 10, fill=LAV)
        d.rounded_rectangle((x0 + 300, y0 + 50 + k * 70, x0 + 380, y0 + 72 + k * 70), 10, fill=V1)
def art_clock(img, t, p):
    d = ImageDraw.Draw(img); cx, cy, r = 540, 760, 280
    d.ellipse((cx - r + 16, cy - r + 18, cx + r + 16, cy + r + 18), fill=INK); d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=WH, outline=INK, width=12)
    for k in range(12):
        a = k * math.pi / 6; d.line((cx + math.sin(a) * (r - 50), cy - math.cos(a) * (r - 50), cx + math.sin(a) * (r - 20), cy - math.cos(a) * (r - 20)), fill=INK, width=10)
    a = t * 6; d.line((cx, cy, cx + math.sin(a) * 200, cy - math.cos(a) * 200), fill=RED, width=12)
    a = t * .5; d.line((cx, cy, cx + math.sin(a) * 140, cy - math.cos(a) * 140), fill=INK, width=18)
    d.ellipse((cx - 22, cy - 22, cx + 22, cy + 22), fill=INK)
def art_check(img, t, p):
    d = ImageDraw.Draw(img); k = back(min(1, t / .35)); r = 260 * k; cx, cy = 540, 760
    if r > 2:
        d.ellipse((cx - r + 16, cy - r + 18, cx + r + 16, cy + r + 18), fill=INK); d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=GRN, outline=INK, width=10)
        d.line((cx - .45 * r, cy, cx - .1 * r, cy + .35 * r, cx + .5 * r, cy - .35 * r), fill=WH, width=int(max(4, .14 * r)), joint='curve')
def art_warn(img, t, p):
    d = ImageDraw.Draw(img); k = back(min(1, t / .35)); s = 300 * k; cx, cy = 540, 780
    if s > 2:
        pts = [(cx, cy - s), (cx + s * 1.05, cy + s * .75), (cx - s * 1.05, cy + s * .75)]
        d.polygon([(x + 16, y + 18) for x, y in pts], fill=INK); d.polygon(pts, fill=YEL, outline=INK, width=10)
        d.text((cx, cy + s * .2), '!', font=font('a', int(s * .9)), fill=INK, anchor='mm')
def art_comment(img, t, p):
    """Scena COMMENTA ANTEPRIMA: sito che si sblocca + barra commento che scrive ANTEPRIMA."""
    d = ImageDraw.Draw(img); x0, y0 = 150, 360
    card(d, (x0, y0, x0 + 780, y0 + 520), 30, WH)
    d.rounded_rectangle((x0, y0, x0 + 780, y0 + 70), 30, fill=LAV, outline=INK, width=8)
    for k, c in enumerate((RED, YEL, GRN)): d.ellipse((x0 + 30 + k * 40, y0 + 22, x0 + 56 + k * 40, y0 + 48), fill=c)
    d.text((x0 + 400, y0 + 36), 'la-tua-azienda.it (esempio)', font=font('b', 30), fill=INK, anchor='mm')
    d.rounded_rectangle((x0 + 40, y0 + 110, x0 + 740, y0 + 300), 24, fill=V2)
    d.text((x0 + 80, y0 + 170), 'Il tuo sito', font=font('a', 70), fill=WH)
    for k in range(3): d.rounded_rectangle((x0 + 40 + k * 240, y0 + 330, x0 + 250 + k * 240, y0 + 480), 20, fill=LAV)
    k = back(min(1, max(0, (t - .3) / .3)))
    if k > 0:
        b = Image.new('RGBA', (300, 110), (0, 0, 0, 0)); bd = ImageDraw.Draw(b); bd.rounded_rectangle((0, 0, 299, 109), 40, fill=GRN, outline=INK, width=7)
        bd.text((150, 56), 'GRATIS', font=font('a', 66), fill=WH, anchor='mm'); b = b.rotate(-8, Image.BICUBIC, expand=True)
        b = b.resize((max(1, int(b.width * k)), max(1, int(b.height * k)))); img.paste(b, (x0 + 690 - b.width // 2, y0 - 75 - b.height // 2), b)
    # barra commento
    yb = 960; card(d, (90, yb, 990, yb + 130), 65, WH)
    word = 'ANTEPRIMA'; n = int(min(1, max(0, (t - .2) / .9)) * len(word))
    d.text((150, yb + 65), word[:n] + ('|' if int(t * 4) % 2 else ''), font=font('a', 76), fill=V2, anchor='lm')
def art_follow(img, t, p):
    d = ImageDraw.Draw(img); cx, cy = 540, 700
    d.ellipse((cx - 170 + 14, cy - 170 + 16, cx + 170 + 14, cy + 170 + 16), fill=INK)
    d.ellipse((cx - 170, cy - 170, cx + 170, cy + 170), fill=WH, outline=INK, width=10)
    lg = logo(240); img.paste(lg, (cx - 120, cy - 120), lg)
    s = 1 + .08 * math.sin(t * 10); bw, bh = 420 * s, 120 * s
    d.rounded_rectangle((cx - bw / 2 + 12, 950 - bh / 2 + 14, cx + bw / 2 + 12, 950 + bh / 2 + 14), 60, fill=INK)
    d.rounded_rectangle((cx - bw / 2, 950 - bh / 2, cx + bw / 2, 950 + bh / 2), 60, fill=V2, outline=WH, width=8)
    d.text((cx, 952), '+ SEGUI', font=font('a', int(70 * s)), fill=WH, anchor='mm')
def art_save(img, t, p):
    d = ImageDraw.Draw(img); cx, cy = 540, 760; k = back(min(1, t / .35)); s = 260 * k
    if s > 2:
        pts = [(cx - s * .7, cy - s), (cx + s * .7, cy - s), (cx + s * .7, cy + s), (cx, cy + s * .45), (cx - s * .7, cy + s)]
        d.polygon([(x + 16, y + 18) for x, y in pts], fill=INK); d.polygon(pts, fill=YEL, outline=INK, width=10)
def art_house(img, t, p):
    """Casa in affitto con chiave che oscilla (11/12: detrazione affitto)."""
    d = ImageDraw.Draw(img); cx, cy = 540, 820; k = back(min(1, t / .35))
    if k < .05: return
    s = k
    body = (cx - 230 * s, cy - 120 * s, cx + 230 * s, cy + 230 * s)
    d.rectangle((body[0] + 16, body[1] + 18, body[2] + 16, body[3] + 18), fill=INK)
    d.rectangle(body, fill=WH, outline=INK, width=9)
    roof = [(cx - 290 * s, cy - 110 * s), (cx, cy - 360 * s), (cx + 290 * s, cy - 110 * s)]
    d.polygon([(x + 16, y + 18) for x, y in roof], fill=INK); d.polygon(roof, fill=V1, outline=INK, width=9)
    d.rounded_rectangle((cx - 60 * s, cy + 60 * s, cx + 60 * s, cy + 230 * s), 14, fill=V2, outline=INK, width=8)
    for wx in (-160, 100):
        d.rectangle((cx + wx * s, cy - 60 * s, cx + (wx + 70) * s, cy + 10 * s), fill=LAV, outline=INK, width=7)
    if k > .9:
        a = math.sin(t * 7) * .35; kx, ky = cx + 250, cy - 330
        ex, ey = kx + math.sin(a) * 170, ky + math.cos(a) * 170
        d.line((kx, ky, ex, ey), fill=INK, width=8)
        d.ellipse((ex - 46 + 8, ey - 46 + 10, ex + 46 + 8, ey + 46 + 10), fill=INK)
        d.ellipse((ex - 46, ey - 46, ex + 46, ey + 46), fill=YEL, outline=INK, width=8)
        d.ellipse((ex - 14, ey - 14, ex + 14, ey + 14), fill=INK)
        d.rounded_rectangle((kx - 120, ky - 70, kx + 120, ky - 10), 26, fill=GRN, outline=INK, width=6)
        d.text((kx, ky - 40), 'AFFITTO', font=font('a', 44), fill=WH, anchor='mm')
def art_stroller(img, t, p):
    """Carrozzina che dondola con cuoricino (11/12: bonus nuovi nati)."""
    d = ImageDraw.Draw(img); k = back(min(1, t / .35))
    if k < .05: return
    cx, cy = 540, 800 + 12 * math.sin(t * 6)
    hood = (cx - 240 * k, cy - 240 * k, cx + 240 * k, cy + 240 * k)
    d.pieslice((hood[0] + 16, hood[1] + 18, hood[2] + 16, hood[3] + 18), 0, 180, fill=INK)
    d.pieslice(hood, 0, 180, fill=(255, 150, 190), outline=INK, width=9)
    d.pieslice((cx - 240 * k, cy - 240 * k, cx + 240 * k, cy + 240 * k), 180, 270, fill=V1, outline=INK, width=9)
    d.line((cx + 240 * k, cy, cx + 330 * k, cy - 120 * k), fill=INK, width=12)
    d.ellipse((cx + 310 * k, cy - 150 * k, cx + 360 * k, cy - 100 * k), fill=YEL, outline=INK, width=6)
    for wx in (-150, 150):
        r = 70 * k; ang = t * 8
        d.ellipse((cx + wx * k - r, cy + 300 * k - r, cx + wx * k + r, cy + 300 * k + r), fill=WH, outline=INK, width=10)
        d.line((cx + wx * k, cy + 300 * k, cx + wx * k + math.cos(ang) * r * .8, cy + 300 * k + math.sin(ang) * r * .8), fill=INK, width=7)
    if k > .9:
        hb = 1 + .15 * math.sin(t * 10); hx, hy, hs = cx, cy - 330, 60 * hb
        d.ellipse((hx - hs, hy - hs * .6, hx, hy + hs * .3), fill=RED, outline=INK, width=6)
        d.ellipse((hx, hy - hs * .6, hx + hs, hy + hs * .3), fill=RED, outline=INK, width=6)
        d.polygon([(hx - hs * .95, hy), (hx + hs * .95, hy), (hx, hy + hs * 1.1)], fill=RED)
def art_bill(img, t, p):
    """Bolletta luce e gas con lampadina e fiamma + timbro che entra (12/12: indennizzo ARERA)."""
    d = ImageDraw.Draw(img); k = back(min(1, t / .35))
    if k < .05: return
    x0, y0, w, h = 540 - 280 * k, 400, 560 * k, 720 * k
    card(d, (x0, y0, x0 + w, y0 + h), 22, WH)
    if k > .9:
        d.rectangle((x0, y0, x0 + w, y0 + 90), fill=V2, outline=INK, width=8)
        d.text((x0 + w / 2, y0 + 46), 'BOLLETTA', font=font('a', 60), fill=WH, anchor='mm')
        for j in range(4): d.rounded_rectangle((x0 + 40, y0 + 140 + j * 70, x0 + 300, y0 + 166 + j * 70), 10, fill=LAV)
        d.text((x0 + 500, y0 + 470), '€', font=font('a', 90), fill=INK, anchor='rm')
        bx, by = x0 + 110, y0 + 540; glow = 8 * math.sin(t * 9)
        d.ellipse((bx - 50 - glow, by - 60 - glow, bx + 50 + glow, by + 40 + glow), fill=YEL, outline=INK, width=6)
        d.rectangle((bx - 22, by + 36, bx + 22, by + 70), fill=LAV, outline=INK, width=5)
        fx, fy = x0 + 280, by; fl = 1 + .1 * math.sin(t * 13)
        d.polygon([(fx - 40, fy + 50), (fx, fy - 70 * fl), (fx + 40, fy + 50)], fill=(80, 140, 255), outline=INK, width=5)
        ks = back(min(1, max(0, (t - .35) / .3)))
        if ks > 0:
            st = Image.new('RGBA', (360, 120), (0, 0, 0, 0)); sd = ImageDraw.Draw(st)
            sd.rounded_rectangle((4, 4, 356, 116), 24, outline=RED, width=10); sd.text((180, 62), 'RECLAMO', font=font('a', 72), fill=RED, anchor='mm')
            st = st.rotate(14, Image.BICUBIC, expand=True); sc = 1 + 1.2 * (1 - ks)
            st = st.resize((int(st.width * sc), int(st.height * sc))); img.paste(st, (int(x0 + w / 2 - st.width / 2 + 40), int(y0 + 300 - st.height / 2)), st)
def art_mail(img, t, p):
    """Busta del reclamo che vola con la data in evidenza (12/12)."""
    d = ImageDraw.Draw(img); k = ease(min(1, t / .4)); cx = 540 - 500 * (1 - k); cy = 760 + 20 * math.sin(t * 6)
    box = (cx - 300, cy - 190, cx + 300, cy + 190)
    card(d, box, 20, WH)
    d.line((box[0], box[1], cx, cy + 40, box[2], box[1]), fill=INK, width=9)
    d.rounded_rectangle((cx + 120, cy + 80, cx + 280, cy + 160), 14, fill=YEL, outline=INK, width=6)
    d.text((cx + 200, cy + 121), 'DATA', font=font('a', 46), fill=INK, anchor='mm')
    for j in range(3): d.line((box[0] - 60 - j * 50, cy - 60 + j * 60, box[0] - 160 - j * 50, cy - 60 + j * 60), fill=LAV, width=10)
def art_cap(img, t, p):
    """Tocco di laurea con nappa che dondola sopra un libro (12/12: studenti fuori sede)."""
    d = ImageDraw.Draw(img); k = back(min(1, t / .35))
    if k < .05: return
    cx, cy = 540, 760 + 10 * math.sin(t * 5)
    bk = (cx - 280 * k, cy + 120 * k, cx + 280 * k, cy + 260 * k)
    d.rectangle((bk[0] + 16, bk[1] + 18, bk[2] + 16, bk[3] + 18), fill=INK); d.rectangle(bk, fill=V1, outline=INK, width=9)
    d.rectangle((bk[0] + 30 * k, bk[1] + 30 * k, bk[2] - 20 * k, bk[3] - 40 * k), fill=WH, outline=INK, width=5)
    d.polygon([(cx - 170 * k, cy - 40 * k), (cx + 170 * k, cy - 40 * k), (cx + 150 * k, cy + 110 * k), (cx - 150 * k, cy + 110 * k)], fill=INK, outline=WH, width=6)
    top = [(cx, cy - 230 * k), (cx + 330 * k, cy - 100 * k), (cx, cy + 20 * k), (cx - 330 * k, cy - 100 * k)]
    d.polygon([(x + 14, y + 16) for x, y in top], fill=(8, 5, 30)); d.polygon(top, fill=INK, outline=WH, width=8)
    if k > .9:
        a = math.sin(t * 6) * .3; ex, ey = cx + 250 + math.sin(a) * 160, cy - 100 + math.cos(a) * 160
        d.line((cx, cy - 100, cx + 250, cy - 100, ex, ey), fill=YEL, width=9)
        d.rounded_rectangle((ex - 20, ey, ex + 20, ey + 70), 8, fill=YEL, outline=INK, width=5)
        d.ellipse((cx - 22, cy - 122, cx + 22, cy - 78), fill=YEL, outline=INK, width=5)
def art_calendar(img, t, p, day='31', month='DICEMBRE'):
    """Calendario con il giorno cerchiato in rosso che si disegna (12/12: scadenze)."""
    d = ImageDraw.Draw(img); k = back(min(1, t / .35))
    if k < .05: return
    cx, cy = 540, 780; w2, h2 = 300 * k, 330 * k
    card(d, (cx - w2, cy - h2, cx + w2, cy + h2), 30, WH)
    if k > .9:
        d.rounded_rectangle((cx - w2, cy - h2, cx + w2, cy - h2 + 140), 30, fill=RED, outline=INK, width=8)
        d.text((cx, cy - h2 + 72), month, font=font('a', 70), fill=WH, anchor='mm')
        for ring in (-150, 150): d.rounded_rectangle((cx + ring - 18, cy - h2 - 40, cx + ring + 18, cy - h2 + 40), 12, fill=LAV, outline=INK, width=6)
        d.text((cx, cy + 90), day, font=font('a', 300), fill=INK, anchor='mm')
        e = min(1, max(0, (t - .3) / .5))
        if e > 0: d.arc((cx - 210, cy - 110, cx + 210, cy + 290), -90, -90 + 360 * e, fill=RED, width=16)
def art_blocks(img, t, p):
    """Cubi giocattolo A-B-C che cadono e si impilano (13/12: bonus asilo nido)."""
    d = ImageDraw.Draw(img)
    spec = [(-170, 900, RED, 'A', 0), (170, 900, GRN, 'B', .12), (0, 640, YEL, 'C', .24)]
    for dx, ty, col, ch, dl in spec:
        f = back(min(1, max(0, (t - dl) / .4)))
        if f <= 0: continue
        cx, cy = 540 + dx, -200 + (ty + 200) * f; s = 120
        d.rounded_rectangle((cx - s + 16, cy - s + 18, cx + s + 16, cy + s + 18), 26, fill=INK)
        d.rounded_rectangle((cx - s, cy - s, cx + s, cy + s), 26, fill=col, outline=INK, width=9)
        d.rounded_rectangle((cx - s + 26, cy - s + 26, cx + s - 26, cy + s - 26), 18, fill=WH, outline=INK, width=6)
        d.text((cx, cy + 6), ch, font=font('a', 150), fill=INK, anchor='mm')
    if t > .7:
        for j, (sx, sy) in enumerate([(250, 520), (830, 560), (300, 1080), (800, 1100)]):
            r = 16 + 8 * math.sin(t * 8 + j)
            d.ellipse((sx - r, sy - r, sx + r, sy + r), fill=LAV, outline=INK, width=4)
def art_dog(img, t, p, cross=True):
    """Musetto di cane che scodinzola le orecchie + croce verde del veterinario (13/12: spese veterinarie)."""
    d = ImageDraw.Draw(img); k = back(min(1, t / .35))
    if k < .05: return
    cx, cy = 540, 800; s = k; a = math.sin(t * 8) * 10
    for sx in (-1, 1):
        ear = [(cx + sx * 150 * s, cy - 170 * s), (cx + sx * (300 * s), cy - 120 * s + a * sx), (cx + sx * 250 * s, cy + 110 * s + a), (cx + sx * 150 * s, cy + 10 * s)]
        d.polygon([(x + 14, y + 16) for x, y in ear], fill=INK); d.polygon(ear, fill=(150, 95, 55), outline=INK, width=9)
    hd = (cx - 210 * s, cy - 230 * s, cx + 210 * s, cy + 200 * s)
    d.ellipse((hd[0] + 16, hd[1] + 18, hd[2] + 16, hd[3] + 18), fill=INK)
    d.ellipse(hd, fill=(230, 180, 120), outline=INK, width=9)
    d.ellipse((cx - 120 * s, cy + 10 * s, cx + 120 * s, cy + 190 * s), fill=(250, 230, 200), outline=INK, width=7)
    for ex in (-80, 80): d.ellipse((cx + ex * s - 24, cy - 80 * s - 24, cx + ex * s + 24, cy - 80 * s + 24), fill=INK)
    d.ellipse((cx - 46 * s, cy + 30 * s, cx + 46 * s, cy + 90 * s), fill=INK)
    d.arc((cx - 60 * s, cy + 60 * s, cx, cy + 140 * s), 20, 160, fill=INK, width=7); d.arc((cx, cy + 60 * s, cx + 60 * s, cy + 140 * s), 20, 160, fill=INK, width=7)
    if k > .9 and cross:
        pb = 1 + .08 * math.sin(t * 9); px, py, r = cx + 280, cy - 300, 80 * pb
        d.ellipse((px - r + 10, py - r + 12, px + r + 10, py + r + 12), fill=INK)
        d.ellipse((px - r, py - r, px + r, py + r), fill=WH, outline=INK, width=8)
        d.rectangle((px - 18 * pb, py - 55 * pb, px + 18 * pb, py + 55 * pb), fill=GRN); d.rectangle((px - 55 * pb, py - 18 * pb, px + 55 * pb, py + 18 * pb), fill=GRN)
def art_whistle(img, t, p):
    """Pallone che rimbalza + fischietto con onde sonore (13/12: compensi sportivi)."""
    d = ImageDraw.Draw(img); k = back(min(1, t / .35))
    if k < .05: return
    by = 900 - abs(math.sin(t * 5)) * 220; bx, r = 400, 170 * k
    d.ellipse((bx - r + 16, by - r + 18, bx + r + 16, by + r + 18), fill=INK)
    d.ellipse((bx - r, by - r, bx + r, by + r), fill=WH, outline=INK, width=9)
    pts = [(bx + r * .38 * math.cos(math.radians(90 + 72 * j)), by - r * .38 * math.sin(math.radians(90 + 72 * j))) for j in range(5)]
    d.polygon(pts, fill=INK)
    for x, y in pts:
        d.line((x, y, bx + (x - bx) * 2.3, by + (y - by) * 2.3), fill=INK, width=6)
    if k > .9:
        wx, wy = 720, 660; wb = 1 + .05 * math.sin(t * 14)
        d.rounded_rectangle((wx - 40 + 12, wy - 30 + 14, wx + 170 + 12, wy + 40 + 14), 20, fill=INK)
        d.ellipse((wx - 110 + 12, wy - 40 + 14, wx + 40 + 12, wy + 110 + 14), fill=INK)
        d.ellipse((wx - 110, wy - 40, wx + 40, wy + 110), fill=YEL, outline=INK, width=8)
        d.rounded_rectangle((wx - 40, wy - 30, wx + 170, wy + 40), 20, fill=YEL, outline=INK, width=8)
        d.ellipse((wx - 50, wy + 20, wx - 10, wy + 60), fill=INK)
        for j in range(3):
            rr = 40 + j * 45 + 15 * ((t * 3) % 1)
            d.arc((wx + 190 - rr, wy - rr, wx + 190 + rr, wy + rr), -50, 50, fill=WH, width=8)
def art_backpack(img, t, p):
    """Zaino di scuola che salta con scontrino che esce (16/12: spese scolastiche)."""
    d = ImageDraw.Draw(img); k = back(min(1, t / .35))
    if k < .05: return
    cx, cy = 540, 820 - 18 * abs(math.sin(t * 6)); s = k
    if k > .9:
        up = 150 * ease(min(1, max(0, (t - .35) / .35)))
        d.rectangle((cx - 90, cy - 250 - up, cx + 90, cy - 100), fill=WH, outline=INK, width=7)
        for j in range(3):
            y = cy - 215 - up + j * 42
            if y < cy - 130: d.rounded_rectangle((cx - 60, y, cx + 60, y + 18), 8, fill=V1)
    d.arc((cx - 80 * s, cy - 330 * s, cx + 80 * s, cy - 150 * s), 180, 360, fill=INK, width=24)
    for sx in (-1, 1):
        x0, x1 = sorted((cx + sx * 215 * s, cx + sx * 285 * s)); d.rounded_rectangle((x0, cy - 10 * s, x1, cy + 210 * s), 26, fill=V1, outline=INK, width=8)
    card(d, (cx - 235 * s, cy - 220 * s, cx + 235 * s, cy + 270 * s), int(110 * s), (255, 150, 70), w=9)
    d.rounded_rectangle((cx - 165 * s, cy + 40 * s, cx + 165 * s, cy + 220 * s), int(34 * s), fill=YEL, outline=INK, width=8)
    d.line((cx - 165 * s, cy + 95 * s, cx + 165 * s, cy + 95 * s), fill=INK, width=8)
    d.rounded_rectangle((cx - 16, cy + 85 * s, cx + 16, cy + 140 * s), 8, fill=WH, outline=INK, width=5)
    d.line((cx - 150 * s, cy - 70 * s, cx + 150 * s, cy - 70 * s), fill=INK, width=9)
    d.ellipse((cx - 17, cy - 87 * s, cx + 17, cy - 53 * s), fill=YEL, outline=INK, width=5)
def art_card(img, t, p):
    """Carta che entra e viene accettata, banconota barrata (16/12: pagamenti tracciabili)."""
    k = ease(min(1, t / .35)); lay = Image.new('RGBA', (640, 420), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.rounded_rectangle((26, 28, 626, 408), 44, fill=INK); d.rounded_rectangle((10, 10, 610, 390), 44, fill=V1, outline=INK, width=9)
    d.rectangle((14, 70, 606, 140), fill=INK); d.rounded_rectangle((60, 190, 160, 265), 14, fill=YEL, outline=INK, width=6)
    for j in range(4): d.rounded_rectangle((60 + j * 125, 310, 160 + j * 125, 336), 10, fill=WH)
    lay = lay.rotate(-8 + 3 * math.sin(t * 5), Image.BICUBIC, expand=True); img.paste(lay, (int(540 - lay.width / 2 + 900 * (1 - k)), int(740 - lay.height / 2)), lay)
    q = back(min(1, max(0, (t - .4) / .3)))
    if q > 0:
        d = ImageDraw.Draw(img); r = 95 * q; x, y = 800, 540
        d.ellipse((x - r + 10, y - r + 12, x + r + 10, y + r + 12), fill=INK); d.ellipse((x - r, y - r, x + r, y + r), fill=GRN, outline=INK, width=8)
        d.line((x - .45 * r, y, x - .1 * r, y + .35 * r, x + .5 * r, y - .35 * r), fill=WH, width=int(max(4, .16 * r)), joint='curve')
def art_truffle(img, t, p):
    """Tartufo sotto terra che spunta dal bosco (16/12: raccolta occasionale)."""
    d = ImageDraw.Draw(img); k = back(min(1, t / .4))
    for x, h in ((170, 330), (340, 250), (760, 270), (920, 340)):
        d.rectangle((x - 18, 760, x + 18, 860), fill=(120, 75, 45), outline=INK, width=6)
        sw = 8 * math.sin(t * 3 + x)
        for j in range(3):
            w2 = 115 - j * 26; y0 = 790 - j * h * .28
            d.polygon([(x - w2 + sw * j * .5, y0), (x + w2 + sw * j * .5, y0), (x + sw * (j + 1) * .5, y0 - h * .42)], fill=GRN, outline=INK, width=7)
    d.rounded_rectangle((60, 850, 1020, 1180), 40, fill=(110, 68, 42), outline=INK, width=9)
    d.rectangle((66, 850, 1014, 885), fill=(60, 190, 110)); d.line((60, 887, 1020, 887), fill=INK, width=7)
    if k < .05: return
    cx, cy = 540, 1010 - 190 * ease(min(1, max(0, (t - .3) / .5))); r = 150 * k
    d.ellipse((cx - 215, 830, cx + 215, 925), fill=(66, 38, 26), outline=INK, width=8)
    pts = [(cx + r * (1 + .1 * math.sin(j * 5.1)) * math.cos(j * math.pi / 11), cy + r * .88 * (1 + .1 * math.cos(j * 3.7)) * math.sin(j * math.pi / 11)) for j in range(22)]
    d.polygon([(x + 12, y + 14) for x, y in pts], fill=INK); d.polygon(pts, fill=(92, 66, 58), outline=(250, 225, 190), width=9)
    for j in range(11):
        a = j * 2.4; q = r * (.18 + .055 * j); x, y = cx + q * math.cos(a), cy + q * .85 * math.sin(a); d.ellipse((x - 14, y - 12, x + 14, y + 12), fill=(140, 106, 92), outline=(52, 34, 30), width=4)
def art_slip(img, t, p):
    """Ricevuta da cui si stacca la fetta del 20% trattenuta (17/12: ritenuta d'acconto)."""
    d = ImageDraw.Draw(img); k = back(min(1, t / .35))
    if k < .05: return
    x0, y0, w, h = 540 - 250 * k, 310, 500 * k, 480 * k
    card(d, (x0, y0, x0 + w, y0 + h), 18, WH)
    if k > .9:
        d.text((540, y0 + 70), 'RICEVUTA', font=font('a', 78), fill=V2, anchor='mm')
        for j in range(4):
            d.rounded_rectangle((x0 + 45, y0 + 150 + j * 75, x0 + 290, y0 + 178 + j * 75), 10, fill=LAV)
            d.rounded_rectangle((x0 + 340, y0 + 150 + j * 75, x0 + 450, y0 + 178 + j * 75), 10, fill=V1)
        e = ease(min(1, max(0, (t - .35) / .4))); oy = 12 + 70 * e
        lay = Image.new('RGBA', (560, 230), (0, 0, 0, 0)); l = ImageDraw.Draw(lay)
        l.rounded_rectangle((34, 36, 534, 206), 18, fill=INK); l.rounded_rectangle((20, 20, 520, 190), 18, fill=YEL, outline=INK, width=8)
        l.text((270, 108), '- 20%', font=font('a', 130), fill=RED, anchor='mm')
        lay = lay.rotate(-5 * e + 1.5 * math.sin(t * 7), Image.BICUBIC, expand=True)
        img.paste(lay, (540 - lay.width // 2, int(y0 + h + oy - 25)), lay)
def art_clap(img, t, p):
    """Ciak da cinema che batte (17/12: comparse)."""
    d = ImageDraw.Draw(img); k = back(min(1, t / .3))
    if k < .05: return
    cx, cy = 540, 820; w, h = 300 * k, 210 * k
    card(d, (cx - w, cy - h, cx + w, cy + h), 24, WH, w=10)
    if k > .9:
        d.text((cx, cy - 95), 'SCENA 1', font=font('a', 100), fill=INK, anchor='mm')
        d.line((cx - 250, cy - 15, cx + 250, cy - 15), fill=INK, width=8)
        d.text((cx - 125, cy + 85), 'CIAK', font=font('a', 88), fill=V2, anchor='mm')
        d.line((cx + 10, cy - 15, cx + 10, cy + 200), fill=INK, width=8)
        d.text((cx + 145, cy + 85), '94 €', font=font('a', 96), fill=GRN, anchor='mm')
    def bar(ang, y):
        n = 1400; lay = Image.new('RGBA', (n, n), (0, 0, 0, 0)); l = ImageDraw.Draw(lay); x0 = yy = n // 2; x1 = x0 + 600 * k
        l.rectangle((x0, yy - 88, x1, yy), fill=WH)
        for j in range(-1, 6): l.polygon([(x0 + j * 120 + 20, yy), (x0 + j * 120 + 80, yy), (x0 + j * 120 + 140, yy - 88), (x0 + j * 120 + 80, yy - 88)], fill=INK)
        l.rectangle((0, 0, x0, n), fill=(0, 0, 0, 0)); l.rectangle((x1, 0, n, n), fill=(0, 0, 0, 0))
        l.rectangle((x0, yy - 88, x1, yy), outline=WH, width=14)
        lay = lay.rotate(ang, Image.BICUBIC, center=(x0, yy)); img.paste(lay, (int(cx - w - x0), int(y - yy)), lay)
    q = t % 1.3; a = 28 * ease(q / .3) if q < .35 else 28 * (1 - ease((q - .35) / .12))
    bar(0, cy - h + 4); bar(a, cy - h - 84)
def art_photos(img, t, p):
    """Due foto, viso e figura intera, per candidarsi (17/12: comparse)."""
    for j, (x, lab, dl, rot) in enumerate(((310, 'VISO', 0, 6), (770, 'INTERA', .22, -6))):
        k = back(min(1, max(0, (t - dl) / .35)))
        if k < .05: continue
        lay = Image.new('RGBA', (440, 640), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        d.rounded_rectangle((26, 28, 426, 618), 20, fill=INK); d.rounded_rectangle((10, 10, 410, 600), 20, fill=WH, outline=INK, width=8)
        d.rectangle((45, 45, 375, 480), fill=LAV if j else (190, 225, 255))
        sk, hr, sh = (244, 205, 170), (80, 48, 36), GRN if j else V2
        if j == 0:
            d.pieslice((75, 360, 345, 640), 180, 360, fill=sh, outline=INK, width=7); d.rectangle((20, 481, 400, 590), fill=WH)
            d.ellipse((115, 130, 305, 350), fill=hr, outline=INK, width=7); d.ellipse((125, 165, 295, 375), fill=sk, outline=INK, width=7)
            for ex in (175, 245): d.ellipse((ex - 11, 250, ex + 11, 278), fill=INK)
            d.arc((175, 280, 245, 335), 15, 165, fill=INK, width=8)
        else:
            for lx in (176, 214): d.rounded_rectangle((lx, 320, lx + 30, 455), 10, fill=INK)
            for s in (-1, 1): d.line((210 + s * 40, 215, 210 + s * 78, 320), fill=sk, width=24)
            d.rounded_rectangle((158, 185, 262, 340), 26, fill=sh, outline=INK, width=6)
            d.ellipse((168, 74, 252, 170), fill=hr, outline=INK, width=6); d.ellipse((174, 94, 246, 182), fill=sk, outline=INK, width=6)
            for ex in (196, 224): d.ellipse((ex - 5, 130, ex + 5, 142), fill=INK)
        d.rectangle((45, 45, 375, 480), outline=INK, width=6)
        d.text((210, 542), lab, font=font('a', 80), fill=INK, anchor='mm')
        lay = lay.rotate(rot + 2 * math.sin(t * 5 + j), Image.BICUBIC, expand=True)
        lay = lay.resize((max(1, int(lay.width * k)), max(1, int(lay.height * k)))); img.paste(lay, (x - lay.width // 2, 700 - lay.height // 2), lay)
def art_cart(img, t, p):
    """Carrello della spesa che corre, con prodotti che cadono dentro (17/12: spesa)."""
    d = ImageDraw.Draw(img); k = ease(min(1, t / .35)); cy = 725 + 6 * math.sin(t * 14); cx = 560 - 900 * (1 - k)
    for j, (x, col, kind) in enumerate(((-130, RED, 'b'), (0, GRN, 'c'), (130, (255, 150, 70), 'b'))):
        f = back(min(1, max(0, (t - .3 - j * .13) / .35)))
        if f <= 0: continue
        y = -300 + (cy + 190) * f; X = cx + x
        if kind == 'b':
            d.rounded_rectangle((X - 55, y - 130, X + 55, y + 110), 14, fill=col, outline=INK, width=8); d.rectangle((X - 55, y - 50, X + 55, y + 10), fill=WH, outline=INK, width=5)
        else:
            d.polygon([(X - 60, y + 110), (X + 60, y + 110), (X + 60, y - 80), (X, y - 160), (X - 60, y - 80)], fill=WH, outline=INK, width=8); d.rectangle((X - 54, y - 50, X + 54, y - 5), fill=V1)
    for c, wd in ((INK, 34), (WH, 16)): d.line((cx - 370, cy - 190, cx - 290, cy - 190, cx - 195, cy + 225, cx + 225, cy + 225), fill=c, width=wd, joint='curve')
    pts = [(cx - 260, cy - 110), (cx + 280, cy - 110), (cx + 215, cy + 160), (cx - 200, cy + 160)]
    d.polygon([(x + 14, y + 16) for x, y in pts], fill=INK); d.polygon(pts, fill=YEL, outline=INK, width=10)
    for j in range(1, 5): q = j / 5; d.line((cx - 260 + 540 * q, cy - 108, cx - 200 + 415 * q, cy + 158), fill=INK, width=7)
    d.line((cx - 235, cy + 25, cx + 250, cy + 25), fill=INK, width=7)
    for wx in (-150, 180):
        r = 48; d.ellipse((cx + wx - r, cy + 285 - r, cx + wx + r, cy + 285 + r), fill=WH, outline=INK, width=12); a = t * 12
        d.line((cx + wx, cy + 285, cx + wx + 34 * math.cos(a), cy + 285 + 34 * math.sin(a)), fill=INK, width=8)
def art_shelf(img, t, p):
    """Scaffale con cartellini: marca cara in rosso, prodotto economico in verde (17/12: spesa)."""
    d = ImageDraw.Draw(img); k = back(min(1, t / .35))
    if k < .05: return
    card(d, (540 - 400 * k, 400, 540 + 400 * k, 400 + 700 * k), 20, V1, w=10)
    if k < .9: return
    for r, (y, col, lab) in enumerate(((640, RED, '€€€'), (985, GRN, '€'))):
        for j in range(4):
            x = 215 + j * 175; f = ease(min(1, max(0, (t - .25 - .06 * (j + r * 2)) / .25)))
            if f < .1: continue
            hh = 160 * f
            d.rounded_rectangle((x, y - hh, x + 125, y), 14, fill=WH, outline=INK, width=7); d.rectangle((x + 6, y - hh * .65, x + 119, y - hh * .3), fill=col)
        d.rectangle((150, y, 930, y + 80), fill=WH, outline=INK, width=8)
        for j in range(4):
            d.rounded_rectangle((225 + j * 175, y + 12, 330 + j * 175, y + 68), 10, fill=col, outline=INK, width=4)
            d.text((277 + j * 175, y + 41), lab, font=font('a', 42), fill=WH, anchor='mm')
ARTS = {'slip': art_slip, 'clap': art_clap, 'photos': art_photos, 'cart': art_cart, 'shelf': art_shelf, 'backpack': art_backpack, 'card': art_card, 'truffle': art_truffle, 'blocks': art_blocks, 'dog': art_dog, 'whistle': art_whistle, 'calendar': art_calendar, 'bill': art_bill, 'mail': art_mail, 'cap': art_cap, 'house': art_house, 'stroller': art_stroller, 'plane': art_plane, 'coins': art_coins, 'piggy': art_piggy, 'phone': art_phone, 'box': art_box, 'receipt': art_receipt,
        'clock': art_clock, 'check': art_check, 'warn': art_warn, 'comment': art_comment, 'follow': art_follow, 'save': art_save}

_logo = {}
def logo(size):
    if size not in _logo:
        lg = Image.open(os.path.join(HERE, 'logo-brand.jpg')).convert('RGBA').resize((size, size), Image.LANCZOS)
        m = Image.new('L', lg.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, size - 1, size - 1), int(size * .22), fill=255); lg.putalpha(m)
        _logo[size] = lg
    return _logo[size]
def logo_pill(img):
    d = ImageDraw.Draw(img); d.rounded_rectangle((40, 1740, 330, 1830), 45, fill=WH, outline=INK, width=5)
    lg = logo(70); img.paste(lg, (52, 1750), lg); d.text((135, 1786), 'WEBORA', font=font('b', 38), fill=INK, anchor='lm')
def sparks(img, T):
    d = ImageDraw.Draw(img); rng = np.random.default_rng(7)
    for k in range(18):
        x = rng.uniform(40, W - 40); sp = rng.uniform(.05, .14); y = (rng.uniform(0, H) - T * sp * H) % H; r = rng.uniform(4, 10)
        d.ellipse((x - r, y - r, x + r, y + r), fill=(214, 208, 255))

def big(img, word, age, idx, cta):
    gold = word.startswith('*'); txt = word.strip('*')
    size = 210 if gold else 130
    m = ImageDraw.Draw(img)
    lim = 800 if (cta and gold) else 940  # 11/12: la pillola verde inclinata non deve uscire dallo schermo
    while m.textlength(txt, font=font('a', size)) > lim: size -= 6
    f = font('a', size); w = int(m.textlength(txt, font=f)) + 130; h = int(size * 1.35)
    lay = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    if cta and gold: d.rounded_rectangle((20, int(h * .06), w - 20, int(h * .94)), 50, fill=GRN + (255,))
    d.text((w / 2, h / 2), txt, font=f, anchor='mm', fill=WH if (cta and gold) else YEL if gold else WH, stroke_width=10, stroke_fill=INK)
    k = min(1, age / .14); sc = 1 + .55 * (1 - ease(k))
    ang = (4 if idx % 2 else -4) * (1.0 if gold else .5)
    lay = lay.rotate(ang + 10 * (1 - ease(k)), Image.BICUBIC, expand=True)
    lay = lay.resize((max(1, int(lay.width * sc)), max(1, int(lay.height * sc))), Image.BILINEAR)
    img.paste(lay, (540 - lay.width // 2, 1350 - lay.height // 2), lay)

class Reel:
    def __init__(self, spec):
        self.SC = spec['scenes']; self.voices = []
        for s in self.SC:
            x, r, L = tts.speak(s['say'], 99, voice='im_nicola', speed=spec.get('speed', 1.2))  # default 1.2 (LEARNING 11/12); la pianificata WEBORA chiede 1.05: si mette "speed": 1.05 nello spec
            if r != SR: x = np.interp(np.linspace(0, len(x) - 1, int(len(x) * SR / r)), np.arange(len(x)), x)
            self.voices.append(np.asarray(x, float))
        self.durs = [len(v) / SR + .06 for v in self.voices]; self.durs[-1] += .5
        self.starts = np.cumsum([0] + self.durs); self.TOTAL = float(self.starts[-1])
        self.words = []
        for i, s in enumerate(self.SC):
            L = np.array([len(w.strip('*')) + 3 for w in s['words']], float); L /= L.sum(); t = float(self.starts[i])
            for w, l in zip(s['words'], L): self.words.append((t, i, w)); t += l * (len(self.voices[i]) / SR)
    def frame(self, T):
        starts, durs, SC = self.starts, self.durs, self.SC
        i = min(max(0, int(np.searchsorted(starts, T, 'right')) - 1), len(SC) - 1)
        t = T - float(starts[i]); p = min(1, t / durs[i]); sc = SC[i]
        wi = max(k for k, w in enumerate(self.words) if w[0] <= T + 1e-6); wt, _, word = self.words[wi]; age = T - wt
        img = background(i)
        ImageDraw.Draw(img)
        if sc.get('art') == 'phone' and sc.get('msg'): art_phone(img, t, p, tuple(sc['msg']))
        elif sc.get('art') == 'dog': art_dog(img, t, p, sc.get('cross', True))
        elif sc.get('art') == 'calendar' and sc.get('day'): art_calendar(img, t, p, sc['day'], sc['month'])
        else: ARTS.get(sc.get('art', 'coins'), art_coins)(img, t, p)
        if i == 0 and T < .3: img = Image.blend(img, Image.new('RGB', (W, H), NIGHT), .6 if T < .1 or .18 < T < .24 else 0)
        punch = .13 * (1 - ease(age / .3)) if word.startswith('*') else .06 * (1 - ease(age / .25))
        z = 1 + punch + .05 * p + (.04 if wi % 2 else 0)
        shake = (1 - min(1, age / .22)) * (26 if word.startswith('*') else 8)
        dx, dy = shake * math.sin(T * 95), shake * math.cos(T * 83)
        cw, ch = W / z, H / z; cx, cy = W / 2 + dx + (16 if wi % 2 else -16), 760 + (H / 2 - 760) / z + dy
        cx = min(max(cx, cw / 2), W - cw / 2); cy = min(max(cy, ch / 2), H - ch / 2)
        img = img.resize((W, H), Image.BILINEAR, box=(cx - cw / 2, cy - ch / 2, cx + cw / 2, cy + ch / 2))
        sparks(img, T)
        if i > 0 and t < .16:
            off = int((1 - ease(t / .16)) * (W * .55)) * (1 if i % 2 else -1)
            base = Image.new('RGB', (W, H), NIGHT); base.paste(img, (off, 0)); img = base
            r, g, b = img.split(); sh = int(30 * (1 - t / .16)) + 1
            r = r.transform(r.size, Image.AFFINE, (1, 0, sh, 0, 1, 0)); b = b.transform(b.size, Image.AFFINE, (1, 0, -sh, 0, 1, 0)); img = Image.merge('RGB', (r, g, b))
        if i > 0 and t < .1: img = Image.blend(img, Image.new('RGB', (W, H), (235, 230, 255)), .75 * (1 - t / .1))
        big(img, word, age, wi, sc.get('cta', False))
        logo_pill(img)
        d = ImageDraw.Draw(img); d.rectangle((0, 0, int(W * T / self.TOTAL), 12), fill=YEL)
        return img
    def audio(self, path):
        n = int(self.TOTAL * SR); voice = np.zeros(n); music = np.zeros(n); rng = np.random.default_rng(1)
        for s, v in zip(self.starts, self.voices):
            a = int(s * SR); v = v[:n - a]; voice[a:a + len(v)] += v
        voice *= .92 / np.abs(voice).max()
        def add(at, sig):
            a = int(at * SR)
            if 0 <= a < n: sig = sig[:n - a]; music[a:a + len(sig)] += sig
        def u(L): return np.arange(int(L * SR)) / SR
        beat = 60 / 128; roots = [110, 87.3, 130.8, 98]
        for k in range(int(self.TOTAL / (beat / 2)) + 1):
            at = k * beat / 2; r = roots[(k // 16) % 4]
            if k % 2 == 0: x = u(.22); add(at, .9 * np.sin(2 * np.pi * (55 * x + 60 * (1 - np.exp(-x * 30)) / 30)) * np.exp(-14 * x))
            else: x = u(.05); add(at, .22 * np.diff(rng.standard_normal(len(x) + 1)) * np.exp(-60 * x))
            if k % 4 == 2: x = u(.14); add(at, .28 * rng.standard_normal(len(x)) * np.exp(-28 * x))
            x = u(beat / 2 * .9); add(at, .35 * np.sign(np.sin(2 * np.pi * r * x)) * np.exp(-7 * x) * (k % 2))
            x = u(.18); f = r * 4 * [1, 1.5, 2, 1.5][k % 4]; add(at, .2 * np.sin(2 * np.pi * f * x) * np.exp(-16 * x))
        for s in self.starts[1:-1]:
            x = u(.22); add(s - .2, .55 * rng.standard_normal(len(x)) * (x / x[-1]) ** 3)
            x = u(.35); add(s, .9 * np.sin(2 * np.pi * 50 * x) * np.exp(-9 * x))
        for t, i, w in self.words:
            if w.startswith('*'): x = u(.09); add(t, .4 * np.sin(2 * np.pi * (500 + 2600 * x) * x) * np.exp(-30 * x))
        music *= .13 / np.abs(music).max()
        e = np.convolve(np.abs(voice), np.ones(2400) / 2400, 'same'); duck = 1 - .55 * np.minimum(1, e / .05)
        mix = np.clip(voice + music * duck, -1, 1)
        with wave.open(path, 'wb') as w:
            w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32000).astype(np.int16).tobytes())

if __name__ == '__main__':
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    stills = sys.argv[sys.argv.index('--stills') + 1] if '--stills' in sys.argv else None
    if stills: args = [a for a in args if a != stills]
    spec = json.load(open(args[0])); out = args[1]; R = Reel(spec)
    print('durata', round(R.TOTAL, 1), '| inizio scene', [round(float(s), 1) for s in R.starts[:-1]])
    if stills:
        os.makedirs(stills, exist_ok=True)
        for k in range(int(R.TOTAL)): R.frame(k + .5).resize((360, 640)).save(f'{stills}/f{k:02d}.png')
        sys.exit()
    wav = out + '.wav'; R.audio(wav)
    ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', wav,
                           '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '21', '-pix_fmt', 'yuv420p', '-af', 'loudnorm=I=-14:TP=-1.5', '-ar', '44100', '-c:a', 'aac', '-b:a', '160k',
                           '-shortest', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
    for k in range(int(R.TOTAL * FPS)): ff.stdin.write(R.frame(k / FPS).tobytes())
    ff.stdin.close(); ff.wait(); os.remove(wav)
    print('ok', out)
