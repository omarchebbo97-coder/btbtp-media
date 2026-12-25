#!/usr/bin/env python3
"""AI57 The court (Omar, 25 Dec 2026): the medicine bottle on trial. 3 Gemini clips cut into shots (slow parts re-timed with motion interpolation, no loops), own sneaky court tune (FluidR3), hammer hits, evil bed under the last line. No credits."""
import sys,os,json,subprocess,numpy as np,cv2,mido
from scipy.io import wavfile
R='/home/claude/btbtp-media/';SP='/home/claude/sp';W='/home/claude/pre/ai57/';os.makedirs(W,exist_ok=True);SR,F=44100,30
sys.path.insert(0,R+'tools');import villain_sound as V
def wav(p): _,x=wavfile.read(p);x=x.astype(float)/32768;return x if x.ndim==2 else np.stack([x,x],1)
REDO=set(int(a) for a in sys.argv[1:] if a.isdigit())   # lines with a second take: work/audio/ai57_lNN_v2.mp3
CUT={4:"aselect='not(between(t,0.95,1.75))',asetpts=N/SR/TB,",5:"aselect='not(between(t,1.28,2.52))',asetpts=N/SR/TB,"}   # shorter breath; one «أنا» instead of two
vo={}
for i in range(1,11):
    tr='silenceremove=start_periods=1:start_threshold=-42dB:start_silence=0.04';src=R+f'work/audio/ai57_l{i:02d}'+('_v2' if i in REDO else '')+'.mp3'
    sp={5:1.08,2:1.05,10:1.04}.get(i,1);subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-i',src,'-af',('' if i in REDO else CUT.get(i,''))+f'{tr},areverse,{tr},areverse,aresample=44100'+(f',atempo={sp}' if sp!=1 else ''),'-ar','44100','-ac','2',f'{W}v{i}.wav'],check=True);vo[i]=wav(f'{W}v{i}.wav')
b=wav(W+'v4.wav');subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-i',W+'v4.wav','-af',V.shift(3),'-ar','44100','-ac','2',W+'v4b.wav'],check=True);b2=wav(W+'v4b.wav')   # the lungs are twins: second voice a bit higher and a bit late
n=max(len(b),len(b2)+900);t4=np.zeros((n,2));t4[:len(b),0]+=b[:,0];t4[:len(b),1]+=.55*b[:,0];t4[900:900+len(b2),0]+=.4*b2[:,0];t4[900:900+len(b2),1]+=.75*b2[:,0];vo[4]=t4
D={i:len(vo[i])/SR for i in vo}
vs={1:.38};GAP={2:.14,3:.12,4:.16,5:.16,6:.18,7:.25,8:.45,9:.3,10:.3};S={1:0.}
for i in range(2,11): S[i]=vs[i-1]+D[i-1]+GAP[i]*.6;vs[i]=S[i]+GAP[i]*.4+(.36 if i==8 else 0)
E0=vs[10]+D[10]+.25;T=E0+3.0;N=int(round(T*F))
RED,GLD,GRN,BLU='rgba(110,18,38,.94)','rgba(176,128,30,.95)','rgba(72,108,48,.95)','rgba(61,88,108,.96)';ORG,PNK='rgba(168,78,18,.95)','rgba(150,72,86,.95)'
fr=lambda i,q:vs[i]+D[i]*q
cap=[('محكمة! مين بدّو يشتكي عالدوا؟','Court! Who wants to file a complaint about the medicine?',RED,vs[1],S[2]),
('أنا! من وراه وجع راس…','Me! He gives me headaches…',PNK,vs[2],fr(2,.49)),('والإيد بترجف وبتكبّ القهوة!','And the hand shakes and spills the coffee!',PNK,fr(2,.49),S[3]),
('وأنا علّالي الضغط!','And he raised my blood pressure!',RED,vs[3],S[4]),
('نحنا؟ خدوا نفس يا جماعة…','Us? Take a breath, everyone…',PNK,vs[4],fr(4,.71)),('ما عملّنا شي!','He did nothing to us!',PNK,fr(4,.71),S[5]),
('أنا؟ نفخة ولعيان نفس كل يوم…','Me? Bloating and nausea every day…',ORG,vs[5],fr(5,.65)),('بس مع الوقت خفّت القصة.','But with time it got better.',ORG,fr(5,.65),S[6]),
('شفتو؟ مش نفس الشي مع الكل.',"See? It's not the same for everyone.",ORG,vs[6],fr(6,.52)),('وبلاي، مين بيحمي الجديدة؟','And without me, who protects the new one?',ORG,fr(6,.52),S[7]),
('حضرة القاضية… لولاه ما كنت هون.',"Your Honour… without him I wouldn't be here.",GLD,vs[7],S[8]),
('براءة!','Innocent!',RED,vs[8],fr(8,.29)),('بس تحت المراقبة.','But under watch.',RED,fr(8,.29),S[9]),
('وإذا زعجك، ما توقّفو لحالك.',"And if he bothers you, don't stop him on your own.",GLD,vs[9],fr(9,.6)),('خبّر فريقك الطبي.','Tell your medical team.',GLD,fr(9,.6),S[10]),
('براءة… وبعد عندي خطط!','Innocent… and I still have plans!',ORG,vs[10],E0),
('لو كنت القاضي، شو بتحكم عالدوا؟','If you were the judge, what would you rule?',BLU,E0,T+1)]
js=[[f'c{k}',dict(ar=c[0],en=c[1],col=c[2],**({'end':1} if k==len(cap)-1 else {}))] for k,c in enumerate(cap)]
open(W+'cap.js','w').write("const {chromium}=require('%s/tpl/node_modules/playwright');const C=%s;(async()=>{const b=await chromium.launch({executablePath:'/opt/pw-browsers/chromium'});const p=await b.newPage({viewport:{width:1080,height:1920}});for(const [n,o] of C){await p.goto('file://%s/v2/cap2.html?n='+n+'#'+encodeURIComponent(JSON.stringify(o)));await p.evaluate(()=>document.fonts.ready.then(()=>1));await p.waitForTimeout(150);await p.screenshot({path:'%s'+n+'.png',omitBackground:true});}await b.close()})()"%(SP,json.dumps(js,ensure_ascii=False),SP,W))
subprocess.run(['node',W+'cap.js'],check=True)
def png(p):
    x=cv2.imread(p,-1);ys,xs=np.where(x[...,3]>0);y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1;c=x[y0:y1,x0:x1].astype(np.float32);return y0,y1,x0,x1,c[...,:3],c[...,3:]/255
