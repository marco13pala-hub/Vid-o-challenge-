#!/usr/bin/env python3
"""MOTORE 3 - Libera di Amare (dal 09/12/2026, direttiva O). Reel 1080x1920 con voce, musica e effetti sonori sintetizzati.
Uso: python3 tools/motore3.py spec.json out.mp4 [--voice] [--frames 0,1.2,10]  (--frames: salva solo PNG di controllo a quei secondi)
Novita' rispetto a make_video.py (che resta per rigenerare i vecchi video):
- palette libera per video ("palette": {"top":[r,g,b],"bot":[..],"accent":[..],"light":[..]}), sfondi per scena "bg": grad|night|spot|split
- personaggio configurabile ("personaggio": {"hair":[r,g,b],"style":"long|bob|bun|curly|pony","skin":[..],"sweater":[..]}), occhi con pupille
  che guardano ("look": left|right|down|up|cam), sopracciglia, lacrime (mood "cry"), vergogna (mood "shy"), determinata ("firm")
- art nuove: face (primo piano), lockscreen (label "ora|notifica"), lastseen (label "nome|stato"), contacts (label "nome|numero": il contatto
  si cancella e il numero riappare a memoria), choice (label "A testo|B testo", "reveal":"A|B"), counter (label "N|parola": conta da 1 a N
  e i segni si moltiplicano), bigword (label = parola gigante), bubbles (righe separate da |; "> " = messaggio mio a destra, con "sta scrivendo")
  piu' le vecchie: girl, girl_phone, phone, clock, lock, door, heart, wave
- tipografia cinetica: parole tra *asterischi* = parola chiave (colore accent, piu' grande, pop + shake); "pos": top|mid; testo con ombra
- il gancio (scena 1) e' gia' leggibile al fotogramma 0; transizioni "tr": slide|punch|flash; camera "cam": push|pull|pan|punch
- "svolta": true su una scena = la musica passa da tensione (minore, battito) a luminosa (maggiore) + accento sonoro
- effetti sonori sintetizzati: impatto iniziale, whoosh agli stacchi, pop sulle parole chiave, tick sui conteggi, ding su notifiche/messaggi
- mix: musica in sidechain sotto la voce (ducking) e livelli controllati
- "bio": (VECCHIO, non usare dal 10/12) pulsante LINK IN BIO a meta' video
- art "segui" (10/12): intermezzo SEGUI con pillola "+ Segui" e freccia animata verso il pulsante Segui in basso a sinistra (sopra y 1600),
  personaggio che guarda la freccia, musica abbassata; label = riga piccola col motivo
- art "dm" (10/12): copertina della guida + pillola "Scrivimi LIBERA in DM" (al secondo 15); label = riga piccola. La chiusa usa la
  stessa pillola (spec "chiusa" = riga piccola). Niente piu' LINK IN BIO.
- lockscreen: label "ora|notifica|giorno"; spec "maxspeed" (default e tetto 1.2, base 1.15 dall'11/12: voce veloce ma scandita; se non entra, accorcia il say): massima accelerazione della voce (1.0 = lettura normale)
- spec "speed" (11/12): velocita' di partenza di Paola (default 1.15); con "speed":1.0 e "maxspeed":1.05 la voce resta a lettura normale (regola del prompt Libera di Amare: max 1.05)
- aree sicure: testi chiave tra y 190 e 1560, x 90-930 (a destra e in basso restano liberi i controlli di Instagram)
Campi scena: l1, l2, say, art, mood, mood2, look, shake, label, kind, dur, pos, bg, cam, tr, svolta, reveal, bio.
Spec: guida, palette, personaggio, musica {"bpm":..,"root":Hz,"heartbeat":bool}, bio, sottotitolo, chiusa, say_chiusa, dur_chiusa."""
import json, math, os, subprocess, sys, tempfile, functools, re
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W,H,FPS,S=1080,1920,30,2
HERE=os.path.dirname(os.path.abspath(__file__)); FD=os.path.join(HERE,"..","fonts")
def fp(n):
    for p in (os.path.join(FD,n),"/usr/share/fonts/truetype/google-fonts/"+n):
        if os.path.exists(p): return p
    return "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
PB,PM=fp("Poppins-Bold.ttf"),fp("Poppins-Medium.ttf")
@functools.lru_cache(maxsize=4096)
def F(p,s): return ImageFont.truetype(p,max(8,int(s*S)))
GUIDE={"Libera di Amare":dict(slug="amare",sub="Come smettere di essere gelosi",top=(70,20,34),bot=(142,50,64),accent=(255,120,140),light=(255,205,212)),
       "Libera da Lui":dict(slug="da-lui",sub="Come dimenticare l'ex",top=(14,26,66),bot=(44,84,156),accent=(120,190,255),light=(196,218,255)),
       "Libera di Andare":dict(slug="andare",sub="Come smettere di dipendere",top=(84,38,16),bot=(152,78,36),accent=(255,176,90),light=(250,222,184))}
WHITE=(255,255,255); CREAM=(255,246,240); INK=(40,20,30); RED=(236,72,88); GREEN=(70,200,120)
def ease(t): t=max(0.0,min(1.0,t)); return t*t*(3-2*t)
def spring(x): x=max(0.0,min(1.0,x)); return 1-math.exp(-6*x)*math.cos(9*x)
def mix(a,b,k): k=max(0,min(1,k)); return tuple(int(a[i]+(b[i]-a[i])*k) for i in range(3))
def RR(d,b,r,**k): d.rounded_rectangle([v*S for v in b],max(0,r*S),**k)
def EL(d,b,**k): d.ellipse([v*S for v in b],**k)
def LN(d,pts,fill,w): d.line([(x*S,y*S) for x,y in pts],fill=fill,width=max(1,int(w*S)),joint="curve")
def tw(d,txt,font): return d.textlength(txt,font=font)/S
def ctext(d,txt,y,font,fill,cx=540,shadow=True):
    w=tw(d,txt,font)
    if shadow: d.text(((cx-w/2+3)*S,(y+4)*S),txt,font=font,fill=(0,0,0))
    d.text(((cx-w/2)*S,y*S),txt,font=font,fill=fill)
def fitF(d,txt,p,size,maxw):
    s=size
    while s>20 and tw(d,txt,F(p,s))>maxw: s-=2
    return s
