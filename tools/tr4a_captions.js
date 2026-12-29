// Captions for the 4 new openings of trial reel topic 4 (medicines). usage: node tr4a_captions.js <cap2.html> <outdir>
const path=require('path');const [tpl,out]=process.argv.slice(2);
const {chromium}=require(path.resolve(path.dirname(tpl),'../tpl/node_modules/playwright'));
const C=[['c1',{ar:'حدا يعطي هالحارس دواه… بدّو يطرد الكلوة الجديدة!',en:'Someone give this guard his medicine… he wants to throw out the new kidney!',col:'rgba(62,112,84,.94)'}],
['c2',{ar:'ولك شو هالشعر؟! هيدا دوا ولا زرع غابة؟!',en:'What is all this hair?! Is this a medicine or did they plant a forest?!',col:'rgba(168,64,112,.94)'}],
['c3',{ar:'ساعتين ريلز… ودقيقة لدوا الكلوة ما عندك؟!',en:"Two hours of reels… and not one minute for the kidney's medicine?!",col:'rgba(61,88,108,.95)'}],
['c4',{ar:'الكلوة الجديدة عم تحكي مع خروف… والدوا عامل حالو بريء!',en:'The new kidney is chatting with a sheep… and the medicine is playing innocent!',col:'rgba(168,64,112,.94)'}],
['wm',{wm:1}]];
(async()=>{const b=await chromium.launch({executablePath:'/opt/pw-browsers/chromium'});const p=await b.newPage({viewport:{width:1080,height:1920}});
for(const [n,o] of C){await p.goto('file://'+path.resolve(tpl)+'?n='+n+'#'+encodeURIComponent(JSON.stringify(o)));
await p.evaluate(()=>{if(document.getElementById('c')){document.getElementById('ar').style.fontSize='56px';document.getElementById('en').style.fontSize='34px'}return document.fonts.ready.then(()=>1)});
await p.waitForTimeout(150);await p.screenshot({path:path.join(out,n+'.png'),omitBackground:true})}await b.close()})();
