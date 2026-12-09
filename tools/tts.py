"""Voci italiane dei reel (dal 09/12/2026, scelta di Marco): le voci Kokoro della skill universal-production-studio.
- Libera di Amare: voce femminile "if_sara".  - WEBORA: voce maschile "im_nicola".
Motore: kokoro-onnx con il modello Kokoro v1.0 a precisione piena (kokoro-v1.0.onnx, migliore dell'int8) in ~/yt/models.
Installazione (una volta per sessione): pip install --break-system-packages kokoro-onnx soundfile ; i modelli si scaricano da GitHub da soli.
La vecchia voce Piper "paola" resta in tools/tts_piper.py solo per rigenerare i video vecchi.
API: speak(text, room, maxspeed=1.25, voice="if_sara", speed=1.0) -> (campioni float64, sample_rate, durata).
Accelera al massimo fino a maxspeed per stare in 'room' secondi (oltre 1,25 la voce perde naturalezza: meglio accorciare il testo)."""
import os, urllib.request
import numpy as np
M=os.path.expanduser('~/yt/models'); BASE='https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/'
MODEL='kokoro-v1.0.onnx'; VOICES='voices-v1.0.bin'
_k=None
def load():
    global _k
    if _k: return _k
    try: from kokoro_onnx import Kokoro
    except ImportError:
        import subprocess, sys
        subprocess.run([sys.executable,'-m','pip','install','--break-system-packages','-q','kokoro-onnx','soundfile'],check=True)
        from kokoro_onnx import Kokoro
    os.makedirs(M,exist_ok=True)
    for f in (MODEL,VOICES):
        p=os.path.join(M,f)
        if not os.path.exists(p) or os.path.getsize(p)<1_000_000: urllib.request.urlretrieve(BASE+f,p)
    _k=Kokoro(os.path.join(M,MODEL),os.path.join(M,VOICES)); return _k
def _trim(x,sr):
    a=np.abs(x); idx=np.where(a>0.01)[0]
    if len(idx)==0: return x
    return x[max(0,idx[0]-int(.02*sr)):idx[-1]+int(.04*sr)]
import re, subprocess, tempfile
# Pause dalla punteggiatura (Marco 09/12): il testo si spezza su . ? ! ... (e : ;) e tra una frase e l'altra si mette una pausa vera;
# le virgole restano dentro la frase (la voce fa da sola la piccola pausa e l'intonazione resta legata).
# Ogni pezzo conserva il suo segno, cosi' l'intonazione resta (la domanda sale, il punto chiude).
# Per dare tempo: punto = pausa, puntini = pausa lunga (sospensione), due punti = attesa prima della rivelazione.
PAUSA={";":0.18,":":0.22,".":0.26,"?":0.30,"!":0.26,"...":0.42,"\u2026":0.42}
def _pieces(text):
    parts=re.findall(r'[^;:.?!\u2026]+(?:\.\.\.|\u2026|[;:.?!]+)?',text)
    out=[]
    for p in parts:
        p=p.strip()
        if not p: continue
        m=re.search(r'(\.\.\.|\u2026|[;:.?!]+)$',p); punct=m.group(1) if m else ""
        key="..." if punct in("...","\u2026") else (punct[-1] if punct else "")
        out.append((p,PAUSA.get(key,0.0)))
    return out or [(text,0.0)]
def _pitch(x,sr,semitoni):
    if not semitoni: return x
    import soundfile as sf
    f=2**(semitoni/12); d=tempfile.mkdtemp(); sf.write(d+"/a.wav",x.astype(np.float32),sr)
    subprocess.run(["ffmpeg","-y","-loglevel","error","-i",d+"/a.wav","-af",f"asetrate={sr}*{f:.5f},aresample={sr},atempo={1/f:.5f}",d+"/b.wav"],check=True)
    y,_=sf.read(d+"/b.wav"); return np.asarray(y,dtype=np.float64)
def _render(k,text,voice,sp,sr_hint=24000):
    style=k.get_voice_style(voice) if isinstance(voice,str) else voice
    chunks=[]; sr=sr_hint
    for p,pause in _pieces(text):
        s,sr=k.create(p,voice=style,speed=sp,lang="it"); chunks.append(_trim(np.asarray(s,dtype=np.float64),sr))
        if pause: chunks.append(np.zeros(int(pause/ max(1.0,sp*0.9) *sr)))
    while chunks and not np.any(chunks[-1]): chunks.pop()
    return np.concatenate(chunks),sr
def speak(text,room,maxspeed=1.25,voice="if_sara",speed=1.0,semitoni=0.0):
    """voice: nome Kokoro (if_sara, im_nicola). semitoni: alza/abbassa il tono senza cambiare velocita' (es. 1.5 = piu' giovane)."""
    k=load(); sp=speed
    for _ in range(4):
        x,sr=_render(k,text,voice,sp); L=len(x)/sr
        if L<=room or sp>=maxspeed: break
        sp=min(maxspeed,sp*L/room*1.02)
    x=_pitch(x,sr,semitoni); L=len(x)/sr
    return x,sr,L
