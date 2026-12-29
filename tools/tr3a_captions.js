// Captions for trial reel topic 3 (food): 4 new openings, and all captions of the rebuilt banana video. usage: node tr3a_captions.js <cap2.html> <outdir>
const path=require('path');const [tpl,out]=process.argv.slice(2);
const {chromium}=require(path.resolve(path.dirname(tpl),'../tpl/node_modules/playwright'));
const BLU='rgba(61,88,108,.94)',GLD='rgba(176,128,30,.95)',GRN='rgba(74,118,84,.95)',BRN='rgba(58,42,38,.86)';
const C=[['c1',{ar:'يلعن هالفنجان! بدّي مي!!',en:'Damn this cup! I want water!!',col:BLU}],
['c2',{ar:'ممنوع تفوت يا موز! خلصت قصّتك مع عمر!',en:"You're banned, banana! It's over between you and Omar!",col:GRN}],
['c3',{ar:'كاس عصير واحد… وبلعب بدواك!',en:'One glass of juice… and I mess with your medicine!',col:'rgba(196,82,62,.95)'}],
['c4',{ar:'فكرك ما بتاكل ملح؟! أنا بصحنك من الصبح!',en:"You think you don't eat salt?! I've been on your plate since morning!",col:BRN}],
['b1',{ar:'وأنا كنت حبّو! ليش طردتوني؟',en:'And I loved him! Why did you kick me out?',col:GLD}],
['b3',{ar:'والبوتاسيوم إذا كتر بالدم، بيلعب بدقّات القلب.',en:'Too much potassium in the blood messes with the heartbeat.',col:GRN}],
['b4',{ar:'يعني أنا… خطير؟',en:"So I'm… dangerous?",col:GLD}],
['b5',{ar:'لأ حبيبي، إنت مش خطير.',en:"No darling, you're not dangerous.",col:BLU}],
['b6',{ar:'بس عالغسيل، الدكتور بيقلّ لكل مريض شو ممنوع وشو مسموح.',en:"But on dialysis, the doctor tells each patient what's banned and what's allowed.",col:BLU}],
['b7',{ar:'وهلّق بعد الزراعة؟ رجعنا أصحاب…',en:"And now, after the transplant? We're friends again…",col:BLU}],
['b8',{ar:'بس دايماً اسألوا فريقكن الطبي.',en:'But always ask your medical team.',col:BLU}],
['b9',{ar:'شو كان ممنوع عليكن؟ خبّروني',en:'What was banned for you? Tell me',col:BLU,end:1}],
['wm',{wm:1}]];
(async()=>{const b=await chromium.launch({executablePath:'/opt/pw-browsers/chromium'});const p=await b.newPage({viewport:{width:1080,height:1920}});
for(const [n,o] of C){await p.goto('file://'+path.resolve(tpl)+'?n='+n+'#'+encodeURIComponent(JSON.stringify(o)));
await p.evaluate(()=>{if(document.getElementById('c')){document.getElementById('ar').style.fontSize='56px';document.getElementById('en').style.fontSize='34px'}return document.fonts.ready.then(()=>1)});
await p.waitForTimeout(150);await p.screenshot({path:path.join(out,n+'.png'),omitBackground:true})}await b.close()})();
