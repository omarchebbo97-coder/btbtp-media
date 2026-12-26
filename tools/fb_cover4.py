#!/usr/bin/env python3
"""Facebook cover 4 (Omar, 26 Dec 2026): close-up, sticker look, deep red inside-the-body background. New kidney LEFT (hand waves over the photo), liver RIGHT (keys on the outside, not hidden). Labels: kidney from his brother, liver from a stranger. 1640x924. Phones show x 84-1556, photo covers x 490-1150 from y 462; computers show y 150-774."""
import cv2,numpy as np,sys
from PIL import Image,ImageDraw,ImageFont,ImageFilter
R='/home/claude/btbtp-media/';W,H=1640,924;OUT=sys.argv[1] if len(sys.argv)>1 else R+'covers/FB_page_cover_4.jpg'
a=cv2.imread(R+'refs/liver_master.jpg');h,w=a.shape[:2]
b=cv2.resize(a[0:int(h*.30)],(W,H),interpolation=cv2.INTER_CUBIC);b=cv2.GaussianBlur(b,(0,0),5).astype(np.float32)
g=b.mean(2,keepdims=True)/150;Y,X=np.mgrid[0:H,0:W].astype(np.float32)
def glow(cx,cy,r): return np.exp(-(((X-cx)**2+(Y-cy)**2)/(2*r*r)))[...,None]
base=np.array([48,26,104],np.float32);hot=np.array([92,92,226],np.float32)
l=np.clip(glow(330,560,230)+glow(1300,560,240),0,1)
im=(base*(1-l)+hot*l)*np.clip(g,.55,1.35)
im=Image.fromarray(cv2.cvtColor(np.clip(im,0,255).astype(np.uint8),cv2.COLOR_BGR2RGB)).convert('RGBA')
def char(f,wd,x,y):
    c=Image.open(R+f);c=c.crop(c.getbbox());c=c.resize((wd,round(c.height*wd/c.width)),Image.LANCZOS)
    p=30;q=Image.new('RGBA',(c.width+2*p,c.height+2*p));q.paste(c,(p,p));m=np.array(q.split()[3])
    o=cv2.GaussianBlur(cv2.dilate(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(17,17))),(0,0),1.2)
    s=Image.new('RGBA',im.size,(0,0,0,0));s.paste((30,4,14,190),(x-p+10,y-p+16),Image.fromarray(o));im.alpha_composite(s.filter(ImageFilter.GaussianBlur(14)))
    e=Image.new('RGBA',im.size,(0,0,0,0));e.paste((255,244,232,255),(x-p,y-p),Image.fromarray(o));im.alpha_composite(e)
    e=Image.new('RGBA',im.size,(0,0,0,0));e.paste(q,(x-p,y-p));im.alpha_composite(e)
char('refs/newkidney_cut.png',470,108,326)
char('refs/liver_cut.png',560,985,326)
RX=lambda z,b=700:ImageFont.truetype(f'{R}tools/fonts/ReadexPro-Arabic-{b}.ttf',z)
K=dict(direction='rtl',language='ar');d=ImageDraw.Draw(im);YL=(255,205,84);WH=(255,255,255)
def words(y,parts,z):
    f=RX(z);sp=d.textlength(' ',font=f);ws=[d.textlength(p,font=f,**K) for p,_ in parts];x=W/2+(sum(ws)+sp*(len(ws)-1))/2
    s=Image.new('RGBA',im.size,(0,0,0,0));sd=ImageDraw.Draw(s);xs=x
    for (p,_),v in zip(parts,ws): sd.text((xs,y+6),p,font=f,fill=(25,2,10,220),anchor='rm',**K);xs-=v+sp
    im.alpha_composite(s.filter(ImageFilter.GaussianBlur(7)));dd=ImageDraw.Draw(im)
    for (p,c),v in zip(parts,ws): dd.text((x,y),p,font=f,fill=c,anchor='rm',**K);x-=v+sp
words(208,[('عايش بأعضاء',WH),('مش إلي',YL)],120)
words(334,[('قصّتي مع زراعة',WH)],38);words(384,[('الكبد والكلى',WH)],38)
d=ImageDraw.Draw(im);ff='/usr/share/fonts/truetype/google-fonts/ofl/sourcesans3/SourceSans3[wght].ttf';hf=ImageFont.truetype(ff,26);hf.set_variation_by_name('Bold')
d.text((W/2,432),'@omar_organtransplants',font=hf,fill=YL,anchor='mm')
def label(x,y,l1,l2):
    f1,f2=RX(42),RX(28);w2=max(d.textlength(l1,font=f1,**K),d.textlength(l2,font=f2,**K))/2+24
    d.rounded_rectangle((x-w2,y-54,x+w2,y+54),20,fill=YL);d.text((x,y-17),l1,font=f1,fill=(74,12,30),anchor='mm',**K);d.text((x,y+29),l2,font=f2,fill=(74,12,30),anchor='mm',**K)
label(296,716,'كلوة من خيّي','معي من ٢٠٢٤');label(1268,716,'كبد من غريب','معي من ٢٠٠٩')
im.convert('RGB').save(OUT,quality=94)
