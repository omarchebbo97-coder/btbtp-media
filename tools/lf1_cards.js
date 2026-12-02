// node lf1_cards.js outdir  -> LF1 recap cards (opening, 12 chapter cards, closing) in 1920x1080 and 1080x1920, plus the YouTube thumbnail
const {chromium}=require('playwright');const path=require('path');const fs=require('fs');
const out=process.argv[2];fs.mkdirSync(out,{recursive:true});
const F='file://'+path.resolve(__dirname,'node_modules/@fontsource/readex-pro/files')+'/';
const aunt='file://'+path.resolve(process.argv[3]||path.resolve(__dirname,'../refs/aunties_master.png'));
const eps=['مين دفع الفاتورة؟','وصل الدوا','الرقم اللي ما وقف يطلع','القلب جايي يشتكي','كرية الدم التعبانة','وصلت الماكينة','ممنوع الموز','المي بالقطّارة','العضم زعلان','البيضات','انطوش الفنطوش','الخالات تقاعدوا'];
const SS='file://'+path.resolve(__dirname,'node_modules/@fontsource/source-sans-3/files')+'/';
const css=`@font-face{font-family:S;src:url(${SS}source-sans-3-latin-600-normal.woff2);font-weight:600}
@font-face{font-family:R;src:url(${F}readex-pro-arabic-400-normal.woff2);font-weight:400}
@font-face{font-family:R;src:url(${F}readex-pro-arabic-600-normal.woff2);font-weight:600}
@font-face{font-family:R;src:url(${F}readex-pro-arabic-700-normal.woff2);font-weight:700}
*{margin:0;box-sizing:border-box}body{font-family:R;direction:rtl;background:#3d4f66;color:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;overflow:hidden}
.k{color:#E8C269;font-weight:600}.t{font-weight:700;line-height:1.3}.s{opacity:.9;font-weight:400}.h{position:absolute;bottom:60px;font:600 34px S;opacity:.8;direction:ltr}`;
const card=(w,h,inner,bg='')=>`<html><head><style>${css} body{width:${w}px;height:${h}px;${bg}}</style></head><body>${inner}</body></html>`;
(async()=>{const b=await chromium.launch();const p=await b.newPage();
 async function shot(name,w,h,html){await p.setViewportSize({width:w,height:h});const f=path.resolve(out,'_tmp.html');fs.writeFileSync(f,html);await p.goto('file://'+f);await p.evaluate(async()=>{await document.fonts.load('700 40px R','ع');await document.fonts.load('400 40px R','ع');await document.fonts.load('600 40px R','ع');await document.fonts.load('600 34px S','a');await document.fonts.ready;});
  const ok=await p.evaluate(()=>document.fonts.check('700 40px R','ع'));if(!ok)throw new Error('FONT FAILED TO LOAD');await p.screenshot({path:`${out}/${name}.png`});}
 for(const [tag,w,h,ts] of [['h',1920,1080,1],['v',1080,1920,1.15]]){
  const big=Math.round(96*ts),mid=Math.round(54*ts),sm=Math.round(44*ts);
  const img=`<div style="width:${tag=='h'?760:900}px;height:${tag=='h'?480:720}px;border-radius:28px;margin-bottom:40px;background:url(${aunt}) 50% 64%/${tag=='h'?'190%':'170%'} no-repeat"></div>`;
  await shot(`open_${tag}`,w,h,card(w,h,`${img}<div class="t" style="font-size:${big}px">فشل الكلى من الأول للآخر</div><div class="s" style="font-size:${mid}px;margin-top:24px">الموسم صفر كامل، مع وداد وسعاد</div><div class="h">@omar_organtransplants</div>`));
  for(let i=0;i<12;i++) await shot(`ch${String(i+1).padStart(2,'0')}_${tag}`,w,h,card(w,h,`<div class="k" style="font-size:${sm}px;margin-bottom:28px">الحلقة ${(i+1).toLocaleString('ar-EG')}</div><div class="t" style="font-size:${big}px;padding:0 80px">${eps[i]}</div><div class="h">@omar_organtransplants</div>`));
  await shot(`close_${tag}`,w,h,card(w,h,`${img}<div class="t" style="font-size:${big}px">الموسم الأول بلّش</div><div class="s" style="font-size:${mid}px;margin-top:24px;padding:0 80px">تابعوني تا تشوفوا شو صار بعد الزراعة</div><div class="h">@omar_organtransplants</div>`));
 }
 await shot('thumb',1280,720,`<html><head><style>${css} body{width:1280px;height:720px;flex-direction:row;justify-content:space-between;padding:0 50px;background:#3d4f66}</style></head><body>
 <div style="width:620px;text-align:right"><div class="k" style="font-size:40px;margin-bottom:18px">الموسم صفر كامل</div><div class="t" style="font-size:84px">فشل الكلى<br>من الأول للآخر</div></div>
 <div style="width:560px;height:600px;border-radius:30px;border:8px solid #E8C269;background:url(${aunt}) center/cover no-repeat"></div></body></html>`);
 fs.unlinkSync(path.resolve(out,'_tmp.html'));await b.close();})();
