const {chromium}=require('/home/claude/sp/tpl/node_modules/playwright');
const C=[['c1',{ar:'يا وداد! وصلت الفاتورة… ومش باسمنا!',en:"Wadad! The bill is here… and it's not in our name!",col:'rgba(62,112,84,.92)'}],
['c2',{ar:'سعاد! ضبّي الشنطة… إجا مين ياخد محلّنا!',en:'Souad! Pack the suitcase… someone came to take our place!',col:'rgba(168,64,112,.92)'}],
['c3',{ar:'فاتت إمّو عالغرفة… وشافت كل شي!',en:'His mom walked into the room… and saw everything!',col:'rgba(62,112,84,.92)'}],
['c4',{ar:'مين أخد معلقتي؟! مبارح كانوا كلّن هون!',en:'Who took my spoon?! Yesterday they were all here!',col:'rgba(176,128,30,.94)'}]];
(async()=>{const b=await chromium.launch({executablePath:'/opt/pw-browsers/chromium'});const p=await b.newPage({viewport:{width:1080,height:1920}});
for(const [n,o] of C){await p.goto('file:///home/claude/sp/v2/cap2.html?n='+n+'#'+encodeURIComponent(JSON.stringify(o)));await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(200);await p.screenshot({path:n+'.png',omitBackground:true});}await b.close();})();
