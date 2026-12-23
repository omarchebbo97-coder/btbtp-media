#!/usr/bin/env python3
"""AI51 salt villain, part 1 (Omar, 23 Dec 2026). Frame by frame build: 3 Gemini clips, sprinkle still with falling salt, heart + kidney film clips,
typed label on the can, villain sound/voice from villain_sound.py, watermark on every frame. Out: video/S1_AI51_salt_villain.mp4"""
import sys,os,json,subprocess,numpy as np,cv2
from scipy.io import wavfile
from scipy.signal import resample_poly
from PIL import Image,ImageDraw,ImageFont
R='/home/claude/btbtp-media/';sys.path.insert(0,R+'tools');import villain_sound as V
SP='/home/claude/sp';W='/home/claude/pre/ai51/';os.makedirs(W,exist_ok=True);SR=44100;F=30
A=lambda i:f'{R}work/audio/ai51_l0{i}_t.wav'
def wav(p): r,x=wavfile.read(p);x=x.astype(float)/32768;return x if x.ndim==2 else np.stack([x,x],1)
TV,TN=1.08,1.04;vo={}
for i in range(1,8):
    if i<5: V.voice(A(i),f'{W}v{i}.wav',TV)
    else: subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-i',A(i),'-af',f'atempo={TN}','-ar','44100','-ac','2',f'{W}v{i}.wav'],check=True)
    vo[i]=wav(f'{W}v{i}.wav')
D={i:V.rd(A(i),'anull').shape[0]/SR/(TV if i<5 else TN) for i in range(1,8)}
# timeline: start of each segment, voice offset inside it
pre={1:2.1,2:.15,3:.12,4:.05,5:.08,6:.05,7:.12};gap={1:.25,2:.2,3:.3,4:.1,5:.2,6:.2,7:2.7};st={};t=0
for i in range(1,8): st[i]=t;t+=pre[i]+D[i]+gap[i]
T=t;N=int(round(T*F));vs={i:st[i]+pre[i] for i in st};w=lambda i,x:vs[i]+x/(TV if i<5 else TN)
print('length',round(T,1),{i:round(vs[i],2) for i in vs})
RED,BRN,GLD,BLU='rgba(110,18,38,.94)','rgba(94,74,58,.94)','rgba(176,128,30,.94)','rgba(61,88,108,.95)';HRT='rgba(190,52,46,.94)'
E1=w(1,4.4);cap=[('كل يوم بتعزمني عطاولتك…','You invite me to your table every day…',RED,vs[1],w(1,2.7)),('وما بتعرف مين أنا.',"and you don't know who I am.",RED,w(1,2.7),st[2]),
('بتخبّى بالكبيس، بمكعّبات المرق،','I hide in the pickles, the stock cubes,',RED,vs[2],w(2,3.3)),('وبكيس الشيبس.','and the bag of chips.',RED,w(2,3.3),st[3]),
('بالبيت اسمي ملح…','At home my name is salt…',RED,vs[3],w(3,2.3)),('وعالعلبة بيكتبوني صوديوم.','On the can they write sodium.',RED,w(3,2.3),st[4]),
('رشّة هون، رشّة هون…','A pinch here, a pinch there…',RED,w(4,1.55),w(4,4.0)),('وما حدا بيحسّ.','and nobody notices.',RED,w(4,4.0),st[5]),
('أنا حاسس! بسببك الضغط عالي،',"I notice! Because of you the pressure is high,",HRT,vs[5],w(5,2.6)),('وأنا عم إشتغل دوبل!',"and I'm working double!",HRT,w(5,2.6),st[6]),
('طيّب طيّب… أنا مش عدوّك.',"OK, OK… I'm not your enemy.",BRN,w(6,.55),w(6,3.4)),('جسمك بدّو منّي شوي.','Your body needs a little of me.',BRN,w(6,3.4),st[7]),
('شوي؟! مش المملحة كلّها…','A little?! Not the whole shaker…',GLD,vs[7],w(7,2.6)),('واحد عكروت!','You little rascal!',GLD,w(7,2.6),vs[7]+D[7]+.15),
('وين الملح مخبّى بأكلك إنت؟','Where is the salt hiding in your food?',BLU,vs[7]+D[7]+.15,T+1)]
js=[[f'c{k}',dict(ar=c[0],en=c[1],col=c[2],**({'end':1} if k==len(cap)-1 else {}))] for k,c in enumerate(cap)]
open(W+'cap.js','w').write("const {chromium}=require('%s/tpl/node_modules/playwright');const C=%s;(async()=>{const b=await chromium.launch({executablePath:'/opt/pw-browsers/chromium'});const p=await b.newPage({viewport:{width:1080,height:1920}});for(const [n,o] of C){await p.goto('file://%s/v2/cap2.html?n='+n+'#'+encodeURIComponent(JSON.stringify(o)));await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(150);await p.screenshot({path:'%s'+n+'.png',omitBackground:true});}await b.close()})()"%(SP,json.dumps(js,ensure_ascii=False),SP,W))
subprocess.run(['node',W+'cap.js'],check=True)
def png(p): x=cv2.imread(p,-1);ys,xs=np.where(x[...,3]>0);y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1;c=x[y0:y1,x0:x1].astype(np.float32);return y0,y1,x0,x1,c[...,:3],c[...,3:]/255
C=[png(f'{W}c{k}.png') for k in range(len(cap))];WM=png(SP+'/v2/wm.png')
def over(f,o,a=1.):
    y0,y1,x0,x1,c,m=o;r=f[y0:y1,x0:x1];f[y0:y1,x0:x1]=(r*(1-m*a)+c*m*a).astype(np.uint8)
