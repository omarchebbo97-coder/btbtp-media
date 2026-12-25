#!/usr/bin/env python3
"""AI56 The sheep (Omar, 25 Dec 2026): hallucinations from medicine are rare. 3 Gemini clips. Own dabke tune (derbake made in code, reed pipe from FluidR3), only the kidney hears it: it stops whenever nobody else sees the sheep. No credits."""
import sys,os,json,subprocess,numpy as np,cv2,mido
from scipy.io import wavfile
R='/home/claude/btbtp-media/';SP='/home/claude/sp';W='/home/claude/pre/ai56/';os.makedirs(W,exist_ok=True);SR,F=44100,30
sys.path.insert(0,R+'tools');import villain_sound as V
def wav(p): _,x=wavfile.read(p);x=x.astype(float)/32768;return x if x.ndim==2 else np.stack([x,x],1)
vo={}
for i in range(1,10):
    tr='silenceremove=start_periods=1:start_threshold=-42dB:start_silence=0.04';subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-i',R+f'work/audio/ai56_l0{i}'+('_v2' if i==4 else '')+'.mp3','-af',f'{tr},areverse,{tr},areverse','-ar','44100','-ac','2',f'{W}v{i}.wav'],check=True);vo[i]=wav(f'{W}v{i}.wav')
D={i:len(vo[i])/SR for i in vo}
vs={1:.12};vs[2]=vs[1]+D[1]+.18;vs[3]=vs[2]+D[2]+.14;vs[4]=vs[3]+D[3]+.16;S2=vs[4]+D[4]+.15
vs[5]=S2+.15;vs[6]=vs[5]+D[5]+.12;vs[7]=vs[6]+D[6]+.15;S3=vs[7]+D[7]+.2
vs[8]=S3+.15;vs[9]=max(vs[8]+D[8]+.25,S3+2.75);E0=vs[9]+D[9]+.3;T=E0+2.9;N=int(round(T*F))
x=np.abs(vo[9]).max(1);env=np.array([x[k:k+441].max() for k in range(0,len(x)-441,441)]);q=np.where(env[60:180]<.02)[0];SEC=vs[9]+(60+q[-1])/100 if len(q) else vs[9]+D[9]*.45   # where the whisper starts
P5=vs[5]+D[5]*.5;P7=vs[7]+D[7]*.43
RED,GLD,GRN,BLU='rgba(110,18,38,.94)','rgba(176,128,30,.95)','rgba(72,108,48,.95)','rgba(61,88,108,.96)'
cap=[('في خروف عم يرقص دبكة!',"There's a sheep dancing dabke!",GLD,vs[1],vs[2]-.05),('وينو؟ ما في شي!',"Where? There's nothing there!",RED,vs[2],vs[3]-.05),
('هونيك! وحامل دربكّة!',"Over there! And he's got a drum!",GLD,vs[3],vs[4]-.05),('يا ويلي… الكلوة الجديدة ضربت فيوزاتها!','Oh dear… the new kidney blew a fuse!',GRN,vs[4],S2),
('مش جنون، هيدي هلوسة.',"It's not madness, it's a hallucination.",BLU,vs[5],P5),('أوقات بتصير بسبب الدوا.','Sometimes the medicine causes it.',BLU,P5,vs[6]-.04),
('بس نادرة، وبتصير مع قلال كتير.',"But it's rare. It happens to very few people.",BLU,vs[6],vs[7]-.04),
('ما توقّف الدوا لحالك،',"Don't stop your medicine on your own.",BLU,vs[7],P7),('خبّر فريقك الطبي دغري.','Tell your medical team right away.',BLU,P7,S3),
('يعني الخروف مش حقيقي؟',"So the sheep isn't real?",GLD,vs[8],vs[9]-.05),('لأ…','No…',RED,vs[9],SEC),('بس أنا كمان صرت شوفو!','But now I see him too!',RED,SEC,E0),
('شو أغرب شي شفتو أو حسّيتو بعد الزراعة؟','What was the strangest thing you saw or felt after your transplant?',BLU,E0,T+1)]
js=[[f'c{k}',dict(ar=c[0],en=c[1],col=c[2],**({'end':1} if k==len(cap)-1 else {}))] for k,c in enumerate(cap)]
open(W+'cap.js','w').write("const {chromium}=require('%s/tpl/node_modules/playwright');const C=%s;(async()=>{const b=await chromium.launch({executablePath:'/opt/pw-browsers/chromium'});const p=await b.newPage({viewport:{width:1080,height:1920}});for(const [n,o] of C){await p.goto('file://%s/v2/cap2.html?n='+n+'#'+encodeURIComponent(JSON.stringify(o)));await p.evaluate(()=>document.fonts.ready.then(()=>1));await p.waitForTimeout(150);await p.screenshot({path:'%s'+n+'.png',omitBackground:true});}await b.close()})()"%(SP,json.dumps(js,ensure_ascii=False),SP,W))
subprocess.run(['node',W+'cap.js'],check=True)
def png(p):
    x=cv2.imread(p,-1);ys,xs=np.where(x[...,3]>0);y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1;c=x[y0:y1,x0:x1].astype(np.float32);return y0,y1,x0,x1,c[...,:3],c[...,3:]/255
