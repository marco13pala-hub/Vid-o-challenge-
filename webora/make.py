#!/usr/bin/env python3
"""WEBORA: spec.json -> reel verticale 720x1280 con musica ed effetti sintetizzati (nessuna voce).
Uso: python3 webora/make.py webora/specs/NNN-nome.json webora/out/NNN-nome.mp4 [--stills DIR]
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
def synth(spec,T,path):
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
    bpm=spec.get('bpm',112); beat=60/bpm
    chords=[(220,261.63,329.63),(174.61,220,261.63),(261.63,329.63,392),(196,246.94,293.66)]
    bass=[55,43.65,65.41,49]; b=0
    while b*beat<T:
        t=b*beat; bar=(b//4)%4
        add(kick(),t,.55); add(hat(),t+beat/2,.18)
        if b%2: add(hat(),t+beat/4*3,.07)
        for k in range(2): add(tone(bass[bar],beat/2,'saw')*env(int(beat/2*sr),.005,.2),t+k*beat/2,.16)
        for k,f in enumerate((chords[bar]*2)[:4]): add(tone(f*2,.2,'tri')*env(int(.2*sr),.003,.09),t+k*beat/4,.10)
        b+=1
    t0=0
    for i,s in enumerate(spec['scenes']):
        add(whoosh(),max(0,t0-0.05),.22); add(blip(660+40*(i%5),.1),t0+.18,.18)
        p=s['prop']; ty=p['type']; o=t0+.1
        if ty=='ban': add(thud(),o+1.7+.1,.9)
        elif ty in('preview','free'): add(ding(),o+.7+.15,.35)
        elif ty=='chat': add(blip(500,.12),o+1.0,.3); add(blip(420,.12),o+2.0,.3)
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
        t0+=s['dur']
    f=np.ones(n); k=int((T-1.0)*sr); f[k:]=np.linspace(1,0,n-k); out*=f
    out=np.tanh(out*1.1); out/=np.max(np.abs(out))/0.8
    wav.write(path,sr,(out*32767).astype(np.int16))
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
    synth(spec,T,f'{tmpdir}/a.wav')
    os.makedirs(os.path.dirname(os.path.abspath(outp)),exist_ok=True)
    subprocess.check_call(['ffmpeg','-v','error','-y','-i',f'{tmpdir}/v.mp4','-i',f'{tmpdir}/a.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','160k','-shortest','-movflags','+faststart',outp])
    shutil.rmtree(tmpdir); print('ok',outp,round(T,1),'s')
if __name__=='__main__': main()
