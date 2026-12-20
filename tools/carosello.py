#!/usr/bin/env python3
"""CAROSELLO (Libera di Amare, dal 20/12/2026) - slide 1080x1350 (4:5) con lo stesso stile delle vignette.
Uso: python3 tools/carosello.py spec.json cartella_out [--foglio foglio.png]
Spec: {"guida": "amare|da-lui|andare", "slides": [ {title, sub, z, y, t, scene}, ... ]}
Ogni slide e' un "cover" di VIGNETTE.md disegnato su 1080x1920 e ritagliato tra y 285 e 1635:
tieni titolo e oggetti tra y 330 e 1590 (titolo y 400-450). Escono slide-01.png, slide-02.png, ...
La slide 1 e' la copertina del carosello (gancio grande), l'ultima la chiusura (Salvalo + Mandalo a, LIBERA in DM, Segui)."""
import sys, os, json, base64, io
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
from vignette import page
from playwright.sync_api import sync_playwright
from PIL import Image
spec=json.load(open(sys.argv[1])); out=sys.argv[2]; os.makedirs(out,exist_ok=True)
Y0=285; files=[]
with sync_playwright() as pw:
    b,p,e=page(pw,dict(guida=spec['guida'],theme=spec.get('theme'),cues=[],dur=1))
    for i,s in enumerate(spec['slides'],1):
        p.evaluate('c=>cover(c)',s)
        im=Image.open(io.BytesIO(base64.b64decode(p.evaluate("cv.toDataURL('image/png').slice(22)")))).convert('RGB').crop((0,Y0,1080,Y0+1350))
        if spec.get('numeri',True) and len(spec['slides'])>1:
            from PIL import ImageDraw, ImageFont
            d=ImageDraw.Draw(im); f=ImageFont.truetype(os.path.join(os.path.dirname(HERE),'fonts','Poppins-Medium.ttf'),38)
            d.text((1040,40),f"{i}/{len(spec['slides'])}",fill=(60,50,70),font=f,anchor='ra')
        fn=os.path.join(out,f'slide-{i:02d}.png'); im.save(fn); files.append(fn)
    b.close()
print('ok',len(files),'slide',e)
if '--foglio' in sys.argv:
    fo=sys.argv[sys.argv.index('--foglio')+1]; ims=[Image.open(f).resize((270,338)) for f in files]
    o=Image.new('RGB',(min(5,len(ims))*276,-(-len(ims)//5)*344),'#222')
    for i,m in enumerate(ims): o.paste(m,(i%5*276,i//5*344))
    o.save(fo); print('foglio',fo)
