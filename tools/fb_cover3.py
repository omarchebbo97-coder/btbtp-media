#!/usr/bin/env python3
"""Facebook cover 3 (Omar, 26 Dec 2026): «عايش بأعضاء مش إلي», the liver (since 2009) and the new kidney (since 2024). Profile picture sits in the bottom centre on phones (x 490-1150, y 462+), so: liver left, new kidney right, words top centre. 1640x924. Phones crop the sides (x 84-1556), computers crop top and bottom (y 150-774)."""
import cv2,numpy as np,sys
from PIL import Image,ImageDraw,ImageFont,ImageFilter
R='/home/claude/btbtp-media/';W,H=1640,924;LY=320;OUT=sys.argv[1] if len(sys.argv)>1 else R+'covers/FB_page_cover_3.jpg'
a=cv2.imread(R+'refs/liver_master.jpg');k=cv2.imread(R+'refs/newkidney_master.png')
# background = the colours that really surround each character, so no patch shows
def ring(im,x0,x1,y0,y1): h,w=im.shape[:2];return np.median(im[int(y0*h):int(y1*h),int(x0*w):int(x1*w)].reshape(-1,3),0)
P=[(-10,520,ring(a,.0,.07,.35,.6)),(320,300,ring(a,.2,.8,.25,.30)),(320,850,ring(a,.1,.9,.77,.82)),(660,520,ring(a,.93,1,.35,.6)),(1330,230,ring(k,.2,.8,.24,.28)),(1080,500,ring(k,0,.1,.35,.6)),(1620,500,ring(k,.92,1,.3,.6)),(1330,860,ring(k,.1,.9,.76,.82)),(820,60,ring(k,.2,.8,.22,.26)),(820,880,ring(k,.1,.9,.78,.82))]
Y_,X_=np.mgrid[0:H,0:W].astype(np.float32);n=np.zeros((H,W,3),np.float32);dw=np.zeros((H,W,1),np.float32)
for px,py,col in P:
    q=1/(((X_-px)**2+(Y_-py)**2)/9e4+.25)**2;n+=q[...,None]*col.astype(np.float32);dw+=q[...,None]
tx=cv2.resize(p_:=cv2.imread(R+'refs/newkidney_master.png')[60:740],(W,H)).astype(np.float32);tx=(tx-cv2.GaussianBlur(tx,(0,0),40))*.55
bg=np.clip(n/dw+tx+np.random.default_rng(1).normal(0,1.4,(H,W,1)),0,255).astype(np.uint8)
def put(bg,im,box,wd,cx,cy,feather):
    h,w=im.shape[:2];x0,y0,x1,y1=[int(v) for v in (box[0]*w,box[1]*h,box[2]*w,box[3]*h)];c=im[y0:y1,x0:x1];s=wd/c.shape[1];c=cv2.resize(c,None,fx=s,fy=s,interpolation=cv2.INTER_AREA)
    ch,cw=c.shape[:2];X,Y=int(cx-cw/2),int(cy-ch/2)
    # match the picture's edge colour to the background so no border shows
    m=np.zeros((ch,cw),np.float32);f=feather;m[f:ch-f,f:cw-f]=1;m=cv2.GaussianBlur(m,(0,0),f/2.2)
    ys,ye,xs,xe=max(Y,0),min(Y+ch,H),max(X,0),min(X+cw,W);c=c[ys-Y:ye-Y,xs-X:xe-X].astype(np.float32);m=m[ys-Y:ye-Y,xs-X:xe-X]
    if X<=0: m[:,:]=np.maximum(m,0)
    r=bg[ys:ye,xs:xe].astype(np.float32);m=np.clip(m,0,1);e=(m<.5);d=(r[e].mean(0)-c[e].mean(0));c=np.clip(c+d*.35*(1-m[...,None]),0,255)
    bg[ys:ye,xs:xe]=(r*(1-m[...,None])+c*m[...,None]).astype(np.uint8);return bg
bg=put(bg,a,(0,.25,1,.82),535,308,574,58)
bg=put(bg,k,(0,.24,1,.82),565,1325,570,64)
im=Image.fromarray(cv2.cvtColor(bg,cv2.COLOR_BGR2RGB)).convert('RGBA')
sh=Image.new('RGBA',im.size,(0,0,0,0));ImageDraw.Draw(sh).ellipse((330,120,1310,500),fill=(84,24,34,125));im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(80)))
RX=lambda z,b=700:ImageFont.truetype(f'{R}tools/fonts/ReadexPro-Arabic-{b}.ttf',z)
def t(y,s_,z,col):
    kw=dict(font=RX(z),anchor='mm',direction='rtl',language='ar');g=Image.new('RGBA',im.size,(0,0,0,0));ImageDraw.Draw(g).text((W//2,y+3),s_,fill=(40,8,16,190),**kw);im.alpha_composite(g.filter(ImageFilter.GaussianBlur(8)));ImageDraw.Draw(im).text((W//2,y),s_,fill=col,**kw)
t(205,'عايش بأعضاء مش إلي',88,(255,255,255));t(310,'قصّتي مع زراعة الكبد والكلى',46,(250,214,130))
ff='/usr/share/fonts/truetype/google-fonts/ofl/sourcesans3/SourceSans3[wght].ttf';hf=ImageFont.truetype(ff,32);hf.set_variation_by_name('Bold');d=ImageDraw.Draw(im);tw=d.textlength('@omar_organtransplants',font=hf)
d.rounded_rectangle((W/2-tw/2-22,372,W/2+tw/2+22,422),25,fill=(232,192,100));d.text((W/2,396),'@omar_organtransplants',font=hf,fill=(44,59,79),anchor='mm')
for x,l in ((285,'كبد، من ٢٠٠٩'),(1322,'كلوة، من ٢٠٢٤')):
    g=RX(36);w2=d.textlength(l,font=g,direction='rtl',language='ar')/2+24;d.rounded_rectangle((x-w2,LY-31,x+w2,LY+31),16,fill=(61,88,108));d.text((x,LY),l,font=g,fill=(255,255,255),anchor='mm',direction='rtl',language='ar')
im.convert('RGB').save(OUT,quality=94)
