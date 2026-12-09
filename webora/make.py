#!/usr/bin/env python3
"""WEBORA: spec.json -> reel verticale 720x1280 con musica ed effetti sintetizzati; voce italiana sintetica opzionale (--voice).
Uso: python3 webora/make.py webora/specs/NNN-nome.json webora/out/NNN-nome.mp4 [--stills DIR] [--voice]
Voce: per ogni scena legge il campo "say" (se manca, il "text" senza [] e senza numeri iniziali). Serve: pip install sherpa-onnx==1.12.26; il modello (~350 MB) si scarica da GitHub la prima volta.
Servono: playwright (chromium o google-chrome), ffmpeg, numpy, scipy."""
import json, os, subprocess, sys, shutil, math, tempfile
from multiprocessing import Pool
import numpy as np, scipy.io.wavfile as wav
from scipy.signal import butter, lfilter
HERE=os.path.dirname(os.path.abspath(__file__)); FPS=30
def chrome():
    for p in ('/usr/bin/google-chrome','/usr/bin/chromium','/usr/bin/chromium-browser'):
        if os.path.exists(p): return p
    return None
def launch(pw):
    c=chrome(); a=['--no-sandbox','--allow-file-access-from-files']
    return pw.chromium.launch(executable_path=c,args=a) if c else pw.chromium.launch(args=a)
def job(args):
    spec,a,b,tmpdir,i=args
    from playwright.sync_api import sync_playwright
    fin=f'{tmpdir}/c{i:02d}.mp4'; tmp=f'{tmpdir}/c{i:02d}.tmp.mp4'
    ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-framerate',str(FPS),'-i','-','-c:v','libx264','-crf','18','-preset','veryfast','-pix_fmt','yuv420p','-r',str(FPS),tmp],stdin=subprocess.PIPE)
    with sync_playwright() as p:
        br=launch(p); pg=br.new_page(viewport={'width':720,'height':1280}); pg.goto('file://'+HERE+'/engine.html'); pg.wait_for_timeout(600)
        pg.evaluate('s=>build(s)',spec)
        for f in range(a,b):
            pg.evaluate(f'render({f/FPS:.4f})'); ff.stdin.write(pg.screenshot(type='jpeg',quality=92))
        br.close()
    ff.stdin.close()
    if ff.wait()==0: os.rename(tmp,fin)
    return i
