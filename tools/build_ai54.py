#!/usr/bin/env python3
"""AI54 baby after transplant (Omar, 23 Dec 2026): 4 Gemini clips, lights off + tablet call made in code, public-domain music from love_music.py, watermark on every frame."""
import sys,os,json,subprocess,numpy as np,cv2
from scipy.io import wavfile
from PIL import Image,ImageDraw,ImageFont
R='/home/claude/btbtp-media/';MUS='/home/claude/fg/mus/';SP='/home/claude/sp';W='/home/claude/pre/ai54/';os.makedirs(W,exist_ok=True);SR,F=44100,30
sys.path.insert(0,R+'tools');import villain_sound as V
def wav(p): _,x=wavfile.read(p);x=x.astype(float)/32768;return x if x.ndim==2 else np.stack([x,x],1)
TN=1.03;vo={}
for i in range(1,8):
    af=f'atempo={TN}'+(',lowpass=f=2600,volume=1.1' if i==7 else ',highpass=f=180' if i==6 else '')
    subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-i',f'{R}work/audio/ai54_l0{i}_t.wav','-af',af,'-ar','44100','-ac','2',f'{W}v{i}.wav'],check=True);vo[i]=wav(f'{W}v{i}.wav')
D={i:len(vo[i])/SR for i in vo}
vs={1:.3,2:3.05,3:5.75,4:8.35};CUT2=7.15;CARD=11.6;BED=13.0;vs[5]=BED+.85
UP=vs[5]+D[5]+.35;COV=UP+1.6;OFF=COV+.35;TAB=OFF+1.55;CALL=TAB+.75;vs[6]=CALL+.1;BACK=vs[6]+D[6]+.25;vs[7]=BACK+.35;E0=vs[7]+D[7]+.45;T=E0+2.9;N=int(round(T*F))
w=lambda i,x:vs[i]+x/TN
RED,GLD,PNK,BLU,TEAL='rgba(110,18,38,.94)','rgba(176,128,30,.94)','rgba(190,72,92,.95)','rgba(61,88,108,.95)','rgba(34,104,110,.95)'
cap=[('بسسس… شو رأيك نجيب ولد؟','Psst… how about we have a baby?',PNK,vs[1],vs[2]-.05),('ولد؟!','A baby?!',GLD,vs[2],w(2,.75),1385),('أنا بعدني واصل مبارح!','I only got here yesterday!',GLD,w(2,.75),vs[3]-.1,1385),
('طيّب… منتجوّز بالأوّل!',"OK… let's get married first!",PNK,vs[3],vs[4]-.05),('لأ! لازم ننطر سنة عالأقل!','No! We have to wait at least a year!',GLD,vs[4],CARD),
('يعني… صرنا جاهزين؟','So… are we ready?',GLD,vs[5],UP+.1),('مسا الخير!','Good evening!',TEAL,vs[6],w(6,1.08)),('قبل أي شي، منراجع الأدوية…','Before anything, we review the medicines…',TEAL,w(6,1.08),w(6,3.45)),('ومنتابعكن عطول.',"and we'll follow you closely, always.",TEAL,w(6,3.45),BACK),
('حتّى هون؟!','Even here?!',PNK,vs[7],E0),('شو أوّل سؤال خطر عبالكن عن الحمل بعد الزراعة؟','What was your first question about pregnancy after a transplant?',BLU,E0,T+1)]
js=[[f'c{k}',dict(ar=c[0],en=c[1],col=c[2],**({'end':1} if k==len(cap)-1 else {}))] for k,c in enumerate(cap)]
open(W+'cap.js','w').write("const {chromium}=require('%s/tpl/node_modules/playwright');const C=%s;(async()=>{const b=await chromium.launch({executablePath:'/opt/pw-browsers/chromium'});const p=await b.newPage({viewport:{width:1080,height:1920}});for(const [n,o] of C){await p.goto('file://%s/v2/cap2.html?n='+n+'#'+encodeURIComponent(JSON.stringify(o)));await p.addStyleTag({content:'.c:not(.end){left:150px;right:150px}'});await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(150);await p.screenshot({path:'%s'+n+'.png',omitBackground:true});}await b.close()})()"%(SP,json.dumps(js,ensure_ascii=False),SP,W))
subprocess.run(['node',W+'cap.js'],check=True)
def png(p,top=None):
    x=cv2.imread(p,-1);ys,xs=np.where(x[...,3]>0);y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1;c=x[y0:y1,x0:x1].astype(np.float32)
    if top: s=top-400;y0+=s;y1+=s
    return y0,y1,x0,x1,c[...,:3],c[...,3:]/255
