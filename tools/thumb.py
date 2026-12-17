#!/usr/bin/env python3
"""Copertine curate (thumbnail) 1080x1920 per i reel. Uso: python3 tools/thumb.py amare-0312|webora-009 out.png
Regole: una sola idea, gancio leggibile in grande, oggetto-simbolo dell'argomento, contrasto alto,
elementi chiave dentro la zona 3:4 della griglia del profilo (y 240-1680) e lontano dai pulsanti di Instagram.
Font: Poppins (repo), Anton e Playfair Display (Google Fonts, OFL) in fonts/."""
import sys, os, math
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W,H,S=1080,1920,2
HERE=os.path.dirname(os.path.abspath(__file__)); FD=os.path.join(HERE,"..","fonts")
def font(name,size,var=None):
    f=ImageFont.truetype(os.path.join(FD,name),int(size*S))
    if var: f.set_variation_by_name(var)
    return f
def canvas(c=(0,0,0,0)): return Image.new("RGBA",(W*S,H*S),c)
def P(*v): return [x*S for x in v]
def grad(top,bot,stops=None):
    y=np.linspace(0,1,H*S)[:,None,None]; a=np.array(top,float); b=np.array(bot,float)
    arr=np.repeat(a+(b-a)*y**1.1,W*S,axis=1); return Image.fromarray(arr.astype(np.uint8)).convert("RGBA")
def radial(cx,cy,r,col,alpha=255,power=2.0):
    yy,xx=np.mgrid[0:H*S:2,0:W*S:2]; d=np.sqrt((xx-cx*S)**2+(yy-cy*S)**2)/(r*S); k=np.clip(1-d,0,1)**power
    k=np.kron(k,np.ones((2,2)))[:H*S,:W*S]
    arr=np.zeros((H*S,W*S,4),np.uint8); arr[...,:3]=col; arr[...,3]=(k*alpha).astype(np.uint8); return Image.fromarray(arr)
def glow_text(base,xy,txt,f,fill,glow,blur=18,anchor="mm",strength=2):
    lay=canvas(); d=ImageDraw.Draw(lay); d.text(P(*xy),txt,font=f,fill=glow+(255,),anchor=anchor)
    g=lay.filter(ImageFilter.GaussianBlur(blur*S))
    for _ in range(strength): base.alpha_composite(g)
    d2=ImageDraw.Draw(base); d2.text(P(*xy),txt,font=f,fill=fill,anchor=anchor)
def shadow(base,shape_fn,off=(0,18),blur=24,alpha=150):
    lay=canvas(); d=ImageDraw.Draw(lay); shape_fn(d,(0,0,0,alpha),off)
    base.alpha_composite(lay.filter(ImageFilter.GaussianBlur(blur*S)))
def grain(im,amt=7):
    a=np.array(im.convert("RGB")).astype(np.int16); n=np.random.RandomState(3).randint(-amt,amt+1,a.shape[:2])[...,None]
    return Image.fromarray(np.clip(a+n,0,255).astype(np.uint8))
def vignette(im,strength=.55):
    yy,xx=np.mgrid[0:H*S:4,0:W*S:4]; d=np.sqrt(((xx-W*S/2)/(W*S*.62))**2+((yy-H*S*.5)/(H*S*.62))**2)
    k=np.clip((d-.55)/.6,0,1)*strength; k=np.kron(k,np.ones((4,4)))[:H*S,:W*S]
    arr=np.zeros((H*S,W*S,4),np.uint8); arr[...,3]=(k*255).astype(np.uint8); im.alpha_composite(Image.fromarray(arr))
def rot_layer(lay,deg,cx,cy):
    return lay.rotate(deg,resample=Image.BICUBIC,center=(cx*S,cy*S))

# ===================== LIBERA DI AMARE: 03:12 =====================
def amare():
    PINK=(255,92,150); LPINK=(255,205,225); INK=(30,10,36)
    im=grad((14,6,24),(58,16,62))
    im.alpha_composite(radial(700,1050,620,(255,70,140),120,1.6))       # alone del telefono
    im.alpha_composite(radial(540,420,520,(120,40,140),90,2))
    st=canvas(); d=ImageDraw.Draw(st)
    rs=np.random.RandomState(5)
    for i in range(70):
        x,y=rs.randint(0,W),rs.randint(0,900); r=rs.choice([1.2,1.8,2.6]); a=int(rs.randint(60,200))
        d.ellipse(P(x-r,y-r,x+r,y+r),fill=(255,230,245,a))
    im.alpha_composite(st)
    # finestra con luna (in alto a destra, dietro il titolo, molto tenue)
    win=canvas(); dw=ImageDraw.Draw(win)
    dw.rounded_rectangle(P(760,70,1120,560),40,outline=(255,255,255,40),width=6*S)
    dw.line(P(940,70,940,560),fill=(255,255,255,35),width=5*S); dw.line(P(760,315,1120,315),fill=(255,255,255,35),width=5*S)
    dw.ellipse(P(950,120,1050,220),fill=(255,240,220,120)); dw.ellipse(P(925,105,1025,205),fill=(20,8,30,255))
    im.alpha_composite(win)
    # --- cuscino e piumone
    def pillow(dd,c,o):
        dd.rounded_rectangle(P(-160+o[0],1160+o[1],640+o[0],1560+o[1]),190,fill=c)
    shadow(im,pillow,(0,30),30,170)
    dd=ImageDraw.Draw(im); pillow(dd,(214,190,230,255),(0,0))
    dd.rounded_rectangle(P(-160,1160,640,1360),190,fill=(232,214,244,255))
    # --- testa sul cuscino (volto ben visibile, guarda il telefono)
    hd=canvas(); h=ImageDraw.Draw(hd); cx,cy,r=300,1300,165
    HAIR=(26,14,22); SKIN=(204,146,112)
    for k in range(18):
        a=k/18*2*math.pi; x=cx+math.cos(a)*r*1.05; y=cy-20+math.sin(a)*r*1.0
        h.ellipse(P(x-78,y-78,x+78,y+78),fill=HAIR)
    for k in range(6):
        x=cx-250+k*40; y=cy+60+math.sin(k*1.7)*26; h.ellipse(P(x-58,y-58,x+58,y+58),fill=HAIR)
    h.ellipse(P(cx-r,cy-r,cx+r,cy+r*1.05),fill=SKIN)
    h.chord(P(cx-r*1.08,cy-r*1.22,cx+r*1.08,cy+r*.28),190,350,fill=HAIR)
    hd.alpha_composite(radial(cx+170,cy+30,230,(255,110,165),150,1.2))
    h=ImageDraw.Draw(hd); ey=cy+18
    for sg in (-1,1):
        x=cx+sg*64+18
        h.ellipse(P(x-32,ey-29,x+32,ey+29),fill=(255,250,252))
        h.ellipse(P(x-2,ey-19,x+32,ey+17),fill=(40,18,30))
        h.ellipse(P(x+8,ey-13,x+19,ey-2),fill=(255,255,255))
        h.ellipse(P(x+20,ey+3,x+26,ey+9),fill=(255,170,215))
        h.arc(P(x-34,ey-32,x+34,ey+32),200,340,fill=(26,12,20),width=int(6*S))
        for q in range(3):
            an=math.radians(200+q*20) if sg<0 else math.radians(340-q*20)
            h.line(P(x+math.cos(an)*34,ey+math.sin(an)*32,x+math.cos(an)*47,ey+math.sin(an)*45),fill=(26,12,20),width=int(4*S))
        h.arc(P(x-28,ey+20,x+28,ey+46),20,160,fill=(140,80,80),width=int(3*S))
        h.line(P(x-30,ey-58+(8 if sg<0 else 0),x+28,ey-58+(0 if sg<0 else 8)),fill=HAIR,width=int(9*S))
    h.ellipse(P(cx+2,cy+96,cx+34,cy+118),fill=(150,60,70))
    h.ellipse(P(cx-140,cy+62,cx-84,cy+94),fill=(230,120,130,130)); h.ellipse(P(cx+120,cy+62,cx+176,cy+94),fill=(230,120,130,130))
    hd=rot_layer(hd,6,cx,cy); im.alpha_composite(hd)
    # piumone
    def duvet(dd,c,o):
        pts=[(-40,1500)]+[(x,1490+math.sin(x/140)*36+o[1]) for x in range(-40,1121,20)]+[(1120,1940),(-40,1940)]
        dd.polygon([(a*S,b*S) for a,b in pts],fill=c)
    shadow(im,duvet,(0,-20),26,160)
    dd=ImageDraw.Draw(im); duvet(dd,(96,46,120,255),(0,0))
    for k in range(5):
        y=1600+k*80; dd.arc(P(-200+k*90,y,700+k*120,y+260),200,330,fill=(120,64,148,255),width=int(8*S))
    # --- mano + telefono (layer ruotato)
    ph=canvas(); p=ImageDraw.Draw(ph); px,py,pw,phh=730,1250,400,760
    halo=radial(px,py,520,(255,90,150),170,1.4); ph.alpha_composite(halo); p=ImageDraw.Draw(ph)
    p.rounded_rectangle(P(px-pw/2-8,py-phh/2-8,px+pw/2+8,py+phh/2+8),70,fill=(8,4,10))
    p.rounded_rectangle(P(px-pw/2+10,py-phh/2+10,px+pw/2-10,py+phh/2-10),58,fill=(252,244,248))
    p.rounded_rectangle(P(px-62,py-phh/2+24,px+62,py-phh/2+52),14,fill=(8,4,10))
    top=py-phh/2+70
    p.rectangle(P(px-pw/2+10,top,px+pw/2-10,top+150),fill=(58,20,66))
    p.ellipse(P(px-pw/2+36,top+30,px-pw/2+126,top+120),fill=(255,180,205))
    p.text(P(px-pw/2+146,top+30),"Lui",font=font("Poppins-Bold.ttf",46),fill=(255,255,255))
    p.text(P(px-pw/2+148,top+94),"ultimo accesso",font=font("Poppins-Medium.ttf",26),fill=(255,205,225))
    for i,(l,mine) in enumerate([(220,0),(270,1),(170,0),(240,1)]):
        y=top+190+i*104; x0=px-pw/2+36 if not mine else px+pw/2-36-l
        p.rounded_rectangle(P(x0,y,x0+l,y+76),38,fill=(236,228,234) if not mine else (255,214,230))
    # lente d'ingrandimento sull'ora
    lx,ly,lr=px+10,top+330,130
    p.ellipse(P(lx-lr-14,ly-lr-14,lx+lr+14,ly+lr+14),fill=(30,10,36))
    p.ellipse(P(lx-lr,ly-lr,lx+lr,ly+lr),fill=(255,250,252))
    p.text(P(lx,ly-18),"02:47",font=font("Anton-Regular.ttf",92),fill=PINK+(255,),anchor="mm")
    p.text(P(lx,ly+52),"accesso",font=font("Poppins-Bold.ttf",26),fill=(90,40,80),anchor="mm")
    p.line(P(lx+lr*.72,ly+lr*.72,lx+lr*1.5,ly+lr*1.5),fill=(30,10,36),width=int(30*S))
    ph=rot_layer(ph,-6,px,py)
    def phs(dd,c,o): dd.rounded_rectangle(P(px-pw/2+20+o[0],py-phh/2+o[1],px+pw/2+20+o[0],py+phh/2+o[1]),70,fill=c)
    shadow(im,phs,(10,40),34,200); im.alpha_composite(ph)
    # --- titolo
    d=ImageDraw.Draw(im)
    d.rounded_rectangle(P(390,232,690,302),35,outline=LPINK+(255,),width=int(4*S))
    d.text(P(540,267),"POV",font=font("Poppins-Bold.ttf",40),fill=LPINK,anchor="mm")
    glow_text(im,(540,460),"03:12",font("Anton-Regular.ttf",300),(255,240,246),(255,70,140),blur=26,strength=3)
    f=font("PlayfairDisplay-Italic-VF.ttf",72,b"ExtraBold Italic")
    for i,l in enumerate(["e controlli","il suo accesso."]):
        lay=canvas(); ImageDraw.Draw(lay).text(P(540,668+i*84),l,font=f,fill=(0,0,0,200),anchor="mm")
        im.alpha_composite(lay.filter(ImageFilter.GaussianBlur(10*S)))
        ImageDraw.Draw(im).text(P(540,668+i*84),l,font=f,fill=(255,255,255),anchor="mm")
    vignette(im,.5)
    return im

