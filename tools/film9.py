#!/usr/bin/env python3
"""Vertical (9:16) parts of the Season 0 film, 23 Dec 2026. usage: film9.py 1|2|3|4 -> video/LF1_film_part<N>_9x16.mp4. Same cut list (work/film/list.py) and voices as film16.py; wide shots are re-framed per shot (VX), not just cropped."""
import json,subprocess,os,runpy,sys
from PIL import Image,ImageDraw,ImageFilter
R='/home/claude/btbtp-media/';A=R+'work/film/a/';os.chdir(R);pt=int(sys.argv[1]);P=f'/home/claude/pre/v{pt}/';os.makedirs(P,exist_ok=True)
def ff(*a): subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-y',*map(str,a)],check=True)
def dur(f,s='a:0'): return float(subprocess.check_output(['ffprobe','-v','error','-select_streams',s,'-show_entries','stream=duration','-of','csv=p=0',f],text=True).split()[0])
I=runpy.run_path('work/film/list.py')['I'];T0=1.05;GAP=.14
a0,a1=[(0,17),(17,43),(43,68),(68,90)][pt-1];ids=list(range(a0,a1))
LAB=f'قصة الفشل الكلوي · الجزء {"١٢٣٤"[pt-1]} من ٤'
NEXT=[['الجزء الجايي','القلب جايي يشتكي',''],['الجزء الجايي','وصلت الماكينة',''],['الجزء الجايي','الكلوة الجديدة','والفيلم كامل على يوتيوب'],None][pt-1]
COL={'Wadad':(168,64,112),'Souad':(62,112,84),'New kidney':(176,128,30),'guest':(61,88,108)}
# (shot, picture): (centre x, share of the width kept)
VX={(0,0):(.5,.98),(2,0):(.53,.58),(3,0):(.5,.64),(5,0):(.6,.68),(6,0):(.6,.68),(7,0):(.6,.68),(7,1):(.5,.6),(8,0):(.52,.6),(9,0):(.55,.55),(10,0):(.55,.82),(11,0):(.45,.68),(12,0):(.52,.62),(13,0):(.48,.58),(15,0):(.51,.8),(16,0):(.5,.8),(17,0):(.47,.6),(18,0):(.5,.62),(20,0):(.47,.56),(21,0):(.45,.72),(22,0):(.5,.62),(23,0):(.55,.46),(25,0):(.5,.58),(27,0):(.5,.42),(28,1):(.5,.92),(29,0):(.31,.5),(32,0):(.48,.55),(34,0):(.58,.84),(35,0):(.53,.92),(37,0):(.48,.52),(38,0):(.6,.76),(40,0):(.5,.62),(41,0):(.5,.5),(43,0):(.52,.9),(46,0):(.5,.72),(47,0):(.55,.8),(48,0):(.52,.8),(50,0):(.5,.8),(53,0):(.62,.8),(55,0):(.6,.62),(58,0):(.55,.86),(59,0):(.5,.62),(61,0):(.45,.64),(63,0):(.48,.56),(64,0):(.58,.88),(66,0):(.49,.84),(68,0):(.5,.64),(69,0):(.48,.72),(70,0):(.5,.58),(74,0):(.45,.72),(78,0):(.45,.66),(79,0):(.5,.58),(82,0):(.53,.6)}
# tall pictures: zoom (z0,z1,cx,cy) when the film's own setting is for the wide frame
VZ={30:(1.0,1.08,.5,.4),31:(1.35,1.5,.5,.62),55:(1,1.2,.72,.7)};VZ.update(runpy.run_path('work/film/v9.py')['VZ'] if os.path.exists('work/film/v9.py') else {})
if os.path.exists('work/film/v9.py'): VX.update(runpy.run_path('work/film/v9.py')['VX'])
def split(ar,en,mx=40 if pt==1 else 52):
    if len(ar)<=mx: return [(ar,en)]
    def cut(s):
        m=len(s)/2;c=[i for i,ch in enumerate(s) if ch in '،.؟?…,!' and .22*len(s)<i<.8*len(s)] or [i for i,ch in enumerate(s) if ch==' ']
        b=min(c,key=lambda i:abs(i-m));return s[:b+1].strip(),s[b+1:].strip()
    a,b=cut(ar);c,d=cut(en);return split(a,c,mx)+split(b,d,mx)
