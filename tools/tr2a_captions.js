// Captions for the 5 new openings of trial reel topic 2 (bladder and tubes). usage: node tr2a_captions.js <cap2.html> <outdir>
const path=require('path');const [tpl,out]=process.argv.slice(2);
const {chromium}=require(path.resolve(path.dirname(tpl),'../tpl/node_modules/playwright'));
const PCH='rgba(168,96,58,.95)',BLU='rgba(61,88,108,.94)',GLD='rgba(176,128,30,.95)';
const C=[['c1',{ar:'مين فات لعندي مع كاميرا؟!',en:'Who came in here with a camera?!',col:BLU}],
['c2',{ar:'ما حدا يدعس عالنربيش!!',en:'Nobody step on the tube!!',col:BLU}],
['c3',{ar:'يا عمّي نسيوه جوّا!!',en:'Oh man, they forgot it inside!!',col:GLD}],
['c4',{ar:'ما بدّي عملية! بدّي شغل!',en:"I don't want an operation! I want a job!",col:'rgba(58,42,38,.86)',low:1}],
['c5',{ar:'سكّروا الحنفية! عم بغرق!',en:"Turn off the tap! I'm drowning!",col:PCH}],
['wm',{wm:1}]];
(async()=>{const b=await chromium.launch({executablePath:'/opt/pw-browsers/chromium'});const p=await b.newPage({viewport:{width:1080,height:1920}});
for(const [n,o] of C){await p.goto('file://'+path.resolve(tpl)+'?n='+n+'#'+encodeURIComponent(JSON.stringify(o)));
await p.evaluate(l=>{const c=document.getElementById('c');if(c){document.getElementById('ar').style.fontSize='58px';document.getElementById('en').style.fontSize='34px';if(l)c.style.top='1180px'}return document.fonts.ready.then(()=>1)},o.low);
await p.waitForTimeout(150);await p.screenshot({path:path.join(out,n+'.png'),omitBackground:true})}await b.close()})();