C=[png(f'{W}c{k}.png') for k in range(len(cap))];WM=png(SP+'/v2/wm.png');print('caption bottoms',[o[1] for o in C])
def over(f,o):
    y0,y1,x0,x1,c,m=o;q=f[y0:y1,x0:x1];f[y0:y1,x0:x1]=(q*(1-m)+c*m).astype(np.uint8)
r=np.random.default_rng(7);tm=lambda d:np.arange(int(d*SR))/SR
# ---------- dabke: own tune, D hijaz (D Eb F# G A Bb C), 2/4, 126 bpm
BPM=126;B=60/BPM;BARS=16;LEN=BARS*2*B
MEL=[(0,.5,74),(.5,.25,75),(.75,.25,78),(1,.5,79),(1.5,.5,78),(2,.5,75),(2.5,.25,78),(2.75,.25,75),(3,.9,74),(4,.5,74),(4.5,.25,75),(4.75,.25,78),(5,.5,79),(5.5,.5,81),(6,.25,82),(6.25,.25,81),(6.5,.5,79),(7,.9,78),
(8,.5,81),(8.5,.5,81),(9,.25,82),(9.25,.25,81),(9.5,.5,79),(10,.5,79),(10.5,.25,81),(10.75,.25,79),(11,.9,78),(12,.5,78),(12.5,.25,79),(12.75,.25,78),(13,.5,75),(13.5,.5,78),(14,.25,75),(14.25,.25,78),(14.5,.5,75),(15,.9,74)]
def tune():
    TB=480;m=mido.MidiFile(ticks_per_beat=TB);t0=mido.MidiTrack();m.tracks.append(t0);t0.append(mido.MetaMessage('set_tempo',tempo=mido.bpm2tempo(BPM)))
    M=[(b+16*k,d*.92,n,v) for k in range(2) for b,d,n in MEL for v in (96,)];DR=[(b,1.0,n,v) for b in range(0,32,1) for n,v in ((38,70),(50,50))]
    for ch,pr,ns in ((0,111,M),(1,21,[(b,d,n-12,v-22) for b,d,n,v in M]),(2,105,[(b,d,n,v-10) for b,d,n,v in M]),(3,32,DR)):
        t=mido.MidiTrack();m.tracks.append(t);t+=[mido.Message('program_change',program=pr,channel=ch),mido.Message('control_change',control=91,value=45,channel=ch)];ev=[];a=0
        for b,d,n,v in ns: ev+=[(int(b*TB),1,n,v),(int((b+d)*TB)-4,0,n,0)]
        for b,on,n,v in sorted(ev,key=lambda e:(e[0],e[1])): t.append(mido.Message('note_on' if on else 'note_off',note=n,velocity=v,channel=ch,time=max(b-a,0)));a=max(b,a)
    m.save(W+'dabke.mid');subprocess.run(['fluidsynth','-ni','-q','-g','.7','-r','44100','-F',W+'dabke_t.wav','/usr/share/sounds/sf2/FluidR3_GM.sf2',W+'dabke.mid'],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    y=wav(W+'dabke_t.wav')[:int(LEN*SR)];y=y/np.abs(y).max()*.5;y=np.pad(y,((0,int(LEN*SR)-len(y)),(0,0)))
    def put(z,b,g):
        i=int(b*B*SR);z=z[:len(y)-i];y[i:i+len(z)]+=(z*g)[:,None]
    q=tm(.28);dum=np.sin(2*np.pi*np.cumsum(78+70*np.exp(-q*45))/SR)*np.exp(-q*13);q=tm(.12)
    tek=(V.hp(r.standard_normal(len(q)),1500)*.55+np.sin(2*np.pi*840*q)*.6+np.sin(2*np.pi*1330*q)*.3)*np.exp(-q*48);q=tm(.09);clap=V.hp(r.standard_normal(len(q)),1000)*np.exp(-q*42)
    for bar in range(BARS):
        b=bar*2
        for p,z,g in ((0,dum,.95),(.75,tek,.42),(1,dum,.75),(1.5,tek,.62)): put(z,b+p,g)
        for p in ((.25,.5,1.25,1.75) if bar%2 else (.5,1.25)): put(tek,b+p,.2)
        if bar%4==3: put(tek,b+1.625,.35);put(tek,b+1.875,.4)
        for p in (.5,1.5): put(clap,b+p,.16);put(clap,b+p+.02,.1)
    wavfile.write(W+'dabke.wav',SR,(y/np.abs(y).max()*.9*32767).astype(np.int16))
tune()
mix=np.zeros((int((T+.05)*SR),2))
def add(x,t0,g=1.):
    if x.ndim==1: x=np.stack([x,x],1)
    i=max(int(t0*SR),0);x=x[:len(mix)-i];mix[i:i+len(x)]+=x*g
def rms(x): m=np.abs(x).max(1);return np.sqrt((x[m>.02]**2).mean())
DK=wav(W+'dabke.wav');lp=lambda x,fc:np.stack([V.lp(x[:,c],fc) for c in (0,1)],1) if hasattr(V,'lp') else x
def music(a,b,g,ss,fi=.01,fo=.03,low=None):
    x=DK[int(ss*SR):int((ss+b-a)*SR)].copy();x=lp(x,low) if low else x;x*=g/rms(DK);t=a+np.arange(len(x))/SR;d=np.ones(len(t))
    for i in vs: d=np.minimum(d,1-.5*np.clip(np.minimum((t-vs[i]+.1)/.1,(vs[i]+D[i]+.15-t)/.15),0,1))
    e=np.minimum(np.clip((t-a)/fi,0,1),np.clip((a+len(x)/SR-t)/fo,0,1));add(x*(d*e)[:,None],a)
bar=2*B
music(0,vs[2]-.06,.12,0);music(vs[3]-.12,vs[4]-.08,.115,bar*2);music(SEC-.2,E0,.05,bar*4,fi=.3);music(E0,T,.13,bar*4+(E0-SEC+.2),fo=.5)
def cut(t0):   # record stop: the music dies the moment nobody else sees the sheep
    q=tm(.22);add(V.hp(r.standard_normal(len(q)),700)*np.abs(np.sin(2*np.pi*(6+30*q)*q))*np.exp(-q*9),t0,.09)
cut(vs[2]-.1);cut(vs[4]-.12)
def cricket(t0,n=3):
    for k in range(n):
        for j in range(3): q=tm(.045);add(np.sin(2*np.pi*4300*q)*np.sin(np.pi*q/.045),t0+.42*k+.06*j,.025)
cricket(vs[2]+.75,2)
q=tm(.7);add(np.sin(2*np.pi*np.cumsum(420-260*q/.7)/SR)*np.exp(-q*3.2),vs[4]-.02,.07)
for j,fr in enumerate((659,880)): q=tm(.9);add(np.sin(2*np.pi*fr*q)*np.exp(-q*6),S2-.02+.13*j,.07)      # tablet call
q=tm(S3-S2);pad=sum(np.sin(2*np.pi*f*q+.3*np.sin(2*np.pi*.2*q)) for f in (220,277.2,329.6))/3*np.minimum(np.clip(q/.6,0,1),np.clip((S3-S2-q)/.4,0,1));add(pad,S2,.022)
q=tm(.5);add(np.sin(2*np.pi*np.cumsum(180+260*q/.5+50*np.sin(2*np.pi*15*q))/SR)*np.exp(-q*5),E0-.12,.09)
G={1:.155,2:.150,3:.155,4:.150,5:.158,6:.158,7:.160,8:.150,9:.155}
for i in vo: add(vo[i],vs[i],G[i]/rms(vo[i]))
wavfile.write(W+'mix.wav',SR,(np.clip(mix,-1,1)*32767).astype(np.int16))
subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-i',W+'mix.wav','-af',f'alimiter=limit=0.7:level=false:attack=2:release=60,afade=t=out:st={T-.4}:d=0.4','-ar','44100',W+'a.wav'],check=True)
def clip(p,ss,sp=1.):
    pr=subprocess.Popen(['ffmpeg','-nostdin','-v','quiet','-ss',f'{ss:.3f}','-i',R+'video/clips/'+p,'-vf',f'setpts=PTS/{sp},fps={F},scale=1080:1920:flags=lanczos,unsharp=5:5:0.5','-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE);last=None
    while True:
        b=pr.stdout.read(1080*1920*3)
        if len(b)<1080*1920*3: break
        last=np.frombuffer(b,np.uint8).reshape(1920,1080,3);yield last
    print('CLIP ENDED, holding last frame:',p)
    while True: yield last
def zoom(f,z,cx,cy):
    if z<1.002: return f.copy()
    w,h=1080/z,1920/z;x=min(max(cx-w/2,0),1080-w);y=min(max(cy-h/2,0),1920-h);return cv2.warpAffine(f,np.float32([[z,0,-x*z],[0,z,-y*z]]),(1080,1920),flags=cv2.INTER_LINEAR)
sp2=min(1.,9.9/(S3-S2))
s1=clip('ai56_c1_sheep.mp4',.25,min(1.,9.65/S2));s2=clip('ai56_c2_doctor.mp4',0,sp2);s3=clip('ai56_c3_secret.mp4',.1)
O=R+'video/S1_AI56_the_sheep.mp4'
en=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r',str(F),'-i','pipe:0','-i',W+'a.wav','-map','0:v','-map','1:a','-vf','scale=out_color_matrix=bt709:out_range=tv','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',O],stdin=subprocess.PIPE)
print('length',round(T,1),{i:round(v,2) for i,v in vs.items()},dict(S2=round(S2,2),S3=round(S3,2),SEC=round(SEC,2),E0=round(E0,2),sp2=round(sp2,3),clip3=round(T-S3,2)),{i:round(d,2) for i,d in D.items()})
for i in range(N):
    t=i/F
    if t<S2:
        f=next(s1)
        if t<vs[2]-.05: f=zoom(f,1.12+.03*t,640,1010)
        elif t<vs[3]-.08: f=zoom(f,1.5,300,1000)
        elif t<vs[4]-.05: f=zoom(f,1.4,800,1000)
        else: f=zoom(f,1.45+.03*(t-vs[4]),330,1010)
    elif t<S3:
        f=next(s2);c2=(t-S2)*sp2
        f=zoom(f,1.7,470,940) if 1.85<c2<5.0 else zoom(f,1.06+.01*(t-S2),540,1000)
    else:
        f=next(s3);q=t-S3
        f=zoom(f,1.06,540,1000) if t<E0-.1 else zoom(f,1.12,560,0)
    for c,o in zip(cap,C):
        if c[3]<=t<c[4]: over(f,o)
    over(f,WM);en.stdin.write(f.tobytes())
en.stdin.close();en.wait()
