#!/usr/bin/env python3
"""Reel Lumì versione veloce: parole a tempo con la voce, stacchi con flash e scossa, cassa a 128 bpm."""
import sys, math, subprocess, wave
import numpy as np
from PIL import Image, ImageDraw, ImageEnhance
import os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tools'))
import tts_piper
from make import W,H,FPS,INK,CREAM,GOLD,font,glow,ease,photo,sparks,scene_torch,scene_phone,scene_comment

CTA = (222,110,60)
# (scena, voce, gruppi di parole a schermo; * = oro gigante)
SC = [
 ("borsa-interno","Stop! Frughi ancora al buio?",["*STOP!","FRUGHI ANCORA","*AL BUIO?"]),
 ("torcia","Chiavi sparite. Davanti al portone.",["CHIAVI","*SPARITE","DAVANTI AL","*PORTONE"]),
 ("telefono","Mani piene, torcia in bocca. Un disastro!",["MANI PIENE","TORCIA IN","*BOCCA","*DISASTRO!"]),
 ("hero-borsa","Poi apri la borsa, e boom: si accende da sola!",["APRI LA","BORSA","*BOOM!","SI ACCENDE","*DA SOLA"]),
 ("tavolo","Zero pulsanti. Zero stress.",["ZERO","*PULSANTI","ZERO","*STRESS"]),
 ("palmo-sera","Commenta Lumì, e ricevi il link per acquistarlo!",["COMMENTA","*LUMI","RICEVI IL LINK","*PER COMPRARLO"]),
 ("idea-regalo","Tagga l'amica che perde sempre tutto.",["TAGGA","*L'AMICA","CHE PERDE","*TUTTO"]),
 ("commento","Commenta Lumì, adesso!",["COMMENTA","*LUMI","*ADESSO!"]),
]
SR=22050
voices=[]
for _,say,_w in SC:
    a=tts_piper.load().generate(say,sid=0,speed=1.15)  # Marco 11/12: veloce ma pulita e scandita; x=np.array(a.samples); assert a.sample_rate==SR
    nz=np.where(np.abs(x)>.012)[0]; voices.append(x[max(0,nz[0]-200):nz[-1]+900])
durs=[len(v)/SR+.05 for v in voices]; starts=np.cumsum([0]+durs); TOTAL=float(starts[-1])+.5; durs[-1]+=.5
# tempi delle parole: proporzionali alla lunghezza
words=[]
for i,(_,_s,ws) in enumerate(SC):
    L=np.array([len(w.strip('*'))+3 for w in ws],float); L/=L.sum(); t=float(starts[i])
    for w,l in zip(ws,L): words.append((t,i,w)); t+=l*(len(voices[i])/SR)
CUTS=sorted(set([w[0] for w in words]))

