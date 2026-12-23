#!/usr/bin/env python3
"""YouTube thumbnail 1280x720: picture + Arabic headline on the right. usage: thumb_yt.py src out centre_x 'small line' 'big|lines' [shift_x]. No ':' '!' '.' (missing glyphs). Keep clear of the bottom-right corner (YouTube's time stamp)."""
import sys
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance
src,out,cx,small,big=sys.argv[1:6];cx=int(cx);im=Image.open(src).convert('RGB').resize((1280,720),Image.LANCZOS)
im=ImageEnhance.Color(im).enhance(1.12).convert('RGBA');F='tools/fonts/ReadexPro-Arabic-700.ttf';q=dict(direction='rtl',language='ar',anchor='mm')
L=big.split('|');items=[(small,58,(255,255,255),150)]+[(t,int(z) if z else 150,(240,198,88),0) for t,_,z in (l.partition('@') for l in L)]
y=165;pos=[]
for i,(t,z,c,_) in enumerate(items): 
    y+=0 if i==0 else (items[i-1][1]*.62+z*.72);pos.append((t,z,c,y))
sh=Image.new('RGBA',im.size,(0,0,0,0));d=ImageDraw.Draw(sh)
for t,z,c,yy in pos: d.text((cx,yy+5),t,font=ImageFont.truetype(F,z),fill=(0,0,0,235),stroke_width=9,stroke_fill=(0,0,0,235),**q)
im=Image.alpha_composite(im,sh.filter(ImageFilter.GaussianBlur(9)));d=ImageDraw.Draw(im)
for t,z,c,yy in pos: d.text((cx,yy),t,font=ImageFont.truetype(F,z),fill=c,stroke_width=5,stroke_fill=(24,30,42),**q)
im.convert('RGB').save(out,quality=93)