plan={};g=[];caps=[]
for n in ids:
    i=I[n];a=i['a'];w=None if a is None else A+(f'E{a[0]}_{a[1]}_{a[2]}' if isinstance(a,tuple) else a)+'.wav'
    D=dur(w)/T0+GAP if w else i['d'];D=round((D+(.5 if a=='P4-18' else 0))*30)/30;plan[n]=(w,D);tot=sum(s[1] for s in i['s'])
    for k,(src,sh,o) in enumerate(i['s']):
        if src.startswith('gfx:'): g.append([src[4:],D*sh/tot,f'{P}g{n}_{k}.mp4'])
    if i.get('ar'):
        for m,(x,e) in enumerate(split(i['ar'],i['en'])): caps.append([f'{P}c{n}_{m}.png',x,e,'rgba(%d,%d,%d,.93)'%COL[i['w']]])
if NEXT: g.append(['next',2.6,P+'gnext.mp4'])
json.dump(dict(gfx=[] if os.environ.get('NOGFX') else g,caps=caps,label=[P+'label.png',LAB],next=NEXT),open(P+'j.json','w'));subprocess.run(['node','work/film/gfx9.js',P+'j.json'],check=True)
def mask(h):
    f=f'{P}m{h}.png'
    if not os.path.exists(f):
        m=Image.new('L',(1080,h),0);ImageDraw.Draw(m).rectangle((-200,70,1280,h-70),fill=255);m=m.filter(ImageFilter.GaussianBlur(34));
        px=m.crop((400,0,401,h)).resize((1080,h));px.save(f)
    return f
YC=1120
def wide(W,H,cx,w,zoom=''):
    cw=int(W*w)//2*2;h=int(H*1080/cw)//2*2;x=int(max(0,min(W-cw,W*cx-cw/2)));y=max(560,YC-h//2) if h<1120 else 560
    return f"crop={cw}:{H}:{x}:0,scale=1080:{h}:flags=lanczos,setsar=1{zoom.replace('@H',str(h))},split[a][b];[a]scale=240:426:force_original_aspect_ratio=increase,crop=240:426,boxblur=16:3,scale=1080:1920,eq=brightness=-0.03[bg];[b]format=yuva420p[f0];movie={mask(h)},loop=-1:1,format=gray[mk];[f0][mk]alphamerge[f];[bg][f]overlay=0:{y}:shortest=1"
SH={1:270,30:-330,31:-450};SH.update(runpy.run_path('work/film/v9.py').get('SH',{}) if os.path.exists('work/film/v9.py') else {})  # tall pictures pushed down so faces clear the caption
def tall(n): 
    y=SH.get(n)
    if not y: return ''
    if y<0:  # pushed up, so faces stay above TikTok's caption area
        h=1920+y;f=P+f't{h}.png';m=Image.new('L',(1,h),255)
        for q in range(150): m.putpixel((0,h-1-q),int(255*(q/150)))
        m.resize((1080,h)).save(f)
        return f",split[ta][tb];[ta]scale=240:426,boxblur=16:3,scale=1080:1920[tg];[tb]crop=1080:{h}:0:{-y},format=yuva420p[tf];movie={f},loop=-1:1,format=gray[tm];[tf][tm]alphamerge[tt];[tg][tt]overlay=0:0:shortest=1"
    h=1920-y+140;f=P+f't{h}.png'
    m=Image.new('L',(1,h),255)
    for q in range(150): m.putpixel((0,q),int(255*(q/150)))
    m.resize((1080,h)).save(f)
    return f",split[ta][tb];[ta]scale=240:426,boxblur=16:3,scale=1080:1920[tg];[tb]crop=1080:{h}:0:0,format=yuva420p[tf];movie={f},loop=-1:1,format=gray[tm];[tf][tm]alphamerge[tt];[tg][tt]overlay=0:{y}:shortest=1"
