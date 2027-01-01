#!/usr/bin/env python3
"""Mosquito food critic (Omar, 1 Jan 2027). 3 Gemini clips + existing character pictures, own music, sounds in code. No credits.
Needs: /home/claude/sp (see README), sources in M, repo refs/."""
import sys,os,json,subprocess,numpy as np,cv2,mido
from scipy.io import wavfile
R='/home/claude/repo/';SP='/home/claude/sp';W='/home/claude/w/b/';M='/mnt/project-files/mosquito-video/';SR,F=44100,30;O=sys.argv[1] if len(sys.argv)>1 and not sys.argv[1].startswith('-') else W+'out.mp4'
sys.path.insert(0,R+'tools');import villain_sound as V
ff=['ffmpeg','-nostdin','-v','error','-y']
def wav(p): _,x=wavfile.read(p);x=x.astype(float)/32768;return x if x.ndim==2 else np.stack([x,x],1)
IDS=['01_mosquito','02_friend','03_mosquito','04_mosquito','05a_mosquito','05b_bottle','06a_souad','06b_mosquito','07_omar','08_mosquito'];K=[n.split('_')[0].lstrip('0') for n in IDS];vo={}
for k,n in zip(K,IDS):
    tr='silenceremove=start_periods=1:start_threshold=-42dB:start_silence=0.03'
    if not os.path.exists(f'{W}v{k}.wav'): subprocess.run(ff+['-i',M+f'voices/line{n}.mp3','-af',f'{tr},areverse,{tr},areverse','-ar','44100','-ac','2',f'{W}v{k}.wav'],check=True)
    vo[k]=wav(f'{W}v{k}.wav')
