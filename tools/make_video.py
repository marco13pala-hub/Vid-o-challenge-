#!/usr/bin/env python3
"""Reel verticale 1080x1920 con musica e, con --voice, voce italiana sintetica (tools/tts.py), nello stile grafico delle guide (sfondo sfumato con cerchi sfocati,
titolo in alto Poppins, personaggio piatto, pulsante bianco "LINK IN BIO", copertina della guida in chiusura).
Uso: python3 tools/make_video.py spec.json out.mp4 [--voice]
Voce: per ogni scena legge "say" (se manca: l1 + l2); per la chiusa legge "say_chiusa" (se manca: chiusa).
spec.json:
 {"guida":"Libera di Amare|Libera da Lui|Libera di Andare",
  "scene":[{"l1":"riga bianca","l2":"riga colorata","art":"girl|girl_phone|phone|clock|lock|door|heart|wave",
            "mood":"worried|surprised|sad|happy|calm","label":"testo nel cerchio/schermo, senza frecce o simboli speciali; a capo con |","kind":"profile|chat"}],
  "bio":"motivo breve del link (es. Smetti di grattare)",   # pulsante bianco "<motivo> / LINK IN BIO" a meta video
  "sottotitolo":"Esercizi e un piano di 30 giorni",          # sotto il titolo nella chiusa
  "chiusa":"Commenta SI se ti ritrovi"}                      # CTA finale (commenta / mi piace / segui)
Ogni scena dura 3.2 s (campo opzionale "dur" per scena o nello spec), chiusa 3.8 s: 8 scene = 29.4 s, 10 scene = 35.8 s.
Movimento: testo parola per parola con rimbalzo, personaggio che respira/ondeggia/trema se preoccupata, entrata con scatto elastico, stacchi a scorrimento alternati, camera con zoom lento e colpo di zoom a ogni scena, bokeh in parallasse.
Campi extra scena: "mood2" (cambia espressione a meta scena), "shake":true (vibra), art "bubbles" (label = messaggi separati da | che appaiono uno alla volta).
Copertina vera: se esiste assets/cover-<slug>.png (slug: amare, da-lui, andare) viene usata, altrimenti ne disegna una."""
import json, math, os, subprocess, sys, tempfile
import numpy as np
from PIL import Image, ImageDraw, ImageFont
W,H,FPS,S=1080,1920,30,2
SC=2.5
HERE=os.path.dirname(os.path.abspath(__file__)); FD=os.path.join(HERE,"..","fonts")
def fp(n):
    for p in (os.path.join(FD,n),"/usr/share/fonts/truetype/google-fonts/"+n):
        if os.path.exists(p): return p
    return "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
PB,PM=fp("Poppins-Bold.ttf"),fp("Poppins-Medium.ttf")
def F(p,s): return ImageFont.truetype(p,int(s*S))
PAL={"Libera di Amare":dict(top=(70,20,34),bot=(142,50,64),body=(228,110,124),light=(255,205,212),slug="amare",sub="Come smettere di essere gelosi"),
     "Libera da Lui":dict(top=(14,26,66),bot=(44,84,156),body=(104,148,232),light=(196,218,255),slug="da-lui",sub="Come dimenticare l'ex"),
     "Libera di Andare":dict(top=(84,38,16),bot=(152,78,36),body=(236,158,92),light=(250,222,184),slug="andare",sub="Come smettere di dipendere")}
SKIN=(246,202,172); HAIR=(62,30,28); WHITE=(255,255,255); CREAM=(255,246,240); INK=(52,22,30)
def ease(t): t=max(0.0,min(1.0,t)); return t*t*(3-2*t)
def mix(a,b,k): return tuple(int(a[i]+(b[i]-a[i])*k) for i in range(3))
def gradient(pal):
    y=np.linspace(0,1,H*S)[:,None,None]; top=np.array(pal["top"])[None,None,:]; bot=np.array(pal["bot"])[None,None,:]
    arr=(top+(bot-top)*y).astype(np.uint8); arr=np.repeat(arr,W*S,axis=1); return Image.fromarray(arr)
