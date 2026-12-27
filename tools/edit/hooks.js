// VFX hooks for the first 2-3 seconds. Used from a scene: media:[{t:'hook',kind:'phone',...}]
const rnd=(i,k=1)=>{const x=Math.sin(i*127.1+k*311.7)*43758.5453;return x-Math.floor(x)};
const shake=(t,at,amp,len=.35)=>{const u=(t-at)/len;if(u<0||u>1)return[0,0];const a=amp*(1-u)*(1-u);return[Math.sin(t*95)*a,Math.cos(t*121)*a]};
function shards(W,H,nx,ny){ // jittered triangles covering a box
 const p=[];for(let j=0;j<=ny;j++)for(let i=0;i<=nx;i++){const e=i%nx&&j%ny;p.push([(i+(i%nx?rnd(i*7+j,1)-.5:0)*.8)*W/nx,(j+(j%ny?rnd(i+j*13,2)-.5:0)*.8)*H/ny])}
 const o=[],q=(i,j)=>p[j*(nx+1)+i];for(let j=0;j<ny;j++)for(let i=0;i<nx;i++){const a=q(i,j),b=q(i+1,j),c=q(i,j+1),d=q(i+1,j+1);o.push([a,b,c],[b,d,c])}return o}
const poly=P=>'polygon('+P.map(a=>a[0]+'px '+a[1]+'px').join(',')+')';
function word3d(p,txt,s,depth,face,side,tf){const g=el(p,'',{position:'absolute',transformStyle:'preserve-3d',transform:tf,...s});
 for(let i=depth;i>=0;i-=3)el(g,'',{position:i==depth?'relative':'absolute',top:0,left:0,right:0,whiteSpace:'nowrap',direction:'rtl',color:i?side:face,transform:`translate3d(0,${i*.55}px,${-i}px)`},txt);return g}