D={k:len(v)/SR for k,v in vo.items()};GAP={'2':.10,'3':.14,'4':.18,'5a':.22,'5b':.28,'6a':.75,'6b':.14,'7':.25,'8':.18}
vs={'1':.12};
for a,b in zip(K,K[1:]): vs[b]=vs[a]+D[a]+GAP[b]
S={k:vs[k]-min(GAP.get(k,0),.2)*.6 for k in K};S['1']=0;E8=vs['8']+D['8']
P0=E8+.05;P1=P0+.85;H1=P1+.75;FL=H1+2.6;T=FL+3.0;N=int(round(T*F))       # spray, wide eyes, hug + flight, end card
at=lambda k,s:vs[k]+s*D[k]/RAW[k]
RAW={'1':2.56,'2':1.44,'3':5.28,'4':4.72,'5a':2.16,'5b':1.6,'6a':2.64,'6b':2.32,'7':3.44,'8':3.28}
MO,FR,BO,SO,OM,EN='rgba(38,58,82,.95)','rgba(176,72,112,.95)','rgba(186,92,28,.96)','rgba(62,112,84,.95)','rgba(150,104,24,.96)','rgba(61,88,108,.96)'
X3a,X3b,X3c,X4a,X4b,X4c,X8a,X8b=at('3',1.45),at('3',2.05),at('3',3.80),at('4',.95),at('4',2.20),at('4',3.35),at('8',.95),at('8',2.04)
X6=vs['6a']+.42*D['6a'];X7=vs['7']+.30*D['7']
cap=[('قرصت واحد… طلعوا تلاتة!','I bit one person… and got three!',MO,0,S['2']),
('كيف يعني تلاتة؟!','What do you mean, three?!',FR,vs['2'],S['3']),
('الكبد من حدا غريب…','The liver is from a stranger…',MO,vs['3'],X3b),('ممم، شاي بحليب.','Mmm, tea with milk.',MO,X3b,X3c),('هيدا من لندن!','This one is from London!',MO,X3c,S['4']),
('والكلوة؟ هيدي من خيّو!','And the kidney? From his brother!',MO,vs['4'],X4b),('نفس الطبخة، بس بهار زيادة!','Same recipe, just extra spice!',MO,X4b,S['5a']),
('يييه! وشو هالمرّ؟!','Ewww! What is this bitter thing?!',MO,vs['5a'],S['5b']),
('أنا. كل يوم.','Me. Every day.',BO,vs['5b'],vs['5b']+D['5b']+.12),
('ونحنا؟! نحنا الأصليّين!','And us?! We are the originals!',SO,vs['6a'],S['6b']),
('إنتو خالصة مدّتكن يا خالتي!','You two are past your expiry date, auntie!',MO,vs['6b'],S['7']),
('نصيحة؟ جرّبي جارنا.','Some advice? Try our neighbour.',OM,vs['7'],at('7',2.15)),('دمّو سادة!','His blood is plain!',OM,at('7',2.15),S['8']),
('سادة؟! بعد هالبوفيه؟!','Plain?! After this buffet?!',MO,vs['8'],X8b),('لفّولي الباقي!','Wrap up the leftovers for me!',MO,X8b,P0),
('لو ناموسة داقتك، شو بتكون طعمتك؟','If a mosquito tasted you, what would you taste like?',EN,FL-.25,T+1)]
js=[[f'c{k}',dict(ar=c[0],en=c[1],col=c[2],**({'end':1} if k==len(cap)-1 else {}))] for k,c in enumerate(cap)]
STK=[('tea','🫖🥛'),('pep','🌶️'),('star','⭐')]
html=lambda b:'data:text/html;charset=utf-8,'+__import__('urllib.parse',fromlist=['quote']).quote('<style>body{margin:0;background:transparent}</style>'+b)
pages=[[n,html(f'<div style="font-size:200px;padding:30px;font-family:Noto Color Emoji;filter:drop-shadow(0 8px 14px rgba(0,0,0,.4))">{e}</div>')] for n,e in STK]
open(W+'wm.html','w').write("<style>@font-face{font-family:S;src:url(%s/tpl/node_modules/@fontsource/source-sans-3/files/source-sans-3-latin-600-normal.woff2)}body{margin:0;background:transparent}div{position:absolute;left:64px;top:1490px;font:34px S;color:rgba(255,255,255,.36)}</style><div>@omar_organtransplants</div>"%SP)
pages.append(['wm','file://'+W+'wm.html'])
open(W+'cap.js','w').write("const {chromium}=require('%s/tpl/node_modules/playwright');const C=%s,P=%s;(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});for(const [n,o] of C){await p.goto('file://%s/v2/cap2.html?n='+n+'#'+encodeURIComponent(JSON.stringify(o)));await p.evaluate(()=>{document.getElementById('ar').style.textWrap='balance';return document.fonts.ready.then(()=>1)});await p.waitForTimeout(120);await p.screenshot({path:'%s'+n+'.png',omitBackground:true})}for(const [n,u] of P){await p.goto(u);await p.evaluate(()=>document.fonts.ready.then(()=>1));await p.waitForTimeout(120);await p.screenshot({path:'%s'+n+'.png',omitBackground:true})}await b.close()})()"%(SP,json.dumps(js,ensure_ascii=False),json.dumps(pages),SP,W,W))
subprocess.run(['node',W+'cap.js'],check=True)
def png(p):
    x=cv2.imread(p,-1);ys,xs=np.where(x[...,3]>0);y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1;c=x[y0:y1,x0:x1].astype(np.float32);return y0,y1,x0,x1,c[...,:3],c[...,3:]/255
C=[png(f'{W}c{k}.png') for k in range(len(cap))];WM=png(W+'wm.png');ST={n:png(W+n+'.png') for n,_ in STK};print('caption bottoms',[int(o[1]) for o in C])
def over(f,o):
    y0,y1,x0,x1,c,m=o;q=f[y0:y1,x0:x1];f[y0:y1,x0:x1]=(q*(1-m)+c*m).astype(np.uint8)
def stick(f,n,cx,cy,sc,rot):       # sticker that pops in
    *_,c,m=ST[n];a=np.dstack([c*m,m*255]);h,w=a.shape[:2];A=cv2.getRotationMatrix2D((w/2,h/2),rot,sc);A[:,2]+=(cx-w/2,cy-h/2);g=cv2.warpAffine(a,A,(1080,1920),flags=cv2.INTER_AREA);m=g[...,3:]/255;f[:]=(f*(1-m)+g[...,:3]).clip(0,255).astype(np.uint8)