C=[png(f'{W}c{k}.png') for k in range(len(cap))];WM=png(SP+'/v2/wm.png');print('caption bottoms',[int(o[1]) for o in C])
def over(f,o):
    y0,y1,x0,x1,c,m=o;q=f[y0:y1,x0:x1];f[y0:y1,x0:x1]=(q*(1-m)+c*m).astype(np.uint8)
# ---------- shots: (from, to, clip, source from, source to, zoom, cx, cy)
c1,c2,c3='ai57_c1_court.mp4','ai57_c2_complainants.mp4','ai57_c3_witness.mp4'
a5,b5=vs[5]+D[5]*.34,vs[5]+D[5]*.58
SH=[(0,1.45,c1,.2,1.65,1.6,300,880),(1.45,S[2],c1,1.65,3.1,1.0,540,960),(S[2],S[3],c2,.1,3.35,1.3,330,1000),(S[3],S[4],c2,3.4,5.35,1.3,770,1000),(S[4],S[5],c2,5.35,7.4,1.5,360,980),
(S[5],a5,c2,7.4,8.7,1.5,790,960),(a5,b5,c1,3.1,4.4,1.5,830,960),(b5,S[6],c2,8.7,9.95,1.5,790,960),
(S[6],S[7],c3,0,4.4,1.0,540,960),(S[7],S[8],c3,4.4,6.85,1.3,350,960),(S[8],S[9],c1,4.93,7.45,1.0,540,960),(S[9],S[10],c3,6.9,9.95,1.12,480,980),
(S[10],E0,c1,7.5,9.95,1.5,790,960),(E0,T+.1,c1,3.1,4.9,1.12,470,900)]
HIT=[.3,S[8]+(5.2-4.93)*(S[9]-S[8])/(7.45-4.93)]
print('length',round(T,1),{i:round(v,2) for i,v in vs.items()},'E0',round(E0,2),{i:round(d,2) for i,d in D.items()});print('speeds',[round((s[4]-s[3])/(s[1]-s[0]),2) for s in SH])
if '--dry' in sys.argv: sys.exit()
def shot(k,s):
    t0,t1,c,a,b,*_=s;sp=(b-a)/(t1-t0);o=f'{W}s{k}.mp4';vf=f'setpts=(PTS-STARTPTS)/{sp:.5f},'+(f'minterpolate=fps={F}:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1' if sp<.92 else f'fps={F}')+',tpad=stop_mode=clone:stop_duration=0.3,scale=1080:1920:flags=lanczos,unsharp=5:5:0.5'
    subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-ss',str(a),'-t',str(b-a),'-i',R+'video/clips/'+c,'-an','-vf',vf,'-c:v','libx264','-preset','ultrafast','-crf','10',o],check=True);return o
