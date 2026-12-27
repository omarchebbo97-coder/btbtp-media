import json
w=json.load(open('/home/claude/edit/048.json')); R='/home/claude/btbtp-media/'
def W(i,**k): return dict(w=k.pop('w',w[i]['w']),s=w[i]['s'],**k)
G='#E8C064';N='#1c2838';T='#C8553D'; BW='grayscale(1) contrast(1.12) brightness(1.04)'; AR=516/576; AB=552/576; CB='/home/claude/edit/cut048b'; PN=dict(t='panel',y=1440,c=N)
sh='0 4px 30px #000a'
S=[
 dict(a=.8,b=3.1,bg='paper',media=[dict(t='disc',x=540,y=990,d=800,c=G),dict(t='cut',cx=540,y=612,w=960,ar=AR,f=BW,zoom=.05),PN],
  lines=[[dict(w='ردّ على تعليق:',s=0)],[W(0,b=1),W(1,w='=')],[W(2,w='موت',b=1,ghost=1),W(3,b=1)]],
  at=[dict(y=262,size=44),dict(y=322,size=112),dict(y=446,size=146,col=T)]),
 dict(a=3.1,b=5.45,bg='dark',ghostY=300,media=[dict(t='cut',cx=540,y=640,w=1040,ar=AR,f='grayscale(1) contrast(1.1) brightness(.62)',mask='linear-gradient(#0000 3%,#000 22%,#000 70%,#0000 98%)',zoom=.07)],
  lines=[[W(4),W(5,b=1,c=G),W(6,b=1,c=G)],[W(7),W(8,b=1,ghost=1,z=1.5),W(9,b=1,z=1.5)]],at=[dict(y=330,size=100),dict(y=470,size=104)],strike=[dict(s=5.0,x=120,y=570,w=640)]),
 dict(a=5.8,b=7.62,bg='paper',ghostY=1050,media=[dict(t='frame',x=130,y=650,w=780,h=760,c=G,src=R+'refs/real/RM4_dialysis_hidden.jpg',iw=980,ix=-70,iy=-150,f=BW,zoom=.12,o='38% 38%'),PN],
  lines=[[W(10),W(11),W(12)],[W(13,b=1,ghost=1)]],at=[dict(y=275,size=84),dict(y=385,size=220)]),
 dict(a=7.62,b=8.5,bg='gold',ghostY=250,media=[dict(t='cut',cx=540,y=612,w=960,ar=AR,f=BW,zoom=.04),PN],
  lines=[[W(14)],[W(15,b=1,ghost=1)]],at=[dict(y=255,size=66),dict(y=318,size=220)]),
 dict(a=8.95,b=11.22,bg='dark',ghostY=300,media=[dict(t='cut',cx=540,y=700,clip=640,w=760,ar=AB,dir=CB,dy=14,c='#8b95a5',f=BW,zoom=.05),dict(t='ring',x=540,y=1020,d=720,c=G)],
  lines=[[W(16),W(17)],[W(18,b=1,ghost=1),W(19,b=1)]],at=[dict(y=320,size=96),dict(y=440,size=170)]),
 dict(a=11.22,b=13.12,bg='paper',ghostY=300,media=[dict(t='disc',x=540,y=990,d=800,c=T),dict(t='cut',cx=540,y=552,w=960,ar=AB,dir=CB,f=BW,zoom=.05),PN],
  lines=[[W(20,b=1,c=T),W(21),W(22)],[W(23,b=1,ghost=1)]],at=[dict(y=262,size=104),dict(y=392,size=170)],strike=[dict(s=12.75,x=200,y=508,w=680)]),
 dict(a=13.12,b=15.6,bg='dark',ghostY=300,media=[dict(t='full',src=R+'refs/real/RM4_dialysis_hidden.jpg',w=2500,x=-1330,y=-220,f='grayscale(1) contrast(1.1) brightness(.62)',zoom=.10,o='55% 50%',shade='linear-gradient(#0d131ce6,#0d131c00 55%)')],
  lines=[[W(24,b=1),W(25),W(26)],[W(27,b=1,c=G,ghost=1)]],at=[dict(y=320,size=104,sh=sh),dict(y=450,size=230,sh=sh)]),
 dict(a=15.6,b=17.4,bg='dark',ghostY=300,media=[dict(t='full',src=R+'photos/omar_fistula_story.jpg',colour=15.8,zoom=.08,shade='linear-gradient(#0d131c99,#0d131c00 50%)')],
  lines=[[W(28)],[W(29,b=1)]],at=[dict(y=300,size=84,sh=sh),dict(y=380,size=290,sh=sh)]),
]
S[0]=dict(a=.8,b=3.1,bg='dark',noOut=1,media=[dict(t='hook',kind='phone',src='/home/claude/edit/src048',card='الغسيل = موت بطيء',word='موت بطيء',c=T,burst=1.35,land=w[2]['s']+.04)],lines=[],at=[])
S[1]['noIn']=1; S[1]['shatter']=dict(s=3.1,word='موت بطيء',c=T)
json.dump(dict(glass=[1.35,3.1],booms=[.97,w[2]['s']+.04,3.1],video=R+'video/tiktok_new/048.mp4',cut='/home/claude/edit/cut048',keep=[[.8,5.4],[5.8,8.4],[8.95,16.28]],scenes=S,tail=1.0,hits=[5.0,7.07,10.07,12.75,15.86],
 chords=[[.8,[110,164.8,220,261.6]],[5.8,[87.3,130.8,174.6,220]],[8.95,[110,164.8,220,261.6]],[13.12,[98,146.8,196,246.9]],[15.6,[130.8,196,261.6,329.6]]]),open('/home/claude/edit/plan048_vfx.json','w'),ensure_ascii=False,indent=1)
