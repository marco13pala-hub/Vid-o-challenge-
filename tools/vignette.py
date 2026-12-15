#!/usr/bin/env python3
"""MOTORE VIGNETTE (Libera di Amare, dal 15/12/2026) - reel cartone piatto: un meccanismo psicologico spiegato con un esempio.
Fondo pastello, personaggi originali a contorno spesso, titolo fisso in alto, parole che compaiono a tempo con la voce.
Uso:
  python3 tools/vignette.py spec.json out.mp4            # video completo (stampa i tempi di ogni battuta)
  python3 tools/vignette.py spec.json foglio.png --foglio  # 2 fotogrammi per battuta, per il controllo (veloce)
  python3 tools/vignette.py spec.json copertina.png --cover # copertina 1080x1920 dal campo "cover"
Guida completa allo spec: VIGNETTE.md. Serve: sherpa-onnx==1.12.26 numpy scipy pillow playwright + ffmpeg."""
import sys, os, json, re, base64, subprocess, tempfile, wave, io
from concurrent.futures import ProcessPoolExecutor
import numpy as np
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.dirname(HERE); sys.path.insert(0,HERE)
FPS=30; SR=44100
def uri(p,m): return f"data:{m};base64,"+base64.b64encode(open(p,'rb').read()).decode()

def build(spec):
    import tts_piper
    from scipy.signal import resample_poly
    tts=tts_piper.load(); t=0.0; cues=[]; voice=[]; title=sub=tz=None
    sp=min(1.2,spec.get('speed',1.1))
    for n,l in enumerate(spec['battute']):
        newt='title' in l and l['title']!=title
        if 'title' in l: title=l['title'] or None; sub=l.get('sub'); tz=l.get('tz')
        if n: t+=l.get('gap',.26 if newt else .1)
        np.random.seed(7)
        a=tts.generate(l['say'],sid=0,speed=sp); x=np.array(a.samples,float)
        k=np.where(np.abs(x)>.004)[0]; pad=int(.05*a.sample_rate); x=x[max(0,k[0]-pad):k[-1]+pad*2]
        x=resample_poly(x,SR,a.sample_rate); f=int(.008*SR); x[:f]*=np.linspace(0,1,f); x[-f:]*=np.linspace(1,0,f)
        L=len(x)/SR; voice.append((t,x))
        # parole a schermo, tempi proporzionali alla lunghezza (+ pausa sulla punteggiatura)
        cap=l.get('cap',l['say']).replace('ì','ì'); ws=[]; hl=False
        for w in cap.split():
            s=w.startswith('*'); e=re.search(r'\*[.,!?:;»]*$',w) is not None and len(w)>1
            if s: hl=True
            ws.append([w.replace('*',''),hl]); 
            if e: hl=False
        wt=[len(re.sub(r'\W','',w))+1.6+(4 if re.search(r'[.?!:]$',w) else 2.2 if w.endswith(',') else 0) for w,_ in ws]
        tot=sum(wt)-(4 if re.search(r'[.?!:]$',ws[-1][0]) else 0); acc=0; g=0; cnt=0; ch=0; W=[]
        for (w,h),q in zip(ws,wt):
            if cnt and (cnt>=4 or ch+len(w)>22): g+=1; cnt=ch=0
            W.append(dict(w=re.sub(r'[.,;:]$','',w),t=round(t+L*acc/tot,3),g=g,hl=h)); acc+=q; cnt+=1; ch+=len(w)+1
            if re.search(r'[.,?!:;]$',w): g+=1; cnt=ch=0
        cues.append(dict(t0=round(t,3),title=title,sub=sub,tz=tz,words=W,scene=l.get('scene',[]),nocap=l.get('nocap',False),say=l['say'],sfx=l.get('sfx')))
        t+=L+l.get('hold',0)
    dur=t+spec.get('coda',.9)
    return dict(guida=spec['guida'],theme=spec.get('theme'),cues=cues,dur=dur,ty=spec.get('ty',250)),voice