V=[];AU=[]
for n in ids:
    i=I[n];w,D=plan[n];tot=sum(s[1] for s in i['s']);N=round(D*30);used=0;parts=[]
    for k,(src,sh,o) in enumerate(i['s']):
        nf=N-used if k==len(i['s'])-1 else round(N*sh/tot);used+=nf;d=nf/30;out=f'{P}s{n}_{k}.mp4';cx,wd=VX.get((n,k),(.5,.56))
        if src.startswith('gfx:'): ins=['-i',f'{P}g{n}_{k}.mp4'];vf='[0:v]fps=30,tpad=stop_mode=clone:stop=60[v0]'
        elif src.endswith('.mp4'):
            ss=o.get('ss',0);end=min(o.get('to',99),dur(src,'v:0'));av=end-ss;sp=d/av if o.get('fit') else min(max(d/av,1),1.8)
            W,H=map(int,subprocess.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=width,height','-of','csv=p=0',src],text=True).strip().split(',')[:2])
            pre=f"[0:v]{'reverse,' if o.get('rev') else ''}setpts={sp:.4f}*(PTS-STARTPTS),fps=30,";ins=['-ss',ss,'-t',av,'-i',src]
            vf=pre+("scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920"+tall(n) if H>W else wide(W,H,cx,wd))+",tpad=stop_mode=clone:stop=400[v0]"
        else:
            W,H=Image.open(src).size;ins=['-framerate',30,'-loop',1,'-i',src]
            if H>W:
                z0,z1,zx,zy=VZ.get(n,(1,1.07,.5,.55) if n%2 else (1.07,1,.5,.55))
                vf=f"[0:v]scale=2160:3840:force_original_aspect_ratio=increase:flags=lanczos,crop=2160:3840,zoompan=z='{z0}+({z1}-{z0})*on/{nf}':x='max(0,min(iw-iw/zoom,iw*{zx}-iw/zoom/2))':y='max(0,min(ih-ih/zoom,ih*{zy}-ih/zoom/2))':d=1:s=1080x1920:fps=30{tall(n)}[v0]"
            else:
                z0,z1=(1,1.06) if n%2 else (1.06,1)
                vf='[0:v]'+wide(W,H,cx,wd,f",scale=2160:-2,zoompan=z='{z0}+({z1}-{z0})*on/{nf}':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d=1:s=1080x@H:fps=30")+'[v0]'
        ins+=['-i','/home/claude/sp/v2/wm.png','-i',P+'label.png'];vf+=';[v0][1:v]overlay=0:0[q0];[q0][2:v]overlay=0:0[c0]';c='c0';j=3
        if i.get('ar'):
            L=split(i['ar'],i['en']);tl=sum(len(x[0]) for x in L);t=-(used-nf)/30;sd=D-GAP
            for m,(x,e) in enumerate(L):
                t1=99 if m==len(L)-1 else t+sd*len(x)/tl
                ins+=['-i',f'{P}c{n}_{m}.png'];vf+=f";[{c}][{j}:v]overlay=0:0:enable='gte(t,{t:.2f})*lt(t,{t1:.2f})'[k{m}]";c=f'k{m}';j+=1;t=t1
        ff(*ins,'-filter_complex',vf+f';[{c}]setsar=1,format=yuv420p[z]','-map','[z]','-an','-frames:v',nf,'-r',30,'-c:v','libx264','-preset','veryfast','-crf',18,out);V.append(out)
    f=f'{P}a{n}.wav';AU.append(f)
    if w: ff('-i',w,'-af',f'atempo={T0},apad','-t',f'{N/30:.4f}','-ar',48000,'-ac',2,f)
    else: ff('-f','lavfi','-i','anullsrc=r=48000:cl=stereo','-t',f'{N/30:.4f}',f)
if NEXT:
    ff('-i',P+'gnext.mp4','-frames:v',78,'-r',30,'-c:v','libx264','-preset','veryfast','-crf',18,'-pix_fmt','yuv420p',P+'snext.mp4');V.append(P+'snext.mp4');ff('-f','lavfi','-i','anullsrc=r=48000:cl=stereo','-t','2.6',P+'anext.wav');AU.append(P+'anext.wav')
for x,l in(('v',V),('a',AU)): open(P+x+'.txt','w').write(''.join(f"file '{q}'\n" for q in l))
ff('-f','concat','-safe',0,'-i',P+'v.txt','-c','copy',P+'V.mp4');ff('-f','concat','-safe',0,'-i',P+'a.txt','-c','copy',P+'A.wav')
O=f'video/LF1_film_part{pt}_9x16.mp4';ff('-i',P+'V.mp4','-i',P+'A.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','160k','-movflags','+faststart',O)
D=dur(O,'v:0');n=36;ff('-i',O,'-vf',f"fps={n/D},drawbox=0:0:1080:240:red@0.12:fill,drawbox=0:1530:1080:390:red@0.12:fill,drawbox=930:900:150:630:red@0.12:fill,scale=200:-1,tile=12x3",'-frames:v',1,f'/tmp/chk_p{pt}.jpg');print(O,D,dur(O))
