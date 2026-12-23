// vertical versions of the film graphics + captions. node gfx9.js jobs.json  ({gfx:[[name,dur,out]],caps:[[out,ar,en,color]],label:[out,text]})
const {chromium}=require('/opt/npm-tools/node_modules/playwright');const {spawn}=require('child_process');const path=require('path');const J=JSON.parse(require('fs').readFileSync(process.argv[2]));
const VB={jobs:[190,1540],title:[420,1080],muscle:[110,1620],pressure:[170,1580],signal:[150,1640],calcium:[270,1380],hormone:[320,1260],calendar:[440,1370],potassium:[80,1620],beat:[80,1760],water:[280,1400],why:[330,1260],years:[290,1340],end:[380,1160],next:[380,1160]};
const FULL=['title','why','end','next'];
(async()=>{const b=await chromium.launch({executablePath:'/opt/pw-browsers/chromium'});const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+path.resolve(__dirname,'gfx.html'));await p.evaluate(()=>Promise.all([document.fonts.load('700 40px R','ع'),...['aunts','bone','heart','banana','testo'].map(n=>{const i=new Image();i.src='g/'+n+'.jpg';return i.decode()})]));
await p.addStyleTag({content:'body{width:1080px!important;height:1920px!important;background-size:cover!important;background-position:center!important}'});
await p.evaluate(N9=>{window.N9=N9;S.next=()=>`${grp(960,330,pop(T/.35),tx(0,0,74,N9[0]))}${grp(960,500,pop((T-.2)/.35),tx(0,0,N9[1].length>15?92:112,N9[1],Y))}${N9[2]?grp(960,670,pop((T-.5)/.35),tx(0,0,58,N9[2])):''}<text x="960" y="820" font-size="46" fill="${Q}" text-anchor="middle" font-family="Liberation Sans">@omar_organtransplants</text>`},J.next||['','','']);
for(const [n,d,o] of J.gfx){const [x,w]=VB[n],h=w,full=FULL.includes(n);
await p.evaluate(([x,w,full])=>{const s=document.getElementById('s');s.setAttribute('viewBox',`${x} 0 ${w} ${w}`);s.setAttribute('preserveAspectRatio','xMidYMin');s.setAttribute('width',1080);s.setAttribute('height',1080);s.style.top=full?'520px':'600px';s.style.overflow='visible';document.body.style.backgroundImage=full?'none':'';document.body.style.backgroundColor=full?'#2C3B4F':''},[x,w,full]);
const f=spawn('ffmpeg',['-loglevel','error','-y','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-c:v','libx264','-preset','veryfast','-crf','14','-pix_fmt','yuv420p',o],{stdio:['pipe','inherit','inherit']});
for(let i=0;i<Math.ceil(d*30);i++){await p.evaluate(([n,t,d])=>draw(n,t,d),[n,i/30,d]);const s=await p.screenshot({type:'jpeg',quality:92});if(!f.stdin.write(s))await new Promise(r=>f.stdin.once('drain',r))}
f.stdin.end();await new Promise(r=>f.on('close',r))}
await p.goto('file:///home/claude/sp/v2/cap2.html#%7B%22ar%22%3A%22%D8%B9%22%2C%22en%22%3A%22a%22%7D');await p.evaluate(()=>document.fonts.ready);
await p.addStyleTag({content:'.c{top:400px!important}'});
for(const [o,a,e,c] of J.caps){await p.evaluate(([a,e,c])=>{const q=document.getElementById('c');q.style.background=c;document.getElementById('ar').textContent=a;document.getElementById('en').textContent=e},[a,e,c]);await p.screenshot({path:o,omitBackground:true})}
await p.addStyleTag({content:'.c{top:270px!important;left:50%!important;right:auto!important;transform:translateX(-50%);padding:8px 30px!important;white-space:nowrap;border-radius:40px!important}.ar{font-size:32px!important}.en{display:none}'});
await p.evaluate(t=>{document.getElementById('c').style.background='rgba(44,59,79,.86)';document.getElementById('ar').textContent=t},J.label[1]);await p.screenshot({path:J.label[0],omitBackground:true});
await b.close()})();