BOK=[(120,300,150),(930,480,110),(300,820,90),(860,1180,170),(180,1380,120),(560,1620,100),(980,1750,90),(60,1000,70),(700,240,80),(420,1500,60),(820,700,60),(250,120,60)]
def RR(d,b,r,**k): d.rounded_rectangle([v*S for v in b],r*S,**k)
def EL(d,b,**k): d.ellipse([v*S for v in b],**k)
def fit(d,txt,p,size,maxw=960):
    s=size
    while s>30 and d.textlength(txt,font=F(p,s))>maxw*S: s-=2
    return F(p,s)
def ctext(d,txt,y,font,fill,cx=540):
    w=d.textlength(txt,font=font); d.text((cx*S-w/2,y*S),txt,font=font,fill=fill)
def face(d,cx,cy,r,mood,t):
    EL(d,(cx-r,cy-r,cx+r,cy+r),fill=SKIN)
    EL(d,(cx-r*1.02,cy-r*1.08,cx+r*1.02,cy-r*0.05),fill=HAIR)            # frangia
    d.pieslice([(cx-r*1.02)*S,(cy-r*1.08)*S,(cx+r*1.02)*S,(cy+r*0.9)*S],180,360,fill=HAIR)
    EL(d,(cx-r*0.82,cy-r*0.55,cx+r*0.82,cy+r*0.98),fill=SKIN)
    d.pieslice([(cx-r*1.02)*S,(cy-r*1.08)*S,(cx+r*1.02)*S,(cy+r*0.62)*S],180,360,fill=HAIR)
    ex=r*0.38; ey=cy+r*0.12; blink=(int(t*10)%37==0)
    for sg in (-1,1):
        x=cx+sg*ex
        if mood in("happy","calm") or blink:
            d.arc([(x-r*.13)*S,(ey-r*.08)*S,(x+r*.13)*S,(ey+r*.16)*S],200,340,fill=INK,width=int(r*.05*S))
        else: EL(d,(x-r*.07,ey-r*.1,x+r*.07,ey+r*.1),fill=INK)
        EL(d,(x+sg*r*.22-r*.12,ey+r*.28,x+sg*r*.22+r*.12,ey+r*.42),fill=(244,140,150))
        if mood in("worried","sad"):
            d.line([(x-sg*r*.12)*S,(ey-r*(.3 if sg<0 else .22))*S,(x+sg*r*.14)*S,(ey-r*(.22 if sg<0 else .3))*S],fill=INK,width=int(r*.04*S))
    my=cy+r*.5
    if mood in("happy","calm"): d.arc([(cx-r*.2)*S,(my-r*.14)*S,(cx+r*.2)*S,(my+r*.16)*S],20,160,fill=(206,92,98),width=int(r*.06*S))
    elif mood=="surprised": EL(d,(cx-r*.06,my-r*.02,cx+r*.06,my+r*.12),fill=(206,92,98))
    else: d.arc([(cx-r*.16)*S,(my-r*.02)*S,(cx+r*.16)*S,(my+r*.22)*S],200,340,fill=(206,92,98),width=int(r*.05*S))
def girl(d,cx,cy,r,mood,t,pal,label=None,hearts=False):
    w=r*1.55
    RR(d,(cx-w,cy+r*.95,cx+w,cy+r*.95+r*1.75),r*.8,fill=pal["body"])
    RR(d,(cx-r*.22,cy+r*.7,cx+r*.22,cy+r*1.2),r*.1,fill=SKIN)
    RR(d,(cx-r*1.08,cy-r*.9,cx+r*1.08,cy+r*.95),r*.55,fill=HAIR)
    face(d,cx,cy,r,mood,t)
    if label:
        rr=r*.78; yy=cy+r*1.95
        EL(d,(cx-rr,yy-rr,cx+rr,yy+rr),outline=(255,235,236),width=int(6*S))
        a=t*2.0; EL(d,(cx+math.sin(a)*rr-12,yy-math.cos(a)*rr-12,cx+math.sin(a)*rr+12,yy-math.cos(a)*rr+12),fill=WHITE)
        parts=label.split("|"); f=F(PM,max(26,int(r*.16)))
        for i,p in enumerate(parts): ctext(d,p,yy-14*len(parts)+i*34,f,WHITE,cx)
    if hearts:
        for k in range(7):
            ph=(t*.35+k/7)%1; x=cx+math.sin(k*2.1)*r*1.9; y=cy+r*1.5-ph*r*3.2
            s=14+8*math.sin(k)
            EL(d,(x-s,y-s,x+s*.1,y+s),fill=pal["light"]); EL(d,(x-s*.1,y-s,x+s,y+s),fill=pal["light"])