C=[png(f'{W}c{k}.png',c[5] if len(c)>5 else None) for k,c in enumerate(cap)];WM=png(SP+'/v2/wm.png');WU=(WM[0]-150,WM[1]-150)+WM[2:]
def over(f,o):
    y0,y1,x0,x1,c,m=o;q=f[y0:y1,x0:x1];f[y0:y1,x0:x1]=(q*(1-m)+c*m).astype(np.uint8)
# ---------- sound
mix=np.zeros((int((T+.05)*SR),2));r=np.random.default_rng(4)
def add(x,t0,g=1.):
    if x.ndim==1: x=np.stack([x,x],1)
    i=max(int(t0*SR),0);x=x[:len(mix)-i];mix[i:i+len(x)]+=x*g
def rms(x): m=np.abs(x).max(1);return np.sqrt((x[m>.02]**2).mean())
tm=lambda d:np.arange(int(d*SR))/SR
def music(n,a,b,g,ss=0,fi=.02,fo=.25):
    x=wav(MUS+n+'.wav')[int(ss*SR):];x=x[:int((b-a)*SR)].copy();x*=g/rms(x);t=a+np.arange(len(x))/SR
    d=np.ones(len(t))
    for i in vs: d=np.minimum(d,1-.52*np.clip(np.minimum((t-vs[i]+.12)/.12,(vs[i]+D[i]+.2-t)/.2),0,1))
    e=np.minimum(np.clip((t-a)/fi,0,1),np.clip((a+len(x)/SR-t)/fo,0,1));add(x*(d*e)[:,None],a)
JUMP=4.05
music('sneak',0,JUMP+.05,.085,fo=.08);music('chase',JUMP+.09,CARD+.05,.095,fo=.12);music('bed',BED-.35,TAB,.085,fi=.3,fo=.05);music('bed',E0-.1,T,.085,ss=6,fi=.2,fo=.8)
q=tm(.55);add(np.sin(2*np.pi*np.cumsum(170+260*q/.55+60*np.sin(2*np.pi*15*q))/SR)*np.exp(-q*5),JUMP,.16)                 # boing on the jump
def whoosh(t0,d,g): q=tm(d);add(V.hp(V.lp(r.standard_normal(len(q)),2600),250)*np.sin(np.pi*q/d)**2,t0,g)
whoosh(5.35,.45,.10);whoosh(COV-.65,.7,.10)
def bell(t0,fr,g=.05,k=5): q=tm(1.2);add((np.sin(2*np.pi*fr*q)+.3*np.sin(2*np.pi*fr*2.76*q))*np.exp(-q*k),t0,g)
for j,fr in enumerate((523,659,784,1047)): bell(CARD+.05+.11*j,fr,.06)
q=tm(.05);add(V.hp(r.standard_normal(len(q)),1500)*np.exp(-q*130),OFF,.30);q=tm(.2);add(np.sin(2*np.pi*95*q)*np.exp(-q*24),OFF,.22)     # light switch
for j in range(3):                                                                                                       # cricket in the dark
    q=tm(.34);add(np.sin(2*np.pi*4300*q)*(np.sin(2*np.pi*26*q)>0)*np.sin(np.pi*q/.34),OFF+.25+.42*j,.030)
for a in (0,.36):                                                                                                        # video-call ring
    for j,fr in enumerate((880,1175)): bell(TAB+.03+a+.12*j,fr,.085,9)
