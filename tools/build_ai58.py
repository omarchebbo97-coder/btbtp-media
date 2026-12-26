#!/usr/bin/env python3
"""AI58 The toilet (Omar, 26 Dec 2026): peeing a lot after the transplant, told by a fed-up toilet. 3 Gemini clips cut into shots, light on/off in code, floating party blower erased, public-domain tunes (Brahms lullaby, Offenbach can-can) and own waltz. Ends on the scream so it loops into the first line. No credits."""
import sys,os,json,subprocess,numpy as np,cv2,mido
from scipy.io import wavfile
R='/home/claude/btbtp-media/';SP='/home/claude/sp';W='/home/claude/pre/ai58/';os.makedirs(W,exist_ok=True);SR,F=44100,30
sys.path.insert(0,R+'tools');import villain_sound as V
def wav(p): _,x=wavfile.read(p);x=x.astype(float)/32768;return x if x.ndim==2 else np.stack([x,x],1)
REDO=set(int(a) for a in sys.argv[1:] if a.isdigit())
vo={}
for i in range(1,10):
    tr='silenceremove=start_periods=1:start_threshold=-42dB:start_silence=0.03';src=R+f'work/audio/ai58_l{i:02d}'+('_v2' if i in REDO else '')+'.mp3'
    af=f'{tr},areverse,{tr},areverse,aresample=44100'
    if i==3: af+=','+V.shift(3.2)          # the bladder is tiny: Omar's voice, higher
    if i==8: af='atrim=0:3.15,'+af        # keep the words, the snores are made in code
    subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-i',src,'-af',af,'-ar','44100','-ac','2',f'{W}v{i}.wav'],check=True);vo[i]=wav(f'{W}v{i}.wav')
D={i:len(vo[i])/SR for i in vo};fr=lambda i,q:vs[i]+D[i]*q
S={1:0.};vs={1:.30};GAP={2:.16,3:.14,4:.12,5:.2,6:.2,7:.3,8:.35}
for i in range(2,9): S[i]=vs[i-1]+D[i-1]+GAP[i]*.6;vs[i]=S[i]+GAP[i]*.4
Q0=vs[8]+D[8]+.15;S[9]=Q0+2.7;vs[9]=S[9]+.06;T=vs[9]+D[9]+.12;N=int(round(T*F))
RED,GLD,GRN,BLU='rgba(110,18,38,.94)','rgba(176,128,30,.95)','rgba(72,108,48,.95)','rgba(61,88,108,.96)';WHT,PCH='rgba(38,58,82,.95)','rgba(168,96,58,.95)'
cap=[('حلّ عنّي! زهقت منّك!',"Leave me alone! I'm sick of you!",WHT,vs[1],S[2],0),
('جاب المخدّة، والبرّاد…','He brought the pillow, and the fridge…',WHT,vs[2],fr(2,.60),0),('وغيّر عنوانو لعندي!','And changed his address to mine!',WHT,fr(2,.60),S[3],0),
('خفّفوا شوي! أنا زغرت من قلّة الشغل!','Slow down! I shrank from doing nothing!',PCH,vs[3],S[4],0),
('ما فيي وقّف! صرلكن سنين ناطريني!',"I can't stop! You've waited years for me!",GLD,vs[4],S[5],0),
('أوّل مرّة بوّل، صرخ: بوّلت!','The first time he peed, he shouted: I peed!',WHT,vs[5],fr(5,.62),1),('والمستشفى كلّو زقّفلو!','And the whole hospital clapped!',WHT,fr(5,.62),S[6],1),
('عملولو حفلة… وأنا ما حدا عزمني!','They threw him a party… and nobody invited me!',WHT,vs[6],S[7],1),
('المثانة بتزغر بسنين الغسيل…','The bladder shrinks in the dialysis years…',GLD,vs[7],fr(7,.62),0),('وبدها وقت لترجع تكبر.','And it needs time to grow back.',GLD,fr(7,.62),S[8],0),
('يلّا، تصبحو على خير…','Well, good night…',WHT,vs[8],Q0,0),
('كم مرّة بتقوم عالحمّام بالليل؟','How many times do you get up to pee at night?',BLU,Q0+.1,S[9],2),
('لأ!! حلّ عنّي!','NO!! Leave me alone!',WHT,vs[9],T+1,0)]
js=[[f'c{k}',dict(ar=c[0],en=c[1],col=c[2],**({'low':1} if c[5]==1 else {'end':1} if c[5]==2 else {}))] for k,c in enumerate(cap)]
open(W+'cap.js','w').write("const {chromium}=require('%s/tpl/node_modules/playwright');const C=%s;(async()=>{const b=await chromium.launch({executablePath:'/opt/pw-browsers/chromium'});const p=await b.newPage({viewport:{width:1080,height:1920}});for(const [n,o] of C){await p.goto('file://%s/v2/cap2.html?n='+n+'#'+encodeURIComponent(JSON.stringify(o)));await p.evaluate(l=>{if(l){const c=document.getElementById('c');c.style.top='1236px';c.style.bottom='auto';c.style.left='56px';c.style.right='160px'}return document.fonts.ready.then(()=>1)},o.low);await p.waitForTimeout(150);await p.screenshot({path:'%s'+n+'.png',omitBackground:true});}await b.close()})()"%(SP,json.dumps(js,ensure_ascii=False),SP,W))
subprocess.run(['node',W+'cap.js'],check=True)
def png(p):
    x=cv2.imread(p,-1);ys,xs=np.where(x[...,3]>0);y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1;c=x[y0:y1,x0:x1].astype(np.float32);return y0,y1,x0,x1,c[...,:3],c[...,3:]/255
