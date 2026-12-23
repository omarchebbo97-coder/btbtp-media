#!/usr/bin/env python3
"""AI52 + AI53: the salt series, parts 2 and 3 (Omar, 23 Dec 2026). usage: build_salt23.py 2|3
Clips + moving stills, code-made sound (villain bed / playful plucks), «صوديوم» tags, watermark on every frame. No credits."""
import sys,os,json,subprocess,numpy as np,cv2
from scipy.io import wavfile
from PIL import Image,ImageDraw,ImageFont
P=int(sys.argv[1]);R='/home/claude/btbtp-media/';sys.path.insert(0,R+'tools');import villain_sound as V
SP='/home/claude/sp';W=f'/home/claude/pre/salt{P}/';os.makedirs(W,exist_ok=True);SR,F=44100,30;ep={2:'ai52',3:'ai53'}[P]
r=np.random.default_rng(5)
A=lambda i:f'{R}work/audio/{ep}_l0{i}_t.wav'
def wav(p): _,x=wavfile.read(p);x=x.astype(float)/32768;return x if x.ndim==2 else np.stack([x,x],1)
RED,BRN,GLD,BLU,GRN='rgba(110,18,38,.94)','rgba(94,74,58,.94)','rgba(176,128,30,.94)','rgba(61,88,108,.95)','rgba(72,108,48,.95)'
if P==2:
    n=6;vil=(1,3,4);TV,TN=1.08,1.05;pitch={}
    pre={1:.75,2:.12,3:.1,4:.1,5:.12,6:.42};gap={1:.18,2:.22,3:.22,4:.3,5:.2,6:2.8}
else:
    n=7;vil=();TV,TN=1.0,1.04;pitch={2:1.5,6:1.5}
    pre={1:.3,2:.1,3:.1,4:.1,5:.35,6:.15,7:.12};gap={1:.2,2:.2,3:.22,4:.25,5:.45,6:.22,7:2.9}
vo={};D={}
for i in range(1,n+1):
    D[i]=len(V.rd(A(i),'anull'))/SR/(TV if i in vil else TN)
    if i in vil: V.voice(A(i),f'{W}v{i}.wav',TV)
    else: subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-i',A(i),'-af',(V.shift(pitch[i])+',' if i in pitch else '')+f'atempo={TN}','-ar','44100','-ac','2',f'{W}v{i}.wav'],check=True)
    vo[i]=wav(f'{W}v{i}.wav')
st={};t=0
for i in range(1,n+1): st[i]=t;t+=pre[i]+D[i]+gap[i]
T=t;N=int(round(T*F));vs={i:st[i]+pre[i] for i in st};w=lambda i,x:vs[i]+x/(TV if i in vil else TN);st[n+1]=T;E0=vs[n]+D[n]+.15
print('length',round(T,1),{i:round(vs[i],2) for i in vs})
if P==2: cap=[('خبّيتني بالخزانة؟','You hid me in the cupboard?',RED,vs[1],w(1,2.4)),('أنا أصلاً بالخبز!',"I'm already in the bread!",RED,w(1,2.4),st[2]),
 ('ما حدا رشّ ملح اليوم…','Nobody added salt today…',GLD,vs[2],w(2,1.7)),('مين هيدا اللي وصل؟','So who just arrived?',GLD,w(2,1.7),st[3]),
 ('في ملح إنت بترشّو…',"There's the salt you add…",RED,vs[3],w(3,2.1)),('وفي ملح واصل قبلك.','and the salt that got there before you.',RED,w(3,2.1),st[4]),
 ('بالجبنة… بالمرتديلا…','In the cheese… in the mortadella…',RED,vs[4],w(4,2.3)),('وبالكاتشب!','and in the ketchup!',RED,w(4,2.3),st[5]),
 ('ما رح نلغيك…',"We won't cancel you…",GLD,vs[5],w(5,1.25)),('بس رح نفتّش على اسمك التاني،',"but we'll look for your other name,",GLD,w(5,1.25),w(5,3.4)),('عالعلبة.','on the label.',GLD,w(5,3.4),st[6]),
 ('صوديوم؟!','Sodium?!',BRN,vs[6],w(6,.88)),('أوف… انكشفت!','Oof… busted!',BRN,w(6,.88),E0),('شو أكتر أكلة طلع فيها ملح وما توقّعتها؟','Which food surprised you with its salt?',BLU,E0,T+1)]