# ---------- pictures
def pic(p,w=2160):
    x=cv2.imread(p);h0,w0=x.shape[:2]
    if h0*9>w0*16: d=(h0-w0*16//9)//2;x=x[d:d+w0*16//9]
    else: d=(w0-h0*9//16)//2;x=x[:,d:d+h0*9//16]
    return cv2.resize(x,(w,w*16//9),interpolation=cv2.INTER_LANCZOS4)
I={'friend':pic(M+'pictures/mosquito_line2_friend.jpg'),'win':pic(M+'pictures/neighbour_window_line7.jpg'),'spray':pic(M+'pictures/spray_hand.jpg'),'liver':pic(R+'refs/liver_master.jpg'),'kid':pic(R+'refs/newkidney_master.png'),'aunt':pic(R+'refs/aunties_master.png')}
pl=cv2.imread('/home/claude/w/plate.png')[250:1198,122:655];pl=cv2.resize(pl,(1080,1920),interpolation=cv2.INTER_LANCZOS4);I['arm']=pl
bt=cv2.imread(R+'refs/medicine_prograf_ar.jpg');bt=cv2.resize(bt,(bt.shape[1]//2,bt.shape[0]//2));bm=cv2.imread('/home/claude/w/bm.png',0);bm[1140:,566:]=0
bm=cv2.GaussianBlur(cv2.erode(bm,np.ones((3,3))),(0,0),1.2);ys,xs=np.where(bm>9);bt=bt[ys.min():ys.max()+1,xs.min():xs.max()+1];bm=bm[ys.min():ys.max()+1,xs.min():xs.max()+1]
z=1.12;bt=cv2.resize(bt,None,fx=z,fy=z,interpolation=cv2.INTER_CUBIC).astype(np.float32);bm=cv2.resize(bm,None,fx=z,fy=z).astype(np.float32)/255;bt*=np.float32([.90,.97,1.])
def bottle(t):      # slides in from the right onto the arm, outside the body
    q=min(t/.24,1);x=int(1080*(1-(1-(1-q)**3)))+(1080-bt.shape[1])//2;sq=1+.05*np.exp(-max(t-.24,0)*9)*np.sin(max(t-.24,0)*38);f=pl.astype(np.float32);h=int(bt.shape[0]*sq);b=cv2.resize(bt,(bt.shape[1],h));m=cv2.resize(bm,(bt.shape[1],h));base=1555
    yy,xx=np.mgrid[0:1920,0:1080].astype(np.float32);f*=(1-.55*np.exp(-(((xx-x-bt.shape[1]/2)/270)**2+((yy-base+8)/34)**2)))[...,None]
    y0=base-h;x1=min(1080,x+b.shape[1])
    if x<1080: mm=m[:,:x1-x,None];f[y0:base,x:x1]=f[y0:base,x:x1]*(1-mm)+b[:,:x1-x]*mm
    return f.clip(0,255).astype(np.uint8)
# ---------- shots: (from, to, source, from, to, zoom start, zoom end, cx, cy)   clip number = Gemini clip
SH=[(0,S['2'],1,0.,2.55,1.0,1.06,500,700),(S['2'],S['3'],'friend',0,0,1.02,1.22,470,850),
(S['3'],X3a,1,3.55,4.95,1.0,1.05,600,900),(X3a,X3b,'liver',0,0,1.0,1.06,540,1000),(X3b,X3c,1,6.5,8.3,1.14,1.22,540,600),(X3c,S['4'],'liver',0,0,1.28,1.42,540,1000),
(S['4'],X4a,1,5.0,5.95,1.1,1.14,620,1100),(X4a,X4b,'kid',0,0,1.12,1.26,540,1000),(X4b,X4c,1,8.25,9.1,1.14,1.18,540,600),(X4c,S['5a'],1,1.95,3.15,1.24,1.3,520,600),
(S['5a'],S['5b'],2,.45,2.75,1.04,1.16,500,650),(S['5b'],vs['5b']+D['5b']+.12,'bottle',0,0,1.0,1.05,540,1000),(vs['5b']+D['5b']+.12,S['6a'],2,4.45,5.1,1.2,1.22,520,700),
(S['6a'],X6,'aunt',0,0,1.0,1.05,540,950),(X6,S['6b'],'aunt',0,0,1.5,1.62,760,1010),(S['6b'],S['7'],2,7.55,9.9,1.14,1.2,520,650),
(S['7'],X7,2,6.8,7.7,1.0,1.02,540,900),(X7,S['8'],'win',0,0,1.28,1.6,420,480),
(S['8'],P0,3,.0,3.5,1.24,1.24,1000,700),(P0,P1,'spray',0,0,1.0,1.07,560,800),(P1,H1,3,5.35,6.1,1.3,1.36,520,650),(H1,FL,3,7.35,9.95,1.0,1.0,540,900),(FL,T+.1,'arm',0,0,1.0,1.03,540,960)]
print('length',round(T,1),{k:round(v,2) for k,v in vs.items()},'spray',round(P0,2),'end',round(FL,2));print('cuts',[round(s[0],2) for s in SH]);print('speeds',[round((s[4]-s[3])/(s[1]-s[0]),2) for s in SH if isinstance(s[2],int)])
if '--dry' in sys.argv: sys.exit()
def shot(a):
    k,s=a
    if not isinstance(s[2],int): return None
    t0,t1,c,a,b=s[:5];sp=(b-a)/(t1-t0);o=f'{W}s{k}.mp4';vf=f'setpts=(PTS-STARTPTS)/{sp:.5f},'+(f'minterpolate=fps={F}:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1' if sp<.9 else f'fps={F}')+',tpad=stop_mode=clone:stop_duration=0.4,scale=1080:1920:flags=lanczos,unsharp=5:5:0.5'
    subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-ss',str(a),'-t',str(b-a),'-i',M+f'clips/Clip {c} from Gemini.mp4','-an','-vf',vf,'-c:v','libx264','-preset','ultrafast','-crf','10',o],check=True);return o
r=np.random.default_rng(9);tm=lambda d:np.arange(int(d*SR))/SR
def synth(name,parts,bpm):
    TB=480;m=mido.MidiFile(ticks_per_beat=TB);t0=mido.MidiTrack();m.tracks.append(t0);t0.append(mido.MetaMessage('set_tempo',tempo=mido.bpm2tempo(bpm)))
    for ch,(pr,ns) in enumerate(parts):
        t=mido.MidiTrack();m.tracks.append(t);t+=[mido.Message('program_change',program=pr,channel=ch),mido.Message('control_change',control=91,value=55,channel=ch)];ev=[];a=0
        for b,d,n,v in ns: ev+=[(int(b*TB),1,n,v),(int((b+d)*TB)-4,0,n,0)]
        for b,on,n,v in sorted(ev,key=lambda e:(e[0],e[1])): t.append(mido.Message('note_on' if on else 'note_off',note=n,velocity=v,channel=ch,time=max(b-a,0)));a=max(b,a)
    m.save(W+name+'.mid');subprocess.run(['fluidsynth','-ni','-q','-g','.7','-r','44100','-F',W+name+'.wav','/usr/share/sounds/sf2/FluidR3_GM.sf2',W+name+'.mid'],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
# own little restaurant waltz in A minor: accordion tune, pizzicato "oom-pah-pah"
ME=[(0,1,76),(1,.5,75),(1.5,.5,76),(2,1,72),(3,2,69),(5,1,71),(6,1,72),(7,.5,71),(7.5,.5,72),(8,1,68),(9,2.6,64),(12,1,74),(13,.5,73),(13.5,.5,74),(14,1,71),(15,2,68),(17,1,71),(18,1,72),(19,.5,71),(19.5,.5,68),(20,1,71),(21,2.6,69)]
OO=[]
for bar,(ro,ch) in enumerate([(45,(60,64)),(45,(60,64)),(40,(59,62)),(40,(56,62)),(38,(57,62)),(40,(56,62)),(40,(56,62)),(45,(60,64))]*3): OO+=[(bar*3,.5,ro,96)]+[(bar*3+q,.3,n,66) for q in (1,2) for n in ch]
synth('wz',[(21,[(b+24*k,d,n,88) for k in range(3) for b,d,n in ME]),(45,OO)],168)
synth('bells',[(14,[(0,1,68,100),(1,1,64,100),(2,1,66,100),(3,2.5,59,104)])],210)       # Westminster chimes, public domain
synth('wah',[(57,[(0,.42,65,104),(.5,.42,64,104),(1,.42,63,104),(1.5,1.7,62,110)])],150)
synth('ta',[(56,[(0,.3,64,100),(.35,.3,68,100),(.7,1.4,69,108)]),(45,[(0,.3,52,90),(.35,.3,52,90),(.7,.6,45,100)])],120)
mix=np.zeros((int((T+.05)*SR),2))
def add(x,t0,g=1.):
    if x.ndim==1: x=np.stack([x,x],1)
    i=max(int(t0*SR),0);x=x[:len(mix)-i];mix[i:i+len(x)]+=x*g
def rms(x): m=np.abs(x).max(1);return np.sqrt((x[m>.02]**2).mean())
def music(n,a,b,g,ss=0,fi=.02,fo=.2,dk=.45):
    x=wav(W+n+'.wav');k=g/rms(x);x=x[int(ss*SR):int((ss+b-a)*SR)]*k;t=a+np.arange(len(x))/SR;d=np.ones(len(t))
    for i in vs: d=np.minimum(d,1-dk*np.clip(np.minimum((t-vs[i]+.1)/.1,(vs[i]+D[i]+.15-t)/.15),0,1))
    e=np.minimum(np.clip((t-a)/fi,0,1),np.clip((a+len(x)/SR-t)/fo,0,1));add(x*(d*e)[:,None],a)
bar=3*60/168
music('wz',S['3'],S['5a'],.055,fi=.1,fo=.06);music('bells',X3c-.05,X3c+1.8,.05,fo=.5,dk=.3);music('wah',vs['5b']+D['5b']-.05,S['6a']+.35,.06,fo=.25,dk=.5)
music('wz',S['6a']+.3,P0,.05,ss=8*bar,fi=.15,fo=.04);music('ta',FL-.3,FL+1.6,.07,fo=.5)
music('wz',FL+1.0,T,.035,ss=0,fi=.3,fo=.35)
def buzz(t0,d,f0,f1,g,a=.05,rel=.15,pan=None):      # mosquito wings
    q=tm(d);f=np.linspace(f0,f1,len(q))*(1+.025*np.sin(2*np.pi*7*q)+.012*np.sin(2*np.pi*19*q));p=np.cumsum(f)/SR;x=sum(np.sin(2*np.pi*p*h)/h**1.1 for h in (1,2,3,4,5));x*=np.minimum(np.clip(q/a,0,1),np.clip((d-q)/rel,0,1))
    if pan: z=q/d;x=np.stack([x*(1-.75*z),x*(.5+.5*z)],1)
    add(x,t0,g)
buzz(0,.5,470,560,.022,a=.01,rel=.4);buzz(S['2']-.05,.35,660,700,.014);buzz(H1+.15,1.1,430,620,.03);buzz(H1+1.2,1.7,620,900,.045,rel=1.3,pan=1)
def slurp(t0,d): q=tm(d);x=V.lp(V.hp(r.standard_normal(len(q)),700),3800)*(.55+.45*np.sin(2*np.pi*(16+10*q/d)*q))*np.sin(np.pi*q/d)**.6;x+=.35*np.sin(2*np.pi*np.cumsum(320+700*(q/d)**2)/SR)*np.sin(np.pi*q/d);add(x,t0,.05)
slurp(X3b-.55,.5);slurp(X4a-.45,.45)
def pop(t0,g=.13): q=tm(.13);add(np.sin(2*np.pi*np.cumsum(380+900*q/.13)/SR)*np.exp(-q*26),t0,g)
def thud(t0,g=.3): q=tm(.22);add(np.sin(2*np.pi*np.cumsum(60+110*np.exp(-q*40))/SR)*np.exp(-q*20)+.25*V.lp(r.standard_normal(len(q)),900)*np.exp(-q*60),t0,g)
def whoosh(t0,d=.28,g=.09): q=tm(d);add(V.lp(V.hp(r.standard_normal(len(q)),500),4200)*np.sin(np.pi*q/d)**2,t0,g)
TEA,PEP=X3b+.18,X4c+.05;pop(TEA);pop(PEP);thud(1.05,.16);whoosh(S['5b'],.24);thud(S['5b']+.22);q=tm(.5)
for j in range(14): add(V.hp(r.standard_normal(int(.012*SR)),2500)*np.exp(-np.arange(int(.012*SR))/SR*300),S['5b']+.2+.02*j+.01*r.random(),.05*(1-j/16))     # pills rattle
whoosh(X7,.35,.05)
q=tm(.55);add(V.hp(r.standard_normal(len(q)),3000)*np.minimum(np.clip(q/.015,0,1),np.clip((.55-q)/.12,0,1)),P0+.2,.11)     # pssst
q=tm(.03);add(np.sin(2*np.pi*1500*q)*np.exp(-q*150),P0+.17,.2);thud(H1+.02,.15)
for k in vo: add(vo[k],vs[k],.155/rms(vo[k]))
wavfile.write(W+'mix.wav',SR,(np.clip(mix,-1,1)*32767).astype(np.int16))
subprocess.run(ff+['-i',W+'mix.wav','-af',f'alimiter=limit=0.7:level=false:attack=2:release=60,afade=t=out:st={T-.15}:d=0.15','-ar','44100',W+'a.wav'],check=True)
def reader(p):
    pr=subprocess.Popen(['ffmpeg','-nostdin','-v','quiet','-i',p,'-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE);last=None
    while True:
        b=pr.stdout.read(1080*1920*3)
        if len(b)<1080*1920*3: break
        last=np.frombuffer(b,np.uint8).reshape(1920,1080,3);yield last
    while True: yield last
def cam(f,z,cx,cy):
    k=f.shape[1]/1080
    if k==1 and z<1.002: return f.copy()
    w,h=1080/z,1920/z;x=min(max(cx-w/2,0),1080-w);y=min(max(cy-h/2,0),1920-h);return cv2.warpAffine(f,np.float32([[z/k,0,-x*z],[0,z/k,-y*z]]),(1080,1920),flags=cv2.INTER_AREA if k>1 else cv2.INTER_LINEAR)
from concurrent.futures import ThreadPoolExecutor
with ThreadPoolExecutor(4) as ex: P=list(ex.map(shot,enumerate(SH)))
RD=[reader(p) if p else None for p in P]
sm=V.lp(np.abs(mix[:,0]),8)
en=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r',str(F),'-i','pipe:0','-i',W+'a.wav','-map','0:v','-map','1:a','-vf','scale=out_color_matrix=bt709:out_range=tv','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',O],stdin=subprocess.PIPE)
RN=np.random.default_rng(3);mist=cv2.GaussianBlur(RN.random((1920,1080)).astype(np.float32),(0,0),38);mist=(mist-mist.min())/(mist.max()-mist.min());mist=np.hstack([mist,mist[:,::-1]]);yy,xx=np.mgrid[0:1920,0:1080].astype(np.float32)
def sticker(f,n,t0,t,cx,cy):
    q=t-t0
    if 0<=q: s=min(q/.12,1)*(1+.25*np.exp(-q*9)*np.cos(q*26));stick(f,n,cx,cy-10*np.sin(q*4),max(s,.05),8*np.sin(q*5))
for i in range(N):
    t=i/F;k=max(j for j,s in enumerate(SH) if t>=s[0]-1e-6);s=SH[k];u=(t-s[0])/(s[1]-s[0]);z=s[5]+(s[6]-s[5])*(1-(1-u)**2 if not isinstance(s[2],int) else u)
    if s[2]=='bottle': f=bottle(t-s[0])
    elif isinstance(s[2],int): f=next(RD[k])
    else: f=I[s[2]]
    cy=s[8]
    if s[2] in('friend','aunt'): cy+=7*np.sin((t-s[0])*17)*min(sm[int(t*SR)]*10,1)      # small nod while they speak
    f=cam(f,z,s[7],cy)
    if s[2]=='spray' and t>P0+.2:
        g=min((t-P0-.2)/.35,1);m=np.exp(-((yy-330-.05*(xx-900))/(60+320*g))**2)*np.clip((xx-870+20)/90,0,1)*(.5+.5*np.roll(mist,int(900*(t-P0)),1)[:,:1080])*.85;f=(f+(255-f)*m[...,None]*min(g*3,1)).astype(np.uint8)
    if P1<=t<H1:
        m=np.clip((900*(t-P1)/.5+250-xx)/500,0,1)*(.25+.75*np.roll(mist,int(700*(t-P1)),1)[:,:1080])*.42;f=(f+(245-f.astype(np.float32))*m[...,None]).clip(0,255).astype(np.uint8)
    if k==4: sticker(f,'tea',TEA,t,815,1290)
    if k==9: sticker(f,'pep',PEP,t,880,1290)
    for c,o in zip(cap,C):
        if c[3]<=t<c[4]: over(f,o)
    over(f,WM);en.stdin.write(f.tobytes())
en.stdin.close();en.wait()