# ===================== WEBORA 009: una stella alle 23 =====================
def webora():
    V1,V2,INK,LAV,YEL,WH=(123,108,255),(68,48,230),(31,21,128),(214,208,255),(255,205,60),(255,255,255)
    im=grad((22,14,92),(68,48,230))
    im.alpha_composite(radial(540,1120,700,(123,108,255),150,1.5))
    d=ImageDraw.Draw(im); rs=np.random.RandomState(9)
    for i in range(26):                                     # coriandoli geometrici del brand
        x,y=rs.choice([rs.randint(20,90),rs.randint(990,1060)]),rs.randint(80,1800); s=rs.randint(10,26)
        if rs.rand()<.5: d.rounded_rectangle(P(x,y,x+s,y+s),4,outline=(214,208,255,70),width=int(3*S))
        else: d.ellipse(P(x,y,x+s,y+s),outline=(214,208,255,70),width=int(3*S))
    # --- titolo stile WEBORA (Anton + evidenziatori gialli)
    glow_text(im,(540,400),"1 STELLA.",font("Anton-Regular.ttf",250),WH,(150,130,255),blur=24,strength=2)
    f=font("Poppins-Bold.ttf",74)
    def chip(y,txt,bg,fg):
        tw=ImageDraw.Draw(im).textlength(txt,font=f)/S
        def sh(dd,c,o): dd.rounded_rectangle(P(540-tw/2-26+o[0],y-50+o[1],540+tw/2+26+o[0],y+50+o[1]),22,fill=c)
        dd=ImageDraw.Draw(im); sh(dd,INK+(255,),(8,10)); sh(dd,bg+(255,),(0,0))
        dd.text(P(540,y+4),txt,font=f,fill=fg,anchor="mm")
    chip(620,"Alle 23:00.",YEL,INK)
    chip(740,"Cosa rispondi?",WH,INK)
    # --- scheda recensione (stile flat con bordo inchiostro e ombra piena)
    cx,cy,cw,ch=520,1150,900,430; x0,y0=cx-cw/2,cy-ch/2
    lay=canvas(); l=ImageDraw.Draw(lay)
    l.rounded_rectangle(P(x0+16,y0+20,x0+cw+16,y0+ch+20),44,fill=INK)
    l.rounded_rectangle(P(x0,y0,x0+cw,y0+ch),44,fill=WH,outline=INK,width=int(7*S))
    av=radial(x0+105,y0+100,60,(255,140,90),255,0.4); lay.alpha_composite(av); l=ImageDraw.Draw(lay)
    l.ellipse(P(x0+50,y0+45,x0+160,y0+155),outline=INK,width=int(5*S))
    l.text(P(x0+190,y0+58),"Cliente (esempio)",font=font("Poppins-Bold.ttf",44),fill=INK)
    def star(dd,x,y,r,fill):
        pts=[]
        for k in range(10):
            a=-math.pi/2+k*math.pi/5; rr=r if k%2==0 else r*.45; pts.append(((x+math.cos(a)*rr)*S,(y+math.sin(a)*rr)*S))
        dd.polygon(pts,fill=fill,outline=INK,width=int(4*S))
    for i in range(5): star(l,x0+215+i*72,y0+150,32,YEL if i==0 else (226,222,245))
    l.text(P(x0+56,y0+220),"Attesa lunghissima, e nessuno",font=font("Poppins-Medium.ttf",44),fill=INK)
    l.text(P(x0+56,y0+278),"mi ha salutato.",font=font("Poppins-Medium.ttf",44),fill=INK)
    # pulsante Rispondi
    bx0,by0=x0+cw-330,y0+ch-110
    l.rounded_rectangle(P(bx0,by0,bx0+270,by0+76),38,fill=V2,outline=INK,width=int(5*S))
    l.text(P(bx0+135,by0+40),"Rispondi",font=font("Poppins-Bold.ttf",38),fill=WH,anchor="mm")
    lay=rot_layer(lay,-3,cx,cy)
    im.alpha_composite(lay)
    # bollino orologio 23:12 (come nel video)
    cl=canvas(); c=ImageDraw.Draw(cl); kx,ky=870,900
    c.ellipse(P(kx-120+10,ky-120+12,kx+120+10,ky+120+12),fill=INK)
    c.ellipse(P(kx-120,ky-120,kx+120,ky+120),fill=WH,outline=INK,width=int(7*S))
    for k in range(12):
        a=k*math.pi/6; c.line(P(kx+math.sin(a)*92,ky-math.cos(a)*92,kx+math.sin(a)*106,ky-math.cos(a)*106),fill=INK,width=int(5*S))
    c.line(P(kx,ky,kx+math.sin(math.radians(335))*62,ky-math.cos(math.radians(335))*62),fill=INK,width=int(12*S))
    c.line(P(kx,ky,kx+math.sin(math.radians(72))*88,ky-math.cos(math.radians(72))*88),fill=(236,72,88),width=int(7*S))
    c.ellipse(P(kx-12,ky-12,kx+12,ky+12),fill=INK)
    c.rounded_rectangle(P(kx-110,ky+100,kx+110,ky+170),30,fill=YEL,outline=INK,width=int(5*S))
    c.text(P(kx,ky+136),"23:12",font=font("Poppins-Bold.ttf",44),fill=INK,anchor="mm")
    im.alpha_composite(rot_layer(cl,8,kx,ky))
    # --- tocco esitante sul pulsante "Rispondi" (cerchi di tocco, niente mano)
    rx,ry=bx0+268,by0+70
    tl=canvas(); t=ImageDraw.Draw(tl)
    for k,(rr,al) in enumerate([(150,60),(110,110),(72,170)]):
        t.ellipse(P(rx-rr,ry-rr,rx+rr,ry+rr),outline=(255,255,255,al),width=int(6*S))
    t.ellipse(P(rx-30,ry-30,rx+30,ry+30),fill=(255,255,255,90),outline=(255,255,255,230),width=int(5*S))
    im.alpha_composite(tl)
    # fumetto del pensiero del titolare
    bxx,byy=300,1520
    d=ImageDraw.Draw(im)
    d.rounded_rectangle(P(bxx-210+10,byy-62+10,bxx+210+10,byy+62+10),62,fill=INK)
    d.rounded_rectangle(P(bxx-210,byy-62,bxx+210,byy+62),62,fill=YEL,outline=INK,width=int(6*S))
    d.text(P(bxx,byy+4),"Prima respira.",font=font("Poppins-Bold.ttf",50),fill=INK,anchor="mm")
    # --- pillola logo ufficiale
    lg=Image.open(os.path.join(HERE,"..","webora","logo-brand.jpg")).convert("RGBA").resize((96*S,96*S),Image.LANCZOS)
    m=Image.new("L",lg.size,0); ImageDraw.Draw(m).rounded_rectangle((0,0,lg.size[0]-1,lg.size[1]-1),22*S,fill=255); lg.putalpha(m)
    d=ImageDraw.Draw(im); d.rounded_rectangle(P(56+8,1640+8,430+8,1760+8),60,fill=INK); d.rounded_rectangle(P(56,1640,430,1760),60,fill=WH,outline=INK,width=int(5*S))
    im.alpha_composite(lg,(int(68*S),int(1652*S)))
    d.text(P(186,1701),"WEBORA",font=font("Poppins-Bold.ttf",44),fill=INK,anchor="lm")
    vignette(im,.35)
    return im

# ===================== LIBERA DI ANDARE: "e' l'ultima volta" x7 =====================
def andare():
    YEL=(255,232,110); CREAM=(255,240,226); INK=(60,20,24); TEAL=(38,140,140)
    im=grad((120,34,44),(246,140,90))
    im.alpha_composite(radial(540,1180,700,(255,200,140),130,1.5))
    bk=canvas(); d=ImageDraw.Draw(bk); rs=np.random.RandomState(11)
    for i in range(14):
        x,y,r=rs.randint(0,W),rs.randint(900,1900),rs.randint(30,110); d.ellipse(P(x-r,y-r,x+r,y+r),fill=(255,220,190,34))
    im.alpha_composite(bk.filter(ImageFilter.GaussianBlur(4*S)))
    # citazione
    f=font("PlayfairDisplay-Italic-VF.ttf",122,b"Black Italic")
    for i,l in enumerate(["\u00abÈ l'ultima","volta.\u00bb"]):
        lay=canvas(); ImageDraw.Draw(lay).text(P(540,330+i*140),l,font=f,fill=(60,0,10,190),anchor="mm")
        im.alpha_composite(lay.filter(ImageFilter.GaussianBlur(12*S)))
        ImageDraw.Draw(im).text(P(540,330+i*140),l,font=f,fill=CREAM,anchor="mm")
    # "detto 7 volte" con tacche
    d=ImageDraw.Draw(im)
    d.text(P(300,660),"Detto",font=font("Poppins-Bold.ttf",70),fill=CREAM,anchor="mm")
    glow_text(im,(470,650),"7",font("Anton-Regular.ttf",190),YEL,(255,160,60),blur=20,strength=2)
    d=ImageDraw.Draw(im); d.text(P(670,660),"volte.",font=font("Poppins-Bold.ttf",70),fill=CREAM,anchor="mm")
    tx0=300
    for j in range(7):
        x=tx0+j*72 if j<5 else tx0+5*72+40+(j-5)*72; y=800
        if j==4: d.line(P(tx0-30,y+50,tx0+4*72-10,y-40),fill=YEL,width=int(16*S))
        else: d.line(P(x+rs.randint(-6,6),y-55,x+rs.randint(-6,6),y+55),fill=YEL,width=int(16*S))
    # telefono con la chat
    ph=canvas(); p=ImageDraw.Draw(ph); px,py,pw,phh=700,1330,420,640
    p.rounded_rectangle(P(px-pw/2-8,py-phh/2-8,px+pw/2+8,py+phh/2+8),66,fill=(30,10,14))
    p.rounded_rectangle(P(px-pw/2+10,py-phh/2+10,px+pw/2-10,py+phh/2-10),54,fill=(255,248,242))
    top=py-phh/2+40
    p.text(P(px,top+30),"Lui",font=font("Poppins-Bold.ttf",40),fill=INK,anchor="mm")
    def bub(y,txt,mine,sz=34):
        fnt=font("Poppins-Bold.ttf" if mine else "Poppins-Medium.ttf",sz); w=p.textlength(txt,font=fnt)/S+56
        x0=px-pw/2+34 if not mine else px+pw/2-34-w
        p.rounded_rectangle(P(x0,y,x0+w,y+76),38,fill=(236,226,222) if not mine else (255,214,150))
        p.text(P(x0+28,y+38),txt,font=fnt,fill=INK,anchor="lm")
    bub(top+90,"Mi manchi.",0); bub(top+186,"Vediamoci?",0); bub(top+300,"Solo stasera.",1); bub(top+396,"Ultima volta.",1)
    ph=rot_layer(ph,6,px,py)
    def phs(dd,c,o): dd.rounded_rectangle(P(px-pw/2+o[0],py-phh/2+o[1],px+pw/2+o[0],py+phh/2+o[1]),66,fill=c)
    shadow(im,phs,(14,34),30,170); im.alpha_composite(ph)
    # ragazza con la coda, occhi bassi (vergogna)
    hd=canvas(); h=ImageDraw.Draw(hd); cx,cy,r=290,1330,150; HA=(214,164,86); SK=(250,214,186)
    h.ellipse(P(cx+r*.55,cy-r*.3,cx+r*1.35,cy+r*.95),fill=HA)
    h.rounded_rectangle(P(cx-r*1.6,cy+r*.95,cx+r*1.6,cy+r*3.2),r*.9,fill=TEAL)
    h.rounded_rectangle(P(cx-r*.24,cy+r*.7,cx+r*.24,cy+r*1.12),r*.1,fill=SK)
    h.ellipse(P(cx-r,cy-r,cx+r,cy+r*1.02),fill=SK)
    h.chord(P(cx-r*1.06,cy-r*1.14,cx+r*1.06,cy+r*.5),180,360,fill=HA)
    h.pieslice(P(cx-r*1.06,cy-r*1.14,cx+r*.3,cy+r*.4),150,280,fill=HA)
    ey=cy+r*.22
    for sg in (-1,1):
        x=cx+sg*r*.38
        h.arc(P(x-r*.16,ey-r*.05,x+r*.16,ey+r*.2),20,160,fill=(50,24,24),width=int(7*S))
        h.line(P(x-r*.18,ey-r*.24+(0 if sg<0 else -6),x+r*.16,ey-r*.3+(-6 if sg<0 else 0)),fill=(150,100,50),width=int(7*S))
        h.ellipse(P(x+sg*r*.12-r*.15,ey+r*.24,x+sg*r*.12+r*.15,ey+r*.4),fill=(240,120,120))
    h.arc(P(cx-r*.16,cy+r*.58,cx+r*.16,cy+r*.78),200,340,fill=(190,80,90),width=int(6*S))
    im.alpha_composite(rot_layer(hd,-6,cx,cy))
    vignette(im,.4)
    return im

# ===================== WEBORA 010-012 (10/12/2026): helper comuni =====================
V1,V2,INK,LAV,YEL,WH,RED,GRN=(123,108,255),(68,48,230),(31,21,128),(214,208,255),(255,205,60),(255,255,255),(229,72,77),(31,174,107)
def w_logo(im,y=1640):
    lg=Image.open(os.path.join(HERE,"..","webora","logo-brand.jpg")).convert("RGBA").resize((96*S,96*S),Image.LANCZOS)
    m=Image.new("L",lg.size,0); ImageDraw.Draw(m).rounded_rectangle((0,0,lg.size[0]-1,lg.size[1]-1),22*S,fill=255); lg.putalpha(m)
    d=ImageDraw.Draw(im); d.rounded_rectangle(P(56+8,y+8,430+8,y+128),60,fill=INK); d.rounded_rectangle(P(56,y,430,y+120),60,fill=WH,outline=INK,width=int(5*S))
    im.alpha_composite(lg,(int(68*S),int((y+12)*S)))
    d.text(P(186,y+61),"WEBORA",font=font("Poppins-Bold.ttf",44),fill=INK,anchor="lm")