r=np.random.default_rng(9);tm=lambda d:np.arange(int(d*SR))/SR
# ---------- music: own sneaky court tune, D minor, 112 bpm: bassoon + pizzicato + soft timpani; warm strings under the witness
BPM=112;BT=60/BPM
def synth(name,parts,bpm):
    TB=480;m=mido.MidiFile(ticks_per_beat=TB);t0=mido.MidiTrack();m.tracks.append(t0);t0.append(mido.MetaMessage('set_tempo',tempo=mido.bpm2tempo(bpm)))
    for ch,(pr,ns) in enumerate(parts):
        t=mido.MidiTrack();m.tracks.append(t);t+=[mido.Message('program_change',program=pr,channel=ch),mido.Message('control_change',control=91,value=60,channel=ch)];ev=[];a=0
        for b,d,n,v in ns: ev+=[(int(b*TB),1,n,v),(int((b+d)*TB)-4,0,n,0)]
        for b,on,n,v in sorted(ev,key=lambda e:(e[0],e[1])): t.append(mido.Message('note_on' if on else 'note_off',note=n,velocity=v,channel=ch,time=max(b-a,0)));a=max(b,a)
    m.save(W+name+'.mid');subprocess.run(['fluidsynth','-ni','-q','-g','.7','-r','44100','-F',W+name+'.wav','/usr/share/sounds/sf2/FluidR3_GM.sf2',W+name+'.mid'],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
ML=[(0,.4,50),(1,.4,53),(1.5,.4,57),(2,.7,56),(3,.4,57),(4,.4,55),(5,.4,58),(5.5,.4,62),(6,.7,61),(7,.4,62),(8,.4,65),(8.5,.4,64),(9,.4,62),(9.5,.4,58),(10,.7,57),(11,.4,53),(12,.4,55),(12.5,.4,53),(13,.4,52),(13.5,.4,49),(14,1.2,50)]
PZ=[]
for bar,ro in enumerate((50,43,46,45)*8):
    PZ+=[(bar*4+q,.3,ro-(0 if q%2==0 else 5),92) for q in range(4)]+[(bar*4+q+.5,.2,n,58) for q in range(4) for n in {50:(62,65,69),43:(62,67,70),46:(62,65,70),45:(61,64,69)}[ro]]
synth('court',[(70,[(b+16*k,d,n,96) for k in range(8) for b,d,n in ML]),(45,PZ),(47,[(b,.5,38,62) for b in range(0,128,4)])],BPM)
synth('warm',[(48,[(0,4,50,60),(0,4,57,60),(0,4,65,64),(4,4,46,60),(4,4,58,60),(4,4,65,64),(8,4,53,60),(8,4,57,60),(8,4,69,64)]),(46,[(b,1,n,70) for b,n in zip(np.arange(0,12,.5),(62,65,69,74,69,65,62,65,58,62,65,70,65,62,58,62,53,57,60,65,69,65,60,57))])],84)
synth('ta',[(61,[(0,.18,n,112) for n in (57,62,65,69)]+[(.25,.18,n,112) for n in (57,62,65,69)]+[(.5,1.6,n,118) for n in (57,62,66,69,74)]),(47,[(.5,.8,38,110)])],120)
V.bed(W+'evil.wav',.9,9.0)
mix=np.zeros((int((T+.05)*SR),2))
def add(x,t0,g=1.):
    if x.ndim==1: x=np.stack([x,x],1)
    i=max(int(t0*SR),0);x=x[:len(mix)-i];mix[i:i+len(x)]+=x*g
def rms(x): m=np.abs(x).max(1);return np.sqrt((x[m>.02]**2).mean())
def music(n,a,b,g,ss=0,fi=.02,fo=.2,dk=.45):
    x=wav(W+n+'.wav');k=g/rms(x);x=x[int(ss*SR):int((ss+b-a)*SR)]*k;t=a+np.arange(len(x))/SR;d=np.ones(len(t))
    for i in vs: d=np.minimum(d,1-dk*np.clip(np.minimum((t-vs[i]+.1)/.1,(vs[i]+D[i]+.15-t)/.15),0,1))
    e=np.minimum(np.clip((t-a)/fi,0,1),np.clip((a+len(x)/SR-t)/fo,0,1));add(x*(d*e)[:,None],a)
BAR=4*BT
music('court',.32,S[4],.085);music('court',S[4]+.0,S[7]-.02,.06,ss=2*BAR,fo=.4);music('warm',S[7]-.1,S[8]+.0,.075,fi=.3,fo=.12);music('ta',HIT[1]+.02,S[9]+.2,.085,fo=.5,dk=.55);music('warm',S[9],S[10]-.05,.05,ss=2.86,fi=.3,fo=.3);music('evil',S[10]-.55,E0+.1,.10,fi=.3,fo=.35,dk=.5);music('court',E0,T,.095,ss=0,fo=.6)
def knock(t0,g):
    q=tm(.35);x=(np.sin(2*np.pi*185*q)*np.exp(-q*26)+.7*np.sin(2*np.pi*430*q)*np.exp(-q*42)+.4*np.sin(2*np.pi*980*q)*np.exp(-q*70))+.5*V.hp(r.standard_normal(len(q)),1200)*np.exp(-q*160);add(V.verb(np.stack([x,x],1),.5,.12),t0,g)
for h in HIT: knock(h,.5);knock(h+.0,.0)
def murmur(a,b,g):   # small crowd: many low vowels
    q=tm(b-a);x=sum(V.lp(V.hp(r.standard_normal(len(q)),f),f*1.5)*(.4+.6*np.abs(np.sin(2*np.pi*(1.5+r.random()*2.5)*q+r.random()*6))) for f in (220,340,480,700));x/=np.abs(x).max();add(x*np.minimum(np.clip(q/.2,0,1),np.clip((b-a-q)/.3,0,1)),a,g)
murmur(HIT[1]+.1,S[9],.05);murmur(S[3]+.1,S[4]+.2,.03)
for j in range(3): q=tm(.09);add(np.sin(2*np.pi*np.cumsum(1500-900*q/.09)/SR)*np.exp(-q*30),fr(2,.8)+.13*j,.05)     # coffee drops
for j in range(4):
    for dt,g in ((0,.22),(.16,.14)): q=tm(.16);add(np.sin(2*np.pi*np.cumsum(62+40*np.exp(-q*60))/SR)*np.exp(-q*22),S[3]+.05+.42*j+dt,g)     # heartbeat
G={i:.155 for i in vo};G.update({1:.160,9:.160,10:.150})
for i in vo:
    x=vo[i]
    if i==10:   # evil: deeper, with a growl and a dark echo
        V.voice(W+'v10.wav',W+'v10e.wav',.97);x=wav(W+'v10e.wav')
    add(x,vs[i],G[i]/rms(vo[i] if i!=10 else x[:int(D[10]*SR)]))
wavfile.write(W+'mix.wav',SR,(np.clip(mix,-1,1)*32767).astype(np.int16))
subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-i',W+'mix.wav','-af',f'alimiter=limit=0.7:level=false:attack=2:release=60,afade=t=out:st={T-.4}:d=0.4','-ar','44100',W+'a.wav'],check=True)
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
RD=[reader(p) for p in P];O=R+'video/S1_AI57_the_court.mp4'
en=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r',str(F),'-i','pipe:0','-i',W+'a.wav','-map','0:v','-map','1:a','-vf','scale=out_color_matrix=bt709:out_range=tv','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',O],stdin=subprocess.PIPE)
for i in range(N):
    t=i/F;k=max(j for j,s in enumerate(SH) if t>=s[0]-1e-6);s=SH[k];f=next(RD[k]);z=s[5]*(1+(.012*(t-s[0]) if k in (2,4,9,12) else 0));f=zoom(f,z,s[6],s[7])
    for c,o in zip(cap,C):
        if c[3]<=t<c[4]: over(f,o)
    over(f,WM);en.stdin.write(f.tobytes())
en.stdin.close();en.wait()
