"""A Gemini clip that came back 16:9 but is a straight crop of its 9:16 picture: put it back into the picture.
usage: clip_16x9_to_vertical.py clip.mp4 picture.jpg out.mp4 y_top   (y_top = where the clip starts in the 1080x1920 picture)
Top edge fades into the picture; the bottom edge is hidden behind a soft mound made of the picture's own floor."""
import cv2,numpy as np,sys,subprocess
clip,pic,out,y0=sys.argv[1:4]+[int(sys.argv[4])]
W,H=1080,1920
P=cv2.resize(cv2.imread(pic),(W,H),interpolation=cv2.INTER_CUBIC).astype(np.float32)
c=cv2.VideoCapture(clip);fps=c.get(5);h=round(c.get(4)*W/c.get(3))
yb=y0+h                                    # bottom of the clip
floor=cv2.resize(P[1340:],(W,H-(yb-60)),interpolation=cv2.INTER_CUBIC)
mound=P.copy();mound[yb-60:]=floor
x=np.linspace(-1,1,W);edge=(yb-34)-14*np.cos(x*2.2)          # gentle curve
yy=np.arange(H)[:,None]
mm=np.clip((yy-edge[None,:]+16)/32,0,1);mm=(mm*mm*(3-2*mm))[...,None].astype(np.float32)
top=np.clip((np.arange(h)-4)/80,0,1)[:,None,None].astype(np.float32)
sh=(1-0.22*np.exp(-((yy-edge[None,:]+6)/22.)**2))[...,None].astype(np.float32)   # soft shadow where the mound starts
p=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(fps),'-i','-','-i',clip,'-map','0:v','-map','1:a?','-c:v','libx264','-preset','veryfast','-crf','17','-pix_fmt','yuv420p','-c:a','aac','-shortest',out],stdin=subprocess.PIPE)
while 1:
    ok,f=c.read()
    if not ok:break
    f=cv2.resize(f,(W,h),interpolation=cv2.INTER_AREA).astype(np.float32)
    B=P.copy();B[y0:yb]=f*top+B[y0:yb]*(1-top)
    B=(B*(1-mm)+mound*mm)*sh
    p.stdin.write(np.clip(B,0,255).astype(np.uint8).tobytes())
p.stdin.close();p.wait()
