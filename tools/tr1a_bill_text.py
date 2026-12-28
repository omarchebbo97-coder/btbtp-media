import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
F='/home/claude/btbtp-media/tools/fonts/ReadexPro-Arabic-700.ttf'
src=Image.open('/mnt/user-data/uploads/1e3a41b7-image.jpg'); icc=src.info.get('icc_profile')
im=np.array(src.convert('RGB')); H,W=im.shape[:2]
def layer(w,h,items):
    l=Image.new('RGBA',(w,h),(0,0,0,0)); d=ImageDraw.Draw(l)
    for it in items:
        if it[0]=='line': d.line((it[1],it[3],it[2],it[3]),fill=(60,45,55,255),width=it[4])
        else: d.text((it[2],it[3]),it[1],font=ImageFont.truetype(F,it[4]),fill=it[5]+(255,),anchor='mm',direction='rtl',language='ar')
    return np.array(l)
def put(im,l,quad):
    l=np.array(Image.fromarray(l).resize((l.shape[1]*3//10,l.shape[0]*3//10),Image.LANCZOS))
    h,w=l.shape[:2]
    M=cv2.getPerspectiveTransform(np.float32([[0,0],[w,0],[w,h],[0,h]]),np.float32(quad))
    p=l.astype(np.float32); p[...,:3]*=p[...,3:]/255
    wl=cv2.warpPerspective(p,M,(W,H),flags=cv2.INTER_LINEAR)
    a=wl[...,3:]/255*.9; lum=im.astype(np.float32)/235
    return np.clip(im*(1-a)+wl[...,:3]*.9*np.clip(lum,0,1),0,255).astype(np.uint8)
K=(45,32,42);R=(185,25,30)
top=[('t','الفاتورة',460,115,150,R),('line',90,830,235,10)]
for i,t in enumerate(['العضم','الدم','الضغط','الجلد']): top.append(('t',t,460,370+i*235,175,K))
im=put(im,layer(920,1200,top),[(842,1468),(1070,1468),(1058,1765),(832,1765)])
im=put(im,layer(1000,560,[('t','مين بيدفع؟',500,290,180,R)]),[(715,1822),(925,1838),(838,1982),(618,1968)])
o=Image.fromarray(im); o.save('/home/claude/tr1/tr1a_p1_bill_text.jpg',quality=95,icc_profile=icc)
o.crop((560,1380,1250,2100)).save('/tmp/c.png')
o.resize((540,960)).save('/tmp/s.png')