# sound
mix=np.zeros((int((T+.05)*SR),2))
def add(x,t0,g):
    i=int(t0*SR);x=x[:len(mix)-i];mix[i:i+len(x)]+=x*g
def rms(x): m=np.abs(x).max(1);return np.sqrt((x[m>.02]**2).mean())
hit=1.6;cape=st[6]+1.55;V.bed(W+'bed.wav',hit,round(cape+1.2,2));b=wav(W+'bed.wav');b=np.stack([V.hp(b[:,c],50) for c in(0,1)],1)
tt=np.arange(len(b))/SR;env=np.interp(tt,[0,vs[1]-.05,vs[1]+.35,st[5],st[5]+.2,st[6],st[6]+.2],[.62,.62,.40,.48,.24,.24,.42]);b*=env[:,None]
k=int(cape*SR);n=int(1.0*SR);sp=np.clip(1-np.arange(n)/n,0,1)**1.2;pos=k+np.cumsum(sp);src=np.stack([np.interp(pos,np.arange(len(b)),b[:,c]) for c in(0,1)],1)*1.6  # tape stop when the cape comes off
b=np.concatenate([b[:k],src*np.linspace(1,.2,n)[:,None]]);add(b,0,1)
r=np.random.default_rng(3);u=np.arange(int(.5*SR))/SR;wh=V.hp(V.lp(r.standard_normal(len(u)),2500),300)*np.sin(np.pi*u/.5)**2*.10;add(np.stack([wh,wh*.8],1),cape-.1,1)   # cape whoosh
for j,(fr,d) in enumerate([(784,0),(988,.12),(1175,.24)]):                                                                                               # small friendly bell
    q=np.arange(int(1.1*SR))/SR;y=(np.sin(2*np.pi*fr*q)+.3*np.sin(2*np.pi*fr*2.76*q))*np.exp(-q*5)*.05;add(np.stack([y,y],1),cape+1.1+d,1)
for i in vo:
    g={5:.155,7:.15}.get(i,.145)/rms(vo[i]);add(vo[i],vs[i],g)
q=np.arange(int(.09*SR))/SR;pop=np.sin(2*np.pi*(500+2600*q)*q)*np.exp(-q*35)*.16;LAB=w(3,3.0);add(np.stack([pop,pop],1),LAB,1)                          # label pop
wavfile.write(W+'mix.wav',SR,(np.clip(mix,-1,1)*32767).astype(np.int16))
subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-i',W+'mix.wav','-af','alimiter=limit=0.6:level=false:attack=2:release=60','-ar','44100',W+'a.wav'],check=True)
# pictures
def clip(p,ss,dur,cx=.5):
    cmd=['ffmpeg','-nostdin','-v','error','-ss',str(ss),'-t',str(dur),'-i',R+p,'-vf',f'fps={F},scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920:(iw-1080)*{cx}:0,unsharp=5:5:0.5','-f','rawvideo','-pix_fmt','bgr24','-']
    pr=subprocess.Popen(cmd,stdout=subprocess.PIPE);last=None
    while True:
        x=pr.stdout.read(1080*1920*3)
        if len(x)<1080*1920*3: break
        last=np.frombuffer(x,np.uint8).reshape(1920,1080,3);yield last
    while True: yield last
S=lambda i:st.get(i+1,T)-st[i]
def label():
    w_,h_=278,170;im=Image.new('RGB',(w_*2,h_*2),(238,229,208));d=ImageDraw.Draw(im);d.rectangle((0,0,w_*2,26),fill=(150,28,44));d.rectangle((0,h_*2-26,w_*2,h_*2),fill=(150,28,44))
    d.text((w_,h_-34),'صوديوم',font=ImageFont.truetype(R+'tools/fonts/ReadexPro-Arabic-700.ttf',88),fill=(40,30,30),anchor='mm',direction='rtl',language='ar')
    try: ef=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',38)
    except OSError: ef=ImageFont.load_default(42)
    d.text((w_,h_+82),'SODIUM',font=ef,fill=(110,90,80),anchor='mm')
    a=cv2.cvtColor(np.array(im),cv2.COLOR_RGB2BGR);H=h_+16;X,Y=np.meshgrid(np.arange(w_),np.arange(H));u=(X-w_/2)/(w_/2);bow=11*np.sqrt(np.clip(1-u*u,0,1))
    mx=((np.arcsin(np.clip(u,-1,1))/np.pi*2*.5+.5)*(w_*2-1)*.86+w_*.14).astype(np.float32);my=((Y-bow)*2).astype(np.float32)
    o=cv2.remap(a,mx,my,cv2.INTER_AREA if 0 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT);m=((my>=0)&(my<h_*2-1)).astype(np.float32);m=cv2.GaussianBlur(m,(3,3),0);return o.astype(np.float32),m[...,None]
