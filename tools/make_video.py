#!/usr/bin/env python3
"""Genera un reel verticale 1080x1920 senza voce, con musica sintetizzata.
Uso: python3 tools/make_video.py spec.json out.mp4
spec.json: {"guida":"Libera di Amare|Libera da Lui|Libera di Andare",
 "scene":[{"icon":"phone|fridge|clock|heart|lock|door|wave","dark":"riga scura","red":"riga rossa","items":["etichetta1","etichetta2"]}],
 "chiusa":"testo finale"}  Ogni scena dura 2.5 s e la chiusa 2.5 s: con 5 scene il video dura 15 s, con 6 scene 17.5 s.
 "bio": testo del riquadro "link in bio" mostrato a meta video (scena centrale). "chiusa": la call to action finale (commenta / mi piace / segui)."""
import json, math, os, subprocess, sys, tempfile
from PIL import Image, ImageDraw, ImageFont
W,H,FPS,S=1080,1920,30,2
SC=2.5
FB="/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
FS="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
PAL={"Libera di Amare":(196,40,52),"Libera da Lui":(40,88,178),"Libera di Andare":(226,120,30)}
BG=(251,243,236); DARK=(48,20,28)
def F(p,s): return ImageFont.truetype(p,s*S)
def ease(t): t=max(0,min(1,t)); return t*t*(3-2*t)
def tint(c,k): return tuple(int(255-(255-v)*k) for v in c)
def ctext(d,txt,y,f,fill):
    w=d.textlength(txt,font=f); d.text(((W*S-w)/2,y*S),txt,font=f,fill=fill)
def RR(d,b,r,**k): d.rounded_rectangle([v*S for v in b],r*S,**k)
def icon(d,name,t,u,col,items):
    cx,cy=540,860
    if name=="phone":
        RR(d,(cx-210,cy-410+math.sin(t*3)*8,cx+210,cy+410+math.sin(t*3)*8),60,fill=DARK)
        y0=cy-410+math.sin(t*3)*8
        RR(d,(cx-188,y0+22,cx+188,y0+798),42,fill=(255,255,255))
        d.ellipse([(cx-55)*S,(y0+70)*S,(cx+55)*S,(y0+180)*S],fill=tint(col,.25))
        for j,l in enumerate((items or ["","",""])[:3]):
            yy=y0+260+j*120; on=u>0.3+j*0.45
            RR(d,(cx-160,yy,cx+160,yy+84),24,fill=col if on else (238,232,230))
            f=F(FS,34); w=d.textlength(l,font=f); d.text((cx*S-w/2,(yy+22)*S),l,font=f,fill=(255,255,255) if on else (130,120,120))
    elif name=="fridge":
        fx,fy,fw,fh=290,470,500,880; op=ease(u/0.6)
        RR(d,(fx,fy,fx+fw,fy+fh),40,fill=(255,int(250-40*(1-op)),int(235-60*(1-op))),outline=DARK,width=8*S)
        for sy in (fy+300,fy+560): d.rectangle([(fx+20)*S,sy*S,(fx+fw-20)*S,(sy+10)*S],fill=(190,200,210))
        if op>.4: d.text(((fx+fw/2-35)*S,(fy+120)*S),"?",font=F(FB,120),fill=(150,150,160))
        dw=fw*(1-.82*op); RR(d,(fx,fy,fx+dw,fy+fh),40,fill=(244,244,248),outline=DARK,width=8*S)
    elif name=="clock":
        r=300; d.ellipse([(cx-r)*S,(cy-r)*S,(cx+r)*S,(cy+r)*S],fill=(255,255,255),outline=DARK,width=10*S)
        for k in range(12):
            a=k*math.pi/6; d.line([(cx+math.sin(a)*(r-40))*S,(cy-math.cos(a)*(r-40))*S,(cx+math.sin(a)*(r-10))*S,(cy-math.cos(a)*(r-10))*S],fill=DARK,width=8*S)
        a=t*2.2; d.line([cx*S,cy*S,(cx+math.sin(a)*230)*S,(cy-math.cos(a)*230)*S],fill=col,width=14*S)
        a2=a/12; d.line([cx*S,cy*S,(cx+math.sin(a2)*140)*S,(cy-math.cos(a2)*140)*S],fill=DARK,width=18*S)
    elif name=="heart":
        s=1+.06*math.sin(t*5); pts=[]
        for k in range(200):
            a=k/200*2*math.pi; x=16*math.sin(a)**3; y=13*math.cos(a)-5*math.cos(2*a)-2*math.cos(3*a)-math.cos(4*a)
            pts.append(((cx+x*16*s)*S,(cy-y*16*s)*S))
        d.polygon(pts,fill=col)
    elif name=="lock":
        RR(d,(cx-230,cy-60,cx+230,cy+330),50,fill=col)
        op=ease(u/0.8); lift=int(40*op)
        d.arc([(cx-150)*S,(cy-210-lift)*S,(cx+150)*S,(cy+90-lift)*S],180,360,fill=DARK,width=40*S)
        d.ellipse([(cx-30)*S,(cy+80)*S,(cx+30)*S,(cy+140)*S],fill=(255,255,255))
    elif name=="door":
        RR(d,(cx-230,cy-400,cx+230,cy+400),30,fill=DARK)
        op=ease(u/0.9); w=460*(1-.7*op)
        RR(d,(cx-230,cy-400,cx-230+w,cy+400),30,fill=tint(col,.55))
        d.ellipse([(cx-230+w-70)*S,(cy)*S,(cx-230+w-40)*S,(cy+30)*S],fill=(255,255,255))
        if op>.3: RR(d,(cx-230+w,cy-400,cx+230,cy+400),20,fill=(255,236,190))
    else: # wave
        for k in range(3):
            pts=[((80+x)*S,(cy+k*90+math.sin(x/70+t*3+k)*40)*S) for x in range(0,921,10)]
            d.line(pts,fill=tint(col,.9-.25*k),width=26*S)
