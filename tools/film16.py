#!/usr/bin/env python3
"""Season 0 film (16:9) builder, 23 Dec 2026. usage: film16.py  -> video/LF1_film_v2_16x9.mp4  (cut list: work/film/list.py)"""
import json,subprocess,os,runpy
from PIL import Image,ImageDraw,ImageFont
R='/home/claude/btbtp-media/';P='/home/claude/pre/f/';A=R+'work/film/a/'
os.chdir(R)
def ff(*a): subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-y',*map(str,a)],check=True)
def dur(f,s='a:0'): return float(subprocess.check_output(['ffprobe','-v','error','-select_streams',s,'-show_entries','stream=duration','-of','csv=p=0',f],text=True).split()[0])
I=runpy.run_path('work/film/list.py')['I'];T0=1.05;GAP=.14
COL={'Wadad':(168,64,112,236),'Souad':(62,112,84,236),'New kidney':(176,128,30,240),'guest':(61,88,108,238)}
fa=ImageFont.truetype('tools/fonts/ReadexPro-Arabic-600.ttf',44);fe=ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/ofl/sourcesans3/SourceSans3[wght].ttf',30);fe.set_variation_by_name('SemiBold')
kw=dict(direction='rtl',language='ar')
def split(ar,en,mx=52):
    if len(ar)<=mx: return [(ar,en)]
    def cut(s):
        m=len(s)/2;c=[i for i,ch in enumerate(s) if ch in '،.؟?…,!' and .22*len(s)<i<.8*len(s)] or [i for i,ch in enumerate(s) if ch==' ']
        b=min(c,key=lambda i:abs(i-m));return s[:b+1].strip(),s[b+1:].strip()
    a,b=cut(ar);c,d=cut(en);return split(a,c,mx)+split(b,d,mx)
def cap(ar,en,who,out):
    im=Image.new('RGBA',(1920,1080),(0,0,0,0));d=ImageDraw.Draw(im)
    w=max(d.textlength(ar,font=fa,**kw),d.textlength(en,font=fe))+80
    d.rounded_rectangle((960-w/2,906,960+w/2,1036),24,fill=COL[who]);d.text((960,946),ar,font=fa,fill='white',anchor='mm',**kw);d.text((960,1003),en,font=fe,fill=(255,243,214),anchor='mm');im.save(out)
wm=Image.new('RGBA',(1920,1080),(0,0,0,0));ImageDraw.Draw(wm).text((44,36),'@omar_organtransplants',font=fe,fill=(255,255,255,84));wm.save(P+'wm.png')
g=[];plan=[]
for n,i in enumerate(I):
    a=i['a'];w=None if a is None else A+(f'E{a[0]}_{a[1]}_{a[2]}' if isinstance(a,tuple) else a)+'.wav'
    D=dur(w)/T0+GAP if w else i['d'];D=round(D*30)/30
    if a=='P4-18': D+=.5
    plan.append((w,D));tot=sum(s[1] for s in i['s'])
    for k,(src,sh,o) in enumerate(i['s']):
        if src.startswith('gfx:'): g.append([src[4:],D*sh/tot,f'{P}g{n}_{k}.mp4'])