def w_chip(im,y,txt,bg,fg,size=74,cx=540,rot=0):
    f=font("Poppins-Bold.ttf",size); tw=ImageDraw.Draw(im).textlength(txt,font=f)/S
    lay=canvas(); dd=ImageDraw.Draw(lay)
    dd.rounded_rectangle(P(cx-tw/2-28+8,y-size*.68+10,cx+tw/2+28+8,y+size*.68+10),24,fill=INK+(255,))
    dd.rounded_rectangle(P(cx-tw/2-28,y-size*.68,cx+tw/2+28,y+size*.68),24,fill=bg+(255,),outline=INK+(255,),width=int(5*S))
    dd.text(P(cx,y+4),txt,font=f,fill=fg,anchor="mm")
    im.alpha_composite(rot_layer(lay,rot,cx,y) if rot else lay)
def w_confetti(im,seed,col=(214,208,255,70)):
    d=ImageDraw.Draw(im); rs=np.random.RandomState(seed)
    for i in range(24):
        x,y=rs.choice([rs.randint(20,90),rs.randint(990,1060)]),rs.randint(80,1800); s=rs.randint(10,26)
        if rs.rand()<.5: d.rounded_rectangle(P(x,y,x+s,y+s),4,outline=col,width=int(3*S))
        else: d.ellipse(P(x,y,x+s,y+s),outline=col,width=int(3*S))
def w_phone(lay,x0,y0,w,h):
    l=ImageDraw.Draw(lay)
    l.rounded_rectangle(P(x0+18,y0+22,x0+w+18,y0+h+22),70,fill=INK)
    l.rounded_rectangle(P(x0,y0,x0+w,y0+h),70,fill=INK)
    l.rounded_rectangle(P(x0+18,y0+18,x0+w-18,y0+h-18),56,fill=WH)
    return l
def w_taps(im,rx,ry,col=(255,255,255)):
    tl=canvas(); t=ImageDraw.Draw(tl)
    for rr,al in [(150,60),(110,110),(72,170)]: t.ellipse(P(rx-rr,ry-rr,rx+rr,ry+rr),outline=col+(al,),width=int(6*S))
    t.ellipse(P(rx-30,ry-30,rx+30,ry+30),fill=col+(90,),outline=col+(230,),width=int(5*S)); im.alpha_composite(tl)

def webora010():  # chiamata finta da "Google": telefono che squilla + NON E' GOOGLE
    im=grad((14,8,60),(52,34,190)); im.alpha_composite(radial(540,1150,720,(123,108,255),140,1.4))
    w_confetti(im,21)
    glow_text(im,(540,330),"NON È GOOGLE.",font("Anton-Regular.ttf",190),WH,(150,130,255),blur=22,strength=2)
    w_chip(im,545,"Ti chiede soldi al telefono?",YEL,INK,62)
    # telefono con chiamata in arrivo
    lay=canvas(); x0,y0,w,h=250,700,580,800; l=w_phone(lay,x0,y0,w,h)
    l.rounded_rectangle(P(x0+18,y0+18,x0+w-18,y0+h-18),56,fill=(40,28,140))
    l.text(P(x0+w/2,y0+110),"Chiamata in arrivo",font=font("Poppins-Medium.ttf",36),fill=(214,208,255),anchor="mm")
    l.ellipse(P(x0+w/2-80,y0+170,x0+w/2+80,y0+330),fill=LAV,outline=WH,width=int(5*S))
    l.text(P(x0+w/2,y0+252),"?",font=font("Anton-Regular.ttf",110),fill=INK,anchor="mm")
    l.text(P(x0+w/2,y0+395),"Numero sconosciuto",font=font("Poppins-Bold.ttf",44),fill=WH,anchor="mm")
    l.rounded_rectangle(P(x0+50,y0+450,x0+w-50,y0+570),40,fill=WH)
    l.text(P(x0+w/2,y0+490),"«Sono Google,",font=font("Poppins-Bold.ttf",40),fill=INK,anchor="mm")
    l.text(P(x0+w/2,y0+538),"la sua scheda scade»",font=font("Poppins-Bold.ttf",40),fill=INK,anchor="mm")
    for bx,col in [(x0+140,RED),(x0+w-140,GRN)]:
        l.ellipse(P(bx-70,y0+610,bx+70,y0+750),fill=col,outline=WH,width=int(5*S))
    # cornetta stilizzata: barra arrotondata
    for bx,deg in [(x0+140,135),(x0+w-140,0)]:
        c=canvas(); cc=ImageDraw.Draw(c); cc.rounded_rectangle(P(bx-40,y0+668,bx+40,y0+692),12,fill=WH); lay.alpha_composite(rot_layer(c,deg,bx,y0+680))
    im.alpha_composite(rot_layer(lay,-5,x0+w/2,y0+h/2))
    # onde dello squillo
    d=ImageDraw.Draw(im)
    for k in range(3):
        r=70+k*45; d.arc(P(180-r,860-r,180+r,860+r),200,250,fill=(255,205,60,230),width=int(9*S))
        d.arc(P(900-r,830-r,900+r,830+r),290,340,fill=(255,205,60,230),width=int(9*S))
    w_chip(im,1585,"NEL DUBBIO, RIATTACCA",RED,WH,50,cx=700,rot=-4)
    w_logo(im); vignette(im,.35); return im