def phone(d,cx,cy,w,h,t,pal,label,kind):
    y0=cy-h/2+math.sin(t*2.4)*6
    RR(d,(cx-w/2,y0,cx+w/2,y0+h),w*.13,fill=(24,18,26))
    RR(d,(cx-w/2+14,y0+14,cx+w/2-14,y0+h-14),w*.1,fill=(250,240,242))
    RR(d,(cx-w*.16,y0+26,cx+w*.16,y0+50),12,fill=(24,18,26))
    if kind=="profile":
        EL(d,(cx-w*.14,y0+h*.1,cx+w*.14,y0+h*.1+w*.28),fill=(106,134,196)); EL(d,(cx-w*.06,y0+h*.12,cx+w*.06,y0+h*.12+w*.12),fill=WHITE)
        ctext(d,label or "il suo profilo",y0+h*.1+w*.31,F(PB,max(24,int(w*.075))),INK,cx)
        cols=[(190,214,238),(244,200,170),(180,226,180)]
        for i in range(9):
            gx=cx-w*.36+(i%3)*w*.25; gy=y0+h*.34+(i//3)*w*.25
            RR(d,(gx,gy,gx+w*.22,gy+w*.22),10,fill=cols[(i+i//3)%3])
    else:
        ctext(d,label or "IL SUO TELEFONO",y0+h*.08,F(PB,max(22,int(w*.06))),INK,cx)
        for i in range(4):
            yy=y0+h*.18+i*h*.16; hl=(i==1 and int(t*2)%2==0)
            RR(d,(cx-w*.38,yy,cx+w*.38,yy+h*.11),18,fill=(250,206,214) if hl else (232,226,228))
            RR(d,(cx-w*.3,yy+h*.04,cx+w*.1,yy+h*.05),6,fill=(190,176,180))
        rr=w*.12; yy=y0+h*.18+h*.16+h*.055
        EL(d,(cx-rr,yy-rr,cx+rr,yy+rr),outline=INK,width=int(5*S))
def prop(d,name,cx,cy,t,u,pal):
    c=pal["body"]
    if name=="clock":
        r=300; EL(d,(cx-r,cy-r,cx+r,cy+r),fill=CREAM,outline=c,width=int(22*S))
        for k in range(12):
            a=k*math.pi/6; d.line([(cx+math.sin(a)*(r-50))*S,(cy-math.cos(a)*(r-50))*S,(cx+math.sin(a)*(r-24))*S,(cy-math.cos(a)*(r-24))*S],fill=INK,width=8*S)
        a=t*2.4; d.line([cx*S,cy*S,(cx+math.sin(a)*220)*S,(cy-math.cos(a)*220)*S],fill=c,width=14*S)
        a=a/12; d.line([cx*S,cy*S,(cx+math.sin(a)*140)*S,(cy-math.cos(a)*140)*S],fill=INK,width=18*S); EL(d,(cx-16,cy-16,cx+16,cy+16),fill=INK)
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
        for k in range(240):
            a=k/240*2*math.pi; x=16*math.sin(a)**3; y=13*math.cos(a)-5*math.cos(2*a)-2*math.cos(3*a)-math.cos(4*a)
            pts.append(((cx+x*17*s)*S,(cy-y*17*s)*S))
        d.polygon(pts,fill=c)
    else:
        for k in range(3):
            pts=[((80+x)*S,(cy+k*100+math.sin(x/70+t*3+k)*44)*S) for x in range(0,921,10)]
            d.line(pts,fill=mix(pal["light"],pal["top"],.25+.25*k),width=28*S)
def cover(d,im,pal,cx,cy,w,h,guida,t):
    p=os.path.join(HERE,"..","assets",f"cover-{pal['slug']}.png")
    y=cy+math.sin(t*2)*6
    if os.path.exists(p):
        RR(d,(cx-w/2+16,y-h/2+22,cx+w/2+16,y+h/2+22),8,fill=mix(pal["top"],(0,0,0),.45))
        c=Image.open(p).convert("RGB"); c=c.resize((int(w*S),int(h*S)),Image.LANCZOS); im.paste(c,(int((cx-w/2)*S),int((y-h/2)*S))); return
    RR(d,(cx-w/2+14,y-h/2+18,cx+w/2+14,y+h/2+18),22,fill=mix(pal["top"],(0,0,0),.4))
    RR(d,(cx-w/2,y-h/2,cx+w/2,y+h/2),22,fill=mix(pal["top"],pal["bot"],.15))
    RR(d,(cx-w/2+22,y-h/2+22,cx+w/2-22,y+h/2-22),12,outline=pal["light"],width=int(2.5*S))
    ix,iy=cx,y-h*.22
    d.arc([(ix-52)*S,(iy-110)*S,(ix+52)*S,(iy+10)*S],180,360,fill=pal["light"],width=10*S)
    pts=[]
    for k in range(120):
        a=k/120*2*math.pi; hx=16*math.sin(a)**3; hy=13*math.cos(a)-5*math.cos(2*a)-2*math.cos(3*a)-math.cos(4*a)
        pts.append(((ix+hx*5.2)*S,(iy+30-hy*5.2)*S))
    d.polygon(pts,fill=pal["light"])
    words=guida.upper().split(" "); a,b=words[0],(" ".join(words[1:]))
    ctext(d,a,y+h*.02,F(PB,int(w*.085)),WHITE,cx); ctext(d,b,y+h*.02+w*.11,F(PM,int(w*.075)),pal["light"],cx)
    RR(d,(cx-w*.3,y+h*.3,cx+w*.3,y+h*.3+3),2,fill=pal["light"])
    ctext(d,"LA GUIDA COMPLETA",y+h*.34,F(PM,int(w*.036)),pal["light"],cx)
def pill(d,small,big,y,pa):
    yy=y+int((1-pa)*160)
    RR(d,(70,yy,1010,yy+180),90,fill=CREAM)
    ctext(d,small,yy+24,fit(d,small,PM,46,820),INK); ctext(d,big,yy+80,F(PB,60),INK)
DUR=3.2; DUR_CHIUSA=3.8; TR=0.32
def timeline(spec):
    durs=[x.get("dur",spec.get("dur",DUR)) for x in spec["scene"]]+[spec.get("dur_chiusa",DUR_CHIUSA)]
    starts=[0.0]
    for x in durs[:-1]: starts.append(starts[-1]+x)
    return starts,durs,sum(durs)
def spring(x):
    x=max(0.0,min(1.0,x)); return 1-math.exp(-6*x)*math.cos(9*x)
def ktext(d,txt,y,font,fill,u,t0,span,bgc):
    words=txt.split(" "); sp=d.textlength(" ",font=font); ws=[d.textlength(w,font=font) for w in words]
    x=540*S-(sum(ws)+sp*(len(words)-1))/2
    for k,(w,wd) in enumerate(zip(words,ws)):
        ts=t0+span*k/max(1,len(words)); a=spring((u-ts)/0.28); al=min(1,max(0,(u-ts)/0.12))
        if al>0.03: d.text((x,(y+(1-a)*44)*S),w,font=font,fill=mix(mix(bgc[0],bgc[1],min(1,y/H)),fill,al))
        x+=wd+sp
def bubbles(d,lines,u,pal,cy):
    for k,l in enumerate(lines):
        a=spring((u-(0.35+k*0.75))/0.4)
        if a<=0.01: continue
        left=(k%2==0); f=F(PM,52); w=d.textlength(l,font=f)/S+80; h=110*min(1.1,a)
        x0=110 if left else 970-w; y0=cy-300+k*190+(1-a)*40
        RR(d,(x0,y0,x0+w*min(1,a),y0+h),55,fill=CREAM if left else pal["light"])
        if a>.85: d.text(((x0+40)*S,(y0+26)*S),l,font=f,fill=INK)
def scene_img(idx,u,t,spec,pal,bg,n,durs):
    im=bg.copy(); d=ImageDraw.Draw(im); dur=durs[idx]
    for k,(x,y,r) in enumerate(BOK):
        yy=(y-t*14*(1+k%3*.3))%(H+300)-100; xx=x+math.sin(t*.5+k)*20
        col=mix(mix(pal["top"],pal["bot"],min(1,max(0,yy/H))),(255,255,255),.1)
        EL(d,(xx-r,yy-r,xx+r,yy+r),fill=col)
    if idx<n:
        s=spec["scene"][idx]; bgc=(pal["top"],pal["bot"])
        span=min(0.9,dur*0.28)
        ktext(d,s["l1"],225,fit(d,s["l1"],PB,76),WHITE,u,0.05,span,bgc)
        if s.get("l2"): ktext(d,s["l2"],325,fit(d,s["l2"],PB,76),pal["light"],u,0.05+span*0.9,span,bgc)
        art=s.get("art","girl"); pop=spring(u/0.65); sc=0.55+0.45*pop
        mood=s.get("mood2") if (s.get("mood2") and u>dur*0.55) else s.get("mood","worried")
        bob=math.sin(t*3.1)*10; nerv=(mood in("worried","surprised") or s.get("shake"))
        jit=math.sin(t*55)*(5 if nerv else 0)*(1 if u<dur*0.8 else 0.3); lean=math.sin(t*1.6)*18
        if art=="girl": girl(d,540+lean+jit,930+bob+(1-sc)*160,240*sc*(1+.012*math.sin(t*3.1+1)),mood,t,pal,s.get("label"),mood in("happy","calm"))
        elif art=="girl_phone": girl(d,300+lean*.6,1180+bob+(1-sc)*120,150*sc,mood,t,pal,None,False); phone(d,690+jit*1.5,1010+(1-sc)*160,400*sc,780*sc,t,pal,s.get("label"),s.get("kind","chat"))
        elif art=="phone": phone(d,540+jit*2.2,1010+(1-sc)*160,470*sc,900*sc,t,pal,s.get("label"),s.get("kind","profile"))
        elif art=="bubbles": bubbles(d,(s.get("label") or "ciao").split("|"),u,pal,1010)
        else: prop(d,art,540,1020+(1-sc)*120,t,u,pal)
        if spec.get("bio") and idx in (n//2,n//2+1 if n>=5 else n//2):
            pa=ease((u-.2)/.45) if idx==n//2 else 1-ease((u-(dur-.6))/.5); pill(d,spec["bio"],"LINK IN BIO",1650,max(0,pa))
    else:
        a=spring(u/0.7); ctext(d,spec["guida"],205+(1-ease(u/.35))*30,F(PB,80),WHITE); ctext(d,spec.get("sottotitolo",pal["sub"]),325,fit(d,spec.get("sottotitolo",pal["sub"]),PM,44),pal["light"])
        cover(d,im,pal,540,880+(1-a)*160,520*(0.7+0.3*a),740*(0.7+0.3*a),spec["guida"],t)
        pill(d,spec.get("chiusa","Commenta e segui"),"LINK IN BIO",1650,ease(u/.4))
    return im
def render(i,spec,pal,bg,n,starts,durs):
    t=i/FPS; idx=max(k for k in range(n+1) if t>=starts[k]-1e-9); u=t-starts[idx]
    im=scene_img(idx,u,t,spec,pal,bg,n,durs)
    if idx>0 and u<TR:
        prev=scene_img(idx-1,durs[idx-1]+u,t,spec,pal,bg,n,durs); e=ease(u/TR); dr=1 if idx%2 else -1
        cv=bg.copy(); cv.paste(prev,(int(-dr*W*S*e),0)); cv.paste(im,(int(dr*W*S*(1-e)),0)); im=cv
    f=u/durs[idx]; z=(1.0+0.045*f if idx%2==0 else 1.045-0.045*f)+0.055*math.exp(-u*7)
    cw,ch=W*S/z,H*S/z; x0=(W*S-cw)/2+(1 if idx%2 else -1)*14*S*(f-.5); y0=(H*S-ch)/2
    return im.crop((int(x0),int(y0),int(x0+cw),int(y0+ch))).resize((W,H),Image.LANCZOS)
def music(dur,path,guida="Libera di Amare"):
    """Musichetta originale: pad caldo + arpeggio morbido (pluck) su 4 accordi; tonalita/tempo variano per guida. Sempre a volume basso sotto la voce."""
    import scipy.io.wavfile as wav
    sr=44100; n=int(sr*dur); t=np.arange(n)/sr; out=np.zeros(n)
    cfg={"Libera di Amare":(96,[(220.0,261.63,329.63),(174.61,220.0,261.63),(261.63,329.63,392.0),(196.0,246.94,293.66)]),
         "Libera da Lui":(84,[(196.0,246.94,293.66),(164.81,196.0,246.94),(220.0,261.63,329.63),(174.61,220.0,261.63)]),
         "Libera di Andare":(104,[(261.63,329.63,392.0),(220.0,261.63,329.63),(174.61,220.0,261.63),(196.0,246.94,293.66)])}
    bpm,ch=cfg.get(guida,cfg["Libera di Amare"]); beat=60.0/bpm; bar=beat*4
    for i in range(int(dur/bar)+1):
        c=ch[i%4]; t0=i*bar
        for f in c:  # pad
            m=(t>=t0)&(t<t0+bar+.4); x=np.clip((t[m]-t0)/.6,0,1)*np.clip((t0+bar+.4-t[m])/.6,0,1)
            out[m]+=0.035*np.sin(2*np.pi*f*t[m])*x
        for k in range(8):  # arpeggio ad ottavi
            f=c[(0,1,2,1,0,2,1,2)[k]]*2; ts=t0+k*beat/2
            if ts>=dur: break
            L=int(.5*sr); j=int(ts*sr); e=min(n,j+L); tt=np.arange(e-j)/sr
            out[j:e]+=0.07*(np.sin(2*np.pi*f*tt)+.25*np.sin(2*np.pi*2*f*tt))*np.exp(-tt*7)*np.minimum(tt/.004,1)
    out*=np.minimum(1,t/1.0)*np.minimum(1,(dur-t)/1.0)
    out/=max(1e-9,np.max(np.abs(out)))/0.6
    wav.write(path,sr,(out*32767).astype(np.int16))
def voice(spec,dur,path):
    import scipy.io.wavfile as wav, tts_piper as tts
    sr=44100; n=len(spec["scene"]); v=np.zeros(int(sr*dur)); prev=0.0; starts,durs,_=timeline(spec)
    items=[(s.get("say") or (s["l1"]+" "+s.get("l2","")),starts[i],starts[i]+durs[i]+0.6) for i,s in enumerate(spec["scene"])]
    items.append((spec.get("say_chiusa") or spec.get("chiusa","Commenta e segui"),starts[n],dur-0.3))
    for txt,t0,tend in items:
        st=max(t0+0.1,prev+0.1); x,r,L=tts.speak(txt,max(0.5,tend-st))
        if L>tend-st+0.01: print("ATTENZIONE voce piu lunga del tempo disponibile:",round(L,2),">",round(tend-st,2),txt)
        m=int(len(x)*sr/r); x=np.interp(np.linspace(0,len(x)-1,m),np.arange(len(x)),x)
        i=int(st*sr); j=min(len(v),i+m); v[i:j]+=x[:j-i]; prev=st+L
    v=v/max(1e-9,np.max(np.abs(v)))*0.95; wav.write(path,sr,(v*32767).astype(np.int16))
def main(sp,out,withvoice=False):
    spec=json.load(open(sp)); pal=PAL.get(spec["guida"],PAL["Libera di Amare"]); n=len(spec["scene"])
    starts,durs,dur=timeline(spec); total=int(dur*FPS); tmp=tempfile.mkdtemp(); bg=gradient(pal)
    for i in range(total): render(i,spec,pal,bg,n,starts,durs).save(f"{tmp}/{i:05d}.png")
    music(dur,f"{tmp}/m.wav",spec.get("guida","Libera di Amare")); ain=["-i",f"{tmp}/m.wav"]; af=[]
    if withvoice:
        sys.path.insert(0,HERE); voice(spec,dur,f"{tmp}/v.wav"); ain=["-i",f"{tmp}/m.wav","-i",f"{tmp}/v.wav"]
        af=["-filter_complex","[1:a]volume=0.35[m];[2:a]volume=1.0[v];[m][v]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95[a]"]
    maps=["-map","0:v","-map","[a]"] if withvoice else []
    subprocess.run(["ffmpeg","-y","-loglevel","error","-framerate",str(FPS),"-i",f"{tmp}/%05d.png"]+ain+af+maps+["-c:v","libx264","-pix_fmt","yuv420p","-crf","20","-c:a","aac","-shortest","-movflags","+faststart",out],check=True)
if __name__=="__main__":
    a=[x for x in sys.argv[1:] if not x.startswith("--")]; main(a[0],a[1],"--voice" in sys.argv)