# ---------------- audio ----------------
sr=44100
def synth(spec,T,path,voice=None):
    rng=np.random.RandomState(7); n=int(sr*T); out=np.zeros(n)
    def add(x,t,g=1.0):
        i=int(t*sr); j=min(n,i+len(x))
        if 0<=i<n: out[i:j]+=x[:j-i]*g
    def env(L,a=0.005,d=0.2): t=np.arange(L)/sr; return np.minimum(t/a,1)*np.exp(-t/d)
    def kick(): L=int(.3*sr); t=np.arange(L)/sr; f=45+90*np.exp(-t*28); return np.sin(2*np.pi*np.cumsum(f)/sr)*np.exp(-t*9)
    def hat(): L=int(.06*sr); b,a=butter(2,7000/(sr/2),'high'); return lfilter(b,a,rng.randn(L))*np.exp(-np.arange(L)/sr*70)
    def tone(f,L,sh='tri'):
        t=np.arange(int(L*sr))/sr; ph=2*np.pi*f*t
        return 2/np.pi*np.arcsin(np.sin(ph)) if sh=='tri' else (2*((f*t)%1)-1 if sh=='saw' else np.sin(ph))
    def whoosh(L=.35):
        N=int(L*sr); x=rng.randn(N); y=np.zeros(N)
        for i in range(0,N,512):
            fc=300+5000*(i/N); b,a=butter(2,[fc*0.7/(sr/2),min(fc*1.3,20000)/(sr/2)],'band'); y[i:i+512]=lfilter(b,a,x[i:i+512])
        return y*np.sin(np.pi*np.arange(N)/N)**1.5
    def blip(f=880,L=.12): return tone(f,L,'sin')*env(int(L*sr),.002,.05)
    def ding(): L=.6; return (tone(1320,L,'sin')+.5*tone(1980,L,'sin'))*env(int(L*sr),.002,.18)
    def thud(): L=int(.5*sr); t=np.arange(L)/sr; f=60+120*np.exp(-t*30); return np.sin(2*np.pi*np.cumsum(f)/sr)*np.exp(-t*8)+0.3*rng.randn(L)*np.exp(-t*40)
    # musichetta originale sintetizzata: atmosfera per video (spec "mood"), sempre sotto la voce (ducking piu' sotto)
    MOODS={'bright':dict(bpm=118,ch=[(261.63,329.63,392),(196,246.94,293.66),(220,261.63,329.63),(174.61,220,261.63)],bs=[65.41,49,55,43.65],kick=1,arp=1),
           'tense':dict(bpm=96,ch=[(220,261.63,329.63),(174.61,220,261.63),(164.81,207.65,246.94),(220,261.63,329.63)],bs=[55,43.65,41.2,55],kick=.6,arp=.7),
           'warm':dict(bpm=86,ch=[(174.61,220,261.63,329.63),(220,261.63,329.63,392),(146.83,174.61,220,261.63),(196,246.94,293.66,349.23)],bs=[43.65,55,36.71,49],kick=.35,arp=.8),
           'drive':dict(bpm=112,ch=[(220,261.63,329.63),(174.61,220,261.63),(261.63,329.63,392),(196,246.94,293.66)],bs=[55,43.65,65.41,49],kick=1,arp=1)}
    M=MOODS.get(spec.get('mood','drive'),MOODS['drive'])
    bpm=spec.get('bpm',M['bpm']); beat=60/bpm; chords=M['ch']; bass=M['bs']; b=0
    while b*beat<T:
        t=b*beat; bar=(b//4)%4
        add(kick(),t,.55*M['kick']); add(hat(),t+beat/2,.18*M['kick'])
        if b%2: add(hat(),t+beat/4*3,.07)
        for k in range(2): add(tone(bass[bar],beat/2,'saw')*env(int(beat/2*sr),.005,.2),t+k*beat/2,.16)
        for k,f in enumerate((list(chords[bar])*2)[:4]): add(tone(f*2,.2,'tri')*env(int(.2*sr),.003,.09),t+k*beat/4,.10*M['arp'])
        if b%4==0: add(sum(tone(f,beat*4,'sin') for f in chords[bar])*env(int(beat*4*sr),.3,beat*2)*.5,t,.06)
        b+=1
    t0=0
    for i,s in enumerate(spec['scenes']):
        add(whoosh(),max(0,t0-0.05),.22); add(blip(660+40*(i%5),.1),t0+.18,.18)
        p=s['prop']; ty=p['type']; o=t0+.1
        fx=s.get('fx','')
        if 'burst' in fx: add(ding(),o+.5,.32)
        if 'flash' in fx: add(whoosh(.2),t0+.08,.3)
        if ty=='ban': add(thud(),o+1.7+.1,.9)
        elif ty in('preview','free'): add(ding(),o+.7+.15,.35)
        elif ty=='chat': add(blip(500,.12),o+.5,.3); add(blip(420,.12),o+1.2,.3)
        elif ty=='checklist':
            for k in range(len(p.get('items',[]))): add(blip(1100+120*k,.1),o+.9+k*.8,.3)
        elif ty=='list':
            for k in range(len(p.get('items',[]))): add(blip(1000+100*k,.1),o+.8+k*.7,.3)
        elif ty=='versus':
            for k in range(len(p['left'].get('items',[]))): add(blip(500,.1),o+.7+k*.45,.25)
            for k in range(len(p['right'].get('items',[]))): add(blip(1000+80*k,.1),o+1.3+k*.45,.3)
        elif ty=='timer': add(ding(),o+2.2,.4)
        elif ty=='price': add(blip(900,.1),o+2.4,.3)
        elif ty=='comment': add(ding(),o+2.0,.3)
        elif ty=='big': add(thud(),o+.35,.6)
        elif ty=='sms':
            for k in range(len(p.get('notes',[]))): add(blip(1320,.08),o+.5+k*.9,.3); add(blip(1760,.1),o+.58+k*.9,.25)
            if p.get('sticker'): add(thud(),o+.6+len(p.get('notes',[]))*.9,.6)
        elif ty=='code':
            for k in range(6): add(blip(1500,.05),o+.5+k*.22,.28)
            if p.get('sticker'): add(thud() if p.get('state')=='danger' else ding(),o+p.get('stickerAt',2.1),.5)
        elif ty=='quiz':
            R=p.get('revealAt',2.4)
            for k in range(3): add(blip(880,.07),o+.8+k*(R-.8)/3,.3)
            add(ding(),o+R,.45)
        elif ty=='devices': add(whoosh(.8),o+p.get('moveAt',1.0),.35); add(ding(),o+p.get('moveAt',1.0)+1.0,.3)
        elif ty=='review':
            add(blip(520,.1),o+.3,.25)
            if p.get('reply'): add(blip(1200,.08),o+p.get('replyAt',1.4),.3)
        elif ty=='clock':
            for k in range(int(s['dur']*2)): add(blip(2400 if k%2 else 1800,.03),o+k*.5,.12)
        t0+=s['dur']
    f=np.ones(n); k=int((T-1.0)*sr); f[k:]=np.linspace(1,0,n-k); out*=f
    out=np.tanh(out*1.1); out/=np.max(np.abs(out))/0.8
    if voice is not None:
        # ducking: la base scende quando parla Nicola (inviluppo della voce lisciato ~120 ms)
        e=np.abs(voice); w=int(.12*sr); e=np.convolve(e,np.ones(w)/w,'same'); e=np.minimum(1,e/0.08)
        out=np.tanh(out*(0.36-0.16*e)+voice*1.0); out*=f
    wav.write(path,sr,(out*32767).astype(np.int16))
# ---------------- voce (opzionale) ----------------
# Voce maschile italiana "Nicola" (Kokoro v1.0 via sherpa-onnx), velocita' 1.15 = energica e giovanile (scelta di Marco).
import re, tarfile, urllib.request
VOICE_NAME='kokoro-multi-lang-v1_0'; VOICE_SID=36; VOICE_SPEED=1.15  # sid 36 = im_nicola
VOICE_URL=f'https://github.com/k2-fsa/sherpa-onnx/releases/download/tts-models/{VOICE_NAME}.tar.bz2'
def say_text(s):
    if s.get('say'): return s['say']
    t=re.sub(r'^\[\d\]\s*','',s['text']); return t.replace('[','').replace(']','')
def voice_track(spec,T):
    import sherpa_onnx
    d=os.path.expanduser('~/.cache/webora-tts'); m=f'{d}/{VOICE_NAME}'
    if not os.path.isdir(m):
        os.makedirs(d,exist_ok=True); tb=f'{d}/k.tar.bz2'; urllib.request.urlretrieve(VOICE_URL,tb)
        with tarfile.open(tb) as t: t.extractall(d)
        os.remove(tb)
    cfg=sherpa_onnx.OfflineTtsConfig(model=sherpa_onnx.OfflineTtsModelConfig(kokoro=sherpa_onnx.OfflineTtsKokoroModelConfig(model=m+'/model.onnx',voices=m+'/voices.bin',tokens=m+'/tokens.txt',data_dir=m+'/espeak-ng-data',dict_dir=m+'/dict',lexicon=m+'/lexicon-us-en.txt',lang='it'),num_threads=4))
    tts=sherpa_onnx.OfflineTts(cfg); v=np.zeros(int(sr*T)); t0=0
    for s in spec['scenes']:
        txt=say_text(s); room=s['dur']-0.4; sp=VOICE_SPEED
        for _ in range(4):
            a=tts.generate(txt,sid=VOICE_SID,speed=sp); x=np.array(a.samples,dtype=np.float64); L=len(x)/a.sample_rate
            if L<=room or sp>=1.45: break
            sp=min(1.45,sp*L/room*1.02)
        if L>room: print('ATTENZIONE voce piu lunga della scena',round(L,2),'>',round(room,2),txt)
        n=int(len(x)*sr/a.sample_rate); x=np.interp(np.linspace(0,len(x)-1,n),np.arange(len(x)),x)
        i=int((t0+0.2)*sr); j=min(len(v),i+n); v[i:j]+=x[:j-i]; t0+=s['dur']
    return v/max(1e-9,np.max(np.abs(v)))*0.95
def main():
    args=[a for a in sys.argv[1:] if not a.startswith('--')]; stills=None
    if '--stills' in sys.argv: stills=sys.argv[sys.argv.index('--stills')+1]; args=[a for a in args if a!=stills]
    spec=json.load(open(args[0])); outp=args[1]
    T=sum(s['dur'] for s in spec['scenes']); N=int(round(T*FPS))
    if stills:
        from playwright.sync_api import sync_playwright
        os.makedirs(stills,exist_ok=True)
        with sync_playwright() as p:
            br=launch(p); pg=br.new_page(viewport={'width':720,'height':1280}); pg.goto('file://'+HERE+'/engine.html'); pg.wait_for_timeout(600); pg.evaluate('s=>build(s)',spec)
            print('fit',json.dumps(pg.evaluate('window.__fit')))
            t0=0
            for i,s in enumerate(spec['scenes']):
                for k,fr in enumerate((0.35,s['dur']*0.55,s['dur']-0.15)):
                    pg.evaluate(f'render({t0+fr:.3f})'); pg.screenshot(path=f'{stills}/s{i:02d}_{k}.png')
                t0+=s['dur']
            br.close()
        return
    K=max(2,math.ceil(N/110)); bounds=[round(i*N/K) for i in range(K+1)]
    tmpdir=tempfile.mkdtemp(prefix='wb_')
    with Pool(2) as pool: pool.map(job,[(spec,bounds[i],bounds[i+1],tmpdir,i) for i in range(K)],chunksize=1)
    lst=f'{tmpdir}/list.txt'; open(lst,'w').write(''.join(f"file '{tmpdir}/c{i:02d}.mp4'\n" for i in range(K)))
    subprocess.check_call(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',lst,'-c','copy',f'{tmpdir}/v.mp4'])
    vo=voice_track(spec,T) if '--voice' in sys.argv else None
    synth(spec,T,f'{tmpdir}/a.wav',vo)
    os.makedirs(os.path.dirname(os.path.abspath(outp)),exist_ok=True)
    subprocess.check_call(['ffmpeg','-v','error','-y','-i',f'{tmpdir}/v.mp4','-i',f'{tmpdir}/a.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','160k','-shortest','-movflags','+faststart',outp])
    shutil.rmtree(tmpdir); print('ok',outp,round(T,1),'s')
if __name__=='__main__': main()