def big(img,word,age,idx,cta):
    gold=word.startswith('*'); txt=word.strip('*')
    size=190 if gold else 124
    m=ImageDraw.Draw(img)
    while m.textlength(txt,font=font('b',size,800))>940: size-=6
    f=font('b',size,800); w=int(m.textlength(txt,font=f))+120; h=int(size*1.5)
    lay=Image.new('RGBA',(w,h),(0,0,0,0)); d=ImageDraw.Draw(lay)
    if cta and gold: d.rounded_rectangle((20,int(h*.1),w-20,int(h*.92)),50,fill=CTA+(255,))
    d.text((w/2,h/2),txt,font=f,anchor='mm',fill=(255,255,255) if cta and gold else GOLD if gold else CREAM,stroke_width=9,stroke_fill=INK)
    k=min(1,age/.14); sc=1+.55*(1-ease(k))
    ang=(4 if idx%2 else -4)*(1.0 if gold else .5)
    lay=lay.rotate(ang+10*(1-ease(k)),Image.BICUBIC,expand=True)
    lay=lay.resize((int(lay.width*sc),int(lay.height*sc)),Image.BILINEAR)
    img.paste(lay,(540-lay.width//2,1330-lay.height//2),lay)

def frame(T):
    i=max(0,int(np.searchsorted(starts,T,'right'))-1); i=min(i,len(SC)-1)
    t=T-float(starts[i]); p=min(1,t/durs[i]); kind=SC[i][0]
    wi=max(k for k,w in enumerate(words) if w[0]<=T+1e-6); wt,_,word=words[wi]; age=T-wt
    if kind=='torcia': img=scene_torch(t*2.4,p)
    elif kind=='telefono': img=scene_phone(t*2,p)
    elif kind=='commento': img=scene_comment(t*1.8+.2,p)
    else: img=photo(kind,p,t)
    if i==0 and T<.32:
        img=ImageEnhance.Brightness(img).enhance(.25 if T<.12 or .2<T<.26 else 1.15)
    if kind=='hero-borsa' and t<1.2: img=ImageEnhance.Brightness(img).enhance(.3+.7*min(1,t/.7))
    # colpo di zoom a ogni parola e scossa sulle parole forti, inclinazione alternata
    punch=.13*(1-ease(age/.3)) if word.startswith('*') else .06*(1-ease(age/.25))
    z=1+punch+.05*(t/durs[i])+(.05 if (wi%2) else 0)
    shake=(1-min(1,age/.22))*(26 if word.startswith('*') else 8)
    dx,dy=shake*math.sin(T*95),shake*math.cos(T*83)
    cw,ch=W/z,H/z; cx,cy=W/2+dx+(18 if wi%2 else -18),760+(H/2-760)/z+dy
    cx=min(max(cx,cw/2),W-cw/2); cy=min(max(cy,ch/2),H-ch/2)
    img=img.resize((W,H),Image.BILINEAR,box=(cx-cw/2,cy-ch/2,cx+cw/2,cy+ch/2))
    sparks(img,T*3)
    # transizione: scorrimento veloce + flash + sdoppiamento colore
    if i>0 and t<.16:
        off=int((1-ease(t/.16))*(W*.55))*(1 if i%2 else -1)
        base=Image.new('RGB',(W,H),INK); base.paste(img,(off,0)); img=base
        r,g,b=img.split(); sh=int(30*(1-t/.16))+1
        r=r.transform(r.size,Image.AFFINE,(1,0,sh,0,1,0)); b=b.transform(b.size,Image.AFFINE,(1,0,-sh,0,1,0)); img=Image.merge('RGB',(r,g,b))
    if i>0 and t<.1: img=Image.blend(img,Image.new('RGB',(W,H),(255,236,200)),.75*(1-t/.1))
    big(img,word,age,wi,kind in('palmo-sera','commento'))
    d=ImageDraw.Draw(img); d.rectangle((0,0,int(W*T/TOTAL),12),fill=GOLD)
    return img

def audio(path):
    n=int(TOTAL*SR); voice=np.zeros(n); music=np.zeros(n); rng=np.random.default_rng(1)
    for s,v in zip(starts,voices):
        a=int(s*SR); v=v[:n-a]; voice[a:a+len(v)]+=v
    voice*=.92/np.abs(voice).max()
    def add(at,sig):
        a=int(at*SR)
        if 0<=a<n: sig=sig[:n-a]; music[a:a+len(sig)]+=sig
    def u(L): return np.arange(int(L*SR))/SR
    beat=60/128; roots=[110,87.3,130.8,98]
    for k in range(int(TOTAL/(beat/2))+1):
        at=k*beat/2; r=roots[(k//16)%4]
        if k%2==0:
            x=u(.22); add(at,.9*np.sin(2*np.pi*(55*x+60*(1-np.exp(-x*30))/30))*np.exp(-14*x))
        else:
            x=u(.05); add(at,.22*np.diff(rng.standard_normal(len(x)+1))*np.exp(-60*x))
        if k%4==2:
            x=u(.14); add(at,.28*rng.standard_normal(len(x))*np.exp(-28*x))
        x=u(beat/2*.9); add(at,.35*np.sign(np.sin(2*np.pi*r*x))*np.exp(-7*x)*(k%2))
        x=u(.18); f=r*4*[1,1.5,2,1.5][k%4]; add(at,.2*np.sin(2*np.pi*f*x)*np.exp(-16*x))
    for s in starts[1:-1]:
        x=u(.22); add(s-.2,.55*rng.standard_normal(len(x))*(x/x[-1])**3)          # whoosh
        x=u(.35); add(s,.9*np.sin(2*np.pi*50*x)*np.exp(-9*x))                     # colpo
    for t,i,w in words:
        if w.startswith('*'):
            x=u(.09); add(t,.4*np.sin(2*np.pi*(500+2600*x)*x)*np.exp(-30*x))
    music*=.16/np.abs(music).max()
    e=np.convolve(np.abs(voice),np.ones(2205)/2205,"same"); duck=1-.5*np.minimum(1,e/.05)  # musica sotto la voce
    mix=np.clip(voice+music*duck,-1,1)
    with wave.open(path,'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix*32000).astype(np.int16).tobytes())

if __name__=='__main__':
    audio('fast.wav')
    ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i','fast.wav',
      '-c:v','libx264','-crf','20','-pix_fmt','yuv420p','-af','loudnorm=I=-14:TP=-1.5','-ar','44100','-c:a','aac','-b:a','160k','-shortest','-movflags','+faststart','lumi-reel-veloce.mp4'],stdin=subprocess.PIPE)
    for k in range(int(TOTAL*FPS)): ff.stdin.write(frame(k/FPS).tobytes())
    ff.stdin.close(); ff.wait()
    print('durata',round(TOTAL,1),'| scene',[round(float(s),1) for s in starts[:-1]])
