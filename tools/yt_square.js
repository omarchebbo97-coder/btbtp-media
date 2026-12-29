const {chromium}=require('playwright');const fs=require('fs');
// node yt_square.js yt_square.json  -> square 1080x1080 Arabic slides with watermark for YouTube posts
// photo layouts: [size, posx, posy(px), panel css]
const J=JSON.parse(fs.readFileSync(process.argv[2]));
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1080}});
for(const j of J){const spec=JSON.parse(fs.readFileSync(j.spec));fs.mkdirSync(j.out,{recursive:true});
for(let i=0;i<spec.slides.length;i++){if(j.only&&!j.only.includes(i+1))continue;const s={...spec.slides[i],w:1080,h:1080};delete s.pad_tt;const L=j.photos[i+1];if(s.photo&&!L)throw 'no layout '+i;
 const src=L?{ground:'slate',en:'x',ar:'x',w:1080,h:1080}:s;
 await p.goto('file://'+__dirname+'/template.html?i='+i+Math.random()+'&t=tiktok#'+encodeURIComponent(JSON.stringify(src)));
 await p.evaluate(([s,L,i])=>{
  if(L)document.getElementById('root').innerHTML=`<div style="position:relative;width:1080px;height:1080px;overflow:hidden;background:url(${L.img}) ${L.x}px ${L.y}px/${L.w}px auto no-repeat">
  ${s.eyebrow_ar?`<div style="position:absolute;right:64px;top:44px;font:600 30px 'Readex Pro';color:#fff;direction:rtl;text-shadow:0 1px 8px rgba(0,0,0,.6)">${s.eyebrow_ar}</div>`:''}
  <div style="position:absolute;${L.panel};background:rgba(61,88,108,.94);border-radius:34px;padding:32px 40px 38px;font:600 ${L.fs||58}px/1.42 'Readex Pro';color:#fff;direction:rtl;text-align:right;box-shadow:0 10px 40px rgba(0,0,0,.2)">${s.label_ar?`<div style="color:#E8C269;font-size:.8em;margin-bottom:6px">${s.label_ar}</div>`:''}${s.ar}</div></div>`;
  const light=L||s.ground==='slate';const c=document.createElement('div');c.style.cssText=`position:fixed;left:0;right:0;text-align:center;bottom:36px;font:600 34px 'Source Sans 3';letter-spacing:.03em;z-index:98;color:${light?'rgba(255,255,255,.65)':'rgba(61,88,108,.5)'};${L?'text-shadow:0 0 6px rgba(0,0,0,.55)':''}`;c.textContent='@omar_organtransplants';document.body.appendChild(c);
  if(i<2){const d=document.createElement('div');d.style.cssText="position:fixed;left:64px;bottom:100px;background:#E8C269;color:#3B2C0A;font:600 34px 'Readex Pro';padding:12px 30px;border-radius:999px;z-index:99;direction:rtl";d.textContent='كمّل ←';document.body.appendChild(d);}
 },[s,L,i]);
 const bad=await p.evaluate(async()=>{await Promise.all([...document.fonts].map(f=>f.load().catch(()=>{})));return [...document.fonts].filter(f=>f.status!=='loaded').map(f=>f.family)});if(bad.length){if((j.t=(j.t||0)+1)<8){i--;continue;}throw new Error('fonts '+bad);}
 await p.waitForTimeout(250);await p.screenshot({path:`${j.out}/${String(i+1).padStart(2,'0')}.jpg`,type:'jpeg',quality:93});}}
await b.close();})();
