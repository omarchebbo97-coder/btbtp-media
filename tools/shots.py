#!/usr/bin/env python3
"""Builds an episode from shots (22 Dec 2026). usage: shots.py work/ep/aiNN.py
Each line = {who, ar, en, shots:[(src, share, opts)]}. Clips are muted, slowed (max 1.7x) then held, never looped.
opts: z=(z0,z1,cx,cy) for stills, ss=start for clips, sq=1 square crop on blurred background, ov=[(png,t0,t1)] overlays."""
import json,subprocess,os,sys,runpy
R='/home/claude/btbtp-media/';PRE='/home/claude/pre/';SP='/home/claude/sp'
def dur(f): return float(subprocess.check_output(['ffprobe','-v','error','-select_streams','v:0' if f.endswith('mp4') else 'a:0','-show_entries','stream=duration','-of','csv=p=0',f],text=True))
def ff(*a): subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-y',*map(str,a)],check=True)
E=runpy.run_path(sys.argv[1])['E'];ep=E['id'];T=E.get('tempo',1.04);gap=E.get('gap',.22);tail=E.get('tail',2.6)
lines=[]
for i,l in enumerate(E['lines'],1):
    a=f"{R}work/audio/{ep}_l{l.get('n',i):02d}_t.wav";last=i==len(E['lines'])
    need=dur(a)/T+(tail if last else gap)+.12;parts=[];tot=sum(s[1] for s in l['shots'])
    for k,(src,sh,o) in enumerate(l['shots']):
        d=need*sh/tot;n=int(round(d*30));src=R+src;out=f'{PRE}{ep}_{i}_{k}.mp4'
        if src.endswith('.mp4'):
            ss=o.get('ss',0);av=dur(src)-ss;sp=min(max(d/av,1),1.7)
            base=("split[a][b];[a]scale=1920:1920:force_original_aspect_ratio=increase,crop=1080:1920,scale=270:480,boxblur=14:2,scale=1080:1920,eq=brightness=-0.12[bg];[b]crop=720:720:280:0,scale=1080:1080:flags=lanczos[f];[bg][f]overlay=0:480" if o.get('sq') else f"scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920:(iw-1080)*{o.get('cx',.5)}:0")
            vf=f"[0:v]setpts={sp:.4f}*(PTS-STARTPTS),fps=30,{base},tpad=stop_mode=clone:stop=300[v0]";ins=['-ss',ss,'-i',src]
        else:
            z0,z1,cx,cy=o.get('z',(1,1.08,.5,.5))
            vf=f"[0:v]scale=2160:3840:force_original_aspect_ratio=increase,crop=2160:3840:(iw-2160)*{o.get('cx',.5)}:0,zoompan=z='{z0}+({z1}-{z0})*on/{n}':x='max(0,min(iw-iw/zoom,iw*{cx}-iw/zoom/2))':y='max(0,min(ih-ih/zoom,ih*{cy}-ih/zoom/2))':d={n}:s=1080x1920:fps=30[v0]";ins=['-loop',1,'-i',src]
        if o.get('sm'):  # whole clip smaller, feathered on a blurred copy, so the top of the picture sits under the caption
            vf=f"[0:v]setpts={sp:.4f}*(PTS-STARTPTS),fps=30,split[a][b];[a]scale=270:480,boxblur=16:3,scale=1080:1920[bg];[b]scale=800:1422:flags=lanczos,format=yuva420p[f0];movie={R}work/ep/feather.png,loop=-1:1,format=gray[mk];[f0][mk]alphamerge[f];[bg][f]overlay=140:470:shortest=1,tpad=stop_mode=clone:stop=300[v0]"
        c='v0'
        for m,(p,t0,t1) in enumerate(o.get('ov',[]),1):
            ins+=['-i',R+p];vf+=f";[{c}][{m}:v]overlay=0:0:enable='between(t,{t0},{t1})'[w{m}]";c=f'w{m}'
        ff(*ins,'-filter_complex',vf+f";[{c}]format=yuv420p[z]",'-map','[z]','-an','-frames:v',n,'-r',30,'-c:v','libx264','-preset','veryfast','-crf',14,out);parts.append(out)
    v=f'{PRE}{ep}_{i}.mp4';open(PRE+'l.txt','w').write(''.join(f"file '{p}'\n" for p in parts));ff('-f','concat','-safe',0,'-i',PRE+'l.txt','-c','copy',v)
    lines.append(dict(who=l['who'],ar=l['ar'],en=l['en'],audio=a,vid=v,img=R+'refs/newkidney_master.png',z=[1,1,.5,.5]))
name=E['out'];spec=dict(out=name,end=E['end'],endsub=E['endsub'],tempo=T,gap=gap,tail=tail,maxlen=E.get('maxlen',34),lines=lines)
sj=f'{R}tools/{ep}.json';json.dump(spec,open(sj,'w'),ensure_ascii=False,indent=1)
subprocess.run(['python3',R+'tools/make2.py',sj],check=True,env={**os.environ,'BTBTP_SP':SP})
b=f'{SP}/v2/{name}/{name}.mp4';f=f'{R}video/{name}.mp4'
ff('-i',b,'-i',SP+'/v2/wm.png','-filter_complex','[0:v][1:v]overlay=0:0','-c:v','libx264','-preset','veryfast','-crf',18,'-c:a','copy','-movflags','+faststart',f)
json.dump([dict(id=ep.upper(),src=R+E['cover'][0],headline=E['cover'][1])],open('/tmp/cv.json','w'),ensure_ascii=False)
subprocess.run(['python3',R+'tools/cover_ar.py','/tmp/cv.json'],check=True,cwd=R)
ff('-i',f,'-i',f'{R}covers/{ep.upper()}_cover_ar.jpg','-filter_complex',"[0:v][1:v]overlay=0:0:enable='lt(t,0.1)'",'-c:v','libx264','-preset','veryfast','-crf',18,'-c:a','copy','-movflags','+faststart',f'{R}video/{name}_ig.mp4')
D=dur(f);N=24
ff('-i',f,'-vf',f"fps={N/D},drawbox=0:0:1080:240:red@0.15:fill,drawbox=0:1530:1080:390:red@0.15:fill,drawbox=930:900:150:630:red@0.15:fill,scale=200:-1,tile=12x2",'-frames:v',1,f'/tmp/chk_{ep}.jpg')
print(name,round(D,1),subprocess.run(f"ffmpeg -hide_banner -i {f} -af volumedetect -f null - 2>&1 | grep -E 'mean|max_vol'; ls -la {f}",shell=True,capture_output=True,text=True).stdout)
