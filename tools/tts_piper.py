"""Voce italiana sintetica (Piper 'paola' via sherpa-onnx) per i reel.
Serve: pip install sherpa-onnx==1.12.26 numpy. Il modello si scarica da GitHub alla prima esecuzione (~65 MB, in ~/.cache/webora-tts)."""
import os, glob, tarfile, urllib.request
import numpy as np
NAME='vits-piper-it_IT-paola-medium'
URL=f'https://github.com/k2-fsa/sherpa-onnx/releases/download/tts-models/{NAME}.tar.bz2'
_tts=None
def load():
    global _tts
    if _tts: return _tts
    import sherpa_onnx
    d=os.path.expanduser('~/.cache/webora-tts'); m=f'{d}/{NAME}'
    if not os.path.isdir(m):
        os.makedirs(d,exist_ok=True); tb=f'{d}/m.tar.bz2'; urllib.request.urlretrieve(URL,tb)
        with tarfile.open(tb) as t: t.extractall(d)
        os.remove(tb)
    cfg=sherpa_onnx.OfflineTtsConfig(model=sherpa_onnx.OfflineTtsModelConfig(vits=sherpa_onnx.OfflineTtsVitsModelConfig(model=glob.glob(m+'/*.onnx')[0],tokens=m+'/tokens.txt',data_dir=m+'/espeak-ng-data'),num_threads=2))
    _tts=sherpa_onnx.OfflineTts(cfg); return _tts
def speak(text,room,maxspeed=1.2,speed=1.15):  # Marco 11/12: voce veloce ma pulita e scandita (base 1.15, max 1.2)
    """Ritorna (campioni float, sample_rate, durata). Parte da speed e accelera fino a maxspeed per stare in 'room' secondi."""
    tts=load(); sp=speed
    for _ in range(4):
        a=tts.generate(text,sid=0,speed=sp); x=np.array(a.samples,dtype=np.float64); L=len(x)/a.sample_rate
        if L<=room or sp>=maxspeed: break
        sp=min(maxspeed,sp*L/room*1.02)
    return x,a.sample_rate,L
