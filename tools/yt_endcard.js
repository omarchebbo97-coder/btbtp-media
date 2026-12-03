const {chromium}=require('playwright');const path=require('path');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
const o={ar:'اشترك بالقناة تا يوصلك الفيديو الجاي',en:'Subscribe for the next one',col:'rgba(61,88,108,.95)'};
await p.goto('file://'+path.resolve(process.argv[2])+'#'+encodeURIComponent(JSON.stringify(o)));
await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
const ok=await p.evaluate(()=>document.fonts.check("600 40px 'Readex Pro'","اشترك"));if(!ok){console.log('FONT FAILED');process.exit(1)}
await p.screenshot({path:'endcard.png',omitBackground:true});await b.close();})();