else: cap=[('ولو! مين قاعد محلّي؟!',"Hey! Who's sitting in my place?!",BRN,vs[1],st[2]),('أهلا! أنا الحامض…',"Hi! I'm Lemon…",GRN,vs[2],w(2,1.85)),('وهيدا رفيقي التوم.','and this is my friend Garlic.',GRN,w(2,1.85),st[3]),
 ('بس بلاي، الأكل ما إلو طعمة!','But without me, food has no taste!',BRN,vs[3],st[4]),('بالأوّل بس…','Only at first…',GLD,vs[4],w(4,1.35)),('شوي شوي، لساننا بيتعوّد.','Little by little, our tongue gets used to it.',GLD,w(4,1.35),st[5]),
 ('يعني خلص…',"So that's it…",BRN,vs[5],w(5,1.45)),('ما بقى بدكن ياني؟',"you don't want me anymore?",BRN,w(5,1.45),st[6]),('لأ، إلك كرسي معنا…','No, you have a chair with us…',GRN,vs[6],w(6,2.5)),('بس كرسي زغير.','just a small one.',GRN,w(6,2.5),st[7]),
 ('زغير؟!','Small?!',BRN,vs[7],w(7,1.15)),('ماشي. بس ما تنسوني!',"Fine. Just don't forget me!",BRN,w(7,1.15),E0),('شو بتحطّ بأكلك بدل الملح؟','What do you use instead of salt?',BLU,E0,T+1)]
js=[[f'c{k}',dict(ar=c[0],en=c[1],col=c[2],**({'end':1} if k==len(cap)-1 else {}))] for k,c in enumerate(cap)]
open(W+'cap.js','w').write("const {chromium}=require('%s/tpl/node_modules/playwright');const C=%s;(async()=>{const b=await chromium.launch({executablePath:'/opt/pw-browsers/chromium'});const p=await b.newPage({viewport:{width:1080,height:1920}});for(const [n,o] of C){await p.goto('file://%s/v2/cap2.html?n='+n+'#'+encodeURIComponent(JSON.stringify(o)));await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(150);await p.screenshot({path:'%s'+n+'.png',omitBackground:true});}await b.close()})()"%(SP,json.dumps(js,ensure_ascii=False),SP,W))
subprocess.run(['node',W+'cap.js'],check=True)
def png(p): x=cv2.imread(p,-1);ys,xs=np.where(x[...,3]>0);y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1;c=x[y0:y1,x0:x1].astype(np.float32);return y0,y1,x0,x1,c[...,:3],c[...,3:]/255
C=[png(f'{W}c{k}.png') for k in range(len(cap))];WM=png(SP+'/v2/wm.png')
def over(f,o):
    y0,y1,x0,x1,c,m=o;q=f[y0:y1,x0:x1];f[y0:y1,x0:x1]=(q*(1-m)+c*m).astype(np.uint8)
# ---------- sound
mix=np.zeros((int((T+.05)*SR),2))
def add(x,t0,g=1.):
    if x.ndim==1: x=np.stack([x,x],1)
    i=max(int(t0*SR),0);x=x[:len(mix)-i];mix[i:i+len(x)]+=x*g
