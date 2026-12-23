#!/usr/bin/env python3
"""FAQ7 English kidney video: "The shy question" (Omar, 22-23 Dec 2026). usage: build_faq7vid.py
5 voiced lines (Omar's cloned voice, English, eleven_v4, one take each, work/audio/faq7vid_l0N.mp3), 4 scenes with slow camera moves,
English captions (tools/cap_en.html), dim handle watermark on every frame, soft code-made chime on the green light. No credits."""
import os,json,subprocess,numpy as np
from scipy.io import wavfile
from PIL import Image,ImageDraw,ImageFont
R='/home/claude/btbtp-media/';SP='/home/claude/sp';W='/home/claude/pre/faq7vid/';os.makedirs(W,exist_ok=True);os.makedirs(SP+'/v2',exist_ok=True)
subprocess.run(['cp',R+'tools/cap_en.html',SP+'/v2/cap_en.html'],check=True)
SR=44100;GLD,BLU,GRN='rgba(176,128,30,.94)','rgba(61,88,108,.95)','rgba(72,108,48,.95)'
S=R+'scenes/'
# line -> scene, zoom (z0,z1), centre (x,y), caption (text, colour)
L=[(S+'faq7_kidney_door_sign.jpg',(1.05,1.22,.5,.55),['My new kidney is nervous','about one question.'],GLD),
   (S+'faq7vid_kidney_phone_bed.jpg',(1.05,1.25,.45,.55),['It wants to ask…','but it\'s too shy.'],GLD),
   (S+'faq7_kidney_green_light.jpg',(1.05,1.22,.5,.5),['The answer? No number of weeks.','Just a green light.'],GRN),
   (S+'faq7vid_kidney_clinic_team.jpg',(1.0,1.2,.55,.6),['When the scar heals,','and your medical team says yes.'],GRN),
   (S+'faq7vid_kidney_phone_bed.jpg',(1.3,1.05,.45,.5),['What did you feel','too shy to ask?'],BLU)]
pre=[.45,.15,.15,.15,.2];gap=[.35,.35,.4,.5,2.6]
def trim(i):
    o=f'{W}l{i}.wav';subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-i',f'{R}work/audio/faq7vid_l0{i}.mp3','-af','silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.05,areverse,silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.05,areverse','-ar',str(SR),'-ac','1',o],check=True);return o
def rd(p): _,x=wavfile.read(p);return x.astype(float)/32768
V={i:rd(trim(i)) for i in range(1,6)};D={i:len(V[i])/SR for i in V}
st={};t=0
for i in range(1,6): st[i]=t;t+=pre[i-1]+D[i]+gap[i-1]
T=t;vs={i:st[i]+pre[i-1] for i in st};print('length',round(T,1),{i:round(vs[i],2) for i in vs})
# captions: one card per line (two lines of text), last line gets the end-card style with handle
js=[[f'c{k}',dict(ar=' '.join(c[2]),en='',col=c[3],**({'end':1} if k==4 else {}))] for k,c in enumerate(L)]
open(W+'cap.js','w').write("const {chromium}=require('%s/tpl/node_modules/playwright');const C=%s;(async()=>{const b=await chromium.launch({executablePath:'/opt/pw-browsers/chromium'});const p=await b.newPage({viewport:{width:1080,height:1920}});for(const [n,o] of C){await p.goto('file://%s/v2/cap_en.html?n='+n+'#'+encodeURIComponent(JSON.stringify(o)));await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(150);await p.screenshot({path:'%s'+n+'.png',omitBackground:true});}await b.close()})()"%(SP,json.dumps(js,ensure_ascii=False),SP,W))
subprocess.run(['node',W+'cap.js'],check=True)
# watermark (dim handle, bottom-left, above the TikTok caption zone)
wm=Image.new('RGBA',(1080,1920),(0,0,0,0));f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',30)
ImageDraw.Draw(wm).text((64,1490),'@omar_organtransplants',font=f,fill=(255,255,255,96));wm.save(W+'wm.png')
# segments
segs=[]
for i in range(1,6):
    img,(z0,z1,cx,cy),_,_=L[i-1];dd=pre[i-1]+D[i]+gap[i-1];n=int(round(dd*30));ins=['-loop','1','-i',img,'-i',f'{W}c{i-1}.png','-i',W+'wm.png']
    ca=f"overlay=0:0:enable='between(t,{pre[i-1]-.05:.2f},{dd:.2f})'"
    if i==5: ca=f"overlay=0:0:enable='gte(t,{pre[i-1]-.05:.2f})'"
    fc=(f"[0]scale=2160:3840:force_original_aspect_ratio=increase,crop=2160:3840,zoompan=z='{z0}+({z1}-{z0})*on/{n}':x='iw*{cx}-iw/zoom/2':y='ih*{cy}-ih/zoom/2':d={n}:s=1080x1920:fps=30[v];[v][1]{ca}[a];[a][2]overlay=0:0,format=yuv420p")
    o=f'{W}seg{i}.mp4';subprocess.run(['ffmpeg','-nostdin','-hide_banner','-loglevel','error','-y',*ins,'-filter_complex',fc,'-t',f'{dd:.3f}','-r','30','-c:v','libx264','-preset','medium','-crf','18',o],check=True);segs.append(o)
open(W+'list.txt','w').write(''.join(f"file '{s}'\n" for s in segs))
subprocess.run(['ffmpeg','-nostdin','-hide_banner','-loglevel','error','-y','-f','concat','-safe','0','-i',W+'list.txt','-c','copy',W+'v.mp4'],check=True)
# audio: voices + a soft chime when the light turns green (line 3, "green light") + a quiet low pad under everything
mix=np.zeros(int(T*SR)+SR)
for i in V:
    a=V[i]*.95;k=int(vs[i]*SR);mix[k:k+len(a)]+=a
q=np.arange(int(1.4*SR))/SR
def bell(t0,fr,g):
    x=(np.sin(2*np.pi*fr*q)+.3*np.sin(2*np.pi*fr*2.76*q))*np.exp(-q*4.5)*g;k=int(t0*SR);mix[k:k+len(x)]+=x
tg=vs[3]+3.36/1.0   # "green" starts about 1.1 s before the end of line 3 (word times from ElevenLabs: green 3.04, light 3.36)
bell(vs[3]+3.0,880,.09);bell(vs[3]+3.12,1320,.07)
# gentle pad (C major, very quiet) to avoid dead air
tt=np.arange(len(mix))/SR
pad=sum(np.sin(2*np.pi*f*tt) for f in (130.8,196.0,261.6))*.012*np.minimum(tt/1.5,1)*np.minimum((T-tt)/1.5,1).clip(0,1)
mix+=pad
pk=np.abs(mix).max();mix=mix/max(pk/.7,1)
wavfile.write(W+'a.wav',SR,(mix*32767).astype(np.int16))
out=R+'video/S1_FAQ7_shy_question_en.mp4'
subprocess.run(['ffmpeg','-nostdin','-hide_banner','-loglevel','error','-y','-i',W+'v.mp4','-i',W+'a.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',out],check=True)
subprocess.run(['ffmpeg','-nostdin','-hide_banner','-loglevel','error','-y','-i',out,'-vf','scale=540:960','-c:v','libx264','-crf','28','-preset','veryfast','-c:a','aac','-b:a','96k','-movflags','+faststart',W+'preview.mp4'],check=True)
subprocess.run(['ffmpeg','-nostdin','-hide_banner','-loglevel','error','-y','-i',out,'-vf','fps=1/4,scale=270x480,tile=6x1','-frames:v','1',W+'frames.jpg'],check=True)
print('built',out,round(T,1))
