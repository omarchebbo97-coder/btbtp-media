from PIL import Image,ImageDraw,ImageFilter
import random,math
random.seed(4);S=2
im=Image.open('scenes/tr3b_p2_aunties.jpg').convert('RGB');W,H=im.size;print(W,H)
b=im.resize((W*S,H*S),Image.LANCZOS).convert('RGBA')
C=[(214,74,84),(240,186,70),(74,150,140),(236,236,226),(150,96,170)]
k=W/756
def P(x,y): return (x*k*S,y*k*S)
def layer(f,shadow=6):
    global b
    l=Image.new('RGBA',b.size,(0,0,0,0));f(ImageDraw.Draw(l))
    a=l.split()[3].point(lambda v:int(v*.45));sh=Image.new('RGBA',b.size,(40,15,5,0));sh.putalpha(a.filter(ImageFilter.GaussianBlur(5*S)))
    b.alpha_composite(sh,(shadow*S//2,shadow*S));b.alpha_composite(l)
def gar(y0,sag,off):
    def f(d):
        pts=[(x,y0+sag*(1-((x-378)/378)**2)) for x in range(-10,770,6)]
        d.line([P(*p) for p in pts],fill=(120,80,50,255),width=4*S)
        for i,x in enumerate(range(-6,756,54)):
            y=lambda q:y0+sag*(1-((q-378)/378)**2)
            c=C[(i+off)%5];d.polygon([P(x+4,y(x+4)),P(x+48,y(x+48)),P(x+26,y(x+26)+54)],fill=c+(255,))
            d.polygon([P(x+4,y(x+4)),P(x+26,y(x+26)),P(x+26,y(x+26)+54)],fill=tuple(int(v*.88) for v in c)+(255,))
    return f
layer(gar(30,70,0));layer(gar(340,60,2))
def conf(d):
    for _ in range(95):
        x,y=random.uniform(0,756),random.uniform(120,1300)
        if 90<x<720 and 560<y<960: continue
        r=random.uniform(4,8);t=random.uniform(0,3.1);q=random.uniform(.4,1)
        d.polygon([P(x+math.cos(t+a)*r*(1 if j%2 else q)*1.4,y+math.sin(t+a)*r) for j,a in enumerate((.6,2.5,3.7,5.7))],fill=random.choice(C)+(255,))
layer(conf,3)
# sugared almonds on the plate
cx,cy=378,1112
pos=[]
for row,(n,yy,sp) in enumerate([(7,cy-14,34),(8,cy+2,33),(7,cy+16,34),(5,cy-26,34),(4,cy-38,33),(2,cy-50,32)]):
    for i in range(n): pos.append((cx+(i-(n-1)/2)*sp+random.uniform(-4,4),yy+random.uniform(-3,3)))
for x,y in sorted(pos[:22],key=lambda p:p[1])+pos[22:]:
    n=int(46*k*S);m=Image.new('RGBA',(n,n),(0,0,0,0));d=ImageDraw.Draw(m)
    col=random.choice([(250,246,240),(250,246,240),(250,214,222),(206,226,244)])
    d.ellipse([2,n*.22,n-2,n*.78],fill=tuple(int(v*.74) for v in col)+(255,));d.ellipse([4,n*.21,n-5,n*.68],fill=col+(255,));d.ellipse([n*.25,n*.28,n*.5,n*.4],fill=(255,255,255,230))
    m=m.rotate(random.uniform(-28,28),resample=Image.BICUBIC);b.alpha_composite(m,(int(x*k*S-n/2),int(y*k*S-n/2)))
b.convert('RGB').resize((W,H),Image.LANCZOS).save('scenes/tr5c_p1_party.jpg',quality=95)