def webora011():  # modifiche suggerite: scheda con campo in blu + 4 GIORNI
    im=grad((236,232,255),(196,186,255)); im.alpha_composite(radial(540,1100,650,(255,255,255),170,1.3))
    w_confetti(im,33,(68,48,230,60))
    glow_text(im,(540,330),"4 GIORNI.",font("Anton-Regular.ttf",250),V2,(255,255,255),blur=18,strength=1)
    w_chip(im,560,"Poi può decidere Google",INK,WH,62)
    lay=canvas(); l=ImageDraw.Draw(lay); x0,y0,cw,ch=110,700,860,690
    l.rounded_rectangle(P(x0+18,y0+22,x0+cw+18,y0+ch+22),44,fill=INK)
    l.rounded_rectangle(P(x0,y0,x0+cw,y0+ch),44,fill=WH,outline=INK,width=int(7*S))
    l.text(P(x0+50,y0+50),"La tua scheda (esempio)",font=font("Poppins-Bold.ttf",46),fill=INK)
    rows=[("Orari","8:30 - 19:30",False),("Telefono","modifica suggerita",True),("Sito web","iltuonegozio.it",False)]
    for i,(k,v,hi) in enumerate(rows):
        yy=y0+150+i*125
        if hi: l.rounded_rectangle(P(x0+30,yy-12,x0+cw-30,yy+92),24,fill=(226,233,255),outline=(40,90,230),width=int(5*S))
        l.text(P(x0+60,yy),k,font=font("Poppins-Medium.ttf",34),fill=(98,105,117))
        l.text(P(x0+60,yy+40),v,font=font("Poppins-Bold.ttf",40),fill=(40,90,230) if hi else INK)
    bx=x0+60; by=y0+ch-150
    l.rounded_rectangle(P(bx,by,bx+330,by+96),48,fill=GRN,outline=INK,width=int(5*S)); l.text(P(bx+165,by+50),"Accetta",font=font("Poppins-Bold.ttf",42),fill=WH,anchor="mm")
    bx2=x0+cw-390
    l.rounded_rectangle(P(bx2,by,bx2+330,by+96),48,fill=WH,outline=INK,width=int(5*S)); l.text(P(bx2+165,by+50),"Rifiuta",font=font("Poppins-Bold.ttf",42),fill=INK,anchor="mm")
    im.alpha_composite(rot_layer(lay,2.5,x0+cw/2,y0+ch/2))
    # calendario con 4 giorni barrati
    cl=canvas(); c=ImageDraw.Draw(cl); kx,ky=860,1545
    c.rounded_rectangle(P(kx-120+10,ky-110+12,kx+120+10,ky+120+12),30,fill=INK)
    c.rounded_rectangle(P(kx-120,ky-110,kx+120,ky+120),30,fill=WH,outline=INK,width=int(6*S))
    c.rounded_rectangle(P(kx-120,ky-110,kx+120,ky-50),30,fill=RED,outline=INK,width=int(6*S))
    for i in range(4):
        cx_=kx-50+(i%2)*100; cy_=ky+5+(i//2)*62
        c.text(P(cx_,cy_),str(i+1),font=font("Poppins-Bold.ttf",40),fill=INK,anchor="mm")
        c.line(P(cx_-26,cy_-22,cx_+26,cy_+22),fill=RED,width=int(7*S))
    im.alpha_composite(rot_layer(cl,-8,kx,ky))
    w_logo(im); vignette(im,.22); return im

def webora012():  # link WhatsApp: telefono con link wa.me + chat che si apre + UN TOCCO
    im=grad((44,26,170),(123,108,255)); im.alpha_composite(radial(540,1150,700,(214,208,255),120,1.5))
    w_confetti(im,45)
    glow_text(im,(540,320),"UN TOCCO.",font("Anton-Regular.ttf",230),WH,(150,130,255),blur=22,strength=2)
    w_chip(im,545,"Numero scritto o link?",YEL,INK,64)
    lay=canvas(); x0,y0,w,h=170,690,560,900; l=w_phone(lay,x0,y0,w,h)
    l.rounded_rectangle(P(x0+18,y0+18,x0+w-18,y0+150),56,fill=GRN)
    l.rectangle(P(x0+18,y0+100,x0+w-18,y0+150),fill=GRN)
    l.text(P(x0+70,y0+84),"Il tuo negozio (esempio)",font=font("Poppins-Bold.ttf",34),fill=WH,anchor="lm")
    l.rounded_rectangle(P(x0+120,y0+210,x0+w-40,y0+320),28,fill=(217,247,232),outline=INK,width=int(4*S))
    l.text(P(x0+140,y0+265),"Ciao! Vorrei prenotare.",font=font("Poppins-Bold.ttf",30),fill=INK,anchor="lm")
    l.rounded_rectangle(P(x0+50,y0+360,x0+w-170,y0+460),28,fill=(239,241,246),outline=INK,width=int(4*S))
    l.text(P(x0+75,y0+410),"Certo! Per che ora?",font=font("Poppins-Bold.ttf",30),fill=INK,anchor="lm")
    l.rounded_rectangle(P(x0+40,y0+h-140,x0+w-40,y0+h-60),40,fill=(239,241,246))
    im.alpha_composite(rot_layer(lay,4,x0+w/2,y0+h/2))
    # bollino link
    w_chip(im,1220,"wa.me/39...",GRN,WH,62,cx=450,rot=4)
    w_taps(im,560,1440,(68,48,230))
    w_logo(im); vignette(im,.35); return im

# ===================== 10/12/2026: helper personaggio + 3 copertine Libera =====================
def tface(lay,cx,cy,r,hair,skin,style="long",mood="sad",look=(1,0),blush=(236,120,130)):
    """Volto cartoon per le copertine: style long|bob|pony, mood sad|worried|hope; look=(dx,dy) direzione dello sguardo."""
    h=ImageDraw.Draw(lay)
    if style=="long":
        h.rounded_rectangle(P(cx-r*1.12,cy-r*.9,cx+r*1.12,cy+r*1.9),int(r*.9),fill=hair)
    if style=="pony":
        h.ellipse(P(cx+r*.8,cy-r*.2,cx+r*1.5,cy+r*1.3),fill=hair)
    h.ellipse(P(cx-r,cy-r,cx+r,cy+r*1.05),fill=skin)
    h.chord(P(cx-r*1.08,cy-r*1.2,cx+r*1.08,cy+r*(.45 if style=="bob" else .25)),180,360,fill=hair)
    if style=="bob":
        h.rectangle(P(cx-r*1.08,cy-r*.3,cx-r*.82,cy+r*.75),fill=hair); h.rectangle(P(cx+r*.82,cy-r*.3,cx+r*1.08,cy+r*.75),fill=hair)
    ey=cy+r*.12; lx,ly=look
    for sg in (-1,1):
        x=cx+sg*r*.4
        h.ellipse(P(x-r*.17,ey-r*.19,x+r*.17,ey+r*.19),fill=(255,250,252))
        h.ellipse(P(x-r*.09+lx*r*.07,ey-r*.11+ly*r*.07,x+r*.09+lx*r*.07,ey+r*.11+ly*r*.07),fill=(40,18,30))
        h.ellipse(P(x-r*.02+lx*r*.07,ey-r*.08+ly*r*.07,x+r*.04+lx*r*.07,ey-r*.02+ly*r*.07),fill=(255,255,255))
        h.arc(P(x-r*.19,ey-r*.21,x+r*.19,ey+r*.21),200,340,fill=(30,14,22),width=int(r*.045*S))
        if mood in("sad","worried"): h.line(P(x-sg*r*.2,ey-r*.42,x+sg*r*.17,ey-r*.3),fill=hair,width=int(r*.06*S))
        else: h.line(P(x-r*.18,ey-r*.36,x+r*.18,ey-r*.38),fill=hair,width=int(r*.06*S))
        h.ellipse(P(x+sg*r*.18-r*.15,ey+r*.27,x+sg*r*.18+r*.15,ey+r*.42),fill=blush+(150,))
    my=cy+r*.62
    if mood=="hope": h.arc(P(cx-r*.2,my-r*.14,cx+r*.2,my+r*.12),20,160,fill=(170,70,80),width=int(r*.05*S))
    else: h.arc(P(cx-r*.18,my,cx+r*.18,my+r*.2),200,340,fill=(170,70,80),width=int(r*.05*S))
    if mood=="sad":
        h.ellipse(P(cx-r*.46,ey+r*.24,cx-r*.36,ey+r*.38),fill=(150,210,255))
def torso(im,cx,top,w,col):
    d=ImageDraw.Draw(im); d.chord(P(cx-w/2,top,cx+w/2,top+w*1.1),180,360,fill=col)
    d.chord(P(cx-w*.14,top-30,cx+w*.14,top+60),0,360,fill=tuple(int(c*.85) for c in col))
def tphone(lay,px,py,pw,ph,screen=(252,244,248)):
    p=ImageDraw.Draw(lay)
    p.rounded_rectangle(P(px-pw/2-8,py-ph/2-8,px+pw/2+8,py+ph/2+8),70,fill=(8,4,10))
    p.rounded_rectangle(P(px-pw/2+10,py-ph/2+10,px+pw/2-10,py+ph/2-10),58,fill=screen)
    p.rounded_rectangle(P(px-56,py-ph/2+24,px+56,py-ph/2+50),14,fill=(8,4,10)); return p
def two_lines(im,lines,y0,size=70,step=84):
    f=font("PlayfairDisplay-Italic-VF.ttf",size,b"ExtraBold Italic")
    for i,l in enumerate(lines):
        lay=canvas(); ImageDraw.Draw(lay).text(P(540,y0+i*step),l,font=f,fill=(0,0,0,220),anchor="mm")
        im.alpha_composite(lay.filter(ImageFilter.GaussianBlur(10*S)))
        ImageDraw.Draw(im).text(P(540,y0+i*step),l,font=f,fill=(255,255,255),anchor="mm")
def stars(im,seed,col,n=60,ymax=900):
    st=canvas(); d=ImageDraw.Draw(st); rs=np.random.RandomState(seed)
    for i in range(n):
        x,y=rs.randint(0,W),rs.randint(0,ymax); r=rs.choice([1.2,1.8,2.6]); d.ellipse(P(x-r,y-r,x+r,y+r),fill=col+(int(rs.randint(60,200)),))
    im.alpha_composite(st)

def dalui_chat():  # Sara rilegge la chat dall'inizio: telefono con la chat che scorre in su + "primo buongiorno" illuminato
    PE=(255,168,112); im=grad((14,16,40),(62,70,140)); stars(im,11,(255,236,220))
    im.alpha_composite(radial(640,1120,640,PE,110,1.5))
    glow_text(im,(540,400),"OGNI SERA.",font("Anton-Regular.ttf",230),(255,244,236),(255,150,90),blur=24,strength=2)
    two_lines(im,["rilegge la chat","dall'inizio."],600,66,80)
    lay=canvas(); px,py,pw,ph=650,1210,430,800; p=tphone(lay,px,py,pw,ph,(246,242,250)); top=py-ph/2+70
    p.rectangle(P(px-pw/2+10,top,px+pw/2-10,top+120),fill=(52,58,110))
    p.ellipse(P(px-pw/2+34,top+24,px-pw/2+104,top+94),fill=(255,214,190))
    p.text(P(px-pw/2+124,top+36),"Lui",font=font("Poppins-Bold.ttf",42),fill=(255,255,255))
    p.text(P(px-pw/2+40,top+150),"14 MARZO",font=font("Poppins-Bold.ttf",24),fill=(130,130,160))
    p.rounded_rectangle(P(px-pw/2+30,top+200,px+pw/2-60,top+300),40,fill=PE)
    p.text(P(px-pw/2+60,top+228),"Buongiorno bella",font=font("Poppins-Bold.ttf",34),fill=(40,20,30))
    p.rounded_rectangle(P(px-40,top+330,px+pw/2-30,top+410),36,fill=(214,220,255))
    for i,(l,mine) in enumerate([(230,0),(190,1),(250,0)]):
        y=top+440+i*90; x0=px-pw/2+30 if not mine else px+pw/2-30-l
        p.rounded_rectangle(P(x0,y,x0+l,y+66),33,fill=(232,230,240) if not mine else (214,220,255))
    p.rounded_rectangle(P(px+pw/2-26,top+140,px+pw/2-16,top+260),5,fill=(120,120,150))   # barra di scorrimento in alto
    # freccia "scorri su"
    p.line(P(px+pw/2+60,py+220,px+pw/2+60,py-200),fill=(255,236,220),width=int(14*S))
    p.polygon([(x*S,y*S) for x,y in [(px+pw/2+60,py-260),(px+pw/2+20,py-190),(px+pw/2+100,py-190)]],fill=(255,236,220))
    lay=rot_layer(lay,5,px,py)
    def phs(dd,c,o): dd.rounded_rectangle(P(px-pw/2+20+o[0],py-ph/2+o[1],px+pw/2+20+o[0],py+ph/2+o[1]),70,fill=c)
    shadow(im,phs,(12,40),34,200); im.alpha_composite(lay)
    torso(im,280,1480,470,(236,176,160)); fc=canvas(); tface(fc,280,1330,170,(112,62,40),(240,198,168),"long","sad",(1,-.3))
    fc.alpha_composite(radial(420,1330,260,PE,110,1.2)); im.alpha_composite(fc)
    vignette(im,.45); return im

def amare_nuova():  # Lui segue una nuova: profilo con "Seguito" + lente + Marta che sbircia, scelta A/B
    CO=(255,112,92); im=grad((6,30,32),(26,92,86)); im.alpha_composite(radial(560,1100,700,(255,140,110),90,1.6))
    d=ImageDraw.Draw(im); d.rounded_rectangle(P(250,232,830,312),40,fill=(255,216,202)); d.text(P(540,272),"Lui segue...",font=font("Poppins-Bold.ttf",44),fill=(30,20,24),anchor="mm")
    glow_text(im,(540,470),"UNA NUOVA.",font("Anton-Regular.ttf",220),(255,246,240),CO,blur=24,strength=2)
    lay=canvas(); px,py,pw,ph=560,1130,520,700; p=tphone(lay,px,py,pw,ph); top=py-ph/2+80
    p.ellipse(P(px-90,top+20,px+90,top+200),fill=(200,214,210)); p.ellipse(P(px-40,top+50,px+40,top+130),fill=(170,186,182)); p.chord(P(px-70,top+120,px+70,top+240),180,360,fill=(170,186,182))
    p.text(P(px,top+240),"nuova persona",font=font("Poppins-Bold.ttf",34),fill=(40,30,34),anchor="mm")
    p.rounded_rectangle(P(px-150,top+290,px+150,top+360),24,fill=(230,234,236)); p.text(P(px,top+325),"Seguito",font=font("Poppins-Bold.ttf",32),fill=(40,30,34),anchor="mm")
    for k in range(6):
        x=px-pw/2+40+(k%3)*((pw-80)/3); y=top+400+(k//3)*120
        p.rectangle(P(x+4,y,x+(pw-80)/3-4,y+112),fill=[(255,200,180),(190,220,214),(255,226,170)][k%3])
    lay=rot_layer(lay,-4,px,py)
    def phs(dd,c,o): dd.rounded_rectangle(P(px-pw/2+20+o[0],py-ph/2+o[1],px+pw/2+20+o[0],py+ph/2+o[1]),70,fill=c)
    shadow(im,phs,(12,40),34,200); im.alpha_composite(lay)
    # lente
    d=ImageDraw.Draw(im); lx,ly,lr=330,860,110
    d.ellipse(P(lx-lr-14,ly-lr-14,lx+lr+14,ly+lr+14),fill=(30,20,24)); d.ellipse(P(lx-lr,ly-lr,lx+lr,ly+lr),fill=(255,250,246,235))
    d.text(P(lx,ly),"?",font=font("Anton-Regular.ttf",150),fill=CO,anchor="mm")
    d.line(P(lx+lr*.7,ly+lr*.7,lx+lr*1.45,ly+lr*1.45),fill=(30,20,24),width=int(28*S))
    torso(im,820,1630,400,(250,196,84)); fc=canvas(); tface(fc,820,1500,150,(24,18,20),(236,190,160),"bob","worried",(-1,-.6)); im.alpha_composite(fc)
    d=ImageDraw.Draw(im)
    for i,(t,c) in enumerate((("A  CHIEDI",(255,216,202)),("B  TACI",CO))):
        x0=110; y0=1380+i*130; d.rounded_rectangle(P(x0,y0,x0+330,y0+100),30,fill=c); d.text(P(x0+165,y0+50),t,font=font("Poppins-Bold.ttf",44),fill=(30,20,24),anchor="mm")
    vignette(im,.45); return im

def andare_domenica():  # Domenica 21:00, nessuna notifica: Irene col telefono in mano che aspetta
    MI=(120,228,188); im=grad((28,8,20),(116,40,66)); stars(im,21,(230,255,245))
    im.alpha_composite(radial(540,1150,620,MI,90,1.5))
    d=ImageDraw.Draw(im); d.rounded_rectangle(P(330,232,750,306),37,outline=MI+(255,),width=int(4*S)); d.text(P(540,269),"DOMENICA",font=font("Poppins-Bold.ttf",40),fill=MI,anchor="mm")
    glow_text(im,(540,450),"21:00.",font("Anton-Regular.ttf",250),(240,255,248),(60,200,150),blur=24,strength=2)
    two_lines(im,["e lui non scrive."],640,70)
    lay=canvas(); px,py,pw,ph=560,1130,420,720; p=tphone(lay,px,py,pw,ph,(30,14,26)); top=py-ph/2+60
    p.text(P(px,top+60),"domenica",font=font("Poppins-Medium.ttf",30),fill=(214,250,236),anchor="mm")
    p.text(P(px,top+170),"21:00",font=font("Poppins-Bold.ttf",120),fill=(255,255,255),anchor="mm")
    p.rounded_rectangle(P(px-170,top+300,px+170,top+400),30,fill=(60,40,56)); p.text(P(px,top+350),"Nessuna notifica",font=font("Poppins-Bold.ttf",30),fill=(214,250,236),anchor="mm")
    for k in range(3): p.ellipse(P(px-50+k*40,top+470,px-30+k*40,top+490),fill=(214,250,236))
    lay=rot_layer(lay,-5,px,py)
    def phs(dd,c,o): dd.rounded_rectangle(P(px-pw/2+20+o[0],py-ph/2+o[1],px+pw/2+20+o[0],py+ph/2+o[1]),70,fill=c)
    shadow(im,phs,(12,40),34,200); im.alpha_composite(lay)
    torso(im,250,1580,420,(92,160,204)); fc=canvas(); tface(fc,250,1440,160,(150,62,32),(250,214,192),"pony","worried",(1,-.4)); im.alpha_composite(fc)
    d=ImageDraw.Draw(im)
    # orologio piccolo in alto a destra della scena
    cx,cy,r=860,1450,95; d.ellipse(P(cx-r,cy-r,cx+r,cy+r),fill=(255,250,246),outline=MI,width=int(10*S))
    d.line(P(cx,cy,cx,cy-70),fill=(30,20,24),width=int(9*S)); d.line(P(cx,cy,cx-50,cy+20),fill=(30,20,24),width=int(11*S))
    vignette(im,.45); return im

# ===================== 11/12/2026: WEBORA money maker (gancio "<importo> € FACILI?") =====================
def w_hook(im,amount,col_amount,col_facili,glow,y=330,size=230):
    glow_text(im,(540,y),amount,font("Anton-Regular.ttf",size),col_amount,glow,blur=22,strength=2)
    glow_text(im,(540,y+215),"FACILI?",font("Anton-Regular.ttf",170),col_facili,glow,blur=18,strength=1)

def webora013():  # detrazione affitto under 31: casa con chiave + 730 (indigo notte, giallo)
    im=grad((12,6,48),(52,34,190)); im.alpha_composite(radial(540,1180,700,(123,108,255),150,1.4)); w_confetti(im,13)
    w_hook(im,"2.000 €",YEL,WH,(150,130,255))
    w_chip(im,750,"Affitto e meno di 31 anni?",WH,INK,58)
    lay=canvas(); l=ImageDraw.Draw(lay); cx,cy=500,1230
    def house(dd,c,o):
        dd.rectangle(P(cx-250+o[0],cy-120+o[1],cx+250+o[0],cy+260+o[1]),fill=c)
        dd.polygon([tuple(P(cx-320+o[0],cy-110+o[1])),tuple(P(cx+o[0],cy-400+o[1])),tuple(P(cx+320+o[0],cy-110+o[1]))],fill=c)
    shadow(im,house,(18,26),26,190)
    l.rectangle(P(cx-250,cy-120,cx+250,cy+260),fill=WH,outline=INK,width=int(9*S))
    l.polygon([tuple(P(cx-320,cy-110)),tuple(P(cx,cy-400)),tuple(P(cx+320,cy-110))],fill=V1,outline=INK,width=int(9*S))
    l.rounded_rectangle(P(cx-70,cy+70,cx+70,cy+260),16,fill=V2,outline=INK,width=int(8*S))
    for wx in (-180,100): l.rectangle(P(cx+wx,cy-60,cx+wx+80,cy+20),fill=LAV,outline=INK,width=int(7*S))
    im.alpha_composite(lay)
    # chiave gialla
    kl=canvas(); k=ImageDraw.Draw(kl); kx,ky=830,1080
    k.ellipse(P(kx-80+10,ky-80+12,kx+80+10,ky+80+12),fill=INK); k.ellipse(P(kx-80,ky-80,kx+80,ky+80),fill=YEL,outline=INK,width=int(9*S))
    k.ellipse(P(kx-26,ky-26,kx+26,ky+26),fill=INK)
    k.rounded_rectangle(P(kx-22,ky+70,kx+22,ky+300),10,fill=YEL,outline=INK,width=int(7*S))
    for t in (200,250): k.rectangle(P(kx+20,ky+t,kx+70,ky+t+30),fill=YEL,outline=INK,width=int(6*S))
    im.alpha_composite(rot_layer(kl,-25,kx,ky+120))
    w_chip(im,1600,"RECUPERI DAL 730",GRN,WH,54,cx=680,rot=-4)
    w_logo(im); vignette(im,.35); return im

def webora014():  # Libretto Famiglia: buoni da 10 euro a ventaglio + ESENTI DA TASSE (lavanda chiara, viola)
    im=grad((238,234,255),(190,178,255)); im.alpha_composite(radial(540,1150,650,(255,255,255),180,1.3)); w_confetti(im,14,(68,48,230,60))
    w_hook(im,"5.000 €",V2,INK,(255,255,255))
    w_chip(im,750,"Lavoretti per le famiglie?",INK,WH,58)
    for i,deg in enumerate((14,4,-6)):
        lay=canvas(); l=ImageDraw.Draw(lay); x0,y0,w,h=250,950,580,340
        l.rounded_rectangle(P(x0+14,y0+18,x0+w+14,y0+h+18),30,fill=INK)
        l.rounded_rectangle(P(x0,y0,x0+w,y0+h),30,fill=WH if i<2 else (255,246,214),outline=INK,width=int(7*S))
        l.rounded_rectangle(P(x0,y0,x0+w,y0+80),30,fill=V2,outline=INK,width=int(7*S)); l.rectangle(P(x0+5,y0+50,x0+w-5,y0+80),fill=V2)
        l.text(P(x0+30,y0+42),"LIBRETTO FAMIGLIA",font=font("Poppins-Bold.ttf",34),fill=WH,anchor="lm")
        l.text(P(x0+w/2,y0+200),"10 €",font=font("Anton-Regular.ttf",150),fill=INK,anchor="mm")
        l.text(P(x0+w/2,y0+300),"1 ora di lavoro",font=font("Poppins-Bold.ttf",34),fill=(98,105,117),anchor="mm")
        im.alpha_composite(rot_layer(lay,deg,x0+w/2,y0+h+250))
    w_chip(im,1530,"ESENTI DA TASSE",GRN,WH,58,cx=600,rot=-3)
    w_logo(im); vignette(im,.2); return im

def webora015():  # bonus nuovi nati: carrozzina + calendario 120 GIORNI (viola, rosa)
    im=grad((50,28,180),(123,108,255)); im.alpha_composite(radial(540,1180,680,(255,190,220),110,1.5)); w_confetti(im,15)
    w_hook(im,"1.000 €",YEL,WH,(255,150,200))
    w_chip(im,750,"Figlio nato nel 2026?",WH,INK,60)
    lay=canvas(); l=ImageDraw.Draw(lay); cx,cy=470,1110; r=270
    def basket(dd,c,o): dd.pieslice(P(cx-r+o[0],cy-r+o[1],cx+r+o[0],cy+r+o[1]),0,180,fill=c); dd.pieslice(P(cx-r+o[0],cy-r+o[1],cx+r+o[0],cy+r+o[1]),180,270,fill=c)
    shadow(im,basket,(16,24),24,190)
    l.pieslice(P(cx-r,cy-r,cx+r,cy+r),0,180,fill=(255,150,190),outline=INK,width=int(10*S))
    l.pieslice(P(cx-r,cy-r,cx+r,cy+r),180,270,fill=V1,outline=INK,width=int(10*S))
    l.line(P(cx+r,cy,cx+r+110,cy-150),fill=INK,width=int(14*S)); l.ellipse(P(cx+r+85,cy-185,cx+r+145,cy-125),fill=YEL,outline=INK,width=int(6*S))
    for wx in (-170,170):
        l.ellipse(P(cx+wx-80,cy+300,cx+wx+80,cy+460),fill=WH,outline=INK,width=int(11*S)); l.ellipse(P(cx+wx-18,cy+362,cx+wx+18,cy+398),fill=INK)
    l.line(P(cx-170,cy+200,cx-170,cy+300),fill=INK,width=int(10*S)); l.line(P(cx+170,cy+200,cx+170,cy+300),fill=INK,width=int(10*S))
    im.alpha_composite(lay)
    # calendario 120 GIORNI
    cl=canvas(); c=ImageDraw.Draw(cl); kx,ky=830,1000
    c.rounded_rectangle(P(kx-150+10,ky-140+12,kx+150+10,ky+150+12),30,fill=INK)
    c.rounded_rectangle(P(kx-150,ky-140,kx+150,ky+150),30,fill=WH,outline=INK,width=int(7*S))
    c.rounded_rectangle(P(kx-150,ky-140,kx+150,ky-60),30,fill=RED,outline=INK,width=int(7*S)); c.rectangle(P(kx-145,ky-90,kx+145,ky-62),fill=RED)
    c.text(P(kx,ky+30),"120",font=font("Anton-Regular.ttf",140),fill=INK,anchor="mm")
    c.text(P(kx,ky+118),"GIORNI",font=font("Poppins-Bold.ttf",36),fill=RED,anchor="mm")
    im.alpha_composite(rot_layer(cl,8,kx,ky))
    w_chip(im,1655,"SOLO SE LO CHIEDI",YEL,INK,54,cx=730,rot=-4)
    w_logo(im); vignette(im,.3); return im

# ===================== 11/12/2026: Libera di Amare (promesse del 10/12 mantenute) =====================
def touch(im,x,y,col,r=46):
    d=ImageDraw.Draw(im)
    for k,a in ((2.2,60),(1.6,110),(1.0,230)): d.ellipse(P(x-r*k,y-r*k,x+r*k,y+r*k),outline=col+(a,),width=int(6*S))
    d.ellipse(P(x-r*.55,y-r*.55,x+r*.55,y+r*.55),fill=col+(230,))
def dalui_23():  # Le 23: il pollice va sulla sua chat (lista chat con "Lui" toccato) + volto ricci che guarda il telefono
    AM=(255,196,92); im=grad((8,20,26),(30,74,86)); stars(im,31,(255,240,210))
    im.alpha_composite(radial(620,1150,660,AM,105,1.5))
    glow_text(im,(540,420),"LE 23.",font("Anton-Regular.ttf",270),(255,246,226),(255,170,60),blur=26,strength=2)
    two_lines(im,["e il pollice va","sulla sua chat."],620,64,78)
    lay=canvas(); px,py,pw,ph=640,1180,440,780; p=tphone(lay,px,py,pw,ph,(248,244,238)); top=py-ph/2+70
    p.rectangle(P(px-pw/2+10,top,px+pw/2-10,top+90),fill=(24,56,64)); p.text(P(px-pw/2+40,top+22),"Chat",font=font("Poppins-Bold.ttf",40),fill=(255,255,255))
    rows=[("Mamma",0),("Lui",1),("Giulia",0),("Lavoro",0)]
    for i,(n,hl) in enumerate(rows):
        y=top+120+i*130
        if hl: p.rounded_rectangle(P(px-pw/2+20,y-8,px+pw/2-20,y+112),30,fill=(255,226,170))
        p.ellipse(P(px-pw/2+40,y+10,px-pw/2+124,y+94),fill=AM if hl else (200,210,214))
        p.text(P(px-pw/2+146,y+14),n,font=font("Poppins-Bold.ttf",38),fill=(30,24,20))
        p.rounded_rectangle(P(px-pw/2+146,y+66,px-pw/2+146+(220 if hl else 170),y+84),9,fill=(190,180,170) if hl else (220,224,226))
    lay=rot_layer(lay,4,px,py)
    def phs(dd,c,o): dd.rounded_rectangle(P(px-pw/2+20+o[0],py-ph/2+o[1],px+pw/2+20+o[0],py+ph/2+o[1]),70,fill=c)
    shadow(im,phs,(12,40),34,200); im.alpha_composite(lay)
    touch(im,770,1168,(255,140,60),40)
    d=ImageDraw.Draw(im); d.rounded_rectangle(P(700,1500,960,1580),40,fill=(20,40,46)); d.text(P(830,1540),"23:00",font=font("Poppins-Bold.ttf",46),fill=AM,anchor="mm")
    torso(im,270,1500,460,(150,190,160)); fc=canvas()
    h=ImageDraw.Draw(fc)
    for a in range(14):  # ricci
        ang=math.pi*(1.05+a/13*0.9); h.ellipse(P(270+math.cos(ang)*180-62,1350+math.sin(ang)*175-62,270+math.cos(ang)*180+62,1350+math.sin(ang)*175+62),fill=(40,26,22))
    tface(fc,270,1350,165,(40,26,22),(206,152,118),"bob","sad",(1,-.4)); im.alpha_composite(fc)
    vignette(im,.45); return im
def amare_cancella():  # "Chi e' quella?" scritto e cancellato: bolla barrata + pulsante Elimina + volto preoccupato
    GO=(255,206,96); im=grad((44,8,20),(126,38,56)); im.alpha_composite(radial(540,1080,700,(255,120,110),90,1.6))
    d=ImageDraw.Draw(im); d.rounded_rectangle(P(260,236,820,312),38,fill=(255,228,214)); d.text(P(540,274),"hai scritto:",font=font("Poppins-Bold.ttf",42),fill=(40,14,22),anchor="mm")
    glow_text(im,(540,470),"CHI È QUELLA?",font("Anton-Regular.ttf",170),(255,244,232),GO,blur=22,strength=2)
    two_lines(im,["...e poi l'hai cancellato."],640,62)
    lay=canvas(); px,py,pw,ph=600,1150,480,700; p=tphone(lay,px,py,pw,ph,(252,246,244)); top=py-ph/2+70
    p.rectangle(P(px-pw/2+10,top,px+pw/2-10,top+100),fill=(90,24,40)); p.ellipse(P(px-pw/2+34,top+18,px-pw/2+98,top+82),fill=(255,214,190)); p.text(P(px-pw/2+118,top+26),"Lui",font=font("Poppins-Bold.ttf",40),fill=(255,255,255))
    by=top+170; p.rounded_rectangle(P(px-pw/2+60,by,px+pw/2-30,by+110),46,fill=(255,226,170))
    p.text(P(px+20,by+55),"Chi è quella?",font=font("Poppins-Bold.ttf",44),fill=(40,14,22),anchor="mm")
    p.line(P(px-pw/2+80,by+58,px+pw/2-50,by+50),fill=(200,40,60),width=int(10*S))
    p.rounded_rectangle(P(px-pw/2+50,by+170,px+pw/2-50,by+270),40,fill=(200,40,60)); p.text(P(px,by+220),"Elimina messaggio",font=font("Poppins-Bold.ttf",36),fill=(255,255,255),anchor="mm")
    p.rounded_rectangle(P(px-pw/2+40,py+ph/2-150,px+pw/2-40,py+ph/2-70),36,fill=(236,230,232))
    lay=rot_layer(lay,-4,px,py)
    def phs(dd,c,o): dd.rounded_rectangle(P(px-pw/2+20+o[0],py-ph/2+o[1],px+pw/2+20+o[0],py+ph/2+o[1]),70,fill=c)
    shadow(im,phs,(12,40),34,200); im.alpha_composite(lay)
    torso(im,830,1640,380,(120,170,230)); fc=canvas(); tface(fc,830,1500,145,(20,16,18),(246,214,190),"long","worried",(-1,-.6)); im.alpha_composite(fc)
    vignette(im,.45); return im
def andare_faccia():  # telefono a faccia in su sul cuscino, cerchi d'attesa + volto con lo chignon che aspetta
    PK=(255,150,170); im=grad((10,28,18),(46,92,60)); stars(im,41,(255,230,236))
    im.alpha_composite(radial(540,1180,640,PK,95,1.5))
    d=ImageDraw.Draw(im); d.rounded_rectangle(P(290,236,790,310),37,outline=PK+(255,),width=int(4*S)); d.text(P(540,273),"CONFESSA:",font=font("Poppins-Bold.ttf",40),fill=PK,anchor="mm")
    glow_text(im,(540,440),"A FACCIA IN SU.",font("Anton-Regular.ttf",165),(255,244,246),(230,90,120),blur=22,strength=2)
    two_lines(im,["per sentirlo subito."],620,66)
    # cuscino
    d=ImageDraw.Draw(im); d.rounded_rectangle(P(150,1000,930,1380),120,fill=(214,150,96)); d.rounded_rectangle(P(170,1010,910,1340),110,fill=(236,176,116))
    lay=canvas(); px,py,pw,ph=560,1150,300,520; p=tphone(lay,px,py,pw,ph,(20,24,22)); top=py-ph/2+50
    p.text(P(px,top+50),"domenica",font=font("Poppins-Medium.ttf",24),fill=(255,226,232),anchor="mm")
    p.text(P(px,top+130),"21:04",font=font("Poppins-Bold.ttf",84),fill=(255,255,255),anchor="mm")
    p.rounded_rectangle(P(px-120,top+220,px+120,top+290),24,fill=(60,56,58)); p.text(P(px,top+255),"Nessuna notifica",font=font("Poppins-Bold.ttf",22),fill=(255,226,232),anchor="mm")
    lay=rot_layer(lay,72,px,py)
    def phs(dd,c,o): dd.ellipse(P(px-300+o[0],py-150+o[1],px+300+o[0],py+150+o[1]),fill=c)
    shadow(im,phs,(0,30),30,170); im.alpha_composite(lay)
    d=ImageDraw.Draw(im)
    for k,a in ((1.0,200),(1.3,130),(1.6,70)): d.ellipse(P(560-330*k,1150-190*k,560+330*k,1150+190*k),outline=PK+(a,),width=int(5*S))
    torso(im,800,1640,380,(230,180,70)); fc=canvas(); h=ImageDraw.Draw(fc); h.ellipse(P(800-80,1300-80,800+80,1300+70),fill=(140,58,36))
    tface(fc,800,1500,150,(140,58,36),(238,200,170),"bob","worried",(-1,-.5)); im.alpha_composite(fc)
    vignette(im,.45); return im

# ===================== 12/12/2026: WEBORA money maker 016-018 =====================
def w_coin(l,cx,cy,r):
    l.ellipse(P(cx-r+8,cy-r+10,cx+r+8,cy+r+10),fill=INK); l.ellipse(P(cx-r,cy-r,cx+r,cy+r),fill=YEL,outline=INK,width=int(7*S))
    l.ellipse(P(cx-r*.72,cy-r*.72,cx+r*.72,cy+r*.72),outline=(230,170,30),width=int(5*S))
    l.text(P(cx,cy+4),"€",font=font("Anton-Regular.ttf",int(r*1.15)),fill=INK,anchor="mm")

def webora016():  # bonus mamme: calendario 31 DICEMBRE cerchiato + pila di monete 60 € (indigo notte, rosso/giallo)
    im=grad((10,6,44),(60,40,200)); im.alpha_composite(radial(540,1150,700,(255,120,140),90,1.5)); w_confetti(im,16)
    w_hook(im,"720 €",YEL,WH,(255,120,150))
    w_chip(im,750,"Mamma che lavora?",WH,INK,60)
    cl=canvas(); c=ImageDraw.Draw(cl); kx,ky=390,1180; w2,h2=260,300
    def cal(dd,col,o): dd.rounded_rectangle(P(kx-w2+o[0],ky-h2+o[1],kx+w2+o[0],ky+h2+o[1]),36,fill=col)
    shadow(im,cal,(18,26),26,200)
    c.rounded_rectangle(P(kx-w2,ky-h2,kx+w2,ky+h2),36,fill=WH,outline=INK,width=int(9*S))
    c.rounded_rectangle(P(kx-w2,ky-h2,kx+w2,ky-h2+130),36,fill=RED,outline=INK,width=int(9*S)); c.rectangle(P(kx-w2+6,ky-h2+90,kx+w2-6,ky-h2+126),fill=RED)
    c.text(P(kx,ky-h2+68),"DICEMBRE",font=font("Anton-Regular.ttf",76),fill=WH,anchor="mm")
    for rx in (-140,140): c.rounded_rectangle(P(kx+rx-18,ky-h2-40,kx+rx+18,ky-h2+40),12,fill=LAV,outline=INK,width=int(6*S))
    c.text(P(kx,ky+80),"31",font=font("Anton-Regular.ttf",260),fill=INK,anchor="mm")
    c.ellipse(P(kx-190,ky-100,kx+190,ky+250),outline=RED,width=int(16*S))
    im.alpha_composite(rot_layer(cl,-5,kx,ky))
    ml=canvas(); m=ImageDraw.Draw(ml)
    for j in range(5): w_coin(m,860,1400-j*62,95)
    im.alpha_composite(ml)
    w_chip(im,1020,"60 € AL MESE",GRN,WH,46,cx=850,rot=6)
    w_chip(im,1560,"DOMANDA ENTRO IL 31",YEL,INK,52,cx=600,rot=-3)
    w_logo(im,1680); vignette(im,.35); return im

def webora017():  # reclamo bolletta: bolletta con timbro RECLAMO + monete che rientrano (viola acceso, rosso)
    im=grad((88,64,240),(30,18,120)); im.alpha_composite(radial(540,1150,650,(214,208,255),130,1.4)); w_confetti(im,17)
    w_hook(im,"90 €",YEL,WH,(40,20,140))
    w_chip(im,750,"Reclamo senza risposta?",WH,INK,56)
    bl=canvas(); b=ImageDraw.Draw(bl); x0,y0,w,h=230,900,520,640
    def bill(dd,col,o): dd.rounded_rectangle(P(x0+o[0],y0+o[1],x0+w+o[0],y0+h+o[1]),26,fill=col)
    shadow(im,bill,(18,26),26,200)
    b.rounded_rectangle(P(x0,y0,x0+w,y0+h),26,fill=WH,outline=INK,width=int(9*S))
    b.rounded_rectangle(P(x0,y0,x0+w,y0+100),26,fill=V2,outline=INK,width=int(9*S)); b.rectangle(P(x0+6,y0+60,x0+w-6,y0+96),fill=V2)
    b.text(P(x0+w/2,y0+52),"BOLLETTA",font=font("Anton-Regular.ttf",64),fill=WH,anchor="mm")
    for j in range(4): b.rounded_rectangle(P(x0+40,y0+150+j*66,x0+320,y0+176+j*66),10,fill=LAV)
    b.text(P(x0+w-40,y0+560),"LUCE E GAS",font=font("Poppins-Bold.ttf",34),fill=INK,anchor="rm")
    im.alpha_composite(rot_layer(bl,-4,x0+w/2,y0+h/2))
    st=canvas(); t=ImageDraw.Draw(st); sx,sy=500,1270
    t.rounded_rectangle(P(sx-230,sy-70,sx+230,sy+70),26,outline=RED,width=int(11*S)); t.text(P(sx,sy+4),"RECLAMO",font=font("Anton-Regular.ttf",96),fill=RED,anchor="mm")
    im.alpha_composite(rot_layer(st,14,sx,sy))
    ml=canvas(); m=ImageDraw.Draw(ml)
    for (cx,cy,r) in ((850,1000,80),(905,1180,70),(830,1330,90)): w_coin(m,cx,cy,r)
    im.alpha_composite(ml)
    w_chip(im,1590,"NON DEVI CHIEDERLI",GRN,WH,52,cx=620,rot=-3)
    w_logo(im,1690); vignette(im,.3); return im

def webora018():  # studenti fuori sede: tocco di laurea su libri + casetta AFFITTO + 19% (indigo notte, verde)
    im=grad((6,4,32),(40,26,150)); im.alpha_composite(radial(540,1180,680,(120,220,170),80,1.5)); w_confetti(im,18)
    w_hook(im,"500 €",YEL,WH,(90,200,150))
    w_chip(im,750,"Studi fuori sede?",WH,INK,60)
    lay=canvas(); l=ImageDraw.Draw(lay); cx,cy=430,1200
    for j,(col,wd) in enumerate(((V1,560),(GRN,520),(RED,580))):
        y=cy+110+j*85; l.rounded_rectangle(P(cx-wd/2+12,y+14,cx+wd/2+12,y+80+14),14,fill=INK)
        l.rounded_rectangle(P(cx-wd/2,y,cx+wd/2,y+80),14,fill=col,outline=INK,width=int(8*S)); l.rectangle(P(cx+wd/2-80,y+14,cx+wd/2-14,y+66),fill=WH,outline=INK,width=int(5*S))
    l.polygon([tuple(P(cx-170,cy-20)),tuple(P(cx+170,cy-20)),tuple(P(cx+150,cy+110)),tuple(P(cx-150,cy+110))],fill=INK,outline=WH)
    top=[(cx,cy-230),(cx+340,cy-90),(cx,cy+40),(cx-340,cy-90)]
    l.polygon([tuple(P(x+14,y+16)) for x,y in top],fill=(4,2,20)); l.polygon([tuple(P(x,y)) for x,y in top],fill=INK,outline=WH,width=int(8*S))
    l.line(P(cx,cy-90,cx+260,cy-90,cx+290,cy+120),fill=YEL,width=int(10*S)); l.rounded_rectangle(P(cx+270,cy+110,cx+310,cy+190),8,fill=YEL,outline=INK,width=int(5*S))
    l.ellipse(P(cx-24,cy-114,cx+24,cy-66),fill=YEL,outline=INK,width=int(5*S))
    im.alpha_composite(lay)
    hl=canvas(); h=ImageDraw.Draw(hl); hx,hy=880,960
    h.rectangle(P(hx-110+10,hy-40+12,hx+110+10,hy+140+12),fill=INK); h.rectangle(P(hx-110,hy-40,hx+110,hy+140),fill=WH,outline=INK,width=int(7*S))
    h.polygon([tuple(P(hx-140,hy-30)),tuple(P(hx,hy-160)),tuple(P(hx+140,hy-30))],fill=V1,outline=INK,width=int(7*S))
    h.rounded_rectangle(P(hx-30,hy+50,hx+30,hy+140),8,fill=V2,outline=INK,width=int(5*S))
    h.text(P(hx,hy+15),"AFFITTO",font=font("Poppins-Bold.ttf",34),fill=GRN,anchor="mm")
    im.alpha_composite(hl)
    w_chip(im,1615,"19% DELL'AFFITTO TORNA",YEL,INK,48,cx=560,rot=-3)
    w_logo(im,1690); vignette(im,.35); return im

# ===================== 13/12/2026: WEBORA money maker 019-021 =====================
def w_block(l,cx,cy,s,col,ch,rot=0):
    l.rounded_rectangle(P(cx-s+14,cy-s+18,cx+s+14,cy+s+18),30,fill=INK)
    l.rounded_rectangle(P(cx-s,cy-s,cx+s,cy+s),30,fill=col,outline=INK,width=int(9*S))
    l.rounded_rectangle(P(cx-s+28,cy-s+28,cx+s-28,cy+s-28),20,fill=WH,outline=INK,width=int(6*S))
    l.text(P(cx,cy+8),ch,font=font("Anton-Regular.ttf",int(s*1.25)),fill=INK,anchor="mm")
def webora019():  # bonus asilo nido: torre di cubi A-B-C + monete + RETTE RIMBORSATE (viola caldo, alone rosa)
    im=grad((70,30,190),(20,12,90)); im.alpha_composite(radial(540,1180,700,(255,150,190),110,1.5)); w_confetti(im,19)
    w_hook(im,"3.600 €",YEL,WH,(255,120,170))
    w_chip(im,750,"Tuo figlio va al nido?",WH,INK,58)
    bl=canvas(); b=ImageDraw.Draw(bl)
    w_block(b,330,1390,140,RED,"A"); w_block(b,630,1390,140,GRN,"B")
    im.alpha_composite(bl); cl=canvas(); c=ImageDraw.Draw(cl); w_block(c,480,1110,140,YEL,"C"); im.alpha_composite(rot_layer(cl,-8,480,1110))
    ml=canvas(); m=ImageDraw.Draw(ml)
    for (cx,cy,r) in ((890,1020,78),(930,1190,66),(890,1340,82)): w_coin(m,cx,cy,r)
    im.alpha_composite(ml)
    w_chip(im,1600,"RETTE RIMBORSATE",GRN,WH,54,cx=560,rot=-3)
    w_logo(im,1700); vignette(im,.32); return im
def webora020():  # spese veterinarie: musetto di cane con croce verde + scontrino 19% (indigo notte, alone ambra)
    im=grad((8,6,40),(48,30,170)); im.alpha_composite(radial(540,1180,680,(255,190,90),95,1.5)); w_confetti(im,20)
    w_hook(im,"80 €",YEL,WH,(255,170,70))
    w_chip(im,750,"Hai un cane o un gatto?",WH,INK,58)
    rl=canvas(); r=ImageDraw.Draw(rl); x0,y0,w,h=720,980,280,460
    r.rectangle(P(x0+12,y0+16,x0+w+12,y0+h+16),fill=INK); r.rectangle(P(x0,y0,x0+w,y0+h),fill=WH,outline=INK,width=int(8*S))
    for j in range(5): r.rounded_rectangle(P(x0+30,y0+40+j*50,x0+w-90,y0+60+j*50),8,fill=LAV)
    r.text(P(x0+w/2+10,y0+h-90),"19%",font=font("Anton-Regular.ttf",110),fill=GRN,anchor="mm")
    im.alpha_composite(rot_layer(rl,8,x0+w/2,y0+h/2))
    dl=canvas(); d=ImageDraw.Draw(dl); cx,cy,s=390,1250,1.12
    BR,FA,MU=(150,95,55),(230,180,120),(250,230,200)
    for sx in (-1,1):
        ear=[(cx+sx*150*s,cy-170*s),(cx+sx*300*s,cy-120*s),(cx+sx*250*s,cy+110*s),(cx+sx*150*s,cy+10*s)]
        d.polygon([tuple(P(x+14,y+16)) for x,y in ear],fill=INK); d.polygon([tuple(P(x,y)) for x,y in ear],fill=BR,outline=INK,width=int(9*S))
    d.ellipse(P(cx-210*s+16,cy-230*s+18,cx+210*s+16,cy+200*s+18),fill=INK); d.ellipse(P(cx-210*s,cy-230*s,cx+210*s,cy+200*s),fill=FA,outline=INK,width=int(9*S))
    d.ellipse(P(cx-120*s,cy+10*s,cx+120*s,cy+190*s),fill=MU,outline=INK,width=int(7*S))
    for ex in (-80,80): d.ellipse(P(cx+ex*s-26,cy-80*s-26,cx+ex*s+26,cy-80*s+26),fill=INK)
    d.ellipse(P(cx-46*s,cy+30*s,cx+46*s,cy+90*s),fill=INK)
    d.arc(P(cx-60*s,cy+60*s,cx,cy+140*s),20,160,fill=INK,width=int(7*S)); d.arc(P(cx,cy+60*s,cx+60*s,cy+140*s),20,160,fill=INK,width=int(7*S))
    px,py,rr=610,960,78
    d.ellipse(P(px-rr+10,py-rr+12,px+rr+10,py+rr+12),fill=INK); d.ellipse(P(px-rr,py-rr,px+rr,py+rr),fill=WH,outline=INK,width=int(8*S))
    d.rectangle(P(px-18,py-55,px+18,py+55),fill=GRN); d.rectangle(P(px-55,py-18,px+55,py+18),fill=GRN)
    im.alpha_composite(dl)
    w_chip(im,1610,"DAL VETERINARIO, NEL 730",YEL,INK,48,cx=560,rot=-3)
    w_logo(im,1700); vignette(im,.35); return im
def webora021():  # compensi sportivi: pallone + fischietto giallo + SENZA TASSE (indigo con alone azzurro)
    im=grad((10,8,60),(40,60,200)); im.alpha_composite(radial(540,1180,700,(100,200,255),100,1.5)); w_confetti(im,21)
    w_hook(im,"15.000 €",YEL,WH,(90,170,255),size=210)
    w_chip(im,750,"Alleni o arbitri?",WH,INK,60)
    bl=canvas(); b=ImageDraw.Draw(bl); bx,by,r=380,1240,230
    b.ellipse(P(bx-r+16,by-r+20,bx+r+16,by+r+20),fill=INK); b.ellipse(P(bx-r,by-r,bx+r,by+r),fill=WH,outline=INK,width=int(10*S))
    import math as _m
    pts=[(bx+r*.38*_m.cos(_m.radians(90+72*j)),by-r*.38*_m.sin(_m.radians(90+72*j))) for j in range(5)]
    b.polygon([tuple(P(x,y)) for x,y in pts],fill=INK)
    for x,y in pts: b.line(P(x,y,bx+(x-bx)*2.4,by+(y-by)*2.4),fill=INK,width=int(7*S))
    im.alpha_composite(bl)
    wl=canvas(); w=ImageDraw.Draw(wl); wx,wy=760,1000
    w.ellipse(P(wx-110+12,wy-40+14,wx+40+12,wy+110+14),fill=INK); w.rounded_rectangle(P(wx-40+12,wy-30+14,wx+180+12,wy+40+14),20,fill=INK)
    w.ellipse(P(wx-110,wy-40,wx+40,wy+110),fill=YEL,outline=INK,width=int(8*S)); w.rounded_rectangle(P(wx-40,wy-30,wx+180,wy+40),20,fill=YEL,outline=INK,width=int(8*S))
    w.ellipse(P(wx-55,wy+15,wx-5,wy+65),fill=INK)
    for j in range(3):
        rr=50+j*45; w.arc(P(wx+200-rr,wy-rr,wx+200+rr,wy+rr),-50,50,fill=WH,width=int(8*S))
    im.alpha_composite(rot_layer(wl,-10,wx,wy))
    w_chip(im,1330,"SENZA TASSE",GRN,WH,56,cx=840,rot=5)
    w_chip(im,1610,"SPORT DILETTANTISTICO",YEL,INK,50,cx=560,rot=-3)
    w_logo(im,1700); vignette(im,.35); return im

# ===================== 12/12/2026: 3 copertine Libera =====================
def phone_shadow(im,px,py,pw,ph):
    def phs(dd,c,o): dd.rounded_rectangle(P(px-pw/2+20+o[0],py-ph/2+o[1],px+pw/2+20+o[0],py+ph/2+o[1]),70,fill=c)
    shadow(im,phs,(12,40),34,200)
def dalui_invia():  # "Mi manchi" scritto, pollice sospeso su Invia: telefono con bozza + pulsante Invia + cerchio di tocco + volto esitante
    MI=(120,236,196); im=grad((14,12,40),(58,46,118)); stars(im,52,(220,250,240))
    im.alpha_composite(radial(560,1120,680,MI,80,1.6))
    d=ImageDraw.Draw(im); d.rounded_rectangle(P(300,236,780,310),37,fill=(214,250,236)); d.text(P(540,273),"hai scritto:",font=font("Poppins-Bold.ttf",42),fill=(20,16,46),anchor="mm")
    glow_text(im,(540,450),"MI MANCHI.",font("Anton-Regular.ttf",220),(240,255,250),MI,blur=24,strength=2)
    two_lines(im,["Il pollice è su Invia."],640,64)
    lay=canvas(); px,py,pw,ph=600,1160,480,720; p=tphone(lay,px,py,pw,ph,(250,248,252)); top=py-ph/2+70
    p.rectangle(P(px-pw/2+10,top,px+pw/2-10,top+100),fill=(40,32,90)); p.ellipse(P(px-pw/2+34,top+18,px-pw/2+98,top+82),fill=(214,250,236)); p.text(P(px-pw/2+118,top+26),"Lui",font=font("Poppins-Bold.ttf",40),fill=(255,255,255))
    p.text(P(px,top+150),"visualizzato 3 settimane fa",font=font("Poppins-Medium.ttf",24),fill=(140,130,150),anchor="mm")
    by=py+90; p.rounded_rectangle(P(px-pw/2+36,by,px+pw/2-36,by+100),48,fill=(236,232,240))
    p.text(P(px-pw/2+70,by+50),"Mi manchi",font=font("Poppins-Bold.ttf",44),fill=(30,22,40),anchor="lm")
    p.rounded_rectangle(P(px-pw/2+60,by+140,px+pw/2-60,by+240),46,fill=MI); p.text(P(px,by+190),"Invia",font=font("Poppins-Bold.ttf",50),fill=(16,30,40),anchor="mm")
    lay=rot_layer(lay,-4,px,py); phone_shadow(im,px,py,pw,ph); im.alpha_composite(lay)
    touch(im,735,1452,(255,255,255),34)
    torso(im,250,1600,400,(230,184,70)); fc=canvas(); h=ImageDraw.Draw(fc)
    tface(fc,250,1450,150,(150,62,36),(244,210,186),"long","worried",(1,.2)); im.alpha_composite(fc)
    vignette(im,.45); return im
def amare_ancora():  # lui risponde male: bolla "Ancora con questa storia?" + bivio INSISTI / MI CHIUDO + volto preoccupato
    CO=(255,132,104); im=grad((14,22,36),(52,80,112)); im.alpha_composite(radial(540,1100,700,CO,85,1.6))
    glow_text(im,(540,330),"INSISTI",font("Anton-Regular.ttf",190),(255,244,238),CO,blur=22,strength=2)
    glow_text(im,(540,520),"O TI CHIUDI?",font("Anton-Regular.ttf",150),(255,244,238),CO,blur=22,strength=2)
    two_lines(im,["quando lui risponde male."],690,60)
    lay=canvas(); px,py,pw,ph=560,1130,500,600; p=tphone(lay,px,py,pw,ph,(250,246,246)); top=py-ph/2+70
    p.rectangle(P(px-pw/2+10,top,px+pw/2-10,top+100),fill=(30,44,64)); p.ellipse(P(px-pw/2+34,top+18,px-pw/2+98,top+82),fill=(255,222,208)); p.text(P(px-pw/2+118,top+26),"Lui",font=font("Poppins-Bold.ttf",40),fill=(255,255,255))
    p.rounded_rectangle(P(px-20,top+140,px+pw/2-36,top+230),44,fill=(255,222,208)); p.text(P(px+(pw/2-56)/2-8,top+185),"Me ne parli?",font=font("Poppins-Bold.ttf",34),fill=(30,20,26),anchor="mm")
    p.rounded_rectangle(P(px-pw/2+30,top+260,px+pw/2-30,top+390),50,fill=(232,228,232))
    p.text(P(px,top+325),"Ancora con questa storia?",font=font("Poppins-Bold.ttf",34),fill=(30,20,26),anchor="mm")
    lay=rot_layer(lay,3,px,py); phone_shadow(im,px,py,pw,ph); im.alpha_composite(lay)
    d=ImageDraw.Draw(im)
    for x,txt,col in ((260,"A  insisto",(255,222,208)),(820,"B  mi chiudo",CO)):
        d.rounded_rectangle(P(x-175,1460,x+175,1545),42,fill=col); d.text(P(x,1502),txt,font=font("Poppins-Bold.ttf",40),fill=(30,20,26),anchor="mm")
    torso(im,540,1700,300,(232,146,166)); fc=canvas(); tface(fc,540,1590,105,(22,18,20),(204,152,116),"bob","worried",(0,-.5)); im.alpha_composite(fc)
    vignette(im,.45); return im
def andare_passi():  # "Passi da me?" e hai gia' detto si': chat con risposta immediata + biglietto "Cena con Giulia" barrato + volto con coda
    YE=(255,214,90); im=grad((50,14,42),(190,88,66)); stars(im,63,(255,236,200),40,700)
    im.alpha_composite(radial(520,1150,660,YE,80,1.6))
    d=ImageDraw.Draw(im); d.rounded_rectangle(P(330,236,750,310),37,outline=YE+(255,),width=int(4*S)); d.text(P(540,273),"lui scrive:",font=font("Poppins-Bold.ttf",40),fill=YE,anchor="mm")
    glow_text(im,(540,450),"PASSI DA ME?",font("Anton-Regular.ttf",180),(255,248,236),(255,170,60),blur=22,strength=2)
    two_lines(im,["...e hai già detto sì."],630,66)
    # biglietto dei piani annullati
    note=canvas(); n=ImageDraw.Draw(note); nx,ny=290,1010
    n.rounded_rectangle(P(nx-190,ny-120,nx+190,ny+150),24,fill=(255,236,200))
    n.text(P(nx,ny-70),"venerdì sera",font=font("Poppins-Bold.ttf",34),fill=(120,60,40),anchor="mm")
    for i,t in enumerate(["Cena con Giulia","Palestra"]):
        y=ny-5+i*75; n.text(P(nx,y),t,font=font("Poppins-Bold.ttf",36),fill=(60,30,30),anchor="mm"); n.line(P(nx-150,y+4,nx+150,y-2),fill=(210,50,60),width=int(7*S))
    note=rot_layer(note,-8,nx,ny); im.alpha_composite(note)
    lay=canvas(); px,py,pw,ph=700,1170,420,640; p=tphone(lay,px,py,pw,ph,(252,246,244)); top=py-ph/2+70
    p.rectangle(P(px-pw/2+10,top,px+pw/2-10,top+100),fill=(80,30,60)); p.ellipse(P(px-pw/2+30,top+18,px-pw/2+94,top+82),fill=(255,214,170)); p.text(P(px-pw/2+112,top+26),"Lui",font=font("Poppins-Bold.ttf",40),fill=(255,255,255))
    p.rounded_rectangle(P(px-pw/2+30,top+140,px+pw/2-60,top+235),44,fill=(232,228,230)); p.text(P(px-pw/2+60,top+188),"Passi da me?",font=font("Poppins-Bold.ttf",36),fill=(30,20,26),anchor="lm")
    p.rounded_rectangle(P(px-40,top+270,px+pw/2-30,top+365),44,fill=YE); p.text(P(px+(pw/2-70)/2-15,top+318),"Sì, arrivo!",font=font("Poppins-Bold.ttf",34),fill=(30,20,26),anchor="mm")
    p.text(P(px+pw/2-50,top+395),"subito",font=font("Poppins-Medium.ttf",24),fill=(150,130,130),anchor="rm")
    lay=rot_layer(lay,5,px,py); phone_shadow(im,px,py,pw,ph); im.alpha_composite(lay)
    torso(im,300,1640,380,(70,170,170)); fc=canvas(); h=ImageDraw.Draw(fc); h.ellipse(P(300+110,1440,300+210,1600),fill=(92,52,30))
    tface(fc,300,1490,150,(92,52,30),(236,196,160),"bob","worried",(1,-.3)); im.alpha_composite(fc)
    vignette(im,.45); return im

# ===================== 16/12/2026: 3 copertine WEBORA =====================
def webora022():  # spese scolastiche: zaino arancio con scontrino 19% + MENSA E GITE (viola acceso, alone arancio)
    im=grad((44,24,150),(110,90,255)); im.alpha_composite(radial(540,1160,680,(255,190,120),120,1.5)); w_confetti(im,22)
    w_hook(im,"190 €",YEL,WH,(255,160,90),size=260)
    w_chip(im,760,"Hai figli a scuola?",WH,INK,62)
    rl=canvas(); r=ImageDraw.Draw(rl); r.rectangle(P(712,912,982,1332),fill=INK); r.rectangle(P(700,900,970,1320),fill=WH,outline=INK,width=int(8*S))
    for j in range(5): r.rounded_rectangle(P(760,1100+j*40,910,1118+j*40),8,fill=LAV)
    r.text(P(838,1010),"19%",font=font("Anton-Regular.ttf",112),fill=GRN,anchor="mm"); im.alpha_composite(rot_layer(rl,-7,835,1110))
    bl=canvas(); b=ImageDraw.Draw(bl); cx,cy=385,1190
    b.arc(P(cx-95,cy-345,cx+95,cy-125),170,370,fill=INK,width=int(28*S))
    for sx in (-1,1):
        x0,x1=sorted((cx+sx*235,cx+sx*305)); b.rounded_rectangle(P(x0,cy,x1,cy+230),28,fill=V1,outline=INK,width=int(9*S))
    b.rounded_rectangle(P(cx-244,cy-222,cx+276,cy+298),120*S,fill=INK); b.rounded_rectangle(P(cx-260,cy-240,cx+260,cy+280),120*S,fill=(255,150,70),outline=INK,width=int(10*S))
    b.rounded_rectangle(P(cx-180,cy+40,cx+180,cy+230),36*S,fill=YEL,outline=INK,width=int(9*S)); b.line(P(cx-180,cy+98,cx+180,cy+98),fill=INK,width=int(9*S))
    b.rounded_rectangle(P(cx-18,cy+86,cx+18,cy+146),8*S,fill=WH,outline=INK,width=int(6*S)); b.line(P(cx-165,cy-80,cx+165,cy-80),fill=INK,width=int(10*S)); b.ellipse(P(cx-19,cy-99,cx+19,cy-61),fill=YEL,outline=INK,width=int(6*S))
    im.alpha_composite(bl); w_chip(im,1590,"MENSA E GITE",GRN,WH,56,cx=745,rot=-3); w_logo(im,1550); vignette(im,.3); return im
def webora023():  # volo in ritardo: aereo bianco + tabellone RITARDO +3h (notte, alone viola)
    im=grad((8,6,40),(60,40,200)); im.alpha_composite(radial(540,1200,720,(150,130,255),140,1.5)); w_confetti(im,23)
    w_hook(im,"600 €",YEL,WH,(255,190,70),size=260)
    w_chip(im,760,"Volo in ritardo?",WH,INK,64)
    tl=canvas(); t=ImageDraw.Draw(tl); t.rounded_rectangle(P(214,896,894,1076),34*S,fill=INK); t.rounded_rectangle(P(200,880,880,1060),34*S,fill=(18,12,52),outline=YEL,width=int(9*S))
    t.text(P(540,974),"RITARDO +3h",font=font("Anton-Regular.ttf",116),fill=YEL,anchor="mm"); im.alpha_composite(rot_layer(tl,3,540,970))
    pl=canvas(); p=ImageDraw.Draw(pl); cx,cy=540,1290
    def poly(pts,c): p.polygon([tuple(P(cx+x,cy+y)) for x,y in pts],fill=c,outline=INK,width=int(9*S))
    poly([(40,-40),(150,-40),(-40,-170),(-110,-170)],V1); poly([(-330,-20),(-250,-30),(-330,-160),(-390,-160)],V1)
    p.rounded_rectangle(P(cx-376,cy-44,cx+404,cy+76),60*S,fill=INK); p.rounded_rectangle(P(cx-390,cy-60,cx+390,cy+60),60*S,fill=WH,outline=INK,width=int(10*S))
    for j in range(8): p.ellipse(P(cx-190+j*58,cy-30,cx-158+j*58,cy+2),fill=V2)
    p.rounded_rectangle(P(cx+300,cy-34,cx+356,cy+2),12*S,fill=V2)
    poly([(60,20),(180,20),(-30,190),(-110,190)],V1); im.alpha_composite(rot_layer(pl,9,cx,cy))
    w_chip(im,1590,"REGOLA EUROPEA",GRN,WH,50,cx=735,rot=-3); w_logo(im,1550); vignette(im,.35); return im
def webora024():  # tartufi: tartufo gigante che esce dalla terra + alberi + cartellino TASSE 100 (indigo, alone verde)
    import math as _m
    im=grad((10,10,56),(44,40,170)); im.alpha_composite(radial(540,1120,700,(90,230,150),105,1.5)); w_confetti(im,24)
    w_hook(im,"7.000 €",YEL,WH,(90,220,150),size=230)
    w_chip(im,750,"Tartufi nel bosco?",WH,INK,62)
    l=canvas(); d=ImageDraw.Draw(l)
    for x,h in ((130,420),(300,320),(790,330),(950,430)):
        d.rectangle(P(x-20,1180,x+20,1300),fill=(120,75,45),outline=INK,width=int(7*S))
        for j in range(3):
            w2=125-j*28; y0=1225-j*h*.28; d.polygon([tuple(P(x-w2,y0)),tuple(P(x+w2,y0)),tuple(P(x,y0-h*.42))],fill=GRN,outline=INK,width=int(8*S))
    d.rectangle(P(-20,1290,1100,1940),fill=(52,32,120)); d.rectangle(P(-20,1290,1100,1335),fill=(60,190,110)); d.line(P(0,1290,1080,1290),fill=INK,width=int(9*S)); d.line(P(0,1337,1080,1337),fill=INK,width=int(8*S))
    d.ellipse(P(220,1270,860,1420),fill=(24,14,62),outline=INK,width=int(9*S))
    cx,cy,r=540,1190,215
    pts=[(cx+r*(1+.09*_m.sin(j*5.1))*_m.cos(j*_m.pi/12),cy+r*.88*(1+.09*_m.cos(j*3.7))*_m.sin(j*_m.pi/12)) for j in range(24)]
    d.polygon([tuple(P(x+14,y+16)) for x,y in pts],fill=INK); d.polygon([tuple(P(x,y)) for x,y in pts],fill=(92,66,58),outline=(250,225,190),width=int(11*S))
    for j in range(16):
        a=j*2.4; q=r*(.15+.042*j); x,y=cx+q*_m.cos(a),cy+q*.85*_m.sin(a); d.ellipse(P(x-19,y-16,x+19,y+16),fill=(140,106,92),outline=(52,34,30),width=int(5*S))
    im.alpha_composite(l); w_chip(im,1590,"TASSE: 100 € FISSI",YEL,INK,50,cx=745,rot=-3); w_logo(im,1550); vignette(im,.32); return im

# ===================== 17/12/2026: 3 copertine WEBORA =====================
def webora025():  # ritenuta occasionale: ricevuta con la fetta -20% che si stacca (viola, alone rosso)
    im=grad((34,18,130),(96,70,245)); im.alpha_composite(radial(540,1160,700,(255,130,120),110,1.5)); w_confetti(im,25)
    w_hook(im,"1.100 €",YEL,WH,(255,150,90),size=240)
    w_chip(im,750,"Hai fatto lavoretti?",WH,INK,60)
    l=canvas(); d=ImageDraw.Draw(l); x0,y0,w,h=250,870,480,400
    d.rectangle(P(x0+14,y0+18,x0+w+14,y0+h+18),fill=INK); d.rectangle(P(x0,y0,x0+w,y0+h),fill=WH,outline=INK,width=int(9*S))
    d.text(P(x0+w/2,y0+70),"RICEVUTA",font=font("Anton-Regular.ttf",84),fill=V2,anchor="mm")
    for j in range(4): d.rounded_rectangle(P(x0+45,y0+145+j*60,x0+285,y0+171+j*60),10*S,fill=LAV); d.rounded_rectangle(P(x0+330,y0+145+j*60,x0+435,y0+171+j*60),10*S,fill=V1)
    im.alpha_composite(rot_layer(l,3,490,1070))
    t=canvas(); d=ImageDraw.Draw(t); d.rectangle(P(264,1318,754,1488),fill=INK); d.rectangle(P(250,1300,740,1470),fill=YEL,outline=INK,width=int(9*S))
    d.text(P(495,1387),"- 20%",font=font("Anton-Regular.ttf",140),fill=RED,anchor="mm"); im.alpha_composite(rot_layer(t,-7,495,1385))
    m=canvas(); c=ImageDraw.Draw(m)
    for x,y,r in ((880,1010,76),(905,1200,88),(870,1390,70)): w_coin(c,x,y,r)
    im.alpha_composite(m); w_chip(im,1600,"RIPRENDILI",GRN,WH,58,cx=745,rot=-3); w_logo(im,1550); vignette(im,.3); return im
def webora026():  # comparsa: ciak gigante con 94 € + riflettori (notte, alone giallo)
    im=grad((8,5,36),(44,28,150)); w_confetti(im,26)
    b=canvas(); d=ImageDraw.Draw(b)
    for pts in (((60,820),(-260,1940),(620,1940)),((1020,820),(460,1940),(1340,1940))): d.polygon([tuple(P(*q)) for q in pts],fill=(255,225,130,46))
    im.alpha_composite(b.filter(ImageFilter.GaussianBlur(10*S))); im.alpha_composite(radial(540,1180,620,(255,215,110),110,1.5))
    w_hook(im,"94 €",YEL,WH,(255,190,70),y=345,size=230)
    w_chip(im,765,"Dentro un film?",WH,INK,62)
    l=canvas(); d=ImageDraw.Draw(l); x0,x1=220,860
    def bar(dr,y):
        dr.rectangle(P(x0,y,x1,y+100),fill=WH)
        for j in range(-1,6):
            a=x0+j*128+20; q=[(a,y+100),(a+64,y+100),(a+144,y),(a+80,y)]
            dr.polygon([tuple(P(min(max(x,x0),x1),yy)) for x,yy in q],fill=INK)
        dr.rectangle(P(x0,y,x1,y+100),outline=INK,width=int(10*S))
    d.rounded_rectangle(P(x0+16,1120,x1+16,1508),20*S,fill=INK); d.rounded_rectangle(P(x0,1100,x1,1490),20*S,fill=WH,outline=INK,width=int(10*S)); bar(d,1045)
    d.text(P(540,1222),"COMPARSE",font=font("Anton-Regular.ttf",122),fill=INK,anchor="mm"); d.line(P(x0+30,1308,x1-30,1308),fill=INK,width=int(8*S))
    d.text(P(540,1402),"CIAK, SI GIRA",font=font("Anton-Regular.ttf",92),fill=V2,anchor="mm")
    u=canvas(); bar(ImageDraw.Draw(u),942); im.alpha_composite(rot_layer(u,9,x0,1042)); im.alpha_composite(l)
    w_chip(im,1600,"SENZA ESPERIENZA",GRN,WH,46,cx=755,rot=-3); w_logo(im,1550); vignette(im,.35); return im
def webora027():  # spesa: carrello giallo pieno + cartellino dell'errore (indigo, alone verde)
    im=grad((20,12,84),(60,50,215)); im.alpha_composite(radial(540,1180,700,(110,240,170),110,1.5)); w_confetti(im,27)
    w_hook(im,"3.790 €",YEL,WH,(100,225,150),size=235)
    w_chip(im,750,"Facendo la spesa",WH,INK,62)
    l=canvas(); d=ImageDraw.Draw(l); cx,cy=560,1155; s=1.1
    def q(*v): return P(*[ (cx+a*s) if i%2==0 else (cy+a*s) for i,a in enumerate(v)])
    for x,col in ((-150,RED),(140,(255,150,70))):
        d.rounded_rectangle(q(x-62,-250,x+62,0),14*S,fill=col,outline=INK,width=int(9*S)); d.rectangle(q(x-62,-205,x+62,-140),fill=WH,outline=INK,width=int(6*S))
    d.polygon([tuple(q(*a)) for a in ((-68,0),(58,0),(58,-215),(-5,-290),(-68,-215))],fill=WH,outline=INK,width=int(9*S)); d.rectangle(q(-63,-190,53,-135),fill=V1)
    for c,wd in ((INK,38),(WH,18)): d.line(q(-385,-190,-290,-190,-195,225,235,225),fill=c,width=int(wd*S),joint="curve")
    pts=((-260,-110),(285,-110),(215,160),(-200,160)); d.polygon([tuple(q(a+13,b+15)) for a,b in pts],fill=INK); d.polygon([tuple(q(*a)) for a in pts],fill=YEL,outline=INK,width=int(11*S))
    for j in range(1,5): z=j/5; d.line(q(-260+545*z,-108,-200+415*z,158),fill=INK,width=int(8*S))
    d.line(q(-235,25,250,25),fill=INK,width=int(8*S))
    for x in (-150,180): d.ellipse(q(x-48,237,x+48,333),fill=WH,outline=INK,width=int(13*S)); d.ellipse(q(x-12,273,x+12,297),fill=INK)
    im.alpha_composite(l); w_chip(im,1600,"1 ERRORE DA EVITARE",RED,WH,42,cx=755,rot=-3); w_logo(im,1550); vignette(im,.32); return im

if __name__=="__main__":
    which,out=sys.argv[1],sys.argv[2]
    im={"amare-0312":amare,"webora-009":webora,"andare-7":andare,"webora-010":webora010,"webora-011":webora011,"webora-012":webora012,"dalui-chat":dalui_chat,"amare-nuova":amare_nuova,"andare-domenica":andare_domenica,"webora-013":webora013,"webora-014":webora014,"webora-015":webora015,"webora-016":webora016,"webora-017":webora017,"webora-018":webora018,"webora-019":webora019,"webora-020":webora020,"webora-021":webora021,"webora-022":webora022,"webora-023":webora023,"webora-024":webora024,"webora-025":webora025,"webora-026":webora026,"webora-027":webora027,"dalui-23":dalui_23,"amare-cancella":amare_cancella,"andare-faccia":andare_faccia,"dalui-invia":dalui_invia,"amare-ancora":amare_ancora,"andare-passi":andare_passi}[which]()
    grain(im.resize((W,H),Image.LANCZOS) if False else im,0).resize((W,H),Image.LANCZOS).save(out)
    g=grain(Image.open(out),5); g.save(out); print("ok",out)
