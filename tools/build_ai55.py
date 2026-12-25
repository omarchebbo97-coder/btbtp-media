#!/usr/bin/env python3
"""AI55 New Year promise (Omar, 25 Dec 2026): 3 Gemini clips, Auld Lang Syne (public domain) played with FluidR3, confetti in code, watermark on every frame. No credits."""
import sys,os,json,subprocess,numpy as np,cv2,mido
from scipy.io import wavfile
R='/home/claude/btbtp-media/';SP='/home/claude/sp';W='/home/claude/pre/ai55/';os.makedirs(W,exist_ok=True);SR,F=44100,30
sys.path.insert(0,R+'tools');import villain_sound as V
def wav(p): _,x=wavfile.read(p);x=x.astype(float)/32768;return x if x.ndim==2 else np.stack([x,x],1)
SRC={1:'ai55_l01.mp3',2:'ai55_l02.mp3',3:'ai55_l03.mp3',4:'ai55_l04_v2.wav',5:'ai55_l05.mp3',6:'ai55_l06.mp3',7:'ai55_l07_v2.mp3'};vo={}
for i,f in SRC.items():
    tr='silenceremove=start_periods=1:start_threshold=-42dB:start_silence=0.04';subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-i',R+'work/audio/'+f,'-af',f'{tr},areverse,{tr},areverse','-ar','44100','-ac','2',f'{W}v{i}.wav'],check=True);vo[i]=wav(f'{W}v{i}.wav')
D={i:len(vo[i])/SR for i in vo}
vs={1:.12};vs[2]=vs[1]+D[1]+.12;vs[3]=vs[2]+D[2]+.18;S2=vs[3]+D[3]+.15;vs[4]=S2+.12;S3=vs[4]+D[4]+.2;vs[5]=S3+.08;J=vs[5]+D[5]+.18;vs[6]=J+.1;S4=vs[6]+D[6]+.75;vs[7]=S4+.12;E0=vs[7]+D[7]+.35;T=E0+3.0;N=int(round(T*F))
RED,GLD,GRN,BLU='rgba(110,18,38,.94)','rgba(176,128,30,.95)','rgba(72,108,48,.95)','rgba(61,88,108,.96)'
LO=1236   # captions under the 2027 picture: low, and narrower so they stay clear of TikTok's buttons (x 930+)
P4=vs[4]+1.95;Q4=vs[4]+4.2
cap=[('باي باي! ما بقى بدنا نشوفك!',"Bye bye! We don't want to see you again!",RED,vs[1],vs[2]-.04),('شو؟! عم تطردوني؟!',"What?! You're kicking me out?!",GLD,vs[2],vs[3]-.05),
('مش إنت يا حبيبي… عم نودّع السنة!',"Not you, habibi… we're saying goodbye to the year!",GRN,vs[3],S2),('آه… خوّفتوني!','Oh… you scared me!',GLD,vs[4],P4,LO),
('أنا بوعدكن ما روح لمطرح…',"I promise I'm not going anywhere…",GLD,P4,Q4,LO),('حتى لو ضلّيتوا تشخّروا كل الليل!','Even if you keep snoring all night!',GLD,Q4,S3,LO),
('نحنا منشخّر؟!','US? Snoring?!',RED,vs[5],J),('أنا لأ… إنتي!',"Not me… you!",GRN,vs[6],S4),
('وإنت؟ شو الوعد يلّي بتوعدو لكلوتك هالسنة؟','And you? What do you promise your kidney this year?',GLD,vs[7],E0,LO),('شو وعدك لكلوتك بـ2027؟','What do you promise your kidney in 2027?',BLU,E0,T+1,LO)]
js=[[f'c{k}',dict(low=int(len(c)>5),ar=c[0],en=c[1],col=c[2],**({'end':1} if k==len(cap)-1 else {}))] for k,c in enumerate(cap)]
open(W+'cap.js','w').write("const {chromium}=require('%s/tpl/node_modules/playwright');const C=%s;(async()=>{const b=await chromium.launch({executablePath:'/opt/pw-browsers/chromium'});const p=await b.newPage({viewport:{width:1080,height:1920}});for(const [n,o] of C){await p.goto('file://%s/v2/cap2.html?n='+n+'#'+encodeURIComponent(JSON.stringify(o)));await p.evaluate(l=>{if(l){const c=document.getElementById('c');c.style.left='56px';c.style.right='160px'}return document.fonts.ready.then(()=>1)},o.low);await p.waitForTimeout(150);await p.screenshot({path:'%s'+n+'.png',omitBackground:true});}await b.close()})()"%(SP,json.dumps(js,ensure_ascii=False),SP,W))
subprocess.run(['node',W+'cap.js'],check=True)
def png(p,top=None):
    x=cv2.imread(p,-1);ys,xs=np.where(x[...,3]>0);y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1;c=x[y0:y1,x0:x1].astype(np.float32)
    if top: s=top-400;y0+=s;y1+=s
    return y0,y1,x0,x1,c[...,:3],c[...,3:]/255
