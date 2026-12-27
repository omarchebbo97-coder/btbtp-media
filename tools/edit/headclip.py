#!/usr/bin/env python3
"""Second pass of cutout.py: follows the face and removes anything stuck above or beside the head.
usage: headclip.py video.mp4 cutdir top     (top = same value used in cutout.py)"""
import sys,os,cv2,numpy as np,subprocess
from PIL import Image
from ai_edge_litert.interpreter import Interpreter
src,cd,top=sys.argv[1],sys.argv[2],int(sys.argv[3])
I=Interpreter('/home/claude/edit/models/face_landmark.tflite',num_threads=2);I.allocate_tensors();di=I.get_input_details()[0];od=I.get_output_details()
def face(f,cx,cy,s,k):
    for _ in range(k):
        M=np.float32([[192/s,0,96-cx*192/s],[0,192/s,96-cy*192/s]]);I.set_tensor(di['index'],cv2.warpAffine(f,M,(192,192)).astype(np.float32)[None]/255);I.invoke()
        p=max((I.get_tensor(d['index']) for d in od),key=lambda a:a.size).reshape(-1,3)[:,:2]*s/192+[cx-s/2,cy-s/2]
        a,b=p.min(0),p.max(0);cx,cy=(a+b)/2;s=max(b-a)*1.5
    return p,cx,cy,s
fs=sorted(int(x[:5]) for x in os.listdir(cd) if x.endswith('.webp')); st=None;last=-9;sm=None
c=cv2.VideoCapture(src);W=int(c.get(3));H=int(c.get(4)); fps=c.get(5)
for n in fs:
    if n!=last+1: c.set(1,round(n*fps/30));st=None;sm=None
    f=c.read()[1][...,::-1].copy()
    p,*st=face(f,*(st or (W/2,H*.46,W*.9)),1 if st else 4); last=n
    v=np.r_[p[10],p[152],p[234],p[454]]; sm=v if sm is None else .5*sm+.5*v; t,b,l,r=sm.reshape(4,2)
    ax=t-b;L=np.linalg.norm(ax);u=ax/L;w=np.linalg.norm(l-r);ce=b+ax*.63;ang=float(np.degrees(np.arctan2(u[1],u[0])))
    m=np.zeros((H,W),np.uint8);cv2.ellipse(m,(tuple(map(float,ce)),(float(L*1.23),float(w*1.23)),ang),255,-1,cv2.LINE_AA)
    yy,xx=np.mgrid[:H,:W]; below=((xx-ce[0])*u[0]+(yy-ce[1])*u[1])<L*.02   # from the ears down, keep everything
    m[below]=255; m=cv2.GaussianBlur(m,(0,0),1.6)
    im=np.array(Image.open(f'{cd}/{n:05d}.webp')); im[...,3]=np.minimum(im[...,3],m[top:top+im.shape[0]]); Image.fromarray(im).save(f'{cd}/{n:05d}.webp',quality=92,method=1)
print(len(fs),'cleaned')
