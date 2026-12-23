#!/usr/bin/env python3
"""Free villain sounds made in code (no credits), Omar 23 Dec 2026.
villain_sound.py bed OUT.wav [hit_seconds] [total_seconds] -> scary intro: rising strings and drone, thunder + organ hit, then a dark bed under the voice
villain_sound.py voice IN OUT.wav -> villain voice: deeper, a growl one octave down, dark room echo"""
import sys,subprocess,numpy as np
from scipy.signal import butter,sosfilt,fftconvolve
from scipy.io import wavfile
SR=44100;R=np.random.default_rng(7)
def lp(x,f,o=2): return sosfilt(butter(o,f,'low',fs=SR,output='sos'),x)
def hp(x,f,o=2): return sosfilt(butter(o,f,'high',fs=SR,output='sos'),x)
def verb(x,sec,wet,dark=2600):
    n=int(sec*SR);out=[]
    for c in range(2):
        ir=lp(R.standard_normal(n),dark)*np.exp(-6*np.arange(n)/n);ir/=np.sqrt((ir**2).sum())
        s=x[:,c];out.append(s+wet*fftconvolve(s,ir)[:len(s)])
    return np.stack(out,1)
def saw(f,t,ph=0): 
    p=np.cumsum(np.broadcast_to(f,t.shape))/SR+ph;return 2*(p%1)-1
def bed(out,hit=3.2,T=10.0):
    n=int(T*SR);t=np.arange(n)/SR;L=np.zeros((n,2));up=np.clip(t/hit,0,1);pre=(t<hit)
    for i,m in enumerate([36,36.12,42,48.07]):                       # drone C + F# (tritone)
        f=440*2**((m-69)/12);v=lp(saw(f,t,R.random()),260)
        L[:,i%2]+=.16*v*(.25+.75*up**1.5)*np.where(pre,1,.42*np.exp(-(t-hit)/9)+.12)
    for i,m in enumerate([71,72,77,78,83,84]):                       # shrieking string cluster sliding up
        f=440*2**((m-69+5*up**2.2+.12*np.sin(2*np.pi*(5.5+i*.3)*t))/12)
        v=hp(lp(saw(f,t,R.random()),5200),500)*(.6+.4*np.sin(2*np.pi*(11+i*.7)*t))
        g=.075*up**2.6*pre;L[:,i%2]+=v*g;L[:,1-i%2]+=.5*v*g
    ris=hp(R.standard_normal(n),900)*(up**6)*pre*.16;L+=ris[:,None]     # reversed cymbal
    k=t-hit;h=k>=0;e=lambda d:np.where(h,np.exp(-np.clip(k,0,None)/d),0)
    f=34+90*np.exp(-np.clip(k,0,None)/.09);L+=(.95*np.sin(2*np.pi*np.cumsum(f)/SR)*e(.75))[:,None]   # boom
    for c in range(2):                                              # thunder
        br=lp(R.standard_normal(n),420,1);br/=np.abs(br).max();cr=np.abs(lp(R.standard_normal(n),7,1));cr/=cr.max()
        L[:,c]+=1.0*br*e(1.25)*(.35+.9*cr);L[:,c]+=.35*hp(R.standard_normal(n),1500)*e(.05)
    for i,m in enumerate([36,43-1,48,51,54,57,60,66]):               # diminished pipe organ stab
        f=440*2**((m-69)/12);v=sum(np.sin(2*np.pi*f*j*t+R.random()*6)/j**.9 for j in (1,2,3,4,6,8))
        a=.05*np.where(h,np.minimum(k/.015,1)*(np.exp(-k/1.5)),0);L[:,i%2]+=v*a;L[:,1-i%2]+=.6*v*a
    for b in np.arange(hit+1.9,T-.4,1.15):                            # slow heartbeat under the voice
        for d,g in ((0,.34),(.24,.22)):
            q=t-b-d;L+=(g*np.where(q>=0,np.sin(2*np.pi*(46+30*np.exp(-np.clip(q,0,None)/.03))*q)*np.exp(-np.clip(q,0,None)/.09),0))[:,None]
    L=verb(L,2.6,.42);L*=np.clip(t/.25,0,1)[:,None]*np.clip((T-t)/.6,0,1)[:,None]
    L=np.tanh(1.5*L/np.abs(L).max()*1.1);L*=.89/np.abs(L).max();wavfile.write(out,SR,(L*32767).astype(np.int16))
def rd(p,af):
    b=subprocess.run(['ffmpeg','-nostdin','-v','error','-i',p,'-af',af,'-ar',str(SR),'-ac','1','-f','f32le','-'],check=True,stdout=subprocess.PIPE).stdout
    return np.frombuffer(b,np.float32).astype(float)
def shift(s): r=2**(s/12);return f'asetrate={SR}*{r:.6f},aresample={SR},atempo={1/r:.6f}'
def voice(i,out,T=.93):
    a=rd(i,f'aresample={SR},'+shift(-2.5)+f',atempo={T}');g=rd(i,f'aresample={SR},'+shift(-10)+f',atempo={T}')
    n=min(len(a),len(g))+int(.9*SR);z=lambda x:np.pad(x[:n],(0,max(0,n-len(x))))
    a=z(a);g=np.tanh(3*lp(z(g),1400));x=a/np.abs(a).max()+.28*g/np.abs(g).max()
    x=x+.45*lp(a/np.abs(a).max(),180);X=verb(np.stack([x,x],1),1.3,.16,3200);X*=.8/np.abs(X).max();wavfile.write(out,SR,(X*32767).astype(np.int16))
if __name__=='__main__':
    if sys.argv[1]=='bed': bed(sys.argv[2],*map(float,sys.argv[3:]))
    else: voice(sys.argv[2],sys.argv[3])