C=[png(f'{W}c{k}.png',c[5] if len(c)>5 else None) for k,c in enumerate(cap)];WM=png(SP+'/v2/wm.png')
def over(f,o):
    y0,y1,x0,x1,c,m=o;q=f[y0:y1,x0:x1];f[y0:y1,x0:x1]=(q*(1-m)+c*m).astype(np.uint8)
# ---------- music: Auld Lang Syne (traditional), pizzicato for the goodbye, music box for the promise and the question
MEL=[(-1,1,60),(0,1.5,65),(1.5,.5,65),(2,1,65),(3,1,69),(4,1.5,67),(5.5,.5,65),(6,1,67),(7,1,69),(8,1.5,65),(9.5,.5,65),(10,1,69),(11,1,72),(12,3,74),(15,1,74),(16,1.5,72),(17.5,.5,69),(18,1,69),(19,1,65),(20,1.5,67),(21.5,.5,65),(22,1,67),(23,1,69),(24,1.5,65),(25.5,.5,62),(26,1,62),(27,1,60),(28,3,65)]
CH=[(0,'F'),(4,'C'),(8,'F'),(12,'B'),(16,'F'),(20,'C'),(24,'B'),(26,'C'),(28,'F')];CN={'F':(41,57,60,65),'C':(36,55,60,64),'B':(34,58,62,65)}
def synth(name,bpm,pm,pc,mv,cv,oct=12):
    TB=480;m=mido.MidiFile(ticks_per_beat=TB);t0=mido.MidiTrack();m.tracks.append(t0);t0.append(mido.MetaMessage('set_tempo',tempo=mido.bpm2tempo(bpm)));acc=[]
    for k,(b,n) in enumerate(CH):
        e=CH[k+1][0] if k+1<len(CH) else 32
        for q in range(b,e): acc+=[(q+1,.9,CN[n][0]+12,cv)] if q%2==0 else [(q+1,.5,x,cv-14) for x in CN[n][1:]]
    for ch,pr,ns in ((0,pm,[(b+1,d*.95,n+oct,mv) for b,d,n in MEL]),(1,pc,acc)):
        t=mido.MidiTrack();m.tracks.append(t);t+=[mido.Message('program_change',program=pr,channel=ch),mido.Message('control_change',control=91,value=70,channel=ch)];ev=[]
        for b,d,n,v in ns: ev+=[(int(b*TB),1,n,v),(int((b+d)*TB)-4,0,n,0)]
        a=0
        for b,on,n,v in sorted(ev,key=lambda e:(e[0],e[1])): t.append(mido.Message('note_on' if on else 'note_off',note=n,velocity=v,channel=ch,time=max(b-a,0)));a=max(b,a)
    m.save(f'{W}{name}.mid');subprocess.run(['fluidsynth','-ni','-q','-g','.7','-r','44100','-F',f'{W}{name}.wav','/usr/share/sounds/sf2/FluidR3_GM.sf2',f'{W}{name}.mid'],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
synth('pizz',176,45,45,100,74);synth('box',104,10,46,96,60)
mix=np.zeros((int((T+.05)*SR),2));r=np.random.default_rng(5);tm=lambda d:np.arange(int(d*SR))/SR
def add(x,t0,g=1.):
    if x.ndim==1: x=np.stack([x,x],1)
    i=max(int(t0*SR),0);x=x[:len(mix)-i];mix[i:i+len(x)]+=x*g
def rms(x): m=np.abs(x).max(1);return np.sqrt((x[m>.02]**2).mean())
def music(n,a,b,g,ss=0,fi=.02,fo=.25):
    x=wav(W+n+'.wav')[int(ss*SR):];x=x[:int((b-a)*SR)].copy();x*=g/rms(x);t=a+np.arange(len(x))/SR;d=np.ones(len(t))
    for i in vs: d=np.minimum(d,1-.5*np.clip(np.minimum((t-vs[i]+.12)/.12,(vs[i]+D[i]+.2-t)/.2),0,1))
    e=np.minimum(np.clip((t-a)/fi,0,1),np.clip((a+len(x)/SR-t)/fo,0,1));add(x*(d*e)[:,None],a)
music('pizz',0,vs[2]-.03,.085,fo=.05);music('pizz',vs[3]-.1,S2+.05,.075,ss=vs[2]-.03,fo=.2);music('box',S2+.05,S3-.02,.08,fi=.15,fo=.05);music('box',S4,T,.085,ss=S3-S2,fi=.15,fo=.7)
q=tm(.6);add(np.sin(2*np.pi*np.cumsum(520-430*(q/.6)**.6)/SR)*np.exp(-q*4),vs[2]-.05,.12)          # music drops when he is shocked
q=tm(.5);add(np.sin(2*np.pi*np.cumsum(180+260*q/.5+50*np.sin(2*np.pi*15*q))/SR)*np.exp(-q*5),vs[5]-.05,.12)     # boing: offended
def bell(t0,fr,g=.05,k=4): q=tm(1.4);add((np.sin(2*np.pi*fr*q)+.3*np.sin(2*np.pi*fr*2.76*q))*np.exp(-q*k),t0,g)
for j,fr in enumerate((784,988,1175,1568)): bell(E0+.05+.1*j,fr)
def pop(t0,g):
    q=tm(.05);add(V.hp(r.standard_normal(len(q)),900)*np.exp(-q*90),t0,g);q=tm(1.0);add(V.hp(r.standard_normal(len(q))*(r.random(len(q))>.985),2500)*np.exp(-q*3.5),t0+.08,g*.8)
pop(E0+.02,.20);pop(E0+.75,.13)
G={1:.150,2:.155,3:.150,4:.158,5:.150,6:.150,7:.160}
for i in vo: add(vo[i],vs[i],G[i]/rms(vo[i]))
wavfile.write(W+'mix.wav',SR,(np.clip(mix,-1,1)*32767).astype(np.int16))
subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-i',W+'mix.wav','-af',f'alimiter=limit=0.7:level=false:attack=2:release=60,afade=t=out:st={T-.4}:d=0.4','-ar','44100',W+'a.wav'],check=True)
# ---------- pictures
def clip(p,ss):
    pr=subprocess.Popen(['ffmpeg','-nostdin','-v','quiet','-ss',f'{ss:.3f}','-i',R+'video/clips/'+p,'-vf',f'fps={F},scale=1080:1920:flags=lanczos,unsharp=5:5:0.5','-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE);last=None
    while True:
        b=pr.stdout.read(1080*1920*3)
        if len(b)<1080*1920*3: break
        last=np.frombuffer(b,np.uint8).reshape(1920,1080,3);yield last
    while True: yield last
def zoom(f,z,cx,cy):
    if z<1.002: return f.copy()
    w,h=1080/z,1920/z;x=min(max(cx-w/2,0),1080-w);y=min(max(cy-h/2,0),1920-h);return cv2.warpAffine(f,np.float32([[z,0,-x*z],[0,z,-y*z]]),(1080,1920),flags=cv2.INTER_LINEAR)
NC=130;cx,cy,vx,vy,rot,sz=r.uniform(0,1080,NC),r.uniform(-900,-20,NC),r.uniform(-50,50,NC),r.uniform(330,620,NC),r.uniform(0,6.3,NC),r.uniform(9,17,NC);COL=[(80,190,240),(110,215,250),(70,80,215),(150,190,90),(235,235,245)]
def confetti(f,q):
    for k in range(NC):
        x=cx[k]+vx[k]*q+18*np.sin(q*3+rot[k]);y=cy[k]+vy[k]*q
        if -30<y<1950: cv2.fillPoly(f,[(cv2.boxPoints(((x,y),(sz[k],sz[k]*1.9*abs(np.cos(q*4+rot[k]))+2),np.degrees(rot[k]+q*2)))*16).astype(np.int32)],COL[k%5],cv2.LINE_AA,4)
W2=vs[6]+1.12
s1=clip('ai55_c1_goodbye.mp4',.45);s2=clip('ai55_c2_promise.mp4',.55);s3=clip('ai55_c3_offended.mp4',0);s3b=clip('ai55_c3_offended.mp4',2.95);s4=clip('ai55_c2_promise.mp4',6.75)
O=R+'video/S1_AI55_new_year_promise.mp4'
en=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r',str(F),'-i','pipe:0','-i',W+'a.wav','-map','0:v','-map','1:a','-vf','scale=out_color_matrix=bt709:out_range=tv','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',O],stdin=subprocess.PIPE)
print('length',round(T,1),{i:round(v,2) for i,v in vs.items()},dict(S2=round(S2,2),S3=round(S3,2),J=round(J,2),W2=round(W2,2),S4=round(S4,2),E0=round(E0,2)),{i:round(d,2) for i,d in D.items()})
for i in range(N):
    t=i/F
    if t<S2: f=next(s1).copy()
    elif t<S3: f=next(s2).copy()
    elif t<J: f=zoom(next(s3),1.06+.02*(t-S3),330,1000)
    elif t<S4: f=zoom(next(s3b),1.0 if t>=W2 else 1.34,760,930)
    else:
        f=next(s4);q=t-S4;f=zoom(f,1+.006*max(0,q-2.8),540,900)
        if t>=E0: confetti(f,t-E0)
    for c,o in zip(cap,C):
        if c[3]<=t<c[4]: over(f,o)
    over(f,WM);en.stdin.write(f.tobytes())
en.stdin.close();en.wait()
