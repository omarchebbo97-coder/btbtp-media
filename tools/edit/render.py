#!/usr/bin/env python3
"""render.py plan.json out.mp4 [stills t1,t2,...]  -> renders the scenes, cuts the pauses, adds the soft music and whooshes. Free, offline."""
import sys,json,subprocess,os,numpy as np
from playwright.sync_api import sync_playwright
P=json.load(open(sys.argv[1])); out=sys.argv[2]; H=os.path.dirname(os.path.abspath(__file__))
ts=[]
for a,b in P['keep']: ts+=[a+i/30 for i in range(round((b-a)*30))]
ts+=[P['keep'][-1][1]+i/30 for i in range(round(P.get('tail',0)*30))]
stills=[float(x) for x in sys.argv[3].split(',')] if len(sys.argv)>3 else None
fl=lambda f:'file://'+os.path.abspath(f)
P['cut']=fl(P['cut'])
for s in P['scenes']:
    for m in s.get('media',[]):
        if 'src' in m: m['src']=fl(m['src'])
        if 'dir' in m: m['dir']=fl(m['dir'])
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files']); g=b.new_page(viewport=dict(width=1080,height=1920))
    g.goto(fl(H+'/scene.html')); g.evaluate('p=>init(p)',P)
    if stills:
        for k,t in enumerate(stills): g.evaluate('t=>frame(t)',t); g.evaluate('()=>document.fonts.ready.then(()=>0)'); g.screenshot(path=f'{out}_{k:02d}.jpg',type='jpeg',quality=85)
        sys.exit()
    g.evaluate('t=>frame(t)',ts[0]); g.wait_for_timeout(300)
    v=subprocess.Popen(['ffmpeg','-y','-v','error','-f','image2pipe','-c:v','mjpeg','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','17','-pix_fmt','yuv420p',out+'.v.mp4'],stdin=subprocess.PIPE)
    for t in ts: g.evaluate('t=>frame(t)',t); v.stdin.write(g.screenshot(type='jpeg',quality=93))
    v.stdin.close(); v.wait(); b.close()
# sound: voice with the pauses cut + whoosh on each scene change + soft pad
SR=48000; raw=subprocess.run(['ffmpeg','-v','error','-i',P['video'],'-ac','1','-ar',str(SR),'-af','highpass=f=80,afftdn=nr=8:nf=-45','-f','f32le','-'],stdout=subprocess.PIPE).stdout
x=np.frombuffer(raw,np.float32); seg=[]
for a,b in P['keep']:
    c=x[int(a*SR):int(a*SR)+round((b-a)*30)*1600].copy(); k=int(.012*SR); c[:k]*=np.linspace(0,1,k); c[-k:]*=np.linspace(1,0,k); seg.append(c)
seg.append(np.zeros(round(P.get('tail',0)*30)*1600,np.float32)); vo=np.concatenate(seg); n=len(vo); vo/=np.sqrt(np.mean(vo[np.abs(vo)>.02]**2))*7; tt=np.arange(n)/SR
def out_t(t):
    o=0
    for a,b in P['keep']:
        if t<b: return o+max(0,t-a)
        o+=round((b-a)*30)/30
    return o
rng=np.random.default_rng(3); fx=np.zeros(n)
import scipy.signal as sg
def add(w,at):
    i=int(at*SR); j=max(0,-i); i=max(i,0); w=w[j:]; e=min(n,i+len(w)); fx[i:e]+=w[:e-i]
for s in P['scenes'][1:]:
    if s.get('noIn'): continue
    L=int(.42*SR); e=np.sin(np.linspace(0,np.pi,L))**3; w=sg.sosfilt(sg.butter(2,[350,3200],'band',fs=SR,output='sos'),rng.normal(size=L))*e*.10; add(w,out_t(s['a'])-.21)
for h in P.get('hits',[]):
    L=int(.7*SR); q=np.arange(L)/SR; add(np.sin(2*np.pi*(52*q+18*(1-np.exp(-q*18))/18))*np.exp(-q*6)*.30,out_t(h))
for h in P.get('glass',[]):   # breaking glass, made here (no samples)
    L=int(.9*SR); q=np.arange(L)/SR; w=sg.sosfilt(sg.butter(2,2600,'high',fs=SR,output='sos'),rng.normal(size=L))*np.exp(-q*16)*.32
    for _ in range(26):
        d=rng.uniform(0,.42); f=rng.uniform(2600,8200); i=int(d*SR); w[i:]+=np.sin(2*np.pi*f*q[:L-i])*np.exp(-q[:L-i]*rng.uniform(18,45))*rng.uniform(.02,.07)
    add(w*P.get('glass_vol',.8),out_t(h))
for h in P.get('booms',[]):
    L=int(1.0*SR); q=np.arange(L)/SR; add((np.sin(2*np.pi*(44*q+60*(1-np.exp(-q*22))/22))*np.exp(-q*4.5)*.55+sg.sosfilt(sg.butter(2,900,'low',fs=SR,output='sos'),rng.normal(size=L))*np.exp(-q*14)*.5),out_t(h))
pad=np.zeros(n); tot=n/SR
for c,(at,fs) in enumerate(P['chords']):
    a0=out_t(at); a1=out_t(P['chords'][c+1][0]) if c+1<len(P['chords']) else tot+.5
    e=np.clip((tt-a0+.25)/.5,0,1)*np.clip((a1+.25-tt)/.5,0,1)
    for f in fs: pad+=e*(np.sin(2*np.pi*f*tt)+.35*np.sin(2*np.pi*2.003*f*tt)+.12*np.sin(2*np.pi*3.01*f*tt))*(1+.15*np.sin(2*np.pi*.31*tt+f))
pad*=.020*np.clip(tt/.3,0,1)*np.clip((tot-tt)/.5,0,1)
env=np.convolve(np.abs(vo),np.ones(4800)/4800,'same'); fx*=1-.55*np.clip(env/.06,0,1)   # effects step back while he speaks
y=(vo+fx+pad).astype(np.float32)
subprocess.run(['ffmpeg','-y','-v','error','-i',out+'.v.mp4','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af','loudnorm=I=-14:TP=-2:LRA=9','-ar','48000','-c:v','copy','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',out],input=y.tobytes(),check=True); os.remove(out+'.v.mp4'); print(out,tot)
