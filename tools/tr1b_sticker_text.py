from PIL import Image,ImageDraw,ImageFont,ImageChops
im=Image.open('tr1b_p2_sticker_blank.jpg').convert('RGB');k=1536/756
F=ImageFont.truetype('/home/claude/btbtp-media/tools/fonts/ReadexPro-Arabic-700.ttf',58*3)
l=Image.new('L',(1200,700),0);d=ImageDraw.Draw(l)
d.text((600,240),'يُحفظ بعيداً',font=F,fill=255,anchor='mm',direction='rtl',language='ar')
d.text((600,460),'عن سعاد',font=F,fill=255,anchor='mm',direction='rtl',language='ar')
l=l.crop(l.getbbox());s=int(118*k);l=l.resize((s,round(l.height*s/l.width)),Image.LANCZOS)
l=l.rotate(5.5,expand=True,resample=Image.BICUBIC)
m=Image.new('L',im.size,0);cx,cy=int(389*k),int(948*k);m.paste(l,(cx-l.width//2,cy-l.height//2));m=m.point(lambda v:int(v*.9))
o=Image.composite(ImageChops.multiply(im,Image.new('RGB',im.size,(120,30,40))),im,m);o.save('tr1b_p2_sticker_text.jpg',quality=95)
o.crop((500,1700,1050,2150)).save('/tmp/s.png')