def rms(x): m=np.abs(x).max(1);return np.sqrt((x[m>.02]**2).mean())
tm=lambda d:np.arange(int(d*SR))/SR
def pop(t0,f=500,g=.16): q=tm(.09);add(np.sin(2*np.pi*(f+2600*q)*q)*np.exp(-q*35),t0,g)
def bell(t0,fr,g=.05): q=tm(1.1);add((np.sin(2*np.pi*fr*q)+.3*np.sin(2*np.pi*fr*2.76*q))*np.exp(-q*5),t0,g)
def pluck(m,t0,g,d=.16): q=tm(d*5);f=440*2**((m-69)/12);add(sum(np.sin(2*np.pi*f*k*q)*np.exp(-q*(1/d)*(1+.6*k))/k for k in (1,2,3,4))*np.minimum(q/.003,1),t0,g)
if P==2:
    hit=.5;tor=st[6]+.2;V.bed(W+'bed.wav',hit,round(tor+1.2,2));b=wav(W+'bed.wav');b=np.stack([V.hp(b[:,c],50) for c in(0,1)],1);tt=np.arange(len(b))/SR
    b*=np.interp(tt,[0,.6,vs[1]+.3,st[2]-.05,st[2]+.2,st[3]-.1,st[3]+.1,st[5]-.05,st[5]+.2],[.6,.6,.40,.44,.22,.22,.48,.48,.22])[:,None]
    k=int((tor-.05)*SR);m=int(.8*SR);sp=np.clip(1-np.arange(m)/m,0,1)**1.2;ps=k+np.cumsum(sp)
    add(np.concatenate([b[:k],np.stack([np.interp(ps,np.arange(len(b)),b[:,c]) for c in(0,1)],1)*1.6*np.linspace(1,.2,m)[:,None]]),0)
    q=tm(.05);add(V.hp(r.standard_normal(len(q)),1500)*np.exp(-q*120),tor,.25);q=tm(.5);add(np.sin(2*np.pi*70*q)*np.exp(-q*9),tor,.25)   # torch click
    TAG=[(w(4,.35),795,1452),(w(4,1.45),232,1452),(w(4,2.75),150,1190)]
    for j,(a,_,_) in enumerate(TAG): pop(a,450+120*j)
    LAB=w(6,.12);pop(LAB,520,.18)
    for j,fr in enumerate((784,988,1175)): bell(E0+.05+.12*j,fr)
