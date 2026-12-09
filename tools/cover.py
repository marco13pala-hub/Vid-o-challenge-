#!/usr/bin/env python3
"""Mette la copertina curata (PNG 1080x1920 fatta con tools/thumb.py) dentro il reel, perche' Buffer accetta come copertina
solo un fotogramma del video (thumbnailOffset). La copertina copre i primi 0,5 s e poi sfuma nel video (l'audio resta identico,
la voce parte da 0). Su Buffer usare thumbnailOffset = 100.
Uso: python3 tools/cover.py video.mp4 copertina.png out.mp4 [secondi=0.5]"""
import sys, subprocess
v,c,o=sys.argv[1:4]; d=float(sys.argv[4]) if len(sys.argv)>4 else 0.5
wh=subprocess.run(["ffprobe","-v","error","-select_streams","v","-show_entries","stream=width,height","-of","csv=p=0",v],capture_output=True,text=True).stdout.strip().split(",")
vw,vh=int(wh[0]),int(wh[1])
subprocess.run(["ffmpeg","-y","-loglevel","error","-i",v,"-loop","1","-t",str(d+0.15),"-i",c,
 "-filter_complex",f"[1:v]scale={vw}:{vh}:flags=lanczos,format=rgba,fade=t=out:st={d}:d=0.12:alpha=1[c];[0:v][c]overlay=0:0:eof_action=pass,format=yuv420p[v]",
 "-map","[v]","-map","0:a","-c:v","libx264","-preset","veryfast","-crf","19","-c:a","copy","-movflags","+faststart",o],check=True)
print("ok",o)
