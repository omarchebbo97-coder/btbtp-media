#!/usr/bin/env python3
"""AI54 music, free (23 Dec 2026): public-domain tunes played with FluidR3 orchestra sounds.
sneak = Habanera, Carmen (Bizet, 1875); chase = Wedding March (Mendelssohn, 1842), fast; bed = Nocturne op. 9 no. 2 (Chopin, 1832) on saxophone.
needs: apt fluidsynth fluid-soundfont-gm, pip mido, and noc.midi (lilypond on Mutopia ChopinFF/O9). usage: love_music.py OUTDIR NOC.midi"""
import sys,subprocess,mido
O,NOC=sys.argv[1],sys.argv[2];TB=480
def write(name,bpm,parts,gain=.7,rev=.5):
    """parts: [(program,channel,pan,[(beat,dur,note,vel)])]"""
    m=mido.MidiFile(ticks_per_beat=TB);t0=mido.MidiTrack();m.tracks.append(t0);t0.append(mido.MetaMessage('set_tempo',tempo=mido.bpm2tempo(bpm)))
    for pr,ch,pan,ns in parts:
        t=mido.MidiTrack();m.tracks.append(t);t+= [mido.Message('program_change',program=pr,channel=ch),mido.Message('control_change',control=10,value=pan,channel=ch),mido.Message('control_change',control=91,value=70,channel=ch)]
        ev=[]
        for b,d,n,v in ns: ev+=[(int(b*TB),1,n,v),(int((b+d)*TB)-4,0,n,0)]
        a=0
        for b,on,n,v in sorted(ev,key=lambda e:(e[0],e[1])): t.append(mido.Message('note_on' if on else 'note_off',note=n,velocity=v,channel=ch,time=max(b-a,0)));a=max(b,a)
    m.save(f'{O}/{name}.mid');subprocess.run(['fluidsynth','-ni','-q','-g',str(gain),'-r','44100','-o','synth.reverb.room-size=0.6','-o',f'synth.reverb.level={rev}','-F',f'{O}/{name}.wav','/usr/share/sounds/sf2/FluidR3_GM.sf2',f'{O}/{name}.mid'],check=True)
# sneak: Habanera
S={'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}
def nn(s): return 12*(int(s[1])+1)+S[s[0]]+(1 if s.endswith('#') else -1 if s.endswith('b') else 0)
T=1/3;X=1/6
mel='R1:1 D5:.5 C5#:.5 C5:T C5:T C5:T B4:.5 B4b:.5 A4:.5 A4:.25 A4:.25 G4#:.5 G4:.5 F4:X G4:X F4:X E4:.25 F4:.25 G4:.5 F4:.5 E4:.5 R1:.5 D5:.5 C5#:.5 C5:T C5:T C5:T B4:.5 B4b:.5 A4:.25 A4:.25 R1:.25 A4:.25 G4:.5 F4:.5 E4:X F4:X E4:X D4:.25 E4:.25 F4:.5 E4:.5 D4:1'.split()
b=4;M=[]
for q in mel:
    n,d=q.split(':');d={'T':T,'X':X}.get(d) or float(d)
    if n[0]!='R': M.append((b,d*.82,nn(n)+12,92))
    b+=d
bars=int(b//2)+1;B=[];H=[]
for k in range(bars):
    o=2*k
    for p,n,d in ((0,38,.5),(.75,45,.2),(1,53,.4),(1.5,45,.4)): B.append((o+p,d,n,96 if p==0 else 76))
    H.append((o+1,.3,57,52));H.append((o+1,.3,62,52))
write('sneak',132,[(45,0,50,B),(71,1,70,[(x,d,n-12,v) for x,d,n,v in M]),(45,2,84,[(x,.3,n,60) for x,d,n,v in M]),(45,3,40,H)],1.0)
# chase: Wedding March, fast
L=[];Q=[];U=[]
def ch(b,d,*n,v=104): 
    for x in n: L.append((b,d,x,v))
for b in (0,2,4): ch(b,.28,60);ch(b+T,.28,60);ch(b+2*T,.28,60);ch(b+1,.8,60)
for b,c in ((6,(60,64)),(7,(60,64)),(8,(60,64,67)),(9,(60,64,67))):
    for j in range(3): ch(b+j*T,.28,*c)
ch(10,.6,60,64,67,v=112);t=12
for rep in range(2):
    for b,d,c in ((0,1.95,(72,78,81,84)),(2,1.45,(71,75,78,83)),(3.5,.45,(71,75,78,83)),(4,.95,(71,75,78,81)),(5,.95,(71,76,79)),(6,.6,(69,74,77)),(7,.6,(69,74)),(8,1.9,(67,72)),(10,.9,(67,74)),(11,.7,(67,)),(11.75,.22,(74,)),(12,1,(67,72,76))): ch(t+b,d,*c)
    for b,n in ((0,45),(1,57),(2,47),(3,59),(4,47),(5,52),(6,50),(7,53),(8,43),(9,55),(10,43),(11,55),(12,48),(13,55),(14,48)): Q.append((t+b,.5,n-12,100));U.append((t+b+.5,.3,n+12,64))
    t+=16
D=[(b*.5,.1,38,58 if b%2 else 74) for b in range(20,int(t*2))]+[(b,.1,35,92) for b in range(12,int(t),2)]+[(12,.5,49,96),(28,.5,49,92)]
write('chase',238,[(61,0,56,L),(56,1,74,[(a,d,n,v-16) for a,d,n,v in L]),(58,2,46,Q),(45,3,84,U),(0,9,64,D)],.75)
# bed: Nocturne on saxophone
m=mido.MidiFile(NOC);k=m.ticks_per_beat
def notes(t):
    a=0;on={};o=[]
    for x in t:
        a+=x.time
        if x.type=='note_on' and x.velocity: on[x.note]=a
        elif x.type in('note_on','note_off') and x.note in on: s=on.pop(x.note);o.append((s/k,(a-s)/k,x.note))
    return o
up=[x for x in notes(m.tracks[1]) if x[0]<25];lo=[x for x in notes(m.tracks[2]) if x[0]<25]
write('bed',104,[(65,0,64,[(b,max(d,.2),n,96) for b,d,n in up]),(46,1,40,[(b,d,n,66) for b,d,n in lo]),(48,2,80,[(b,1.4,n,44) for b,d,n in lo if n>50 and (b*2)%3==2])],.95,.8)