async function hookPhone(S,m,s,t){const u=t-s.a,B=m.burst-s.a,L=m.land-s.a,q=[.17,B,L].map((a,i)=>shake(u,a,[26,30,44][i])).reduce((a,b)=>[a[0]+b[0],a[1]+b[1]]);
 const push=1+.05*E(u/.5)+.05*Math.max(0,u-B)/2;
 const C=el(S,'',{position:'absolute',inset:'0',perspective:'1500px',transform:`translate(${q[0]}px,${q[1]}px) scale(${push})`,transformOrigin:'50% 55%'});
 // light rays + floor glow after the burst
 if(u>B)el(C,'',{position:'absolute',inset:'-300px',background:`repeating-conic-gradient(from ${u*14}deg at 50% 52%,#E8C06455 0 7deg,#0000 7deg 20deg)`,opacity:.55*Math.min(1,(u-B)/.15),WebkitMask:'radial-gradient(circle at 50% 52%,#000 15%,#0000 62%)'});
 // phone drops in
 const d=Math.min(1,u/.17),y=(1-d*d)*-1500,tilt=u<B?-7+Math.sin(u*9)*2:-7*(1-E((u-B)/.3)),X=160,Y=640,W=760,H=1080;
 const ph=el(C,'',{position:'absolute',left:P(X),top:P(Y),width:P(W),height:P(H),borderRadius:'92px',background:'#07090d',boxShadow:'0 0 0 5px #5b6578,0 60px 120px #000c,24px 14px 0 -2px #1b2230',transform:`translateY(${y}px) rotateZ(${tilt}deg) rotateY(${u<B?14:0}deg)`,transformStyle:'preserve-3d'});
 const sc=el(ph,'',{position:'absolute',inset:'22px',borderRadius:'72px',overflow:'hidden',background:'#2b2118'});
 const n=String(Math.round(t*30)).padStart(5,'0'),pop=E((u-B)/.22);
 await im(sc,m.src+'/'+n+'.jpg',{width:P(W-44),left:0,top:'-150px',filter:u<B?'':'blur(22px) brightness(.55)'});
 if(u<B)el(sc,'',{position:'absolute',left:'-6px',top:'96px',width:'640px',height:'252px',padding:'26px',borderRadius:'26px',background:'#fff',color:'#1c2838',direction:'rtl',fontWeight:700,fontSize:'54px',lineHeight:1.5,textAlign:'center',whiteSpace:'nowrap'},'').innerHTML='<div style="font-weight:300;font-size:36px;opacity:.7">ردّ على تعليق</div>'+m.card;
 // cracks just before the burst
 const ck=Math.max(0,Math.min(1,(u-B+.13)/.13));if(ck>0){const v=document.createElementNS('http://www.w3.org/2000/svg','svg');v.setAttribute('viewBox','0 0 716 1036');Object.assign(v.style,{position:'absolute',inset:0});let D='';for(let i=0;i<15;i++){let a=i/15*6.283+rnd(i)*.3,x=358,yy=430;D+=`M${x} ${yy}`;for(let k=0;k<5;k++){a+=(rnd(i,k+3)-.5)*.7;x+=Math.cos(a)*120*ck;yy+=Math.sin(a)*120*ck;D+=`L${x} ${yy}`}}v.innerHTML=`<path d="${D}" fill="none" stroke="#fff" stroke-width="4" opacity="${u<B?.95:.35}"/>`;sc.append(v)}
 if(u<B){for(let i=0;i<14;i++){const k=(u-.17)/.4;if(k>0&&k<1)el(C,'',{position:'absolute',left:P(540+(rnd(i)-.5)*(700+900*k)),top:P(1690-60*k*rnd(i,2)),width:P(120+160*k),height:P(120+160*k),borderRadius:'50%',background:'#c9b894',filter:'blur(26px)',opacity:.35*(1-k)})}}
 else{ // he comes out of the screen
  const z=.55+.45*pop+.06*Math.sin(Math.min(1,(u-B)/.35)*3.14),w=850,h=w*516/576,top=1395-h,sq=u>L?1-.05*Math.exp(-(u-L)*9)*Math.cos((u-L)*30):1;
  const c=el(C,'',{position:'absolute',left:P(540-w/2),top:P(top),width:P(w),height:P(h),overflow:'visible',transform:`scale(${z},${z*sq})`,transformOrigin:'50% 100%',filter:'drop-shadow(0 26px 34px #000b)'});
  await im(c,plan.cut+'/'+n+'.webp',{width:P(w),left:0,top:0,filter:'contrast(1.05) saturate(.82) brightness(1.03)'});
  const pn=el(C,'',{position:'absolute',left:P(X+22),top:'1390px',width:P(W-44),height:P(Y+H-22-1390),borderRadius:'0 0 72px 72px',background:'#111826',color:'#fff',direction:'rtl',textAlign:'center',transform:`translateY(${(1-pop)*40}px)`});
  el(pn,'',{margin:'34px auto 0',width:'560px',background:'#fff',color:'#1c2838',borderRadius:'24px',padding:'10px 20px',fontSize:'40px',fontWeight:700,lineHeight:1.5},m.card);el(pn,'',{fontFamily:"'Source Sans 3',sans-serif",fontSize:'34px',opacity:.6,marginTop:'22px',direction:'ltr'},'@omar_organtransplants');
  // glass
  const G=shards(W-44,H-44,6,8),k=u-B;if(k<1.1)G.forEach((P3,i)=>{const gx=(P3[0][0]+P3[1][0]+P3[2][0])/3-358,gy=(P3[0][1]+P3[1][1]+P3[2][1])/3-430,r=.6+rnd(i)*1.5;
   el(C,'',{position:'absolute',left:P(X+22),top:P(Y+22),width:P(W-44),height:P(H-44),clipPath:poly(P3),background:`linear-gradient(${rnd(i,4)*360}deg,#ffffffe0,#b9d6ee66 45%,#ffffff22)`,transformOrigin:`${gx+358}px ${gy+430}px`,opacity:Math.max(0,1-k/.95),
    transform:`translate3d(${gx*k*4.2*r}px,${gy*k*3.4*r+900*k*k}px,${k*1500*rnd(i,5)}px) rotateX(${k*900*(rnd(i,6)-.5)}deg) rotateY(${k*900*(rnd(i,7)-.5)}deg)`})});
  if(k<.12)el(S,'bg',{background:'#fff',opacity:.42*(1-k/.12)})}
 // giant word falls and lands on his head
 const f=(u-L+.2)/.2;if(f>0){const g=Math.min(1,f),yy=(1-g*g)*-900,sq=u>L?1-.16*Math.exp(-(u-L)*10)*Math.cos((u-L)*26):1;
  word3d(C,m.word,{left:0,right:0,top:'318px',textAlign:'center',fontWeight:700,fontSize:'172px',lineHeight:1.35},42,'#fff',m.c,`translateY(${yy}px) rotateX(${14-6*g}deg) rotateZ(${-3*g}deg) scale(${1/sq},${sq})`);
  const k=(u-L)/.55;if(k>0&&k<1)for(let i=0;i<22;i++)el(C,'',{position:'absolute',left:P(540+(rnd(i,8)-.5)*(780+700*k)-70),top:P(500+(rnd(i,9)-.6)*160*k),width:P(90+190*k),height:P(90+190*k),borderRadius:'50%',background:'#d9ccb0',filter:'blur(22px)',opacity:.5*(1-k)})}
}
// the word breaks into pieces over the next scene
function shatter(S,m,t){const k=t-m.s;if(k<0||k>1)return;const W=1080,H=340,q=shake(t,m.s,34);const C=el(S,'',{position:'absolute',inset:0,perspective:'1400px',transform:`translate(${q[0]}px,${q[1]}px)`});
 shards(W,H,9,4).forEach((T,i)=>{const cx=(T[0][0]+T[1][0]+T[2][0])/3,cy=(T[0][1]+T[1][1]+T[2][1])/3,r=.6+rnd(i,3)*1.4;
  const e=el(C,'',{position:'absolute',left:0,top:'318px',width:P(W),height:P(H),clipPath:poly(T),transformOrigin:`${cx}px ${cy}px`,opacity:Math.max(0,1-k/.8),transform:`translate3d(${(cx-540)*k*3.4*r}px,${(cy-170)*k*5*r+1500*k*k-260*k}px,${k*1500*rnd(i,5)}px) rotate3d(${rnd(i,6)-.5},${rnd(i,7)-.5},.4,${k*700*r}deg)`});
  el(e,'',{textAlign:'center',fontWeight:700,fontSize:'172px',lineHeight:1.35,color:rnd(i,9)>.3?'#fff':m.c,direction:'rtl',transform:'rotate(-3deg)',textShadow:`0 18px 0 ${m.c}`},m.word)});
 if(k<.1)el(S,'bg',{background:'#fff',opacity:.35*(1-k/.1)})}
