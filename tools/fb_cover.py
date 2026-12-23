#!/usr/bin/env python3
"""Facebook page cover (Omar, 23 Dec 2026: his real photo + the clay kidney + handle). 1640x924; everything important sits in the centre (phones crop the sides, computers crop top and bottom); lower left stays free for the profile picture."""
import cv2,numpy as np,sys
from PIL import Image,ImageDraw,ImageFont,ImageFilter
R='/home/claude/btbtp-media/';W,H=1640,924;OUT=sys.argv[1] if len(sys.argv)>1 else R+'covers/FB_page_cover.jpg'
k=cv2.imread(R+'refs/newkidney_master.png');s=.47;k=cv2.resize(k,None,fx=s,fy=s,interpolation=cv2.INTER_AREA);h,w=k.shape[:2]
cx=int(.462*w);cy=int(.543*h);X=1210-cx;y0=cy-446;k=k[y0:y0+H]
L,Rt=X,W-X-w
bg=cv2.copyMakeBorder(k,0,0,max(L,0),max(Rt,0),cv2.BORDER_REFLECT_101)[:, :W]
b1=cv2.GaussianBlur(bg,(0,0),60)
xx=np.arange(W,dtype=np.float32);m=np.clip((xx-(X+40))/190,0,1)*np.clip((X+w-20-xx)/70,0,1);m=(m*m*(3-2*m))[None,:,None]
f=b1*(1-m)+bg*m
g=np.random.default_rng(1).normal(0,2.2,(H,W,1));f=f+g*(1-m)
sh=np.clip(1-(xx-120)/760,0,1)[None,:,None]*.30;f=f*(1-sh)+np.array([44,28,74])*sh
im=Image.fromarray(cv2.cvtColor(np.clip(f,0,255).astype(np.uint8),cv2.COLOR_BGR2RGB)).convert('RGBA')
# photo card
p=Image.open(R+'guides/src/img/food_cover_omar.jpg').convert('RGB');p=p.crop((500,0,1100,690)).resize((600,690),Image.LANCZOS)
c=Image.new('RGBA',(660,840),(252,249,243,255));c.paste(p,(30,30));d=ImageDraw.Draw(c)
RX=lambda z,b=700:ImageFont.truetype(f'{R}tools/fonts/ReadexPro-Arabic-{b}.ttf',z)
d.text((330,780),'عمر',font=RX(78),fill=(61,88,108),anchor='mm',direction='rtl',language='ar')
c=c.resize((330,420),Image.LANCZOS);pad=Image.new('RGBA',(520,600),(0,0,0,0));pad.paste(c,(95,90));sd=Image.new('RGBA',pad.size,(0,0,0,0));ImageDraw.Draw(sd).rectangle((99,100,433,520),fill=(40,10,16,150));sd=sd.filter(ImageFilter.GaussianBlur(14))
sd.alpha_composite(pad);sd=sd.rotate(5,Image.BICUBIC);im.alpha_composite(sd,(634,128))
# words
d=ImageDraw.Draw(im);ff='/usr/share/fonts/truetype/google-fonts/ofl/sourcesans3/SourceSans3[wght].ttf'
def t(y,s_,z,col,x=690):
    g_=Image.new('RGBA',im.size,(0,0,0,0));ImageDraw.Draw(g_).text((x,y),s_,font=RX(z),fill=(40,8,16,150),anchor='rm',direction='rtl',language='ar');im.alpha_composite(g_.filter(ImageFilter.GaussianBlur(7)));ImageDraw.Draw(im).text((x,y),s_,font=RX(z),fill=col,anchor='rm',direction='rtl',language='ar')
t(268,'الحياة',88,(255,255,255));t(380,'بعد الزراعة',88,(255,255,255));t(480,'مع شوية ضحك',58,(250,214,130))
hf=ImageFont.truetype(ff,36);hf.set_variation_by_name('Bold');tw=d.textlength('@omar_organtransplants',font=hf);d=ImageDraw.Draw(im);d.rounded_rectangle((690-tw-44,546,690,606),30,fill=(232,192,100));d.text((690-22-tw/2,575),'@omar_organtransplants',font=hf,fill=(44,59,79),anchor='mm')
im.convert('RGB').save(OUT,quality=93)
