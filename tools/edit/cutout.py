#!/usr/bin/env python3
"""Cut the speaker out of his background (free, offline, about 1 s a frame).
usage: cutout.py video.mp4 outdir top bottom start-end [start-end ...]
top/bottom = rows of the source kept (head top to just above any burned-in captions). Files are numbered by source frame at 30 fps."""
import sys,os,subprocess,numpy as np,onnxruntime as ort,cv2
from PIL import Image
src,out,top,bot=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]); os.makedirs(out,exist_ok=True)
W,H=[int(v) for v in subprocess.check_output(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=width,height','-of','csv=p=0:s=x',src],text=True).strip().split('x')[:2]]
S=ort.InferenceSession('/home/claude/edit/models/hs.onnx',providers=['CPUExecutionProvider']); N=S.get_inputs()[0].name
for rg in sys.argv[5:]:
    a,b=map(float,rg.split('-')); n=round(a*30); prev=None
    p=subprocess.Popen(['ffmpeg','-nostdin','-v','error','-ss',str(n/30),'-t',str(b-a),'-i',src,'-vf','fps=30','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
    while len(d:=p.stdout.read(W*H*3))==W*H*3:
        f=np.frombuffer(d,np.uint8).reshape(H,W,3)[top:bot]
        x=cv2.resize(f,(320,320),interpolation=cv2.INTER_AREA).astype(np.float32); x/=x.max()
        x=((x-[.485,.456,.406])/[.229,.224,.225]).astype(np.float32).transpose(2,0,1)[None]
        m=S.run(None,{N:x})[0][0,0]; m=(m-m.min())/(m.max()-m.min()); m=cv2.resize(m,(W,bot-top),interpolation=cv2.INTER_CUBIC)
        m=np.clip((m-.35)/.5,0,1); m=m if prev is None else .7*m+.3*prev; prev=m
        Image.fromarray(np.dstack([f,(m*255).astype(np.uint8)]),'RGBA').save(f'{out}/{n:05d}.webp',quality=92,method=1); n+=1