for j,fr in enumerate((784,988,1175)): bell(E0+.05+.12*j,fr)
for i in vo: add(vo[i],vs[i],{1:.135,7:.15}.get(i,.155)/rms(vo[i]))
wavfile.write(W+'mix.wav',SR,(np.clip(mix,-1,1)*32767).astype(np.int16))
subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-i',W+'mix.wav','-af',f'alimiter=limit=0.7:level=false:attack=2:release=60,afade=t=out:st={T-.35}:d=0.35','-ar','44100',W+'a.wav'],check=True)
# ---------- pictures
def clip(p,ss):
    pr=subprocess.Popen(['ffmpeg','-nostdin','-v','quiet','-ss',str(ss),'-i',R+'video/clips/'+p,'-vf',f'fps={F},scale=1080:1920:flags=lanczos,unsharp=5:5:0.5','-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE);last=None
    while True:
        b=pr.stdout.read(1080*1920*3)
        if len(b)<1080*1920*3: break
        last=np.frombuffer(b,np.uint8).reshape(1920,1080,3);yield last
    while True: yield last
RX=lambda s:ImageFont.truetype(R+'tools/fonts/ReadexPro-Arabic-700.ttf',s)
def bgr(im): return cv2.cvtColor(np.array(im.convert('RGB')),cv2.COLOR_RGB2BGR)
cd=Image.new('RGB',(1080,1920),(74,28,44));d=ImageDraw.Draw(cd);d.text((540,900),'بعد سنة',font=RX(170),fill=(255,243,214),anchor='mm',direction='rtl',language='ar')
d.text((540,1045),'One year later…',font=ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/ofl/sourcesans3/SourceSans3[wght].ttf',58),fill=(240,190,180),anchor='mm');CD=bgr(cd)
def heldframe():
    c=cv2.VideoCapture(R+'video/clips/ai54_c3b_bed_dark.mp4')
    for _ in range(72): _,f=c.read()
    f=cv2.resize(f,(1080,1920),interpolation=cv2.INTER_LANCZOS4);return cv2.addWeighted(f,1.4,cv2.GaussianBlur(f,(0,0),2),-.4,0)
H=heldframe();yy,xx=np.mgrid[0:1920,0:1080].astype(np.float32)
BM=np.zeros((480,270),np.float32);cv2.ellipse(BM,(124,278),(86,41),0,0,360,1,-1);BM=cv2.resize(cv2.GaussianBlur(BM,(0,0),11),(1080,1920))
G=np.zeros((480,270),np.float32);cv2.circle(G,(229,354),50,1,-1);G=cv2.resize(cv2.GaussianBlur(G,(0,0),33),(1080,1920))[...,None]
DK=np.array([.34,.22,.20]);Q=np.float32([(568,929),(678,916),(663,995),(553,1012)])*1.5
tm_=Image.open(R+'scenes/faq7vid_kidney_clinic_team.jpg').convert('RGB');w_,h_=tm_.size;tm_=tm_.crop((int(.622*w_),int(.362*h_),int(.997*w_),int(.362*h_)+int(.375*w_)))
TEAM=cv2.resize(bgr(tm_),(1000,1000),interpolation=cv2.INTER_CUBIC);TEAM=cv2.addWeighted(TEAM,1.35,cv2.GaussianBlur(TEAM,(0,0),3),-.35,0)
def bed(t,lit):
    f=H
    if t>OFF:
        a=3.6*np.sin(t*36)*max(0,np.sin((t-OFF)*2.4))
        if t>=vs[7]-.1: a=9*np.sin(t*44)*np.exp(-(t-vs[7]+.1)*2.2)
        if abs(a)>.05: f=cv2.remap(H,xx,(yy+a*BM).astype(np.float32),cv2.INTER_LINEAR)
        d=cv2.transform(f,np.diag(DK)).clip(0,255).astype(np.uint8)
        if lit:
            s=min(1,(t-TAB)/.12);d=np.clip(d+f*G*np.array([.8,.66,.46])*s,0,255).astype(np.uint8)
            M=cv2.getPerspectiveTransform(np.float32([(0,170),(1000,170),(1000,830),(0,830)]),Q);o=cv2.warpPerspective(TEAM,M,(1080,1920),flags=cv2.INTER_AREA);m=np.zeros((1920,1080),np.uint8);cv2.fillConvexPoly(m,Q.astype(np.int32),255,cv2.LINE_AA);m=(m/255.*s)[...,None]
            d=(d*(1-m)+np.minimum(o*1.08+10,255)*m).astype(np.uint8)
        return d
    return f.copy()
BGD=cv2.GaussianBlur(cv2.transform(H,np.diag(DK*1.1)).clip(0,255).astype(np.uint8),(0,0),22)
X0,Y0,X1,Y1=110,650,970,1470
def rr(sz,box,rad): m=Image.new('L',(sz[0]*2,sz[1]*2),0);ImageDraw.Draw(m).rounded_rectangle([v*2 for v in box],rad*2,fill=255);return np.array(m.resize(sz,Image.LANCZOS)).astype(np.float32)[...,None]/255
MF=rr((1080,1920),(X0,Y0,X1,Y1),56);MS=rr((1080,1920),(X0+30,Y0+30,X1-30,Y1-30),30);HALO=cv2.GaussianBlur(MF[...,0],(0,0),60)[...,None]
bar=Image.new('RGBA',(1080,1920),(0,0,0,0));d=ImageDraw.Draw(bar);d.rounded_rectangle((X0+54,Y0+54,X0+374,Y0+128),37,fill=(20,28,40,205));d.text((X0+226,Y0+90),'فريقكن الطبي',font=RX(36),fill='white',anchor='mm',direction='rtl',language='ar');d.ellipse((X0+76,Y0+80,X0+98,Y0+102),fill=(70,200,110))
d.ellipse((492,Y1-150,588,Y1-54),fill=(214,52,58));d.arc((514,Y1-112,566,Y1-68),200,340,fill='white',width=12)
BAR=cv2.cvtColor(np.array(bar),cv2.COLOR_RGBA2BGRA).astype(np.float32);env=np.abs(vo[6]).max(1);env=np.convolve(env,np.ones(2205)/2205,'same');env/=env.max()
def call(t):
    k=min(max(int((t-vs[6])*SR),0),len(env)-1);e=env[k] if t<vs[6]+D[6] else 0;q=t-CALL
    z=1.05+.012*q+.012*e;a=1.1*np.sin(q*2.1);M=cv2.getRotationMatrix2D((500,1000),a,z*.8);M[0,2]+=540-500;M[1,2]+=(Y1-10)-1000-10*e
    o=cv2.warpAffine(TEAM,M,(1080,1920),flags=cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE)
    f=BGD+np.array([70,55,36])*HALO;f=f*(1-MF)+np.array([26,24,24])*MF;f=f*(1-MS)+o*MS;m=BAR[...,3:]/255;f=f*(1-m)+BAR[...,:3]*m;s=min(1,.86+.14*q/.12)
    f=np.clip(f,0,255).astype(np.uint8);return f if s==1 else cv2.addWeighted(f,s,bed(t,1),1-s,0)
s1=clip('ai54_c1_sneak.mp4',.95);s2=clip('ai54_c2_chase.mp4',5.0);s3=clip('ai54_c3a_bed_talk.mp4',1.2);s4=clip('ai54_c3b_bed_dark.mp4',3.0-(COV-UP));last=None
O=R+'video/S1_AI54_baby.mp4'
en=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r',str(F),'-i','pipe:0','-i',W+'a.wav','-map','0:v','-map','1:a','-vf','scale=out_color_matrix=bt709:out_range=tv','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',O],stdin=subprocess.PIPE)
print('length',round(T,1),{i:round(v,2) for i,v in vs.items()},dict(UP=UP,OFF=OFF,TAB=TAB,CALL=CALL,BACK=BACK,E0=E0))
for i in range(N):
    t=i/F
    if t<CUT2: f=next(s1).copy()
    elif t<CARD: f=next(s2).copy();last=f.copy()
    elif t<BED:                                          # cartoon circle closes on the chase, then the card
        q=(t-CARD)/.38;f=CD.copy()
        if q<1: m=np.zeros((1920,1080),np.uint8);cv2.circle(m,(520,960),int(1150*(1-q)**1.3),255,-1,cv2.LINE_AA);f=np.where(m[...,None]>127,last,np.uint8([44,28,74]))
        elif q<1.4: f=cv2.addWeighted(CD,(q-1)/.4,np.full_like(CD,(44,28,74)),1-(q-1)/.4,0)
    elif t<UP: f=next(s3).copy()
    elif t<COV: f=next(s4).copy()
    elif t<TAB: f=bed(t,0)
    elif t<CALL: f=bed(t,1)
    elif t<BACK: f=call(t)
    else: f=bed(t,1)
    for c,o in zip(cap,C):
        if c[3]<=t<c[4]: over(f,o)
    over(f,WU if vs[2]-.05<=t<vs[3]-.1 else WM);en.stdin.write(f.tobytes())
en.stdin.close();en.wait()