def frame(i,total,spec,col):
    t=i/FPS; sc=SC; n=len(spec["scene"]); idx=min(int(t//sc),n); u=t-idx*sc
    im=Image.new("RGB",(W*S,H*S),BG); d=ImageDraw.Draw(im)
    for k,(x,y,r) in enumerate([(150,300,260),(950,1500,340),(900,420,160)]):
        o=math.sin(t*1.2+k)*14; d.ellipse([(x-r)*S,(y+o-r)*S,(x+r)*S,(y+o+r)*S],fill=tint(col,.12))
    ctext(d,spec["guida"].upper(),120,F(FS,40),col)
    a=ease(u/.4); f=F(FB,92)
    if idx<n:
        s=spec["scene"][idx]; icon(d,s.get("icon","wave"),t,u,col,s.get("items"))
        ctext(d,s["dark"],1470+int((1-a)*40),f,DARK)
        if u>1.2 and s.get("red"): ctext(d,s["red"],1590,f,col)
        if idx==n//2 and spec.get("bio"):
            pa=ease((u-0.2)/0.4); y=220+int((1-pa)*-30)
            RR(d,(70,y,1010,y+110),55,fill=col); ctext(d,spec["bio"],y+26,F(FS,46),(255,255,255))
    else:
        RR(d,(140,700,940,1180),50,fill=col)
        ctext(d,spec["guida"],800,F(FB,84),(255,255,255)); ctext(d,spec.get("chiusa","Link in bio"),980,F(FS,64),(255,255,255))
    RR(d,(90,1800,90+900*(i+1)/total,1812),6,fill=col)
    return im.resize((W,H),Image.LANCZOS)
def music(dur,path):
    # arpeggio dolce sintetizzato
    ex="+".join(f"0.05*sin(2*PI*{f}*t)*(0.5+0.5*sin(2*PI*{r}*t))" for f,r in [(220,.5),(277.2,.4),(329.6,.33),(440,.25)])
    subprocess.run(["ffmpeg","-y","-loglevel","error","-f","lavfi","-i",f"aevalsrc={ex}:s=44100:d={dur}","-af",f"afade=t=in:d=0.5,afade=t=out:st={dur-.8}:d=0.8",path],check=True)
def main(sp,out):
    spec=json.load(open(sp)); col=PAL.get(spec["guida"],(196,40,52)); n=len(spec["scene"])
    dur=SC*(n+1); total=int(dur*FPS); tmp=tempfile.mkdtemp()
    for i in range(total): frame(i,total,spec,col).save(f"{tmp}/{i:05d}.png")
    music(dur,f"{tmp}/m.wav")
    subprocess.run(["ffmpeg","-y","-loglevel","error","-framerate",str(FPS),"-i",f"{tmp}/%05d.png","-i",f"{tmp}/m.wav","-c:v","libx264","-pix_fmt","yuv420p","-crf","20","-c:a","aac","-shortest","-movflags","+faststart",out],check=True)
if __name__=="__main__": main(sys.argv[1],sys.argv[2])
