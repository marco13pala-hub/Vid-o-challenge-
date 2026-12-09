#!/usr/bin/env python3
"""Motore 2 (direttiva O): renderer HTML canvas a tipografia cinetica. Uso: motore2.py <nome> <dur> <audio> <out.mp4> <W> <H>"""
import sys,subprocess,os
from playwright.sync_api import sync_playwright
n,dur,aud,out,W,H=sys.argv[1],float(sys.argv[2]),sys.argv[3],sys.argv[4],int(sys.argv[5]),int(sys.argv[6])
FPS=30;N=int(dur*FPS);HERE=os.path.dirname(os.path.abspath(__file__))
ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-framerate',str(FPS),'-i','-','-i',aud,'-map','0:v','-map','1:a','-c:v','libx264','-crf','18','-preset','veryfast','-pix_fmt','yuv420p','-c:a','aac','-t',str(dur),out],stdin=subprocess.PIPE)
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox','--allow-file-access-from-files'])
    pg=b.new_page(viewport={'width':W,'height':H});pg.goto('file://'+HERE+'/motore2.html');pg.evaluate('window.ready')
    for f in range(N):
        pg.evaluate(f'draw("{n}",{f/FPS:.4f})');ff.stdin.write(pg.screenshot(type='jpeg',quality=92))
ff.stdin.close();ff.wait();print('ok',out)