open(P+'gj.json','w').write(json.dumps(g))
if not os.environ.get('NOGFX'): subprocess.run(['node','work/film/gfx.js',json.dumps(g)],check=True)
V=[];AU=[]
for n,(i,(w,D)) in enumerate(zip(I,plan)):
    tot=sum(s[1] for s in i['s']);N=round(D*30);used=0;parts=[]
    for k,(src,sh,o) in enumerate(i['s']):
        nf=N-used if k==len(i['s'])-1 else round(N*sh/tot);used+=nf;d=nf/30;out=f'{P}s{n}_{k}.mp4'
        if src.startswith('gfx:'): ins=['-i',f'{P}g{n}_{k}.mp4'];vf='[0:v]fps=30,tpad=stop_mode=clone:stop=60[v0]'
        elif src.endswith('.mp4'):
            ss=o.get('ss',0);end=min(o.get('to',99),dur(src,'v:0'));av=end-ss;sp=min(max(d/av,1),1.8)
            W,H=map(int,subprocess.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=width,height','-of','csv=p=0',src],text=True).strip().split(',')[:2])
            if 'crop' in o: c='crop=%d:%d:%d:%d,'%o['crop']
            elif H>W: c=f"crop={W}:{W*9//16//2*2}:0:(ih-oh)*{o.get('cy',.5)},"
            else: c=''
            ins=['-ss',ss,'-t',av,'-i',src];vf=f"[0:v]{'reverse,' if o.get('rev') else ''}setpts={sp:.4f}*(PTS-STARTPTS),fps=30,{c}scale=1920:1080:force_original_aspect_ratio=increase:flags=lanczos,crop=1920:1080,tpad=stop_mode=clone:stop=400[v0]"
        else:
            W,H=Image.open(src).size;ins=['-loop',1,'-i',src]
            if 'pan' in o:
                p0,p1=o['pan'];h=int(2880*H/W);vf=f"[0:v]scale=2880:-2,crop=2880:1620:0:'(ih-1620)*({p0}+({p1}-{p0})*min(1,t/{d:.2f}))',scale=1920:1080,fps=30[v0]";ins=['-framerate',30]+ins
            else:
                z0,z1,cx,cy=o.get('z',(1,1.07,.5,.5) if n%2 else (1.07,1,.5,.5));c=f"crop=iw:iw*9/16:0:(ih-oh)*{o.get('cy',.6)}," if H>W else ''
                vf=f"[0:v]{c}scale=3840:2160:force_original_aspect_ratio=increase:flags=lanczos,crop=3840:2160,zoompan=z='{z0}+({z1}-{z0})*on/{nf}':x='max(0,min(iw-iw/zoom,iw*{cx}-iw/zoom/2))':y='max(0,min(ih-ih/zoom,ih*{cy}-ih/zoom/2))':d={nf}:s=1920x1080:fps=30[v0]"
        ff(*ins,'-filter_complex',vf+';[v0]setsar=1,format=yuv420p[z]','-map','[z]','-an','-frames:v',nf,'-r',30,'-c:v','libx264','-preset','veryfast','-crf',14,out);parts.append(out)
    open(P+'l.txt','w').write(''.join(f"file '{p}'\n" for p in parts));ff('-f','concat','-safe',0,'-i',P+'l.txt','-c','copy',f'{P}j{n}.mp4')
    ins=['-i',f'{P}j{n}.mp4','-i',P+'wm.png'];fc='[0:v][1:v]overlay=0:0[c0]';c='c0'
    if i.get('ar'):
        L=split(i['ar'],i['en']);tl=sum(len(x[0]) for x in L);t=0;sd=D-GAP
        for m,(a,e) in enumerate(L):
            cap(a,e,i['w'],f'{P}c{n}_{m}.png');t1=99 if m==len(L)-1 else t+sd*len(a)/tl
            ins+=['-i',f'{P}c{n}_{m}.png'];fc+=f";[{c}][{m+2}:v]overlay=0:0:enable='gte(t,{t:.2f})*lt(t,{t1:.2f})'[c{m+1}]";c=f'c{m+1}';t=t1
    ff(*ins,'-filter_complex',fc+f';[{c}]format=yuv420p[z]','-map','[z]','-an','-r',30,'-c:v','libx264','-preset','veryfast','-crf',18,f'{P}v{n}.mp4')
    if w: ff('-i',w,'-af',f'atempo={T0},apad','-t',f'{D:.4f}','-ar',48000,'-ac',2,f'{P}a{n}.wav')
    else: ff('-f','lavfi','-i','anullsrc=r=48000:cl=stereo','-t',f'{D:.4f}',f'{P}a{n}.wav')
for x,e in(('v','mp4'),('a','wav')): open(P+x+'.txt','w').write(''.join(f"file '{P}{x}{n}.{e}'\n" for n in range(len(I))))
ff('-f','concat','-safe',0,'-i',P+'v.txt','-c','copy',P+'V.mp4');ff('-f','concat','-safe',0,'-i',P+'a.txt','-c','copy',P+'A.wav')
O='video/LF1_film_v2_16x9.mp4';ff('-i',P+'V.mp4','-i',P+'A.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k','-movflags','+faststart',O)
t=0;S=[]
for n,(w,D) in enumerate(plan): S.append((n,round(t,2),round(D,2)));t+=D
json.dump(S,open('/home/claude/film_times.json','w'));print(O,round(t,1),dur(O,'v:0'),dur(O))