C=[png(f'{W}c{k}.png') for k in range(len(cap))];WM=png(SP+'/v2/wm.png');print('caption bottoms',[int(o[1]) for o in C])
def over(f,o):
    y0,y1,x0,x1,c,m=o;q=f[y0:y1,x0:x1];f[y0:y1,x0:x1]=(q*(1-m)+c*m).astype(np.uint8)
# ---------- shots: (from, to, clip, source from, source to, zoom, cx, cy)
c1,c2,c3='ai58_c1_toilet.mp4','ai58_c2_flood.mp4','ai58_c3_party_clean.mp4'
if not os.path.exists(R+'video/clips/'+c3):   # erase the party blower that floats in the air (2.08 to 4.56 s) with clean wall from 4.7 s
    r_=lambda ss,n:subprocess.run(['ffmpeg','-nostdin','-v','error','-ss',str(ss)]*(1)+['-i',R+'video/clips/ai58_c3_party.mp4','-frames:v',str(n),'-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE,check=True).stdout
    fs=np.frombuffer(r_(0,10000),np.uint8).reshape(-1,1280,720,3).copy();pl=fs[113].astype(np.float32);m=np.zeros((1280,720),np.float32);m[774:914,96:244]=1;m=cv2.GaussianBlur(m,(0,0),2.5)[...,None];m[:768]=0
    for k in range(50,111): fs[k]=(fs[k]*(1-m)+pl*m+.5).astype(np.uint8)
    p=subprocess.Popen(['ffmpeg','-nostdin','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','720x1280','-r','24','-i','-','-c:v','libx264','-preset','veryfast','-crf','12','-pix_fmt','yuv420p',R+'video/clips/'+c3],stdin=subprocess.PIPE);p.stdin.write(fs.tobytes());p.stdin.close();p.wait()
SH=[(0,S[2],c1,.05,2.3,1.3,540,930),(S[2],S[3],c1,2.35,5.4,1.0,540,960),(S[3],S[4],c2,.15,3.35,1.18,620,1000),(S[4],S[5],c2,3.45,6.0,1.12,420,980),
(S[5],S[6],c3,.35,5.0,1.0,540,960),(S[6],S[7],c3,5.0,9.0,1.22,540,860),(S[7],S[8],c2,6.75,9.95,1.12,430,980),
(S[8],Q0,c1,5.35,7.1,1.12,540,950),(Q0,S[9],c1,7.1,8.1,1.12,540,950),(S[9],T+.1,c1,8.18,9.95,1.3,540,930)]
print('length',round(T,1),{i:round(v,2) for i,v in vs.items()},'Q0',round(Q0,2),{i:round(d,2) for i,d in D.items()});print('speeds',[round((s[4]-s[3])/(s[1]-s[0]),2) for s in SH])
if '--dry' in sys.argv: sys.exit()
def shot(k,s):
    t0,t1,c,a,b,*_=s;sp=(b-a)/(t1-t0);o=f'{W}s{k}.mp4';vf=f'setpts=(PTS-STARTPTS)/{sp:.5f},'+(f'minterpolate=fps={F}:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1' if sp<.92 else f'fps={F}')+',tpad=stop_mode=clone:stop_duration=0.3,scale=1080:1920:flags=lanczos,unsharp=5:5:0.5'
    subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-ss',str(a),'-t',str(b-a),'-i',R+'video/clips/'+c,'-an','-vf',vf,'-c:v','libx264','-preset','ultrafast','-crf','10',o],check=True);return o
r=np.random.default_rng(9);tm=lambda d:np.arange(int(d*SR))/SR
# ---------- music
def synth(name,parts,bpm):
    TB=480;m=mido.MidiFile(ticks_per_beat=TB);t0=mido.MidiTrack();m.tracks.append(t0);t0.append(mido.MetaMessage('set_tempo',tempo=mido.bpm2tempo(bpm)))
    for ch,(pr,ns) in enumerate(parts):
        t=mido.MidiTrack();m.tracks.append(t);t+=[mido.Message('program_change',program=pr,channel=ch),mido.Message('control_change',control=91,value=60,channel=ch)];ev=[];a=0
        for b,d,n,v in ns: ev+=[(int(b*TB),1,n,v),(int((b+d)*TB)-4,0,n,0)]
        for b,on,n,v in sorted(ev,key=lambda e:(e[0],e[1])): t.append(mido.Message('note_on' if on else 'note_off',note=n,velocity=v,channel=ch,time=max(b-a,0)));a=max(b,a)
    m.save(W+name+'.mid');subprocess.run(['fluidsynth','-ni','-q','-g','.7','-r','44100','-F',W+name+'.wav','/usr/share/sounds/sf2/FluidR3_GM.sf2',W+name+'.mid'],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
# own little night waltz (clarinet + pizzicato), G minor
WZ=[(0,.8,67),(1,.4,70),(2,.4,69),(3,1.6,62),(5,.4,66),(6,.8,69),(7,.4,72),(8,.4,70),(9,1.6,67),(11,.4,67),(12,.8,75),(13,.4,74),(14,.4,72),(15,.8,70),(16,.4,69),(17,.4,67),(18,.8,66),(19,.4,69),(20,.4,66),(21,2.4,67)]
OO=[]
for bar,(ro,ch) in enumerate([(43,(58,62)),(38,(57,60)),(38,(57,60)),(43,(58,62)),(48,(60,63)),(43,(58,62)),(38,(57,60)),(43,(58,62))]*3): OO+=[(bar*3,.5,ro,96)]+[(bar*3+q,.3,n,66) for q in (1,2) for n in ch]
synth('waltz',[(71,[(b+24*k,d,n,92) for k in range(3) for b,d,n in WZ]),(45,OO)],150)
# Offenbach, can-can (1858, public domain), C major, trumpets + tuba
CC=[(0,1.9,60),(2,.45,62),(2.5,.45,65),(3,.45,64),(3.5,.45,62),(4,.9,67),(5,.9,67),(6,.45,67),(6.5,.45,69),(7,.45,64),(7.5,.45,65),(8,.9,62),(9,.9,62),(10,.45,62),(10.5,.45,65),(11,.45,64),(11.5,.45,62),(12,.45,60),(12.5,.45,72),(13,.45,71),(13.5,.45,69),(14,.45,67),(14.5,.45,65),(15,.45,64),(15.5,.45,62)]
OP=[(b*1.,.4,n,92) for b,n in enumerate([48,43,48,43,48,43,48,43,43,50,43,50,48,43,43,43]*2)]+[(b+.5,.3,n,60) for b in range(32) for n in ((64,67) if (b%16)//4 not in (2,) else (62,65))]
synth('cancan',[(56,[(b+16*k,d,n+12,86) for k in range(2) for b,d,n in CC]),(58,[x for x in OP if x[2]<55]),(45,[x for x in OP if x[2]>=55]),(47,[(b,.3,36,60) for b in range(0,32,2)])],290)
# Brahms, Wiegenlied (1868, public domain), celesta
LB=[(0,.5,64),(.5,.5,64),(1,1.5,67),(2.5,.5,64),(3,1,64),(4,2,67),(6,.5,64),(6.5,.5,67),(7,1,72),(8,1.5,71),(9.5,.5,69),(10,1,69),(11,1,67),(12,.5,62),(12.5,.5,64),(13,1,65),(14,1,62),(15,.5,62),(15.5,.5,64),(16,2,65)]
synth('lull',[(8,[(b,d+.6,n+12,88) for b,d,n in LB]),(46,[(1+3*k,1,n,52) for k,n in enumerate((48,48,48,48,43,43))]+[(2+3*k+q,.8,n,40) for k in range(6) for q in (0,1) for n in ((64,67) if k<4 else (62,65))])],104)
synth('wah',[(57,[(0,.42,65,104),(.5,.42,64,104),(1,.42,63,104),(1.5,1.7,62,110)])],118)
synth('soft',[(48,[(0,6,48,58),(0,6,60,56),(0,6,64,60),(0,6,67,56)]),(46,[(q*.5,.9,n,64) for q,n in enumerate((60,64,67,72,67,64,60,64,67,72,76,72))])],96)
mix=np.zeros((int((T+.05)*SR),2))
def add(x,t0,g=1.):
    if x.ndim==1: x=np.stack([x,x],1)
    i=max(int(t0*SR),0);x=x[:len(mix)-i];mix[i:i+len(x)]+=x*g
def rms(x): m=np.abs(x).max(1);return np.sqrt((x[m>.02]**2).mean())
def music(n,a,b,g,ss=0,fi=.02,fo=.2,dk=.45):
    x=wav(W+n+'.wav');k=g/rms(x);x=x[int(ss*SR):int((ss+b-a)*SR)]*k;t=a+np.arange(len(x))/SR;d=np.ones(len(t))
    for i in vs: d=np.minimum(d,1-dk*np.clip(np.minimum((t-vs[i]+.1)/.1,(vs[i]+D[i]+.15-t)/.15),0,1))
    e=np.minimum(np.clip((t-a)/fi,0,1),np.clip((a+len(x)/SR-t)/fo,0,1));add(x*(d*e)[:,None],a)
music('waltz',.9,S[3]-.02,.055,fi=.25,fo=.12);music('cancan',S[3]+.0,S[5]-.05,.085,fo=.12,dk=.5);music('waltz',S[5],S[6]-.02,.06,ss=9.6*.4,fi=.05,fo=.15);music('wah',fr(6,1)-.05,fr(6,1)+.95,.075,fo=.25,dk=.2)
music('soft',S[7]+.05,S[8]-.05,.05,fi=.2,fo=.3);music('lull',S[8]+.02,S[9],.055,fi=.1,fo=.02,dk=.4)
def click(t0,g=.32):      # light switch
    for dt,k in ((0,1.),(.045,.6)): q=tm(.05);add((V.hp(r.standard_normal(len(q)),2200)+.8*np.sin(2*np.pi*1900*q))*np.exp(-q*190)*k,t0+dt,g)
LON=[.16,S[9]];LOFF=[Q0-.35];[click(t) for t in LON+LOFF]
q=tm(S[5]-S[3]);sp=V.lp(V.hp(r.standard_normal(len(q)),500),5200)*(.75+.25*np.sin(2*np.pi*1.3*q))*np.minimum(np.clip(q/.05,0,1),np.clip((q[-1]-q)/.15,0,1));add(sp,S[3],.035)      # hose
for t0 in (S[3]+.25,S[3]+1.3,S[3]+2.3,S[4]+.9): q=tm(.35);add(V.lp(V.hp(r.standard_normal(len(q)),300),2600)*np.exp(-((q-.07)/.09)**2),t0,.12)   # splashes
for j in range(5): q=tm(.12);add(np.sin(2*np.pi*np.cumsum(500+900*q/.12)/SR)*np.sin(np.pi*q/.12),S[7]+.15+.33*j,.045)      # last drops
A0=fr(5,.86);cl=np.zeros(int(1.9*SR))      # the whole hospital claps
for _ in range(210):
    q=tm(.03);k=int(r.random()*(len(cl)-len(q)-1));cl[k:k+len(q)]+=V.hp(r.standard_normal(len(q)),900+900*r.random())*np.exp(-q*(130+90*r.random()))*(.4+.6*r.random())
e=np.arange(len(cl))/SR;add(cl/np.abs(cl).max()*np.minimum(np.clip(e/.25,0,1),np.clip((1.9-e)/.7,0,1)),A0,.13)
for j in range(2):      # snores during the question
    q=tm(.85);f=62+18*np.sin(np.pi*q/.85);x=V.lp((((np.cumsum(f)/SR)%1)*2-1)+.35*r.standard_normal(len(q)),700)*np.sin(np.pi*q/.85)**1.3;add(x,Q0+.15+1.25*j,.13)
    q=tm(.35);add(np.sin(2*np.pi*(900-500*q/.35)*q)*np.sin(np.pi*q/.35),Q0+1.02+1.25*j,.03)
G={i:.155 for i in vo};G.update({3:.150,8:.140,9:.165,1:.165})
for i in vo: add(vo[i],vs[i],G[i]/rms(vo[i]))
wavfile.write(W+'mix.wav',SR,(np.clip(mix,-1,1)*32767).astype(np.int16))
subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-i',W+'mix.wav','-af',f'alimiter=limit=0.7:level=false:attack=2:release=60,afade=t=out:st={T-.06}:d=0.06','-ar','44100',W+'a.wav'],check=True)
def reader(p):
    pr=subprocess.Popen(['ffmpeg','-nostdin','-v','quiet','-i',p,'-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE);last=None
    while True:
        b=pr.stdout.read(1080*1920*3)
        if len(b)<1080*1920*3: break
        last=np.frombuffer(b,np.uint8).reshape(1920,1080,3);yield last
    while True: yield last
def zoom(f,z,cx,cy):
    if z<1.002: return f.copy()
    w,h=1080/z,1920/z;x=min(max(cx-w/2,0),1080-w);y=min(max(cy-h/2,0),1920-h);return cv2.warpAffine(f,np.float32([[z,0,-x*z],[0,z,-y*z]]),(1080,1920),flags=cv2.INTER_LINEAR)
from concurrent.futures import ThreadPoolExecutor
with ThreadPoolExecutor(2) as ex: P=list(ex.map(lambda a:shot(*a),enumerate(SH)))
RD=[reader(p) for p in P];O=R+'video/S1_AI58_the_toilet.mp4'
en=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r',str(F),'-i','pipe:0','-i',W+'a.wav','-map','0:v','-map','1:a','-vf','scale=out_color_matrix=bt709:out_range=tv','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',O],stdin=subprocess.PIPE)
yy,xx=np.mgrid[0:1920:4,0:1080:4].astype(np.float32);DK=np.stack([.44+.10*np.exp(-(((xx-925)/230)**2+((yy-1190)/260)**2)),.34+.30*np.exp(-(((xx-925)/230)**2+((yy-1190)/260)**2)),.28+.42*np.exp(-(((xx-925)/230)**2+((yy-1190)/260)**2))],-1);DK=cv2.resize(DK,(1080,1920));DKI=(DK*255).astype(np.uint8)
def dark(t):   # 1 = light off
    return 1. if t<LON[0] or LOFF[0]<=t<LON[1] else 0.
for i in range(N):
    t=i/F;k=max(j for j,s in enumerate(SH) if t>=s[0]-1e-6);s=SH[k];f=next(RD[k]);z=s[5]*(1+(.012*(t-s[0]) if k in (0,2,5,9) else 0));f=zoom(f,z,s[6],s[7])
    if dark(t): f=cv2.multiply(f,DKI,scale=1/255)
    for c,o in zip(cap,C):
        if c[3]<=t<c[4]: over(f,o)
    over(f,WM);en.stdin.write(f.tobytes())
en.stdin.close();en.wait()