else:
    be=60/112
    q=tm(.28);sc=V.hp(V.lp(r.standard_normal(len(q)),3800),700)*np.abs(np.sin(2*np.pi*(9*q+22*q*q)))*np.exp(-q*5);add(sc,.02,.22)   # record scratch
    def tune(a,z,g):
        t0,k=a,0;ba=[48,55,50,55];up=[(64,67),(67,72),(65,69),(67,71)]
        while t0<z-.1:
            pluck(ba[(k//2)%4]if k%2==0 else ba[(k//2)%4]+12,t0,g);
            for m in up[(k//2)%4]: pluck(m,t0+be/2,g*.42,.09)
            t0+=be;k+=1
    tune(st[2],st[5]-.1,.075);tune(st[6],T-.5,.075)
    for j,m in enumerate([69,72,76,74,72,69,71]): pluck(m,st[5]+.1+j*.52,.075,.5)                                      # sad part
    CH=w(6,2.55);q=tm(.6);add(np.sin(2*np.pi*np.cumsum(190+150*np.exp(-q*4)*np.sin(2*np.pi*13*q))/SR)*np.exp(-q*6),CH,.2)   # boing
    for j,fr in enumerate((784,988,1175)): bell(E0+.05+.12*j,fr)
for i in vo: add(vo[i],vs[i],(.155 if i in vil or P==3 else .165)/rms(vo[i]))
wavfile.write(W+'mix.wav',SR,(np.clip(mix,-1,1)*32767).astype(np.int16))
subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-i',W+'mix.wav','-af',f'alimiter=limit=0.7:level=false:attack=2:release=60,afade=t=out:st={T-.35}:d=0.35','-ar','44100',W+'a.wav'],check=True)
# ---------- pictures
def clip(p,ss,dur,sp=1.,z=1.,x=.5,y=.5):
    """sp>1 = slower; z,x,y = zoom window"""
    vf=f'setpts={sp}*(PTS-STARTPTS),minterpolate=fps={F}:mi_mode=blend,crop=iw/{z}:ih/{z}:(iw-iw/{z})*{x}:(ih-ih/{z})*{y},scale=1080:1920:flags=lanczos,unsharp=5:5:0.5'
    pr=subprocess.Popen(['ffmpeg','-nostdin','-v','quiet','-ss',str(ss),'-i',R+p,'-t',str(dur),'-vf',vf,'-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE);last=None
    while True:
        b=pr.stdout.read(1080*1920*3)
        if len(b)<1080*1920*3: break
        last=np.frombuffer(b,np.uint8).reshape(1920,1080,3);yield last
    while True: yield last
def still(p,n,z0,z1,cx,cy,shake=0,grains=None):
    im=cv2.imread(R+p);im=cv2.resize(im,(2160,3840),interpolation=cv2.INTER_LANCZOS4);im=cv2.addWeighted(im,1.35,cv2.GaussianBlur(im,(0,0),3),-.35,0);k=0
    if grains: x0,y0,x1,y1,Q=grains;gx=r.uniform(x0,x1,Q);ph=r.uniform(0,1,Q);v=r.uniform(.7,1.2,Q);sz=r.uniform(1.6,4,Q);dx=r.uniform(-20,20,Q)
    while True:
        z=z0+(z1-z0)*min(k/max(n,1),1);vw,vh=2160/z,3840/z;ox=min(max(2160*cx-vw/2,0),2160-vw);oy=min(max(3840*cy-vh/2,0),3840-vh);s=1080/vw
        jx,jy=(shake*np.sin(k*2.6),shake*.6*np.cos(k*3.3)) if shake else (0,0);sg=s*(1.012 if shake else 1)
        o=cv2.warpAffine(im,np.float32([[sg,0,-ox*sg+jx-(6 if shake else 0)],[0,sg,-oy*sg+jy-(10 if shake else 0)]]),(1080,1920),flags=cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE)
        if grains:
            q=(ph+k/F*v)%1
            for a,b_,s_ in zip((gx+dx*q)*2,(y0+(y1-y0)*q**1.6)*2,sz): cv2.circle(o,(int((a-ox)*s*8),int((b_-oy)*s*8)),int(s_*s*10),(238,242,246),-1,cv2.LINE_AA,3)
        k+=1;yield o
RX=lambda s:ImageFont.truetype(R+'tools/fonts/ReadexPro-Arabic-700.ttf',s)
def tag():
    im=Image.new('RGBA',(520,200),(0,0,0,0));d=ImageDraw.Draw(im);d.rounded_rectangle((8,8,512,192),46,fill=(150,28,44,255),outline=(255,246,228,255),width=9);d.text((260,96),'صوديوم',font=RX(104),fill=(255,246,228),anchor='mm',direction='rtl',language='ar')
    return cv2.cvtColor(np.array(im.resize((260,100),Image.LANCZOS)),cv2.COLOR_RGBA2BGRA).astype(np.float32)
def stamp(f,g,cx,cy,s,mul=0,rot=0.):
    h,w_=g.shape[:2];M=cv2.getRotationMatrix2D((w_/2,h/2),rot,s);H,WW=int(h*1.4),int(w_*1.4);M[0,2]+=(WW-w_)/2;M[1,2]+=(H-h)/2;o=cv2.warpAffine(g,M,(WW,H));m=o[...,3:]/255
    y0,x0=int(cy-H/2),int(cx-WW/2);yy,xx=max(-y0,0),max(-x0,0);o=o[yy:,xx:1080-x0];m=m[yy:,xx:1080-x0];y0,x0=max(y0,0),max(x0,0);q=f[y0:y0+o.shape[0],x0:x0+o.shape[1]]
    if mul: lum=cv2.GaussianBlur(q,(0,0),7).astype(np.float32)/235;c=o[...,:3]*np.clip(lum,.35,1.05)
    else: c=o[...,:3]
    f[y0:y0+o.shape[0],x0:x0+o.shape[1]]=np.clip(q*(1-m)+c*m,0,255).astype(np.uint8)
grow=lambda d:min(d/.13,1)*(1+.14*np.sin(np.pi*min(d/.28,1)))
S=lambda i:st[i+1]-st[i];n_=lambda a,b:int((b-a)*F)+1
if P==2:
    im=Image.new('RGBA',(640,300),(0,0,0,0));d=ImageDraw.Draw(im);d.text((320,110),'صوديوم',font=RX(128),fill=(44,30,30,255),anchor='mm',direction='rtl',language='ar');d.text((320,236),'SODIUM',font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',58),fill=(120,96,84,255),anchor='mm')
    LB=cv2.cvtColor(np.array(im.resize((236,111),Image.LANCZOS)),cv2.COLOR_RGBA2BGRA).astype(np.float32);TG=tag();c3=w(3,2.15)
    seq=[(0,clip('video/clips/salt2_c1_bread.mp4',0,9,max(S(1)/3.95,1))),(st[2],clip('scenes/ai45_s2.mp4',.1,6)),
     (st[3],still('scenes/salt_p3_sprinkle.jpg',n_(st[3],c3),1.02,1.14,.47,.60,0,(395,715,440,1440,120))),(c3,clip('video/clips/salt_c1_villain.mp4',6.6,5)),
     (st[4],still('scenes/salt2_p2_fridge.jpg',n_(st[4],st[5]),1.0,1.05,.5,.72)),(st[5],clip('scenes/ai46_s1.mp4',0,6)),(st[6],still('scenes/salt2_p3_caught.jpg',n_(st[6],T),1.0,1.05,.5,.66,2.2))]
    OUT='S1_AI52_salt_part2'
else:
    c6=w(6,2.52);c7=w(7,1.12)
    seq=[(0,clip('video/clips/salt3_c1_jealous.mp4',0,6)),(st[2],clip('video/clips/salt3_c1_jealous.mp4',1.35,8,max(S(2)/2.6,1),1.62,1.0,.72)),
     (st[3],still('scenes/salt3_p1_jealous.jpg',n_(st[3],st[4]),1.42,1.5,.26,.62)),(st[4],still('scenes/gemini_kidney_meal.jpg',n_(st[4],st[5]),1.0,1.1,.46,.6)),
     (st[5],still('scenes/salt3_p2_suitcase.jpg',n_(st[5],st[6]),1.0,1.12,.5,.6)),(st[6],still('scenes/salt3_p3_tiny_chair.jpg',n_(st[6],c6),1.5,1.56,.80,.60)),
     (c6,still('scenes/salt3_p3_tiny_chair.jpg',n_(c6,st[7]),1.0,1.03,.5,.6)),(st[7],still('scenes/salt3_p3_tiny_chair.jpg',n_(st[7],c7),1.42,1.5,.2,.60)),(c7,still('scenes/salt3_p3_tiny_chair.jpg',n_(c7,T),1.0,1.05,.5,.6))]
    OUT='S1_AI53_salt_part3'
fs=[int(round(a*F)) for a,_ in seq]
en=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r',str(F),'-i','pipe:0','-i',W+'a.wav','-map','0:v','-map','1:a','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',f'{R}video/{OUT}.mp4'],stdin=subprocess.PIPE)
for i in range(N):
    t=i/F;s=max(k for k,a in enumerate(fs) if a<=i);f=next(seq[s][1]).copy()
    if P==2:
        if s==0 and 0<=t-hit<.45: a=14*np.exp(-(t-hit)*8);f=cv2.warpAffine(f,np.float32([[1.03,0,-16+a*np.sin((t-hit)*95)],[0,1.03,-28+a*np.cos((t-hit)*80)]]),(1080,1920),borderMode=cv2.BORDER_REPLICATE)
        if s==0 and t<hit: f=cv2.convertScaleAbs(f,alpha=.35+.25*t/hit)
        if s==4:
            for a,x,y in TAG:
                if t>=a: stamp(f,TG,x,y,grow(t-a),0,3*np.sin((t-a)*7)*np.exp(-(t-a)*2))
        if s==6:
            if t>=LAB: stamp(f,LB,592,1404,grow(t-LAB),1)
            if t<tor: f=cv2.convertScaleAbs(f,alpha=.10)
    elif s==6:
        q=t-seq[6][0]
        if q<.35: a=10*np.exp(-q*9);f=cv2.warpAffine(f,np.float32([[1.02,0,-11],[0,1.02,-19+a*np.sin(q*60)]]),(1080,1920),borderMode=cv2.BORDER_REPLICATE)
    for c,o in zip(cap,C):
        if c[3]<=t<c[4]: over(f,o)
    over(f,WM);en.stdin.write(f.tobytes())
en.stdin.close();en.wait();json.dump({'st':st,'vs':vs,'T':T},open(W+'time.json','w'));print(OUT)
