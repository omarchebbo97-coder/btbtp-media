import cv2,numpy as np,subprocess,sys
from PIL import Image
R='/home/claude/btbtp-media/';A='/home/claude/tr1/'
def rgba(p): return np.array(Image.open(p).convert('RGBA'))
WM=rgba('/home/claude/sp/v2/wm.png')
def over(f,l):
    x0,y0,x1,y1=Image.fromarray(l).getbbox();a=l[y0:y1,x0:x1,3:]/255.
    r=f[y0:y1,x0:x1];f[y0:y1,x0:x1]=(r*(1-a)+l[y0:y1,x0:x1,:3]*a).astype(np.uint8)
# name, voice, trim start, source, start(z,x0,y0), end(z,x0,y0), keep ranges of the original, original, needs watermark
J={
'tr1a_1_who_pays':('tr1a_1_bill.mp3',.18,'scenes/tr1a_p1_bill_text.jpg',(1,0,0),(1.25,110,168),[(13.1333,None)],'video/S0E1_who_paid_the_bill.mp4',1),
'tr1a_2_old_kidneys_stay':('tr1a_2_suitcase.mp3',0,'video/clips/tr1a_c2_suitcase.mp4',(1.18,100,293),(1.18,100,293),[(12.1,None)],'video/S1_AI41_old_kidneys.mp4',0),
'tr1a_3_freedom':('tr1a_3_mom.mp3',.33,'scenes/tr1a_p3_gown.jpg',(1.05,40,0),(1.15,120,0),[(0,3.3),(9.4333,None)],'video/S1E1_freedom.mp4',1),
'tr1a_4_two_thieves':('tr1a_4_spoon.mp3',.05,'scenes/tr1a_p4_spoons.jpg',(1,0,0),(1.15,95,80),[(3.9667,None)],'video/S1_AI48_two_thieves.mp4',0)}
def dur(f): return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]))
for i,(n,(v,ts,src,s,e,keep,orig,wm)) in enumerate(J.items(),1):
    if len(sys.argv)>1 and str(i) not in sys.argv[1:]: continue
    T=1.06; d=(dur(A+v)-ts)/T+.22; N=round(d*30); d=N/30
    cap=rgba(f'c{i}.png'); mv=src.endswith('.mp4')
    if mv: vc=cv2.VideoCapture(R+src)
    else:
        im=Image.open(R+src).convert('RGB');k=max(1080/im.width,1920/im.height)
        base=np.array(im);k0=k;off=((im.width*k-1080)/2,(im.height*k-1920)/2)
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','14','-pix_fmt','yuv420p',f'o{i}.mp4'],stdin=subprocess.PIPE)
    last=-1
    for f in range(N):
        t=f/(N-1);t=1-(1-t)**2
        z,x0,y0=[a+(b-a)*t for a,b in zip(s,e)]
        if mv:
            w=int(f/30*24)
            while last<w: ok,fr=vc.read();last+=1
            base=cv2.cvtColor(fr,cv2.COLOR_BGR2RGB);k0=1.5;off=(0,0)
        M=np.float32([[k0*z,0,-(off[0]+x0)*z],[0,k0*z,-(off[1]+y0)*z]])
        o=cv2.warpAffine(base,M,(1080,1920),flags=cv2.INTER_CUBIC if k0*z>1 else cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE)
        over(o,cap);over(o,WM);p.stdin.write(o.tobytes())
    p.stdin.close();p.wait()
    # opening voice: match the original's loudness (-18), 44.1 stereo
    fc=f"[0:v]setsar=1,format=yuv420p[v0];[1:a]atrim={ts},asetpts=PTS-STARTPTS,atempo={T},loudnorm=I=-18:TP=-2,aresample=44100,aformat=channel_layouts=stereo,afade=t=in:d=0.02,apad,atrim=0:{d:.4f}[a0];"
    L='[v0][a0]'
    inp=['-i',f'o{i}.mp4','-i',A+v,'-i',R+orig]
    if wm: inp+=['-i','wm1.png' if i==1 else '/home/claude/sp/v2/wm.png']
    m=len(keep)
    fc+=(f"[2:v][3]overlay=0:0,setsar=1,format=yuv420p" if wm else "[2:v]setsar=1,format=yuv420p")+(f",split={m}"+''.join(f'[s{j}]' for j in range(m)) if m>1 else '[s0]')+';'
    fc+=("[2:a]"+f"asplit={m}"+''.join(f'[t{j}]' for j in range(m)) if m>1 else "[2:a]anull[t0]")+';'
    for j,(a,b) in enumerate(keep):
        r=f"start={a-.001 if a else 0}"+(f":end={b-.001}" if b else '')
        fc+=f"[s{j}]trim={r},setpts=PTS-STARTPTS[w{j}];[t{j}]atrim={r},asetpts=PTS-STARTPTS,afade=t=in:d=0.01[u{j}];";L+=f'[w{j}][u{j}]'
    fc+=L+f"concat=n={m+1}:v=1:a=1[v][a]"
    subprocess.run(['ffmpeg','-v','error','-y',*inp,'-filter_complex',fc,'-map','[v]','-map','[a]','-r','30','-c:v','libx264','-preset','veryfast','-crf','18','-c:a','aac','-b:a','192k','-movflags','+faststart',n+'.mp4'],check=True)
    print(n,round(d,2),round(dur(n+'.mp4'),2),flush=True)
    subprocess.run(['ffmpeg','-v','error','-y','-i',n+'.mp4','-vf',f"select='eq(n,3)+eq(n,{N//2})+eq(n,{N-1})+eq(n,{N})+eq(n,{N+8})+eq(n,{N+98})+eq(n,{N+99})+eq(n,{N+110})',scale=270:-1,tile=8x1",'-frames:v','1',f'k{i}.jpg'])
