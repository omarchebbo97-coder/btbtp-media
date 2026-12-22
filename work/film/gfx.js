const {chromium}=require('/opt/npm-tools/node_modules/playwright');const {spawn}=require('child_process');const path=require('path');
const jobs=JSON.parse(process.argv[2]);// [[name,dur,out]]
(async()=>{const b=await chromium.launch({executablePath:'/opt/pw-browsers/chromium'});const p=await b.newPage({viewport:{width:1920,height:1080}});await p.goto('file://'+path.resolve(__dirname,'gfx.html'));await p.evaluate(()=>Promise.all([document.fonts.load('700 40px R','ع'),...['aunts','bone','heart','banana','testo'].map(n=>{const i=new Image();i.src='g/'+n+'.jpg';return i.decode()})]));
for(const [n,d,o,still] of jobs){if(still){await p.evaluate(([n,t,d])=>draw(n,t,d),[n,d*still,d]);await p.waitForTimeout(80);await p.screenshot({path:o,type:'jpeg',quality:85});continue}
const f=spawn('ffmpeg',['-loglevel','error','-y','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-c:v','libx264','-preset','veryfast','-crf','14','-pix_fmt','yuv420p',o],{stdio:['pipe','inherit','inherit']});
for(let i=0;i<Math.ceil(d*30);i++){await p.evaluate(([n,t,d])=>draw(n,t,d),[n,i/30,d]);const s=await p.screenshot({type:'jpeg',quality:92});if(!f.stdin.write(s))await new Promise(r=>f.stdin.once('drain',r))}
f.stdin.end();await new Promise(r=>f.on('close',r));console.log(n)}await b.close()})();
