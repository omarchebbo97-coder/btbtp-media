// Captions for the new opening of trial reel topic 5 (matching). usage: node tr5a_captions.js <cap2.html> <outdir>
const path=require('path');const [tpl,out]=process.argv.slice(2);
const {chromium}=require(path.resolve(path.dirname(tpl),'../tpl/node_modules/playwright'));
const C=[['c1',{ar:'طلبوا بصمة الكلوة! شو هي… متّهمة؟!',en:"They asked for the kidney's fingerprint! What is she… a suspect?!",col:'rgba(62,112,84,.94)'}],
['wm',{wm:1}]];
(async()=>{const b=await chromium.launch({executablePath:'/opt/pw-browsers/chromium'});const p=await b.newPage({viewport:{width:1080,height:1920}});
for(const [n,o] of C){await p.goto('file://'+path.resolve(tpl)+'?n='+n+'#'+encodeURIComponent(JSON.stringify(o)));
await p.evaluate(()=>{if(document.getElementById('c')){document.getElementById('ar').style.fontSize='56px';document.getElementById('en').style.fontSize='34px'}return document.fonts.ready.then(()=>1)});
await p.waitForTimeout(150);await p.screenshot({path:path.join(out,n+'.png'),omitBackground:true})}await b.close()})();