# ---------------- sfondi
def bg_make(kind,pal):
    y=np.linspace(0,1,H*S)[:,None,None]; top=np.array(pal["top"],float); bot=np.array(pal["bot"],float)
    if kind=="night":
        top=top*0.35; bot=bot*0.55
    arr=top+(bot-top)*y; arr=np.repeat(arr,W*S,axis=1)
    if kind=="spot":
        yy,xx=np.mgrid[0:H*S:4,0:W*S:4]; r=np.sqrt(((xx-W*S/2)/(W*S))**2+((yy-H*S*0.52)/(H*S*.55))**2)
        k=np.clip(1-r*1.5,0,1)[...,None]; k=np.kron(k,np.ones((4,4,1)))[:H*S,:W*S]
        arr=arr*(0.78+0.22*k)+np.array(pal["light"],float)*0.16*k
    if kind=="split":
        arr[:, :W*S//2]=arr[:, :W*S//2]*0.8
    return Image.fromarray(np.clip(arr,0,255).astype(np.uint8))
BOK=[(120,300,150),(930,480,110),(300,820,90),(860,1180,170),(180,1380,120),(560,1620,100),(980,1750,90),(60,1000,70),(700,240,80),(420,1500,60),(820,700,60),(250,120,60)]
STARS=[((i*397)%1080,(i*733)%1300+520,1+(i%3)) for i in range(46)]
def bg_deco(d,kind,pal,t):
    if kind=="night":
        for k,(x,y,r) in enumerate(STARS):
            a=.5+.5*math.sin(t*2+k); EL(d,(x-r,y-r,x+r,y+r),fill=mix(pal["top"],WHITE,.35+.5*a))
        EL(d,(850,560,950,660),fill=(250,240,210)); EL(d,(826,544,926,644),fill=mix(pal["top"],(0,0,0),.6))
        return
    for k,(x,y,r) in enumerate(BOK):
        yy=(y-t*16*(1+k%3*.3))%(H+300)-100; xx=x+math.sin(t*.5+k)*22
        col=mix(mix(pal["top"],pal["bot"],min(1,max(0,yy/H))),WHITE,.09)
        EL(d,(xx-r,yy-r,xx+r,yy+r),fill=col)
# ---------------- personaggio
def char_cfg(spec):
    c=spec.get("personaggio",{})
    return dict(hair=tuple(c.get("hair",(62,30,28))),style=c.get("style","long"),skin=tuple(c.get("skin",(246,202,172))),sweater=tuple(c.get("sweater",(0,0,0))) if c.get("sweater") else None)
def face(d,cx,cy,r,mood,t,who,look="cam",u=0.0):
    SK,HA=who["skin"],who["hair"]
    st=who["style"]
    if st=="curly":
        for k in range(14):
            a=k/14*2*math.pi; EL(d,(cx+math.cos(a)*r*.95-r*.38,cy-r*.15+math.sin(a)*r*.95-r*.38,cx+math.cos(a)*r*.95+r*.38,cy-r*.15+math.sin(a)*r*.95+r*.38),fill=HA)
    elif st=="bun":
        EL(d,(cx-r*.45,cy-r*1.62,cx+r*.45,cy-r*.78),fill=HA)
    EL(d,(cx-r,cy-r,cx+r,cy+r),fill=SK)
    d.pieslice([(cx-r*1.04)*S,(cy-r*1.1)*S,(cx+r*1.04)*S,(cy+r*0.72)*S],180,360,fill=HA)
    if st in("long","pony","bob"):
        d.pieslice([(cx-r*1.04)*S,(cy-r*1.1)*S,(cx+r*.2)*S,(cy+r*.3)*S],160,300,fill=HA)
    blink=((int(t*10)+7)%41==0)
    lx={"left":-1,"right":1}.get(look,0)*r*.07+math.sin(t*.9)*r*.015; ly={"down":1,"up":-1,"phone":1}.get(look,0)*r*.06
    if look=="phone": lx=r*.06
    ex=r*.38; ey=cy+r*.1
    for sg in (-1,1):
        x=cx+sg*ex
        if mood in("happy","calm") or blink:
            d.arc([(x-r*.15)*S,(ey-r*.08)*S,(x+r*.15)*S,(ey+r*.18)*S],200,340,fill=INK,width=int(r*.055*S))
        elif mood=="shy":
            d.arc([(x-r*.13)*S,(ey-r*.02)*S,(x+r*.13)*S,(ey+r*.2)*S],20,160,fill=INK,width=int(r*.05*S))
        else:
            big=1.25 if mood=="surprised" else 1.0
            EL(d,(x-r*.15*big,ey-r*.17*big,x+r*.15*big,ey+r*.17*big),fill=WHITE)
            EL(d,(x-r*.085+lx,ey-r*.1+ly,x+r*.085+lx,ey+r*.1+ly),fill=INK)
            EL(d,(x-r*.03+lx+r*.03,ey-r*.06+ly,x+r*.0+lx+r*.05,ey-r*.03+ly),fill=WHITE)
            for q in (0,1): LN(d,[(x+sg*r*(.1+q*.05),ey-r*(.12-q*.04)*big),(x+sg*r*(.2+q*.05),ey-r*(.2-q*.03)*big)],INK,r*.03)
        # sopracciglia
        if mood in("worried","sad","cry"): b=[(x-sg*r*.18,ey-r*.38),(x+sg*r*.16,ey-r*.27)]
        elif mood=="firm": b=[(x-sg*r*.18,ey-r*.27),(x+sg*r*.16,ey-r*.37)]
        elif mood=="surprised": b=[(x-r*.16,ey-r*.42),(x+r*.16,ey-r*.42)]
        else: b=[(x-r*.16,ey-r*.33),(x+r*.16,ey-r*.33)]
        LN(d,b,mix(HA,INK,.4),r*.05)
        EL(d,(x+sg*r*.2-r*.13,ey+r*.24,x+sg*r*.2+r*.13,ey+r*.38),fill=(244,140,150) if mood!="shy" else (236,96,110))
        if mood=="cry":
            k=(t*.8+(0 if sg<0 else .5))%1; ty=ey+r*.18+k*r*.6
            EL(d,(x-r*.05,ty-r*.07,x+r*.05,ty+r*.07),fill=(150,210,255))
    my=cy+r*.55
    if mood in("happy","calm"): d.arc([(cx-r*.22)*S,(my-r*.16)*S,(cx+r*.22)*S,(my+r*.16)*S],20,160,fill=(196,80,90),width=int(r*.06*S))
    elif mood=="surprised": EL(d,(cx-r*.08,my-r*.06,cx+r*.08,my+r*.14),fill=(150,50,60))
    elif mood=="firm": LN(d,[(cx-r*.15,my+r*.04),(cx+r*.15,my+r*.02)],(196,80,90),r*.055)
    else: d.arc([(cx-r*.17)*S,(my)*S,(cx+r*.17)*S,(my+r*.24)*S],200,340,fill=(196,80,90),width=int(r*.055*S))
def girl(d,cx,cy,r,mood,t,pal,who,look="cam",phone_up=False,u=0.0):
    sw=who["sweater"] or pal["accent"]
    if who["style"]=="pony":
        sway=math.sin(t*3)*r*.15; EL(d,(cx+r*.7+sway,cy-r*.2,cx+r*1.35+sway,cy+r*.9),fill=who["hair"])
    if who["style"]=="long": RR(d,(cx-r*1.1,cy-r*.85,cx+r*1.1,cy+r*1.25),r*.55,fill=who["hair"])
    if who["style"]=="bob": RR(d,(cx-r*1.2,cy-r*.85,cx+r*1.2,cy+r*.85),r*.45,fill=who["hair"])
    RR(d,(cx-r*1.55,cy+r*.95,cx+r*1.55,cy+r*2.9),r*.8,fill=sw)
    RR(d,(cx-r*.5,cy+r*.95,cx+r*.5,cy+r*1.15),r*.1,fill=mix(sw,WHITE,.25))
    RR(d,(cx-r*.22,cy+r*.7,cx+r*.22,cy+r*1.1),r*.1,fill=who["skin"])
    face(d,cx,cy,r,mood,t,who,look,u)
    if phone_up:
        px,py=cx+r*.95,cy+r*1.05
        RR(d,(px-r*.38,py-r*.62,px+r*.38,py+r*.62),r*.12,fill=(24,18,26)); RR(d,(px-r*.31,py-r*.54,px+r*.31,py+r*.54),r*.08,fill=mix(pal["light"],WHITE,.5))
        EL(d,(px-r*.45,py+r*.15,px+r*.05,py+r*.65),fill=who["skin"])
        glow=.5+.5*math.sin(t*6); EL(d,(px-r*.1,py-r*.1,px+r*.1,py+r*.1),fill=mix(pal["accent"],WHITE,glow*.5))
# ---------------- oggetti
def phone_frame(d,cx,cy,w,h,t,screen=(250,240,242)):
    y0=cy-h/2+math.sin(t*2.2)*6
    RR(d,(cx-w/2,y0,cx+w/2,y0+h),w*.12,fill=(22,16,24)); RR(d,(cx-w/2+14,y0+14,cx+w/2-14,y0+h-14),w*.09,fill=screen)
    RR(d,(cx-w*.14,y0+26,cx+w*.14,y0+48),11,fill=(22,16,24)); return y0
def art_phonechat(d,cx,cy,t,u,dur,pal,label,step=0.3):
    """Telefono con contenuto (10/12): righe di label separate da |: "~testo" intestazione piccola, "> testo" messaggio mio,
    "# testo" pulsante grande in colore accento, altrimenti messaggio ricevuto. Le righe compaiono una dopo l'altra."""
    w,h=560,900; y0=phone_frame(d,cx,cy+40,w,h,t); y=y0+90
    for k,l in enumerate(label.split("|")):
        a=spring((u-0.1-k*step)/.3)
        if a<=0: break
        dy=(1-a)*30
        if l.startswith("~"):
            l=l[1:].strip(); RR(d,(cx-w/2+14,y-20,cx+w/2-14,y+70),0,fill=mix(pal["top"],WHITE,.15)); d.text(((cx-w/2+50)*S,(y-2+dy)*S),l,font=F(PB,40),fill=WHITE); y+=120; continue
        if l.startswith("#"):
            l=l[1:].strip(); f=F(PB,fitF(d,l,PB,44,w-120)); RR(d,(cx-w/2+40,y+dy,cx+w/2-40,y+110+dy),40,fill=pal["accent"]); ctext(d,l,y+28+dy,f,INK if sum(pal["accent"])>500 else WHITE,cx,False); y+=140; continue
        mine=l.startswith(">"); l=l.lstrip("> ").strip(); f=F(PB,fitF(d,l,PB,38,w-150)); tw_=tw(d,l,f)+60
        x0=cx+w/2-40-tw_ if mine else cx-w/2+40
        RR(d,(x0,y+dy,x0+tw_,y+90+dy),40,fill=pal["light"] if mine else (232,226,230)); d.text(((x0+30)*S,(y+22+dy)*S),l,font=f,fill=INK); y+=115
def art_lockscreen(d,cx,cy,t,u,dur,pal,label):
    p=(label or "03:12|notifica").split("|"); w,h=540,900; cy=cy+70
    y0=phone_frame(d,cx,cy,w,h,t,screen=mix(pal["top"],(0,0,0),.5))
    ctext(d,p[2] if len(p)>2 else "mercoledi",y0+120,F(PM,34),pal["light"],cx,False)
    ctext(d,p[0],y0+165,F(PB,150),WHITE,cx,False)
    if len(p)>1:
        a=spring((u-dur*.35)/.5)
        if a>0:
            by=y0+420-(1-a)*120; RR(d,(cx-w/2+40,by,cx+w/2-40,by+150),34,fill=(250,246,248))
            EL(d,(cx-w/2+66,by+40,cx-w/2+136,by+110),fill=pal["accent"])
            f=F(PB,fitF(d,p[1],PB,36,w-220)); d.text(((cx-w/2+156)*S,(by+52)*S),p[1],font=f,fill=INK)
    for k in range(3):
        EL(d,(cx-60+k*48,y0+h-110,cx-36+k*48,y0+h-86),fill=mix(pal["light"],pal["top"],.3))
def art_lastseen(d,cx,cy,t,u,dur,pal,label):
    p=(label or "Lui|ultimo accesso alle 02:47").split("|"); w,h=600,940; cy=cy+50
    y0=phone_frame(d,cx,cy,w,h,t)
    RR(d,(cx-w/2+14,y0+70,cx+w/2-14,y0+230),0,fill=mix(pal["top"],WHITE,.15))
    EL(d,(cx-w/2+50,y0+100,cx-w/2+150,y0+200),fill=pal["light"])
    d.text(((cx-w/2+175)*S,(y0+100)*S),p[0],font=F(PB,46),fill=WHITE)
    st=p[1] if len(p)>1 else "online"
    on=(int(t*2.5)%2==0)
    d.text(((cx-w/2+175)*S,(y0+160)*S),st,font=F(PM,fitF(d,st,PM,32,w-220)),fill=mix(pal["light"],WHITE,.4) if on else pal["light"])
    for i,(l,mine) in enumerate([(56,0),(70,1),(48,0)]):
        yy=y0+290+i*130; x0=cx-w/2+50 if not mine else cx+w/2-50-l*5
        RR(d,(x0,yy,x0+l*5,yy+90),40,fill=(232,226,228) if not mine else pal["light"])
    # occhio che controlla
    a=ease((u-.4)/.4)
    if a>0:
        ey=y0+h-220; r=70*a
        d.chord([(cx-r*1.6)*S,(ey-r)*S,(cx+r*1.6)*S,(ey+r)*S],0,360,fill=WHITE,outline=INK,width=int(4*S))
        EL(d,(cx-r*.55+math.sin(t*3)*r*.4,ey-r*.55,cx+r*.55+math.sin(t*3)*r*.4,ey+r*.55),fill=INK)
def art_contacts(d,cx,cy,t,u,dur,pal,label):
    p=(label or "Lui|347 812 5591").split("|"); w,h=560,940
    y0=phone_frame(d,cx,cy+50,w,h,t)
    gone=ease((u-dur*.42)/.25)
    if gone<1:
        x=cx-(gone*700)
        RR(d,(x-w/2+40,y0+180,x+w/2-40,y0+420),30,fill=(240,232,236))
        EL(d,(x-60,y0+200,x+60,y0+320),fill=pal["light"]); ctext(d,p[0],y0+325,F(PB,40),INK,x,False)
        ctext(d,p[1],y0+372,F(PM,30),(110,96,104),x,False)
    press=u>dur*.25 and u<dur*.45
    RR(d,(cx-170,y0+560,cx+170,y0+660),50,fill=RED if not press else mix(RED,(0,0,0),.25))
    ctext(d,"Elimina contatto",y0+584,F(PB,34),WHITE,cx,False)
    if gone>=1:
        ctext(d,"Contatto eliminato",y0+460,F(PM,32),(110,96,104),cx,False)
    # il numero riappare a memoria, da solo, sullo schermo vuoto
    num=p[1]; f=F(PB,62); tot=tw(d,num,f); x=cx-tot/2
    for k,ch in enumerate(num):
        cw=tw(d,ch,f); a=spring((u-dur*.62-k*.06)/.3)
        if a>0 and ch!=" ":
            yy=y0+250+(1-a)*-60+math.sin(t*4+k)*4
            d.text(((x+2)*S,(yy+3)*S),ch,font=F(PB,62*min(1.15,a+.15)),fill=mix(pal["accent"],(0,0,0),.6))
            d.text((x*S,yy*S),ch,font=F(PB,62*min(1.15,a+.15)),fill=mix(pal["accent"],INK,.35))
        x+=cw
def art_choice(d,cx,cy,t,u,dur,pal,label,reveal):
    p=(label or "A|B").split("|")
    rv=ease((u-dur*.62)/.3) if reveal else 0
    for i,txt in enumerate(p[:2]):
        a=spring((u-.1-i*.25)/.45); x=290+i*500; ww,hh=430,560
        if a<=0: continue
        win=(reveal=="AB"[i]); k=rv*(1 if win else -1)
        y=cy-hh/2+(1-a)*200-(20*k if win else 0)
        col=mix(pal["light"] if i==0 else pal["accent"],(80,70,80),max(0,-k)*.6)
        RR(d,(x-ww/2,y,x+ww/2,y+hh),44,fill=col)
        RR(d,(x-ww/2+18,y+18,x+ww/2-18,y+hh-18),30,outline=WHITE,width=int(4*S))
        ctext(d,"AB"[i],y+50,F(PB,140),WHITE,x)
        words=re.sub(r"^[AB][:.]\s*","",txt).split(" "); lines=[]; cur=""
        for wd in words:
            if tw(d,(cur+" "+wd).strip(),F(PB,44))>ww-70: lines.append(cur); cur=wd
            else: cur=(cur+" "+wd).strip()
        lines.append(cur)
        for j,l in enumerate(lines[:4]): ctext(d,l,y+250+j*60,F(PB,44),INK,x,False)
        if win and rv>.5:
            EL(d,(x+ww/2-80,y-30,x+ww/2+20,y+70),fill=GREEN); LN(d,[(x+ww/2-58,y+20),(x+ww/2-40,y+40),(x+ww/2-8,y+2)],WHITE,10)
    if not reveal or rv<=0:
        s=1+.12*math.sin(t*6); ctext(d,"?",cy+330,F(PB,int(90*s)),WHITE)
def art_counter(d,cx,cy,t,u,dur,pal,label):
    p=(label or "7|volte").split("|"); N=int(p[0]); s0=int(p[2]) if len(p)>2 else 1; span=min(dur*.6,1.0)
    steps=max(1,N-s0+1); k=min(N,s0+int(max(0,u-.05)/span*steps))
    for j in range(k):
        a=spring((u-.05-(j-s0+1)*span/steps)/.3) if j>=s0 else 1
        x=540-(N-1)*36+j*72; y=cy+250
        if j%5==4: LN(d,[(x-300,y+60),(x-20,y-10)],pal["accent"],14)
        else: LN(d,[(x,y-60*a),(x,y+60*a)],pal["accent"],18)
    last=(u-.05)%(span/steps) if k<N else 9
    s=1+.25*math.exp(-last*8) if k<N else 1+.05*math.sin(t*5)
    ctext(d,str(k),cy-300,F(PB,int(330*s)),WHITE)
    if len(p)>1: ctext(d,p[1],cy+90,F(PB,64),pal["light"])
def art_bigword(d,cx,cy,t,u,dur,pal,label):
    txt=label or "PAURA"; a=spring(u/.5); sz=fitF(d,txt,PB,220,880)*(0.6+0.4*a)
    jx=math.sin(t*40)*6*math.exp(-u*2); ctext(d,txt,cy-sz*.6+jx,F(PB,sz),pal["accent"])
    for k in range(10):
        ang=k/10*2*math.pi+t*.4; rr=300+200*ease(u/.8)
        EL(d,(cx+math.cos(ang)*rr-10,cy+math.sin(ang)*rr*.7-10,cx+math.cos(ang)*rr+10,cy+math.sin(ang)*rr*.7+10),fill=pal["light"])
def art_bubbles(d,lines,u,pal,cy,t,step=0.85):
    for k,l in enumerate(lines):
        mine=l.startswith(">"); l=l.lstrip("> ").strip(); ts=0.25+k*step
        if u>ts-0.55 and u<ts and not mine:  # sta scrivendo
            x0=110; y0=cy-400+k*230
            RR(d,(x0,y0,x0+170,y0+90),45,fill=CREAM)
            for j in range(3): EL(d,(x0+38+j*38,y0+38-6*math.sin(t*12+j),x0+56+j*38,y0+56-6*math.sin(t*12+j)),fill=(150,140,146))
        a=spring((u-ts)/0.4)
        if a<=0.01: continue
        f=F(PM,fitF(d,l,PM,60,720)); w=tw(d,l,f)+90; h=132
        x0=110 if not mine else 930-w; y0=cy-400+k*230+(1-a)*40
        RR(d,(x0,y0,x0+w*min(1,a),y0+h*min(1.05,a)),56,fill=CREAM if not mine else pal["light"])
        if a>.85: d.text(((x0+45)*S,(y0+30)*S),l,font=f,fill=INK)
def art_cta(d,cx,cy,t,u,dur,pal,label):
    """CTA fisse (Marco 09/12): label "Salva|motivo|Condividi|motivo|Segui|motivo" (2 o 3 coppie). Icone: segnalibro, aeroplanino, persona+."""
    p=(label or "Salva|per rileggerlo|Condividi|con un'amica|Segui|per domani").split("|")
    n=max(1,min(3,len(p)//2)); hh=300 if n<3 else 236; gap=360 if n<3 else 272; top=cy-330 if n<3 else cy-430
    for i in range(n):
        a=spring((u-.1-i*.5)/.45)
        if a<=0: continue
        y=top+i*gap+(1-a)*120; x0,x1=110,930
        RR(d,(x0+10,y+14,x1+10,y+hh+14),56,fill=mix(pal["top"],(0,0,0),.5))
        act=(n==3 and dur>4 and min(2,int(max(0,u-.3)/max(.1,(dur-.3)/3)))==i and a>=.99)  # 11/12: evidenzia la CTA che la voce sta dicendo
        if act:
            g=6+4*math.sin(t*8); RR(d,(x0-14-g,y-14-g,x1+14+g,y+hh+14+g),64,fill=pal["accent"])
        RR(d,(x0,y,x1,y+hh),56,fill=CREAM)
        ix,iy=x0+115,y+hh/2; c=pal["accent"] if sum(pal["accent"])<450 else mix(pal["accent"],INK,.45); k=hh/300
        if i==0:  # segnalibro
            pts=[(ix-50*k,iy-75*k),(ix+50*k,iy-75*k),(ix+50*k,iy+80*k),(ix,iy+40*k),(ix-50*k,iy+80*k)]
            d.polygon([(x*S,y_*S) for x,y_ in pts],fill=c)
        elif i==1:  # aeroplanino
            pts=[(ix-70*k,iy+5*k),(ix+70*k,iy-70*k),(ix+20*k,iy+75*k),(ix,iy+20*k)]
            d.polygon([(x*S,y_*S) for x,y_ in pts],fill=c); LN(d,[(ix+70*k,iy-70*k),(ix,iy+20*k)],CREAM,6)
        else:       # persona con +
            EL(d,(ix-30*k,iy-70*k,ix+30*k,iy-10*k),fill=c); d.chord([(ix-60*k)*S,(iy)*S,(ix+60*k)*S,(iy+120*k)*S],180,360,fill=c)
            RR(d,(ix+48*k,iy-40*k,ix+66*k,iy+20*k),4,fill=c); RR(d,(ix+27*k,iy-19*k,ix+87*k,iy-1*k),4,fill=c)
        w=p[i*2].upper(); r=p[i*2+1] if len(p)>i*2+1 else ""
        sc=1+.06*math.sin(t*6+i) if a>=.99 else 1
        d.text(((x0+220)*S,(y+hh*.15)*S),w,font=F(PB,fitF(d,w,PB,int(84*k*sc),560)),fill=INK)
        if r: d.text(((x0+222)*S,(y+hh*.56)*S),r,font=F(PM,fitF(d,r,PM,40,580)),fill=mix(INK,(120,100,110),.4))
PA=fp("Anton-Regular.ttf")
def arrow(d,pts,col,w,head=46):
    """Freccia lungo una polilinea (ultimo punto = punta)."""
    LN(d,pts,col,w); (x1,y1),(x2,y2)=pts[-2],pts[-1]; a=math.atan2(y2-y1,x2-x1)
    hp=[(x2+math.cos(a)*head*.35,y2+math.sin(a)*head*.35),(x2+math.cos(a+2.5)*head,y2+math.sin(a+2.5)*head),(x2+math.cos(a-2.5)*head,y2+math.sin(a-2.5)*head)]
    d.polygon([(x*S,y*S) for x,y in hp],fill=col)
def art_segui(d,cx,cy,t,u,dur,pal,label,who=None):
    """Intermezzo SEGUI (Marco 10/12): scritta grande SEGUI, pillola "+ Segui" disegnata e freccia animata che scende in basso
    fino alla FINE del nome del profilo, dove c'e' il vero pulsante Segui. Tutto sopra y 1600. label = riga piccola (motivo)."""
    a=spring((u-.05)/.45); sc=.75+.25*a
    sz=int(250*sc); ctext(d,"SEGUI",470-sz*.55,F(PA,sz),pal["accent"] if sum(pal["accent"])<640 else WHITE)
    if label:
        ctext(d,label,640,F(PM,fitF(d,label,PM,44,860)),pal["light"])
    if who is not None:
        girl(d,770+math.sin(t*1.6)*8,1080+math.sin(t*3.1)*8,170,"happy",t,pal,who,"left",u=u)
    pa=spring((u-.35)/.4)
    if pa>0:
        x0,y0=110,1170+(1-pa)*80; x1,y1=470,1290+(1-pa)*80; pul=1+.03*math.sin(t*5)
        RR(d,(x0+8,y0+12,x1+8,y1+12),60,fill=mix(pal["top"],(0,0,0),.5))
        RR(d,(x0-6*pul,y0-4*pul,x1+6*pul,y1+4*pul),60,fill=pal["accent"] if sum(pal["accent"])<640 else CREAM)
        tc=WHITE if sum(pal["accent"])<640 else INK
        ctext(d,"+ Segui",y0+18,F(PB,64),tc,(x0+x1)/2,False)
    k=ease((u-.55)/.5)
    if k>0:
        bob=math.sin(t*7)*14*(1 if k>=1 else 0)
        pts=[(330,1320),(420,1390),(520,1450),(605+bob*.4,1515+bob*.6),(665+bob*.5,1585+bob*.6)]  # fine del nome profilo = pulsante Segui (Marco 10/12)
        n=max(2,int(len(pts)*k+.999)); col=WHITE
        LN(d,[(x+4,y+5) for x,y in pts[:n]],(0,0,0),26)
        arrow(d,pts[:n],col,22,60)
def dm_pill(d,small,big,y,pa,pal,t):
    """Pillola grande 'Scrivimi LIBERA in DM' (sostituisce LINK IN BIO, Marco 10/12)."""
    if pa<=0: return
    yy=y+(1-pa)*140; pul=1+.03*math.sin(t*6); x0,x1=90-10*pul,950+10*pul
    RR(d,(x0+8,yy+14,x1+8,yy+214),70,fill=mix(pal["top"],(0,0,0),.5))
    RR(d,(x0,yy,x1,yy+200),70,fill=CREAM)
    ac=pal["accent"] if sum(pal["accent"])<450 else mix(pal["accent"],INK,.45)  # 12/12: accenti chiari (giallo, menta) scuriti sulla pillola crema
    ctext(d,small,yy+18,F(PM,fitF(d,small,PM,40,780)),mix(INK,(120,100,110),.3),520,False)
    # "Scrivimi LIBERA in DM" con LIBERA in colore accento
    parts=big.split("LIBERA") if "LIBERA" in big else [big]
    sz=fitF(d,big,PB,70,800); f=F(PB,sz); wtot=tw(d,big,f); x=520-wtot/2
    for i,pt in enumerate(parts):
        d.text((x*S,(yy+80)*S),pt,font=f,fill=INK); x+=tw(d,pt,f)
        if i<len(parts)-1: d.text((x*S,(yy+80)*S),"LIBERA",font=f,fill=ac); x+=tw(d,"LIBERA",f)
def art_dm(d,im,cx,cy,t,u,dur,pal,label):
    """Guida in DM al secondo 15 (Marco 10/12): copertina della guida + 'Scrivimi LIBERA in DM'. label = riga piccola."""
    a=spring(u/.6); cover(d,im,pal,540,800+(1-a)*120,440*(.75+.25*a),620*(.75+.25*a),t)
    # aeroplanino che vola verso la pillola
    k=ease((u-.2)/.8); px,py=860-k*160,560+k*640
    if k<1: d.polygon([(x*S,y*S) for x,y in [(px-50,py),(px+50,py-40),(px+15,py+45),(px,py+12)]],fill=WHITE)
    dm_pill(d,label or "e ti mando la guida",DM_BIG,1250,ease((u-.25)/.4),pal,t)
DM_BIG="Scrivimi LIBERA in DM"
def art_old(d,name,cx,cy,t,u,pal):
    c=pal["accent"]
    if name=="clock":
        r=290; EL(d,(cx-r,cy-r,cx+r,cy+r),fill=CREAM,outline=c,width=int(22*S))
        for k in range(12):
            a=k*math.pi/6; LN(d,[(cx+math.sin(a)*(r-50),cy-math.cos(a)*(r-50)),(cx+math.sin(a)*(r-24),cy-math.cos(a)*(r-24))],INK,8)
        a=t*2.4; LN(d,[(cx,cy),(cx+math.sin(a)*220,cy-math.cos(a)*220)],c,14)
        a=a/12; LN(d,[(cx,cy),(cx+math.sin(a)*140,cy-math.cos(a)*140)],INK,18); EL(d,(cx-16,cy-16,cx+16,cy+16),fill=INK)
    elif name=="lock":
        op=ease(u/.9); lift=int(46*op)
        d.arc([(cx-150)*S,(cy-190-lift)*S,(cx+150)*S,(cy+110-lift)*S],180,360,fill=pal["light"],width=44*S)
        RR(d,(cx-230,cy-40,cx+230,cy+340),60,fill=c); EL(d,(cx-34,cy+90,cx+34,cy+158),fill=CREAM); RR(d,(cx-12,cy+140,cx+12,cy+240),8,fill=CREAM)
    elif name=="door":
        RR(d,(cx-220,cy-420,cx+220,cy+420),36,fill=(30,16,24)); op=ease(u/.9); w=440*(1-.72*op)
        if op>.2: RR(d,(cx-220+w,cy-420,cx+220,cy+420),24,fill=(255,238,196))
        RR(d,(cx-220,cy-420,cx-220+w,cy+420),36,fill=c); EL(d,(cx-220+w-80,cy-14,cx-220+w-48,cy+18),fill=CREAM)
    elif name=="heart":
        s=1+.07*math.sin(t*5); pts=[]
        for k in range(200):
            a=k/200*2*math.pi; x=16*math.sin(a)**3; y=13*math.cos(a)-5*math.cos(2*a)-2*math.cos(3*a)-math.cos(4*a)
            pts.append(((cx+x*17*s)*S,(cy-y*17*s)*S))
        d.polygon(pts,fill=c)
    else:
        for k in range(3):
            LN(d,[(80+x,cy+k*100+math.sin(x/70+t*3+k)*44) for x in range(0,921,12)],mix(pal["light"],pal["top"],.25+.25*k),28)
def cover(d,im,pal,cx,cy,w,h,t):
    p=os.path.join(HERE,"..","assets",f"cover-{pal['slug']}.png"); y=cy+math.sin(t*2)*6
    RR(d,(cx-w/2+16,y-h/2+22,cx+w/2+16,y+h/2+22),8,fill=mix(pal["top"],(0,0,0),.45))
    if os.path.exists(p):
        c=Image.open(p).convert("RGB").resize((int(w*S),int(h*S)),Image.LANCZOS); im.paste(c,(int((cx-w/2)*S),int((y-h/2)*S)))
    else: RR(d,(cx-w/2,y-h/2,cx+w/2,y+h/2),22,fill=pal["bot"])
def pill(d,small,big,y,pa,pal,t):
    if pa<=0: return
    yy=y+(1-pa)*140; pul=1+.03*math.sin(t*6)
    x0,x1=110-10*pul,930+10*pul
    RR(d,(x0,yy,x1,yy+170),85,fill=CREAM)
    ctext(d,small,yy+22,F(PM,fitF(d,small,PM,42,740)),INK,520,False); ctext(d,big,yy+74,F(PB,62),pal["accent"] if sum(pal["accent"])<600 else INK,520,False)
# ---------------- testo cinetico
def parse(txt):
    out=[]; on=False
    for w in txt.split(" "):
        st=w.startswith("*"); hl=on or st
        if w.count("*")==1: on=not on if (st or on) else on
        out.append((w.replace("*",""),hl))
    return out
def ktext(d,txt,y,size,col,pal,u,t0,span,first=False):
    words=parse(txt)
    def fs(hl): return size*(1.12 if hl else 1)
    def width(ws_): return sum(tw(d,w,F(PB,fs(h))) for w,h in ws_)+tw(d," ",F(PB,size))*(len(ws_)-1)
    if width(words)>880*1.12 and len(words)>2:   # va a capo invece di rimpicciolire troppo
        lines=[]; cur=[]
        for wd in words:
            if cur and width(cur+[wd])>880: lines.append(cur); cur=[wd]
            else: cur.append(wd)
        lines.append(cur)
    else: lines=[words]
    k=min(1,880/max(1,max(width(l) for l in lines))); size*=k
    sp=tw(d," ",F(PB,size)); idx=0; N=len(words)
    for li,line in enumerate(lines):
        ws=[tw(d,w,F(PB,fs(h))) for w,h in line]; x=520-(sum(ws)+sp*(len(line)-1))/2; yl=y+li*size*1.18
        for (w,hl),wd in zip(line,ws):
            ts=-9 if first else t0+span*idx/max(1,N); a=spring((u-ts)/0.28); idx+=1
            if u>=ts:
                sc=1 if first else (0.7+0.3*a); f=F(PB,fs(hl)*sc); dy=(1-a)*40
                jx=(math.sin(u*48)*5*math.exp(-(u-ts)*3) if hl else 0)
                yy=yl+dy+(size-fs(hl))*0.9+(fs(hl)-fs(hl)*sc)*0.5
                d.text(((x+jx+4)*S,(yy+5)*S),w,font=f,fill=(0,0,0))
                d.text(((x+jx)*S,yy*S),w,font=f,fill=pal["accent"] if hl else col)
            x+=wd+sp
    return y+len(lines)*size*1.18
# ---------------- timeline e scena
DUR=2.4; DUR_CHIUSA=3.8; TR=0.3
def timeline(spec):
    durs=[x.get("dur",spec.get("dur",DUR)) for x in spec["scene"]]+[spec.get("dur_chiusa",DUR_CHIUSA)]
    st=[0.0]
    for x in durs[:-1]: st.append(st[-1]+x)
    return st,durs,sum(durs)
def bio_idx(spec):
    n=len(spec["scene"])
    for i,s in enumerate(spec["scene"]):
        if s.get("bio"): return i
    return n//2
def scene_img(idx,u,t,spec,pal,bgs,n,durs,who):
    if idx<n:
        s=spec["scene"][idx]; kind=s.get("bg",spec.get("bg","grad"))
    else: s={}; kind="spot"
    im=bgs[kind].copy(); d=ImageDraw.Draw(im); dur=durs[idx]
    bg_deco(d,kind,pal,t)
    if idx<n:
        top=s.get("pos","top")=="top"; y1=215 if top else 1180
        sz=s.get("size",82 if idx else 92)
        span=min(1.0,dur*0.32)
        ye=ktext(d,s["l1"],y1,sz,WHITE,pal,u,0.0,span,first=(idx==0))
        if s.get("l2"): ktext(d,s["l2"],ye+6,sz*.92,pal["light"],pal,u,span*.85,span,first=(idx==0))
        art=s.get("art","girl"); pop=spring((u+(0.6 if idx==0 else 0))/0.6); sc=0.6+0.4*pop
        mood=s.get("mood2") if (s.get("mood2") and u>dur*0.5) else s.get("mood","worried")
        bob=math.sin(t*3.1)*10; nerv=(mood in("worried","surprised","cry") or s.get("shake"))
        jit=math.sin(t*50)*(6 if nerv else 0)*(1 if u<dur*.8 else .3); lean=math.sin(t*1.6)*16
        cy=1000 if top else 760; look=s.get("look","cam")
        if art=="girl": girl(d,540+lean+jit,cy-60+bob+(1-sc)*160,230*sc,mood,t,pal,who,look,u=u)
        elif art=="face": girl(d,540+jit,cy+40+bob*.5+(1-sc)*120,330*(0.92+0.08*sc)*(1+0.04*ease(u/dur)),mood,t,pal,who,look,u=u)
        elif art=="girl_phone": girl(d,470+lean*.6+jit,cy-40+bob+(1-sc)*140,210*sc,mood,t,pal,who,"phone",phone_up=True,u=u)
        elif art=="phone" and s.get("label"): art_phonechat(d,540,cy+20+(1-sc)*120,t,u+(2 if idx==0 else 0),dur,pal,s["label"],s.get("step",0.3))
        elif art=="phone": phone_frame(d,540+jit,cy+20+(1-sc)*160,470*sc,860*sc,t)
        elif art=="lockscreen": art_lockscreen(d,540+jit*.6,cy+30+(1-sc)*160,t,u,dur,pal,s.get("label"))
        elif art=="lastseen": art_lastseen(d,540+jit*.5,cy+30+(1-sc)*160,t,u,dur,pal,s.get("label"))
        elif art=="contacts": art_contacts(d,540,cy+30+(1-sc)*160,t,u,dur,pal,s.get("label"))
        elif art=="choice": art_choice(d,540,cy+40,t,u,dur,pal,s.get("label"),s.get("reveal"))
        elif art=="counter": art_counter(d,540,cy+80,t,u,dur,pal,s.get("label"))
        elif art=="bigword": art_bigword(d,540,cy+60,t,u,dur,pal,s.get("label"))
        elif art=="bubbles": art_bubbles(d,(s.get("label") or "ciao").split("|"),u,pal,cy+60,t,s.get("step",0.85))
        elif art=="cta": art_cta(d,540,cy+40,t,u,dur,pal,s.get("label"))
        elif art=="segui": art_segui(d,540,cy,t,u,dur,pal,s.get("label"),who)
        elif art=="dm": art_dm(d,im,540,cy+40,t,u,dur,pal,s.get("label"))
        elif art=="cover": cover(d,im,pal,520+lean*.3,cy-20+(1-sc)*120+bob*.5,380*sc,540*sc,t)
        else: art_old(d,art,540,cy+40+(1-sc)*120,t,u,pal)
        bi=bio_idx(spec)
        if spec.get("bio") and idx in (bi,bi+1):
            pa=ease((u-.15)/.4) if idx==bi else 1-ease((u-(dur-.5))/.45)
            pill(d,spec["bio"],"LINK IN BIO",1360,pa,pal,t)
    else:
        a=spring(u/0.7); ctext(d,spec["guida"],200+(1-ease(u/.35))*30,F(PB,82),WHITE)
        sub=spec.get("sottotitolo",pal["sub"]); ctext(d,sub,315,F(PM,fitF(d,sub,PM,44,860)),pal["light"])
        cover(d,im,pal,520,820+(1-a)*160,470*(0.7+0.3*a),670*(0.7+0.3*a),t)
        dm_pill(d,spec.get("chiusa","e ti mando la guida"),DM_BIG,1250,ease(u/.4),pal,t)
    return im
def render(i,spec,pal,bgs,n,starts,durs,who):
    t=i/FPS; idx=max(k for k in range(n+1) if t>=starts[k]-1e-9); u=t-starts[idx]
    im=scene_img(idx,u,t,spec,pal,bgs,n,durs,who)
    s=spec["scene"][idx] if idx<n else {}
    if idx>0 and u<TR:
        tr=s.get("tr",["slide","punch","slide","flash"][idx%4]); e=ease(u/TR)
        if tr=="slide":
            prev=scene_img(idx-1,durs[idx-1]+u,t,spec,pal,bgs,n,durs,who); dr=1 if idx%2 else -1
            cv=bgs["grad"].copy(); cv.paste(prev,(int(-dr*W*S*e),0)); cv.paste(im,(int(dr*W*S*(1-e)),0)); im=cv
        elif tr=="flash":
            im=Image.blend(im,Image.new("RGB",im.size,WHITE),max(0,1-e)*0.55)
    cam=s.get("cam",["push","pull","pan","push"][idx%4] if idx<n else "push"); f=u/durs[idx]
    z={"push":1.0+0.07*f,"pull":1.07-0.07*f,"pan":1.05,"punch":1.0+0.06*f}.get(cam,1.03)
    punch=0.09 if (cam=="punch" or s.get("tr")=="punch" or (idx%4==1 and "tr" not in s)) else 0.05
    if idx==0: punch=0.0
    z+=punch*math.exp(-u*7)
    cw,ch=W*S/z,H*S/z; px=(1 if idx%2 else -1)*24*S*(f-.5) if cam=="pan" else 0
    x0=(W*S-cw)/2+px; y0=(H*S-ch)/2
    return im.crop((int(x0),int(y0),int(x0+cw),int(y0+ch))).resize((W,H),Image.LANCZOS)
# ---------------- audio
SR=44100
def music(dur,spec,starts):
    m=spec.get("musica",{}); bpm=m.get("bpm",92); root=m.get("root",220.0); beat=60/bpm; bar=beat*4
    sv=next((starts[i] for i,s in enumerate(spec["scene"]) if s.get("svolta")),dur*.6)
    semis=lambda r,ch:[r*2**(x/12) for x in ch]
    tens=[(0,3,7),(-4,0,3),(-2,2,5),(-5,-1,2)]    # i VI VII v (minore, sospeso)
    lum=[(3,7,10),(-2,2,5),(0,3,7),(-4,0,3)]      # III VII i VI -> piu' luminoso
    lum=[(0,4,7),(-5,-1,2),(-3,0,4),(-7,-3,0)]    # I V vi IV (maggiore, relativo)
    n=int(SR*dur); t=np.arange(n)/SR; out=np.zeros(n)
    for i in range(int(dur/bar)+2):
        t0=i*bar
        if t0>=dur: break
        bright=t0>=sv-0.01; ch=semis(root*(1.19 if bright else 1),(lum if bright else tens)[i%4])
        for f in ch:
            msk=(t>=t0)&(t<t0+bar+.4); x=np.clip((t[msk]-t0)/.5,0,1)*np.clip((t0+bar+.4-t[msk])/.5,0,1)
            out[msk]+=0.03*(np.sin(2*np.pi*f*t[msk])+.3*np.sin(2*np.pi*f*2.003*t[msk]))*x
        pat=(0,1,2,1,0,2,1,2) if bright else (0,2,1,2)
        steps=8 if bright else 4
        for k in range(steps):
            f=ch[pat[k%len(pat)]]*(2 if bright else 1); ts=t0+k*bar/steps
            if ts>=dur: break
            L=int(.45*SR); j=int(ts*SR); e=min(n,j+L); tt=np.arange(e-j)/SR
            out[j:e]+=0.06*(np.sin(2*np.pi*f*tt)+.2*np.sin(2*np.pi*3*f*tt))*np.exp(-tt*8)*np.minimum(tt/.004,1)
        if m.get("heartbeat",True) and not bright:
            for k in range(4):
                for off,amp in ((0,1),(0.22,.6)):
                    ts=t0+k*beat+off; j=int(ts*SR)
                    if j>=n: continue
                    L=int(.18*SR); e=min(n,j+L); tt=np.arange(e-j)/SR
                    out[j:e]+=0.16*amp*np.sin(2*np.pi*(55+40*np.exp(-tt*30))*tt)*np.exp(-tt*22)
        elif bright:
            for k in range(4):
                j=int((t0+k*beat)*SR); L=int(.08*SR); e=min(n,j+L); tt=np.arange(e-j)/SR
                if j<n: out[j:e]+=0.03*np.random.RandomState(k).randn(e-j)*np.exp(-tt*60)
    out*=np.minimum(1,t/0.6)*np.minimum(1,(dur-t)/1.2)
    for i,s in enumerate(spec["scene"]):   # musica che si abbassa nell'intermezzo Segui (Marco 10/12)
        if s.get("art")=="segui" or s.get("music_low"):
            a=starts[i]; b=a+s.get("dur",DUR); env=np.clip(np.minimum(t-a+.3,b+.3-t)/.3,0,1); out*=1-0.6*env
    return out/max(1e-9,np.max(np.abs(out)))*0.6
def sfx(dur,spec,starts,durs,pops):
    n=int(SR*dur); out=np.zeros(n); rs=np.random.RandomState(7)
    def add(ts,x,g):
        j=int(ts*SR)
        if j<0 or j>=n: return
        e=min(n,j+len(x)); out[j:e]+=g*x[:e-j]
    def whoosh():
        L=int(.35*SR); tt=np.arange(L)/SR; x=rs.randn(L); x=np.convolve(x,np.ones(12)/12,"same")
        return x*np.sin(np.pi*tt/.35)**2
    def pop(f=880):
        L=int(.09*SR); tt=np.arange(L)/SR; return np.sin(2*np.pi*f*tt*(1+tt*8))*np.exp(-tt*45)
    def ding(f=1320):
        L=int(.6*SR); tt=np.arange(L)/SR; return (np.sin(2*np.pi*f*tt)+.5*np.sin(2*np.pi*f*1.5*tt))*np.exp(-tt*6)
    def boom():
        L=int(.5*SR); tt=np.arange(L)/SR; return np.sin(2*np.pi*(45+80*np.exp(-tt*12))*tt)*np.exp(-tt*6)
    def chime():
        L=int(1.4*SR); tt=np.arange(L)/SR; return sum(np.sin(2*np.pi*f*tt)*np.exp(-tt*(2.5+i)) for i,f in enumerate((523.25,659.25,783.99,1046.5)))/3
    add(0.0,boom(),0.55)
    for i,s in enumerate(spec["scene"]):
        st=starts[i]; d=durs[i]
        if i>0: add(st-0.12,whoosh(),0.10)
        a=s.get("art")
        if a=="lockscreen": add(st+d*.35,ding(),0.22)
        if a=="bubbles":
            for k,l in enumerate((s.get("label") or "").split("|")): add(st+0.25+k*s.get("step",.85),pop(1200 if l.startswith(">") else 900),0.22)
        if a=="counter":
            N=int((s.get("label") or "7").split("|")[0])
            lb=(s.get("label") or "7").split("|"); s0=int(lb[2]) if len(lb)>2 else 1; span=min(d*.6,1.0); st_=max(1,N-s0+1)
            for j in range(st_): add(st+.05+j*span/st_,pop(1500),0.16)
        if a=="contacts": add(st+d*.42,whoosh(),0.16); add(st+d*.6,ding(990),0.14)
        if a=="segui": add(st+.4,pop(1046),0.22); add(st+.6,whoosh(),0.10)
        if a=="dm": add(st+.3,whoosh(),0.12); add(st+.7,pop(784),0.22)
        if a=="cta": add(st+.1,pop(880),0.25); add(st+.6,pop(1100),0.25); add(st+1.1,pop(1320),0.25)
        if a=="choice" and s.get("reveal"): add(st+d*.62,ding(1568),0.2)
        if s.get("svolta"): add(st,chime(),0.30)
        if s.get("bio") or (i==bio_idx(spec) and spec.get("bio")): add(st+.15,pop(660),0.25)
    add(starts[-1],chime(),0.22)
    for ts in pops: add(ts,pop(1000),0.08)
    return out
def voice(spec,dur,starts,durs):
    import tts, tts_piper
    v=np.zeros(int(SR*dur)); prev=0.0; n=len(spec["scene"]); warn=[]
    items=[(s.get("say") or (s["l1"]+" "+s.get("l2","")).replace("*",""),starts[i],starts[i]+durs[i]+0.5) for i,s in enumerate(spec["scene"])]
    items.append((spec.get("say_chiusa") or spec.get("chiusa","Segui per il prossimo"),starts[n]+0.1,dur-0.25))
    for k,(txt,t0,tend) in enumerate(items):
        st=max(t0+(0.0 if k==0 else 0.08),prev+0.08); vo=spec.get("voce","paola")
        x,r,L=(tts_piper.speak(txt,max(0.5,tend-st),maxspeed=min(1.2,spec.get("maxspeed",1.2)),speed=min(spec.get("speed",1.15),spec.get("maxspeed",1.2))) if vo=="paola" else tts.speak(txt,max(0.5,tend-st),maxspeed=1.25,voice=vo))
        if L>tend-st+0.01: warn.append(f"ATTENZIONE voce piu lunga del tempo disponibile: {L:.2f} > {tend-st:.2f} | {txt}")
        m=int(len(x)*SR/r); x=np.interp(np.linspace(0,len(x)-1,m),np.arange(len(x)),x)
        i=int(st*SR); j=min(len(v),i+m); v[i:j]+=x[:j-i]; prev=st+L
    for w in warn: print(w)
    return v/max(1e-9,np.max(np.abs(v)))*0.95
def wavw(p,x):
    import scipy.io.wavfile as wav; wav.write(p,SR,(np.clip(x,-1,1)*32767).astype(np.int16))
def main(sp,out,withvoice,frames=None):
    spec=json.load(open(sp)); g=GUIDE.get(spec["guida"],GUIDE["Libera di Amare"]); pal=dict(g)
    for k,v in spec.get("palette",{}).items(): pal[k]=tuple(v)
    who=char_cfg(spec); n=len(spec["scene"]); starts,durs,dur=timeline(spec)
    kinds=set(s.get("bg",spec.get("bg","grad")) for s in spec["scene"])|{"grad","spot"}
    bgs={k:bg_make(k,pal) for k in kinds}
    if frames:
        base=os.path.splitext(out)[0]
        for ts in frames: render(int(ts*FPS),spec,pal,bgs,n,starts,durs,who).save(f"{base}_{ts:05.1f}.png")
        print("frames ok"); return
    tmp=tempfile.mkdtemp(); total=int(dur*FPS)
    ff=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-c:v","libx264","-preset","veryfast","-crf","19","-pix_fmt","yuv420p",f"{tmp}/v.mp4"],stdin=subprocess.PIPE)
    for i in range(total): ff.stdin.write(render(i,spec,pal,bgs,n,starts,durs,who).tobytes())
    ff.stdin.close(); ff.wait()
    pops=[]  # pop sulle parole chiave (approssimato all'inizio delle scene con *)
    for i,s in enumerate(spec["scene"]):
        if "*" in s.get("l1","")+s.get("l2",""): pops.append(starts[i]+0.35)
    wavw(f"{tmp}/m.wav",music(dur,spec,starts)); wavw(f"{tmp}/s.wav",sfx(dur,spec,starts,durs,pops))
    if withvoice:
        sys.path.insert(0,HERE); wavw(f"{tmp}/vo.wav",voice(spec,dur,starts,durs))
        fc=("[1:a]volume=0.30[m0];[3:a]asplit=2[vk][vv];[m0][vk]sidechaincompress=threshold=0.02:ratio=10:attack=15:release=350[md];"
            "[2:a]volume=0.55[sx];[md][sx][vv]amix=inputs=3:duration=first:normalize=0:weights=1 1 1,alimiter=limit=0.95,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[a]")
        ins=["-i",f"{tmp}/m.wav","-i",f"{tmp}/s.wav","-i",f"{tmp}/vo.wav"]
    else:
        fc="[1:a]volume=0.5[m];[2:a]volume=0.6[sx];[m][sx]amix=inputs=2:duration=first:normalize=0[a]"; ins=["-i",f"{tmp}/m.wav","-i",f"{tmp}/s.wav"]
    subprocess.run(["ffmpeg","-y","-loglevel","error","-i",f"{tmp}/v.mp4"]+ins+["-filter_complex",fc,"-map","0:v","-map","[a]","-c:v","copy","-c:a","aac","-b:a","160k","-shortest","-movflags","+faststart",out],check=True)
    print("ok",out,round(dur,2),"s")
if __name__=="__main__":
    a=[x for x in sys.argv[1:] if not x.startswith("--")]
    fr=None
    if "--frames" in sys.argv: fr=[float(x) for x in sys.argv[sys.argv.index("--frames")+1].split(",")]; a=[x for x in a if x!=sys.argv[sys.argv.index("--frames")+1]]
    main(a[0],a[1],"--voice" in sys.argv,fr)
