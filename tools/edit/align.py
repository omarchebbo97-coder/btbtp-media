#!/usr/bin/env python3
"""Exact start/end of every word, free and offline.
usage: align.py video.mp4 "text actually spoken" out.json [start end]
Text comes from the speech reader (tools/transcribe.py) and is corrected first; this only times it."""
import sys,json,subprocess,re,numpy as np,onnxruntime as ort
D='/home/claude/edit/models/omni/sherpa-onnx-omnilingual-asr-1600-languages-300M-ctc-int8-2025-11-12/'
src,text,out=sys.argv[1:4]; a,b=(float(sys.argv[4]),float(sys.argv[5])) if len(sys.argv)>5 else (0,38)
raw=subprocess.run(['ffmpeg','-nostdin','-v','error','-ss',str(a),'-t',str(b-a),'-i',src,'-ac','1','-ar','16000','-f','f32le','-'],stdout=subprocess.PIPE).stdout
x=np.frombuffer(raw,np.float32); x=(x-x.mean())/np.sqrt(x.var()+1e-7)
tok={}
for l in open(D+'tokens.txt',encoding='utf8'):
    l=l.rstrip('\n'); i=l.rfind(' '); tok[l[:i] if l[:i] else ' ']=int(l[i+1:])
S=ort.InferenceSession(D+'model.int8.onnx',providers=['CPUExecutionProvider'])
lp=S.run(None,{S.get_inputs()[0].name:x[None]})[0][0]
lp=lp-np.log(np.exp(lp-lp.max(1,keepdims=True)).sum(1,keepdims=True))-lp.max(1,keepdims=True)
inv={v:k for k,v in tok.items()}
g=lp.argmax(1); blank=int(np.bincount(g).argmax())
print('heard:',''.join(inv[i] for j,i in enumerate(g) if i!=blank and (j==0 or g[j-1]!=i)))
words=text.split(); ids=[];own=[]
for w,t in enumerate(words):
    if w and ' ' in tok: ids.append(tok[' '])or own.append(-1)
    for c in re.sub(r'[\u064b-\u0652،؟?.!…:]','',t):
        if c in tok: ids.append(tok[c]);own.append(w)
        else: print('no token',c)
# CTC viterbi
T=len(lp);L=2*len(ids)+1;lab=[blank]*L;lab[1::2]=ids
dp=np.full(L,-1e9);dp[0]=lp[0,blank];dp[1]=lp[0,lab[1]];bt=np.zeros((T,L),np.int8);la=np.array(lab)
skip=np.array([s>=2 and lab[s]!=blank and lab[s]!=lab[s-2] for s in range(L)])
for t in range(1,T):
    c0=dp;c1=np.r_[-1e9,dp[:-1]];c2=np.where(skip,np.r_[-1e9,-1e9,dp[:-2]],-1e9)
    m=np.stack([c0,c1,c2]);k=m.argmax(0);bt[t]=k;dp=m[k,np.arange(L)]+lp[t,la]
s=L-1 if dp[-1]>dp[-2] else L-2;path=[0]*T
for t in range(T-1,-1,-1): path[t]=s;s-=int(bt[t,s])
fr=(b-a if len(x)>=16000*(b-a)-800 else len(x)/16000)/T;res=[]
for w,t in enumerate(words):
    f=[i for i,s in enumerate(path) if s%2 and own[s//2]==w]
    res.append(dict(w=t,s=round(a+f[0]*fr,2),e=round(a+(f[-1]+1)*fr,2),p=round(float(np.exp(np.mean([lp[i,la[path[i]]] for i in f]))),2)))
json.dump(res,open(out,'w'),ensure_ascii=False,indent=0)
for r in res: print(r['s'],r['e'],r['p'],r['w'])