def audio(d,voice,path):
    """Voce protagonista, musichetta originale sintetizzata in ducking, pop e fruscii sugli stacchi."""
    n=int(d['dur']*SR)+SR//2; v=np.zeros(n); m=np.zeros(n); fx=np.zeros(n); rng=np.random.default_rng(3)
    for t,x in voice: i=int(t*SR); v[i:i+len(x)]+=x[:n-i]
    v*=.82/np.abs(v).max()
    def add(b,t,x): i=int(t*SR); x=x[:max(0,n-i)]; b[i:i+len(x)]+=x
    def pluck(f,L=.5,a=1): q=np.arange(int(L*SR))/SR; return a*np.exp(-q*7)*(np.sin(6.2832*f*q)+.35*np.sin(6.2832*2*f*q)*np.exp(-q*9)+.15*np.sin(6.2832*3.01*f*q)*np.exp(-q*16))
    bpm=104; b=60/bpm; mid=lambda k:440*2**((k-69)/12)
    sv=next((c['t0'] for c in d['cues'] if (c['title'] or '').lower().startswith(('il consiglio','cosa fare'))),d['dur']*.65)
    A=[[57,60,64],[53,57,60],[50,53,57],[52,56,59]]; B=[[60,64,67],[55,59,62],[57,60,64],[53,57,60]]
    t=0;k=0
    while t<d['dur']:
        c=(B if t>=sv else A)[(k//8)%4]; 
        if k%4==0: add(m,t,pluck(mid(c[0]-12),.7,.9))
        add(m,t,pluck(mid(c[[0,2,1,2,0,1,2,1][k%8]]+12),.4,.42))
        if k%4==2: q=np.arange(int(.05*SR))/SR; add(m,t,rng.standard_normal(len(q))*np.exp(-q*90)*.16)
        t+=b/2;k+=1
    e=np.abs(v); w=int(.12*SR); env=np.convolve(e,np.ones(w)/w,'same'); duck=1-.55*np.clip(env/.06,0,1)
    m*=duck*.115/ (np.abs(m).max()+1e-9)*1.0
    def pop(f=520): q=np.arange(int(.09*SR))/SR; return .13*np.sin(6.2832*(f*q+1800*q*q))*np.exp(-q*38)
    def whoosh(): q=np.arange(int(.26*SR))/SR; x=np.convolve(rng.standard_normal(len(q)),np.ones(14)/14,'same'); return .16*x*np.sin(np.pi*q/.26)**2
    def ding(): q=np.arange(int(.8*SR))/SR; return .09*np.exp(-q*5)*(np.sin(6.2832*1318*q)+.5*np.sin(6.2832*1975*q))
    pt=None; seen=set()
    for c in d['cues']:
        if c['t0']>.2 and c['title']!=pt: add(fx,max(0,c['t0']-.12),whoosh())
        ids=set()
        for j,e in enumerate(c['scene']):
            i_=e.get('id') or e.get('who') or f"{id(c)}{j}"; ids.add(i_)
            if i_ in seen or 'who' in e: continue
            W=c['words']; tw=W[min(e.get('w') or 0,len(W)-1)]['t']; add(fx,max(0,tw-.05),ding() if e.get('k') in('check','bulb','lock') else pop(440+60*(j%4)))
            for mw in (e.get('mw') or [])[1:]:
                if mw is not None: add(fx,W[min(mw,len(W)-1)]['t'],pop(620))
        seen=ids; pt=c['title']
    x=v+m+fx; f=int(.5*SR); x=x[:int(d['dur']*SR)]; x[-f:]*=np.linspace(1,0,f); pk=np.abs(x).max(); x*=min(1,.84/pk)
    with wave.open(path,'wb') as w_: w_.setnchannels(1); w_.setsampwidth(2); w_.setframerate(SR); w_.writeframes((x*32767).astype('<i2').tobytes())
    print(f"audio: picco {20*np.log10(np.abs(x).max()):.1f} dBFS, musica sotto la voce di {20*np.log10(np.sqrt((v[v!=0]**2).mean())/np.sqrt((m**2).mean())):.0f} dB")

def page(pw,d):
    b=pw.chromium.launch(); p=b.new_page(viewport={'width':1080,'height':1920}); errs=[]
    p.on('pageerror',lambda e:errs.append(str(e))); p.goto('file://'+HERE+'/vignette.html')
    p.evaluate('d=>init(d)',{**d,'font':uri(ROOT+'/fonts/PatrickHand.woff2','font/woff2'),'cover':uri(f"{ROOT}/assets/cover-{d['guida']}.png",'image/png')}); return b,p,errs

def seg(a):
    d,f0,f1,out=a
    from playwright.sync_api import sync_playwright
    ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-c:v','mjpeg','-r',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','17','-pix_fmt','yuv420p','-r',str(FPS),out],stdin=subprocess.PIPE)
    with sync_playwright() as pw:
        b,p,_=page(pw,d)
        for f in range(f0,f1): ff.stdin.write(base64.b64decode(p.evaluate('t=>grab(t)',f/FPS)))
        b.close()
    ff.stdin.close(); ff.wait(); return out

def main():
    spec=json.load(open(sys.argv[1])); out=sys.argv[2]
    from playwright.sync_api import sync_playwright
    from PIL import Image
    if '--cover' in sys.argv:
        with sync_playwright() as pw:
            b,p,e=page(pw,dict(guida=spec['guida'],theme=spec.get('theme'),cues=[],dur=1)); p.evaluate('c=>cover(c)',spec['cover'])
            open(out,'wb').write(base64.b64decode(p.evaluate("cv.toDataURL('image/png').slice(22)"))); b.close(); print('ok',out,e)
        return
    d,voice=build(spec)
    for c in d['cues']: print(f"{c['t0']:6.2f}  {c['say']}")
    print(f"durata {d['dur']:.1f} s")
    if '--foglio' in sys.argv:
        ts=[]
        for i,c in enumerate(d['cues']):
            e=d['cues'][i+1]['t0'] if i+1<len(d['cues']) else d['dur']; ts+=[c['t0']+(e-c['t0'])*.45,e-.06]
        with sync_playwright() as pw:
            b,p,errs=page(pw,d); ims=[Image.open(io.BytesIO(base64.b64decode(p.evaluate('t=>grab(t)',t)))).resize((270,480)) for t in ts]; b.close()
        R=8; o=Image.new('RGB',(R*276,-(-len(ims)//R)*486),'#222')
        for i,m in enumerate(ims): o.paste(m,(i%R*276,i//R*486))
        o.save(out); print('foglio',out,errs); return
    tmp=tempfile.mkdtemp(); audio(d,voice,tmp+'/a.wav'); N=int(d['dur']*FPS); k=max(1,min(6,os.cpu_count() or 2)); c=[N*i//k for i in range(k+1)]
    with ProcessPoolExecutor(k) as ex: parts=list(ex.map(seg,[(d,c[i],c[i+1],f'{tmp}/{i}.mp4') for i in range(k)]))
    open(tmp+'/l.txt','w').write(''.join(f"file '{p}'\n" for p in parts))
    subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-safe','0','-i',tmp+'/l.txt','-i',tmp+'/a.wav','-c:v','copy','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',out],check=True); print('ok',out)
if __name__=='__main__': main()