LB,LM=label();LX,LY=641,1366
def canlabel(f,t):
    if t<LAB: return
    s=min((t-LAB)/.14,1);s=s*(1+.10*np.sin(np.pi*min((t-LAB)/.28,1)));h,w_=LB.shape[:2];M=np.float32([[s,0,w_/2*(1-s)],[0,s,h/2*(1-s)]])
    o,m=(LB,LM) if t>LAB+.3 else (cv2.warpAffine(LB,M,(w_,h)),cv2.warpAffine(LM,M,(w_,h))[...,None])
    r=f[LY:LY+h,LX:LX+w_];lum=cv2.GaussianBlur(cv2.cvtColor(r,cv2.COLOR_BGR2GRAY),(0,0),9).astype(np.float32)[...,None]/255;sh=np.clip(.42+.95*lum,0,1.05)
    f[LY:LY+h,LX:LX+w_]=np.clip(r*(1-m)+o*sh*m,0,255).astype(np.uint8)
def sprinkle(n):
    im=cv2.imread(R+'scenes/salt_p3_sprinkle.jpg');big=cv2.resize(im,(2160,3840),interpolation=cv2.INTER_CUBIC);P=130;x0=r.uniform(395,440,P);ph=r.uniform(0,1,P);v=r.uniform(.75,1.25,P);sz=r.uniform(1.6,4.2,P);dx=r.uniform(-75,-25,P)
    cut=int((w(4,1.45)-st[4])*F)
    for i in range(n):
        if i<cut: e=i/max(cut,1);z=1.62+.10*e;cx,cy=.555,.475
        else: e=(i-cut)/max(n-cut,1);z=1.02+.16*e;cx,cy=.47,.60
        f=big.copy() if 0 else big
        vw,vh=2160/z,3840/z;ox=min(max(2160*cx-vw/2,0),2160-vw);oy=min(max(3840*cy-vh/2,0),3840-vh);sc=1080/vw
        out=cv2.warpAffine(f,np.float32([[sc,0,-ox*sc],[0,sc,-oy*sc]]),(1080,1920),flags=cv2.INTER_AREA)
        q=(ph+i/F*v)%1;px=(x0+dx*q)*2;py=(715+(1440-715)*q**1.6)*2
        for a_,b_,s_ in zip(px,py,sz):
            X,Y=(a_-ox)*sc,(b_-oy)*sc
            if 0<X<1080 and 0<Y<1920: cv2.circle(out,(int(X*8),int(Y*8)),int(s_*sc*2*8*.62),(238,242,246),-1,cv2.LINE_AA,3)
        yield out
n4=int(round(st[5]*F))-int(round(st[4]*F))
seg={1:clip('video/clips/salt_c1_villain.mp4',1.6,S(1)+.2),2:clip('video/clips/salt_c2_disguise.mp4',.35,S(2)+.2),3:clip('video/clips/salt_c2_disguise.mp4',10-S(3)-.1,S(3)+.1),4:sprinkle(n4+2),
5:clip('video/clips/V7_heart_overtime.mp4',3.0,S(5)+.2,.45),6:clip('video/clips/salt_c3_cape_off.mp4',1.0,S(6)+.2),7:clip('video/clips/V13_new_kidney.mp4',5.3,4,.52),8:clip('video/clips/salt_c3_cape_off.mp4',6.2,3.8)}
rs=w(7,2.55);O=R+'video/S1_AI51_salt_villain.mp4'
en=subprocess.Popen(['ffmpeg','-nostdin','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r',str(F),'-i','-','-i',W+'a.wav','-map','0:v','-map','1:a','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',O],stdin=subprocess.PIPE) if 0 else None
en=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r',str(F),'-i','pipe:0','-i',W+'a.wav','-map','0:v','-map','1:a','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',O],stdin=subprocess.PIPE)
fs={i:int(round(st[i]*F)) for i in st}
for i in range(N):
    t=i/F;s=max(j for j in fs if fs[j]<=i);s=8 if s==7 and t>=rs else s;f=next(seg[s]).copy()
    if s in(2,3): canlabel(f,t)
    if s==1:                                              # shake on the thunder hit
        q=t-hit
        if 0<=q<.45: a=14*np.exp(-q*8);f=cv2.warpAffine(f,np.float32([[1.03,0,-16+a*np.sin(q*95)],[0,1.03,-28+a*np.cos(q*80)]]),(1080,1920),borderMode=cv2.BORDER_REPLICATE)
    for c,o in zip(cap,C):
        if c[3]<=t<c[4]: over(f,o)
    over(f,WM);en.stdin.write(cv2.cvtColor(f,cv2.COLOR_BGR2RGB).tobytes())
en.stdin.close();en.wait();json.dump({'st':st,'vs':vs,'T':T},open(W+'time.json','w'))
