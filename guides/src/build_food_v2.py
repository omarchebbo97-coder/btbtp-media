# Food After Transplant guide v2 (Arabic) - template build.
# One design system, six layouts: cover, intro, tiles, big-number, myth, profiles, checklist, sources.
# Food tiles look for a real photo at img/food/<key>.jpg. Until one exists they show a placeholder.
# To swap a photo: drop the jpg in img/food/ with the key name and rebuild. No HTML editing needed.
import os
D = os.path.dirname(os.path.abspath(__file__))
FONT = "../../tools/node_modules/@fontsource/readex-pro/files/readex-pro-"
AR = "٠١٢٣٤٥٦٧٨٩"
def n2(i): return "".join(AR[int(c)] for c in f"{i:02d}")

CSS = f"""
@font-face{{font-family:R;src:url({FONT}arabic-400-normal.woff2);font-weight:400}}
@font-face{{font-family:R;src:url({FONT}arabic-600-normal.woff2);font-weight:600}}
@font-face{{font-family:R;src:url({FONT}latin-400-normal.woff2);font-weight:400;unicode-range:U+0000-00FF,U+2000-206F}}
@font-face{{font-family:R;src:url({FONT}latin-600-normal.woff2);font-weight:600;unicode-range:U+0000-00FF,U+2000-206F}}
@page{{size:5.625in 10in;margin:0}}
*{{box-sizing:border-box;margin:0;padding:0}}
:root{{--navy:#1f2a44;--gold:#b08a3c;--cream:#f6f1ea;--red:#c62828;--green:#2e7d4f;--amber:#c7791a;--ink:#2b2a33;--mute:#6b6878}}
body{{font-family:R,sans-serif;color:var(--ink);background:var(--cream)}}
.page{{width:5.625in;height:10in;position:relative;overflow:hidden;page-break-after:always;padding:30px 22px 44px;background:var(--cream)}}
.num{{font-size:11px;color:var(--gold);font-weight:600;letter-spacing:.5px}}
h1{{font-size:26px;font-weight:600;line-height:1.3;color:var(--navy);margin:2px 0 4px}}
.sub{{font-size:14px;line-height:1.65;color:#4a4858;margin-bottom:12px}}
p{{font-size:13.6px;line-height:1.75}}
.foot{{position:absolute;bottom:14px;left:22px;right:22px;display:flex;justify-content:space-between;font-size:9.5px;color:#8b8796}}
.foot .h{{direction:ltr}}
.lat{{direction:ltr;unicode-bidi:isolate}}

/* verdict badges: the whole guide speaks in four words */
.b{{display:inline-block;font-size:12.5px;font-weight:600;color:#fff;border-radius:999px;padding:3px 11px;line-height:1.5}}
.b.yes{{background:var(--green)}} .b.no{{background:var(--red)}} .b.less{{background:var(--amber)}} .b.ask{{background:var(--navy)}}

/* tiles */
.tiles{{display:grid;grid-template-columns:1fr 1fr;gap:10px}}
.tile{{background:#fff;border-radius:16px;overflow:hidden;box-shadow:0 1px 3px rgba(0,0,0,.07);position:relative}}
.tile .ph{{height:1.42in;background:#efe6d6 center/cover no-repeat;display:flex;align-items:center;justify-content:center;font-size:64px}}
.tile .ph.empty{{background:repeating-linear-gradient(135deg,#efe6d6 0 10px,#f4ecdf 10px 20px)}}
.tile .ph .need{{position:absolute;top:8px;left:8px;font-size:9px;background:rgba(31,42,68,.75);color:#fff;border-radius:6px;padding:1px 6px}}
.tile .b{{position:absolute;top:8px;right:8px;box-shadow:0 1px 4px rgba(0,0,0,.25)}}
.tile .t{{padding:7px 10px 2px;font-size:14.5px;font-weight:600;color:var(--navy);line-height:1.35}}
.tile .s{{padding:0 10px 9px;font-size:11.2px;color:var(--mute);line-height:1.5}}
.why{{display:flex;gap:10px;align-items:flex-start;background:var(--navy);color:#fff;border-radius:14px;padding:11px 14px;margin-top:11px}}
.why .k{{color:#e8c269;font-weight:600;font-size:12px;white-space:nowrap;padding-top:2px}}
.why p{{font-size:13px;line-height:1.65;color:#fff}}

/* hero image band */
.hero{{height:2.5in;margin:-30px -22px 14px;background:center/cover no-repeat;border-radius:0 0 28px 28px}}

/* big number */
.big{{text-align:center;margin:18px 0 6px}}
.big .v{{font-size:62px;font-weight:600;color:var(--navy);line-height:1.35}}
.big .l{{font-size:16px;color:var(--mute);margin-top:10px}}
.vs{{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:14px}}
.vs div{{background:#fff;border-radius:14px;padding:12px;text-align:center}}
.vs .v{{font-size:30px;font-weight:600;color:var(--gold)}}
.vs .l{{font-size:12px;color:var(--mute);line-height:1.5}}

/* one-page summary */
.sum{{display:flex;gap:12px;background:#fff;border-radius:16px;padding:14px 16px;margin:11px 0;border-right:7px solid var(--c)}}
.sum .b{{margin-bottom:5px}} .sum p{{font-size:16px;line-height:1.8}}
/* medicine and food box on the divider */
.medbox{{background:rgba(255,255,255,.09);border-radius:16px;padding:15px 16px;margin-top:24px}}
.medbox h2{{color:#e8c269;font-size:18px;font-weight:600;margin-bottom:8px}}
.medbox .two{{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-bottom:9px}}
.medbox .two div{{background:#fff;border-radius:12px;padding:9px;text-align:center;color:var(--navy);font-size:13px;line-height:1.5}}
.medbox .two b{{display:block;font-size:19px;font-weight:600;color:var(--gold)}}
.medbox p{{font-size:13.4px;line-height:1.7;margin-top:5px}}

/* myth */
.heard{{background:#fff;border-radius:18px;padding:14px 16px;position:relative;margin-bottom:12px}}
.heard .k{{font-size:11.5px;color:var(--gold);font-weight:600}}
.heard .q{{font-size:21px;font-weight:600;color:var(--navy);line-height:1.45;margin:2px 0 8px}}
.facts{{list-style:none}}
.facts li{{display:flex;gap:10px;align-items:flex-start;background:#fff;border-radius:14px;padding:10px 12px;margin:7px 0;font-size:13.4px;line-height:1.65}}
.facts li .i{{font-size:22px;line-height:1.2}}
.if{{border:1.5px dashed var(--amber);background:#fff8ec;border-radius:14px;padding:10px 13px;margin-top:8px}}
.if b{{color:var(--amber)}}

/* omar */
.omar{{background:#3d4f66;color:#fff;border-radius:14px;padding:11px 14px;margin:10px 0}}
.omar p{{font-size:14px;color:#fff}}
.omar .who{{font-size:10.5px;color:#e8c269;margin-top:3px}}

/* profiles */
.prof{{display:flex;gap:12px;background:#fff;border-radius:16px;padding:12px;margin:9px 0;align-items:flex-start}}
.prof .ic{{flex:0 0 62px;height:62px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:32px}}
.prof h2{{font-size:16.5px;color:var(--navy);font-weight:600;margin-bottom:2px}}
.prof .row{{font-size:12.6px;line-height:1.6}}
.prof .row b{{color:var(--gold);font-weight:600}}

/* cards / grid of 4 */
.g4{{display:grid;grid-template-columns:1fr 1fr;gap:10px}}
.g4 div{{background:#fff;border-radius:16px;padding:11px 10px;text-align:center}}
.g4 .e{{font-size:34px;line-height:1.2}}
.g4.tight{{gap:8px}} .g4.tight div{{padding:7px 10px}}
.g4 .v{{font-size:24px;font-weight:600;color:var(--navy);direction:ltr}}
.g4 .t{{font-size:14px;font-weight:600;color:var(--navy);margin-top:2px}}
.g4 .s{{font-size:11.5px;color:var(--mute);line-height:1.5;margin-top:3px}}

/* three columns verdict */
.cols{{display:grid;grid-template-columns:1fr 1fr 1fr;gap:8px;margin-top:6px}}
.cols div{{background:#fff;border-radius:14px;padding:12px 8px;text-align:center}}
.cols .e{{font-size:34px}}
.cols .t{{font-size:13px;font-weight:600;color:var(--navy);margin:4px 0 6px}}
.cols .s{{font-size:11.2px;color:var(--mute);line-height:1.55;margin-top:6px}}

/* week plan */
.daily{{display:grid;grid-template-columns:repeat(4,1fr);gap:6px;margin-bottom:8px}}
.daily div{{background:#fff;border-radius:12px;padding:6px 4px;text-align:center;font-size:10.2px;line-height:1.4;color:var(--ink)}}
.daily .e{{font-size:20px;display:block}}
.daily b{{color:var(--navy);display:block;font-size:11px}}
table.week{{width:100%;border-collapse:separate;border-spacing:0 5px;font-size:11.2px;line-height:1.5}}
table.week th{{font-size:10.5px;color:var(--gold);font-weight:600;text-align:right;padding:0 5px}}
table.week td{{background:#fff;padding:5px 6px;vertical-align:top}}
table.week td:first-child{{border-radius:0 10px 10px 0;font-weight:600;color:var(--navy);white-space:nowrap;width:46px}}
table.week td:last-child{{border-radius:10px 0 0 10px}}
table.week .fish{{color:#1f6f8b;font-weight:600}}
.tip{{display:flex;gap:8px;align-items:flex-start;background:var(--navy);color:#fff;border-radius:12px;padding:7px 11px;margin-top:6px;font-size:11.2px;line-height:1.55}}
.tip .k{{color:#e8c269;font-weight:600;white-space:nowrap}}

/* section divider */
.divp{{background:var(--navy);display:flex;flex-direction:column;justify-content:center;padding:40px 30px}}
.divp .n{{font-size:90px;color:#e8c269;font-weight:600;line-height:1}}
.divp h1{{color:#fff;font-size:30px;margin:10px 0 12px}}
.divp p{{color:#dfe3ea;font-size:15px;line-height:1.8}}
.divp .tag{{display:inline-block;margin-top:18px;background:rgba(255,255,255,.1);color:#e8c269;border-radius:999px;padding:5px 14px;font-size:12px}}

/* checklist */
.chk p{{display:flex;gap:10px;align-items:flex-start;background:#fff;border-radius:12px;padding:9px 12px;margin:6px 0;font-size:13.6px}}
.chk .box{{flex:0 0 16px;height:16px;border:2px solid var(--gold);border-radius:4px;margin-top:4px}}

.src p{{font-size:10.3px;line-height:1.4;background:#fff;border-radius:10px;padding:4px 10px;margin:3px 0}}
.src b{{color:var(--navy)}}

.cover{{padding:0;background:var(--navy)}}
.cover .img{{height:6.6in;background:center 45%/cover}}
.cover .txt{{padding:20px 26px;color:#fff}}
.cover .k{{color:#e8c269;font-size:12px;font-weight:600}}
.cover h1{{color:#fff;font-size:33px;margin:6px 0 8px}}
.cover p{{color:#dfe3ea;font-size:14px}}
.cover .by{{margin-top:14px;font-size:12px;color:#e8c269}}
.hd{{display:inline-flex;align-items:center;gap:4px;direction:ltr}}
.cover .handles{{position:absolute;left:0;right:0;bottom:0;padding:12px 26px 16px;border-top:1px solid rgba(232,194,105,.35);display:flex;flex-direction:column;gap:7px}}
.cover .handles .r{{display:flex;justify-content:space-between;align-items:center;font-size:11.5px;color:#dfe3ea}}
.cover .handles .hd{{color:#e8c269;font-size:12.5px;font-weight:600;gap:6px}}
.legend{{display:flex;gap:6px;flex-wrap:wrap;margin-top:12px}}
"""


def ico(kind, size=14, color="currentColor"):
    st=f'width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="{color}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="vertical-align:-2px"'
    if kind=="ig": return f'<svg {st}><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.3" cy="6.7" r="0.6" fill="{color}"/></svg>'
    if kind=="yt": return f'<svg {st}><rect x="2" y="5" width="20" height="14" rx="4"/><path d="M10 9l5 3-5 3z" fill="{color}"/></svg>'
    if kind=="tt": return f'<svg {st}><path d="M14 3v11.5a3.5 3.5 0 1 1-3.5-3.5"/><path d="M14 3c.5 2.6 2.4 4.4 5 4.6"/></svg>'
def handle(kinds, h, size=14, color="currentColor"):
    return '<span class="hd">' + "".join(ico(k,size,color) for k in kinds) + f'<bdi dir="ltr">@{h}</bdi></span>'

FOOT = '<div class="foot"><span>للتوعية فقط. فريقك الطبي هو من يقرّر.</span><span class="h">' + handle(["ig","tt","yt"], "omar_organtransplants", 10) + '</span></div>'
BADGE = {"yes": "نعم", "no": "لا", "less": "قلّل", "ask": "اسأل فريقك الطبي"}
def badge(v): return f'<span class="b {v}">{BADGE[v]}</span>'

MISSING = []
def tile(key, emoji, verdict, title, sub=""):
    img = f"img/food/{key}.jpg"
    if os.path.exists(os.path.join(D, img)):
        ph = f'<div class="ph" style="background-image:url({img})"></div>'
    else:
        MISSING.append((key, title))
        ph = f'<div class="ph empty">{emoji}<span class="need">صورة: {key}</span></div>'
    s = f'<div class="s">{sub}</div>' if sub else '<div class="s"></div>'
    return f'<div class="tile">{ph}{badge(verdict)}<div class="t">{title}</div>{s}</div>'

def why(text, k="لماذا؟"): return f'<div class="why"><span class="k">{k}</span><p>{text}</p></div>'
def omar(t): return f'<div class="omar"><p>«{t}»</p><div class="who">عمر</div></div>'

P = []
num = [1]  # printed number = PDF page number (cover is 1)
def page(title, body, sub="", hero=None, pos="center 50%"):
    num[0] += 1
    h = f'<div class="hero" style="background-image:url(img/{hero});background-position:{pos}"></div>' if hero else ""
    s = f'<p class="sub">{sub}</p>' if sub else ""
    P.append(f'<section class="page">{h}<div class="num">{n2(num[0])}</div><h1>{title}</h1>{s}{body}{FOOT}</section>\n')

def divider(n, title, text, tag, extra=""):
    num[0] += 1
    P.append(f'<section class="page divp"><div class="n">{n}</div><h1>{title}</h1><p>{text}</p><div><span class="tag">{tag}</span></div>{extra}{FOOT}</section>\n')

def tiles_page(title, sub, items, why_text, why_k="لماذا؟", quote=None):
    page(title, '<div class="tiles">' + "".join(tile(*i) for i in items) + "</div>" + (omar(quote) if quote else "") + why(why_text, why_k), sub)

def myth(title, heard, verdict_html, facts, if_text, hero=None, pos="center 50%", quote=None):
    f = "".join(f'<li><span class="i">{i}</span><span>{t}</span></li>' for i, t in facts)
    body = f'<div class="heard"><div class="k">سمعت إنّو…</div><div class="q">{heard}</div>{verdict_html}</div><ul class="facts">{f}</ul>'
    if quote: body += omar(quote)
    body += f'<div class="if"><p><b>ينطبق عليك أكثر إذا:</b> {if_text}</p></div>'
    page(title, body, hero=hero, pos=pos)

def profile(emoji, color, title, cause, food):
    return (f'<div class="prof"><div class="ic" style="background:{color}">{emoji}</div><div>'
            f'<h2>{title}</h2><div class="row"><b>ليش؟</b> {cause}</div><div class="row"><b>قد يطلب فريقك الطبي:</b> {food}</div></div></div>')

# ---------- 1 cover ----------
P.append('''<section class="page cover">
 <div class="img" style="background-image:url(img/food_cover_omar.jpg);background-position:center 35%"></div>
 <div class="txt">
  <div class="k">دليل مجاني · بعد زراعة الكلية أو الكبد</div>
  <h1>ماذا آكل بعد الزراعة؟</h1>
  <p>وماذا تسأل فريقك الطبي.</p>
 </div>
 <div class="handles">
  <div class="r"><span>من عمر</span>''' + handle(["ig","tt","yt"], "omar_organtransplants", 15, "#e8c269") + '''</div>
  <div class="r"><span>راجعته أخصائية التغذية ياسمين الأسطة</span>''' + handle(["ig"], "wellthbyyasmine", 15, "#e8c269") + '''</div>
 </div>
</section>
''')

# ---------- 2 read first ----------
page("اقرأ هذا أولاً",
 '<div class="g4">'
 '<div><div class="e">🧭</div><div class="t">للتوعية</div><div class="s">ليس نظاماً غذائياً لك. يساعدك تعرف ماذا تسأل.</div></div>'
 '<div><div class="e">🩸</div><div class="t">فحوصاتك تقرّر</div><div class="s">ما يناسب غيرك قد لا يناسبك.</div></div>'
 '<div><div class="e">👩‍⚕️</div><div class="t">مَن تسأل؟</div><div class="s">طبيب الزراعة وأخصائي التغذية في مركزك.</div></div>'
 '<div><div class="e">💊</div><div class="t">والصيدلي</div><div class="s">قبل أي عشبة أو مكمّل أو دواء جديد.</div></div>'
 '</div>'
 + omar("بعد الزراعة: اللحم والسمك والبيض دايماً مستويين منيح، ولا جريب فروت. الرمّان بيختلف حسب مركزك، فاسأل فريقك الطبي. وملح وسكر أقل، وبلا أكل مصنّع.")
 + '<div class="legend" style="margin-top:16px"><span class="sub" style="margin:0 0 0 4px">كيف تقرأ الدليل:</span>'
 + badge("yes") + badge("no") + badge("less") + badge("ask") + '</div>'
 + why("لا تغيّر أكلك أو دواءك وحدك بسبب هذا الدليل. خذه معك إلى موعدك القادم.", "مهم"),
 sub="كتبته كمريض، لا كطبيب. جمعت فيه ما تعلّمته وما تقوله مراكز زراعة معروفة.",
 hero="food_newkidney_master.jpg", pos="center 43%;height:2.2in")

# ---------- 3 why different answers ----------
page("لماذا سمعت أجوبة مختلفة؟",
 omar("ناس قالولي اللحمة الحمرا ممنوعة، وناس قالوا الفاصوليا. واحد منعولو الرمّان، وواحد قلّو الدكتور بس الجريب فروت.")
 + '<div class="g4">'
 '<div><div class="e">💊</div><div class="t">دواؤك</div><div class="s">تاكروليموس؟ سيكلوسبورين؟ كورتيزون؟ كل دواء له أطعمة تزعجه.</div></div>'
 '<div><div class="e">📅</div><div class="t">متى زرعت</div><div class="s">الأسابيع الأولى غير السنة الأولى، وغير بعد سنوات.</div></div>'
 '<div><div class="e">🩸</div><div class="t">فحوصات دمك</div><div class="s">مستوى البروغراف، سكر، بوتاسيوم، مغنيزيوم، فوسفور، صوديوم…</div></div>'
 '<div><div class="e">🏥</div><div class="t">طبيبك ومستشفاك</div><div class="s">كل طبيب وكل مستشفى له قواعده.</div></div>'
 '</div>'
 + why("لهذا قد يكون كل واحد منهم على حق، بالنسبة لمريضه هو.", "الخلاصة"),
 hero="food_world_sources.jpg", pos="center 45%")

# ---------- 4 every patient, every goal (Omar, 26 Dec 2026) ----------
page("كل مريض مختلف، وكل هدف مختلف",
 '<ul class="facts">'
 '<li><span class="i">⚖️</span><span><b>الوزن:</b> زيادته، أو إنقاصه، أو الحفاظ عليه.</span></li>'
 '<li><span class="i">💪</span><span><b>العضلات والبروتين:</b> تتمرّن وتريد بناء عضلاتك؟ قد تحتاج بروتيناً أكثر، والكمية يحدّدها أخصائي التغذية.</span></li>'
 '<li><span class="i">🍬</span><span><b>السكر أو الضغط:</b> مرتفع عندك؟</span></li>'
 '<li><span class="i">🩸</span><span><b>الدهون:</b> ارتفع الكوليسترول أو الدهون الثلاثية بعد الزراعة؟</span></li>'
 '<li><span class="i">📋</span><span><b>مشكلة صحية من قبل الزراعة</b> وما زالت معك؟</span></li>'
 '</ul>'
 + why("ما هدفي الغذائي الآن، وكم بروتين أحتاج؟", "اسأل في موعدك"),
 sub="هذا الدليل ليس خطة وجبات لك. هدفك الغذائي تحدّده مع فريقك الطبي وأخصائي التغذية. فما هدفك أنت؟",
 hero="food_three_kidneys.jpg", pos="center 50%")

# ---------- 5 one-page summary ----------
def summ(v, c, t): return f'<div class="sum" style="--c:var(--{c})"><div>{badge(v)}<p>{t}</p></div></div>'
page("الدليل بصفحة واحدة",
 summ("yes", "green", "لحم ودجاج وسمك وبيض مطبوخة كاملاً<br>ماء، ولبن ولبنة مبسترة، وخضار مطبوخة")
 + summ("no", "red", "لحم أو سمك أو بيض نيّ، وبراعم نيّة<br>حليب وأجبان غير مبسترة<br>مرتديلا وسجق ولحوم مدخّنة<br>جريب فروت وبوملي ونارنج<br>عشبة القديس يوحنا وإشنسا وجنسنغ<br>على ورقتي أيضاً: مكسّرات وفاكهة مجفّفة، كبيس وزيتون، كريما مخفوقة، حلويات عربية، عصير معلّب")
 + summ("less", "amber", "الملح والسكر والكولا<br>الأجبان المالحة واللحمة الحمرا")
 + summ("ask", "navy", "متى أعود إلى الخضار والفاكهة النيّة؟<br>كم ماء أشرب؟<br>الرمّان ودبسه<br>باقي الأعشاب، والمكمّلات، وأكل الشارع<br>الكحول (بعد زراعة الكبد: عادةً لا)")
 + why("متى تأكل ومتى تأخذ دواءك، وأي تقيّؤ أو إسهال: اسأل فريقك الطبي.", "والدواء"),
 sub="صوّر هذه الصفحة واحتفظ بها. التفاصيل والأسباب في الصفحات التالية.")

# ---------- div1 ----------
divider("١", "أول فترة بعد الزراعة: الوقاية من العدوى", "مناعتك أضعف بسبب أدوية منع الرفض. الأكل النيّ من لحم وسمك وبيض ممنوع دائماً، والخضار والفاكهة النيّة ممنوعة في الفترة الأولى فقط، والمدة يحدّدها مركزك.", "دائم ومؤقت")

# ---------- 4 big number: no raw ----------
page("أول فترة: لا خضار ولا فاكهة نيّة",
 '<div class="big"><div class="v">مركزك</div><div class="l">هو من يحدّد متى تعود إلى الخضار والفاكهة النيّة</div></div>'
 '<div class="vs"><div><div class="v">٦ أسابيع</div><div class="l">مستشفاي في بيروت</div></div>'
 '<div><div class="v">٦ أشهر</div><div class="l">مستشفى في غلاسكو (NHS)، للأطعمة الأكثر جراثيم</div></div></div>'
 + why("هذه أمثلة، مش قاعدة عامة. اتّبع المدة التي يعطيك إياها مركزك.", "مهم")
 + why("اللحم والسمك والبيض النيّ ممنوعة دائماً، مش بس بالبداية. المؤقّت هو الخضار والفاكهة النيّة فقط.", "انتبه")
 + why("صينيتي في المستشفى بعد الزراعة: الخضار مسلوقة، واللحم والدجاج مطبوخ كاملاً. هكذا قُدّم لي الأكل.", "بالصورة"),
 sub="بعد الزراعة مباشرة، الخضار والفاكهة مطبوخة أو معلّبة في عبوات فردية فقط.", hero="food_hospital_trays.jpg", pos="center 50%;height:1.62in")

# ---------- 5 tiles: germs ----------
tiles_page("خطر الجراثيم", "ممنوعة دائماً، مش بس بالفترة الأولى.", [
 ("raw_meat", "🥩", "no", "كبّة نيّة ولحم نيّ", "ونصف مستوي"),
 ("sushi", "🍣", "no", "سوشي وسمك نيّ", "ومحار"),
 ("raw_egg", "🥚", "no", "بيض نيّ أو برشت", "والمايونيز (على ورقتي)"),
 ("raw_milk", "🥛", "no", "حليب غير مبستر", "ومنه حليب النوق الطازج"),
 ("soft_cheese", "🧀", "no", "أجبان غير مبسترة", "وأجبان العفن: بري، روكفور"),
 ("sprouts", "🌱", "no", "براعم نيّة", "وسلطات البوفيه"),
], "أدوية منع الرفض تُضعف المناعة. جرثومة يتحمّلها غيرك قد تدخلك المستشفى.", quote="السوشي شطبتو من صحني بعد الزراعة.")

# ---------- 6 tiles: processed ----------
tiles_page("اللحوم المصنّعة", "من أوضح الممنوعات على ورقتي.", [
 ("mortadella", "🥪", "no", "مرتديلا وجامبون", "ولانشون"),
 ("basterma", "🥩", "no", "بسطرما", "مجفّفة ومملّحة"),
 ("sujuk", "🌭", "no", "سجق ومقانق", "ونقانق"),
 ("smoked", "🥓", "no", "لحوم مدخّنة", "وسمك مدخّن"),
 ("street_food", "🌯", "ask", "أكل الشارع", "شاورما وغيرها"),
 ("cooked_meat", "🍖", "yes", "لحمة مطبوخة منيح", "مشوية أو مسلوقة"),
], "ملح عالٍ يرفع الضغط، واللحوم الباردة الجاهزة قد تحمل جرثومة الليستيريا.")

# ---------- restaurants ----------
page("أكل المطاعم: وين الخطر بالضبط؟",
 '<ul class="facts">'
 '<li><span class="i">🔥</span><span><b>طبخ غير كافٍ:</b> لحم أو دجاج أو بيض لم يستوِ في الوسط.</span></li>'
 '<li><span class="i">🔪</span><span><b>تلوّث متبادل:</b> نفس اللوح أو السكين للنيّ والمطبوخ.</span></li>'
 '<li><span class="i">🧊</span><span><b>تبريد سيئ:</b> برّاد غير بارد كفاية، أو أكل محفوظ أكثر من اللازم.</span></li>'
 '<li><span class="i">🧤</span><span><b>تحضير غير نظيف:</b> أيدٍ وأدوات غير مغسولة.</span></li>'
 '<li><span class="i">⏳</span><span><b>أكل متروك بحرارة الغرفة:</b> بوفيه، صواني مكشوفة، أكل تحضّر من ساعات.</span></li>'
 '</ul>'
 + why("الخطر مش بالمطعم نفسه، بل بطريقة الطبخ والحفظ. اطلب أكلاً سخناً مطبوخاً كاملاً، واسأل فريقك الطبي متى تعود للمطاعم.", "يعني"),
 sub="لهذا تمنع مراكز كثيرة أكل الشارع والبوفيه في الفترة الأولى.")

# ---------- 7 tiles: safer swaps ----------
tiles_page("بدل منها", "أطعمة تسمح بها معظم المراكز إذا طُبخت وحُفظت جيداً.", [
 ("chicken", "🍗", "yes", "دجاج مطبوخ كاملاً", "افحصه بميزان حرارة، مش باللون"),
 ("fish", "🐟", "yes", "سمك مطبوخ", "أو تونة وسردين معلّب"),
 ("boiled_egg", "🍳", "yes", "بيض مستوي كاملاً", "صفار قاسٍ"),
 ("labneh", "🥣", "yes", "لبن ولبنة مبسترة", "وحليب مبستر أو بودرة"),
 ("cooked_veg", "🥦", "yes", "خضار مطبوخة", "أو نيّة بعد الغسل، حين يسمح مركزك"),
 ("bread", "🍞", "yes", "خبز طازج مغلّف", "ومناقيش سخنة"),
], "المهم الطبخ الكامل والحفظ النظيف، وليس نوع الطعام وحده.", "القاعدة")

# ---------- 8 kitchen numbers ----------
page("المطبخ بأربعة أرقام",
 '<div class="g4">'
 '<div><div class="e">🔥</div><div class="v">74°C</div><div class="t">سخّن البقايا</div><div class="s">افحصها بميزان حرارة للطعام، مش بالشكل.</div></div>'
 '<div><div class="e">⏱️</div><div class="v">1h</div><div class="t">إلى البرّاد</div><div class="s">خلال ساعة من الطبخ.</div></div>'
 '<div><div class="e">🧊</div><div class="v">4–5°C</div><div class="t">البرّاد</div><div class="s">اشترِ ميزان حرارة صغير.</div></div>'
 '<div><div class="e">❄️</div><div class="v">−18°C</div><div class="t">الفريزر</div><div class="s">لحفظ البقايا مدة أطول.</div></div>'
 '</div>'
 + why("اغسل الخضار والفاكهة تحت ماء جارٍ نظيف، حتى الليمون. لا صابون ولا منظّفات (FDA). ورقتي قالت مطهّر: اسأل فريقك الطبي.", "الغسل")+ why("اغسل يديك وافصل النيّ عن المطبوخ. احفظ السخن سخناً والبارد بارداً، وغطِّ الأكل، والمشتريات إلى البرّاد فوراً.", "وكمان")+ why("اشترِ بيضاً يكفي أسبوعاً أو اثنين فقط. لا تغسله قبل البرّاد، واحفظه في علبة مغلقة، ولا تتركه خارج البرّاد أكثر من ساعتين.", "البيض"),
 sub="الحرارة تُقاس بميزان حرارة للطعام، مش بالشكل أو اللون.")

# ---------- from my paper: surprising no ----------
tiles_page("على ورقتي: ممنوع، لكن…", "ورقتي منعتها. أخصائية التغذية: العبرة بالنظافة والبسترة وطريقة التحضير.", [
 ("zaatar", "🌿", "ask", "زعتر", "مش ممنوع عموماً: المحضّر والمغلّف بنظافة مقبول"),
 ("nuts", "🥜", "no", "مكسّرات", "وأي خبز أو حلو فيه مكسّرات"),
 ("dried_fruit", "🍇", "no", "فاكهة مجفّفة", "وخبز أو كورنفليكس فيه فاكهة مجفّفة"),
 ("herb_cheese", "🧀", "ask", "شنكليش وأجبان بأعشاب", "مبستر؟ كيف حُضّر؟ نظيف؟"),
 ("whipped_cream", "🍰", "no", "كريما مخفوقة", "وحلو بالكريما: إكلير، ميل فوي"),
 ("loose_icecream", "🍦", "ask", "بوظة غير مغلّفة", "مبسترة؟ محفوظة باردة ونظيفة؟"),
], "ورقتي لا تشرح السبب، والخميرة غير المطبوخة أيضاً عليها. اسأل فريقك الطبي عن لائحتهم.", "ملاحظة")

# ---------- from my paper: allowed ----------
tiles_page("على ورقتي: مسموح", "ما سمحت به ورقة مستشفاي، بشروطها.", [
 ("single_packs", "🧈", "yes", "عبوات فردية", "زبدة، زيت، بهارات، كاتشب وخردل بكمية قليلة"),
 ("white_cheese", "🧀", "yes", "جبنة بيضاء مبسترة مغلّفة", "قليلة الملح. لا تأكل منها أكثر من مرة بعد الفتح"),
 ("jam_honey", "🍯", "yes", "مربّى وعسل مبستر", "وبسكويت مغلّف، كيك ناشف، شوكولا"),
 ("packed_icecream", "🍨", "yes", "بوظة مغلّفة", "من حليب مبستر"),
 ("hot_drinks", "☕", "yes", "شاي، قهوة، يانسون، كاكاو", "بماء مغلي. والشوربة الطازجة"),
 ("boiled_ice", "🧊", "yes", "ثلج من ماء مغلي", "والماء معدني أو مكرّر"),
], "رز وبطاطا ومعكرونة مطبوخة جيداً وطازجة. والمناقيش السخنة والكرواسان المغلّف بكميات قليلة. والعصير الطازج من فاكهة مغسولة جيداً مسموح على ورقتي، لكن مراكز أخرى تمنع غير المبستر: اسأل فريقك الطبي.", "وكمان")

# ---------- div2 ----------
divider("٢", "الأكل والدواء", "بعض الأطعمة والأعشاب تغيّر تركيز الدواء في الدم: تركيز أعلى قد يسبب سمّية، وأقل قد يرفع خطر الرفض.", "طول ما تأخذ الدواء",
 '<div class="medbox"><h2>قبل الأكل أو بعده؟</h2><div class="two"><div><b>ساعة</b>قبل الأكل</div><div><b>ساعتان</b>بعد الأكل</div></div>'
 '<p><b style="color:#e8c269">لماذا نُبعد الأكل عن الدواء؟</b> الأكل، وخصوصاً الدسم، قد يقلّل امتصاص الدواء، فيخفّ مفعوله.</p>'
 '<p>هذه قاعدة شائعة، وقد تختلف حسب نوع دوائك ومركزك. الأهم: الطريقة نفسها والوقت نفسه كل يوم. لا تغيّرها قبل أن تسأل فريقك الطبي.</p>'
 '<p>تقيّأت أو عندك إسهال؟ اتصل بفريقك الطبي، فقد يتغيّر مستوى الدواء.</p></div>')

# ---------- 9 tiles: fruits vs meds ----------
tiles_page("فواكه تلعب بمستوى دوائك", "خصوصاً مع التاكروليموس (بروغراف) والسيكلوسبورين.", [
 ("grapefruit", "🍊", "no", "جريب فروت", "وعصيره، وأي مشروب فيه خلاصته"),
 ("pomelo", "🍈", "no", "بوملي", "قريب الجريب فروت"),
 ("seville_orange", "🍊", "no", "نارنج (أبو صفير)", "والأكل المتبّل بعصيره"),
 ("pomegranate", "🔴", "ask", "رمّان وعصيره", "بعض المراكز تمنعه، وبعضها لا"),
 ("pom_molasses", "🫙", "ask", "دبس الرمّان", "بالفتوش والمحمّرة"),
 ("orange", "🍊", "yes", "برتقال عادي", "باعتدال"),
], "تغيّر تركيز الدواء في الدم: أعلى = خطر سمّية، أقل = خطر رفض.")

# ---------- fruits from TikTok comments ----------
tiles_page("فواكه سألتموني عنها", "من تعليقاتكم على فيديو الجريب فروت.", [
 ("grapefruit_cut", "🍊", "no", "ما هو الجريب فروت؟", "يشبه برتقالة كبيرة، لبّه وردي أو أحمر وطعمه مرّ قليلاً"),
 ("citron", "🍋", "ask", "ترنج", "بعض الأطباء يمنعونه مع الجريب فروت"),
 ("amla", "🟢", "ask", "أملا", "فاكهة هندية تُباع أيضاً كمكمّل"),
 ("mango", "🥭", "ask", "منجا", "اسأل قبل أن تأكلها بكثرة"),
 ("clementine", "🍊", "less", "يوسفي وكلمنتينا", "حالة مسجّلة: أكثر من كيلو يومياً رفع مستوى الدواء"),
 ("unknown_fruit", "🔍", "ask", "فاكهة غير متأكد منها", "اسأل فريقك الطبي، مش جوجل"),
], "كل واحد منكم سمع لائحة مختلفة من طبيبه. الأدلّة على هذه الفواكه أقل من الجريب فروت، فالجواب عند فريقك الطبي.", "لاحظ")

# ---------- 13 myth: pomegranate ----------
myth("الرمّان أم الجريب فروت؟", "الدكتور قال بس الجريب فروت. غيري قالولو الرمّان كمان.", badge("no") + ' <span class="sub">الجريب فروت</span> &nbsp; ' + badge("ask") + ' <span class="sub">الرمّان، حسب مركزك</span>', [
 ("🍊", "الجريب فروت: ممنوع مع التاكروليموس (بروغراف) والسيكلوسبورين، لأنه يرفع مستوى الدواء في الدم."),
 ("🔴", "الرمّان: مؤسسة الكلى الأميركية (NKF) تضعه على لائحة التجنّب. مراكز أخرى لا تذكره."),
 ("🧪", "إذا تغيّر مستوى دوائك فجأة، اذكر لطبيبك كل ما أكلته وشربته."),
], "تأخذ تاكروليموس أو سيكلوسبورين.", quote="العصير الوحيد الممنوع عليّ بسبب الدوا: الجريب فروت. وبتجنّب الرمّان كمان.")

# ---------- 10 tiles: herbs ----------
tiles_page("أعشاب وزهورات: «طبيعي» لا يعني آمن", "", [
 ("st_johns_wort", "🌼", "no", "عشبة القديس يوحنا", "تخفّض الدواء، وحالات رفض"),
 ("echinacea", "🌸", "no", "إشنسا", "تنشّط المناعة"),
 ("ginseng", "🫚", "no", "جنسنغ", ""),
 ("licorice", "🥤", "ask", "عرق سوس", "يرفع الضغط ويخفض البوتاسيوم"),
 ("black_seed", "⚫", "ask", "حبّة البركة", "دراسات حيوانية: تغيّر مستوى السيكلوسبورين"),
 ("herbal_tea", "🫖", "ask", "زهورات وشاي أعشاب", "بابونج، نعنع، شاي أخضر"),
], "الأعشاب غير مراقبة كالأدوية. اسأل الطبيب أو الصيدلي قبل أي عشبة أو مكمّل، حتى فيتامين C وحبوب الكركم.", "القاعدة")

# ---------- supplements ----------
tiles_page("مكمّلات رياضية وفيتامينات", "حتى ما يُباع في الصيدلية أو النادي الرياضي.", [
 ("creatine", "💪", "ask", "كرياتين", "قد يرفع الكرياتينين بالفحص ويربك متابعة الكلية"),
 ("whey", "🥛", "ask", "بروتين واي ومكمّلات بروتين", "كمية البروتين يحدّدها أخصائي التغذية"),
 ("vitamin_c", "🍊", "ask", "فيتامين C بجرعات عالية", "حالات ترسّب أوكسالات في الكلية المزروعة"),
 ("turmeric_pills", "🟡", "ask", "حبوب كركم", "الكركم بالطبخ شيء، والحبوب شيء آخر"),
 ("multivitamin", "💊", "ask", "فيتامينات متعددة", "خذ فقط ما يصفه طبيبك"),
 ("detox", "🧴", "ask", "منتجات تنحيف وديتوكس", "مكوّنات غير واضحة"),
], "«مكمّل» لا يعني «بلا أثر». اسأل فريقك الطبي أو الصيدلي قبل أي علبة.", "القاعدة")

# ---------- div3 ----------
divider("٣", "على المدى الطويل: القلب والسكر والضغط", "بعد الأشهر الأولى، الهدف قلب سليم، سكر وضغط مضبوطان، ووزن صحي.", "عادات للعمر")

# ---------- WHO baseline ----------
page("القاعدة العامة لكل الناس",
 '<div class="g4 tight">'
 '<div><div class="e">🧂</div><div class="v">5 g</div><div class="t">ملح في اليوم كحدّ أقصى</div><div class="s">حوالي ملعقة صغيرة واحدة.</div></div>'
 '<div><div class="e">🍬</div><div class="v">١٢</div><div class="t">ملعقة صغيرة سكر مضاف كحدّ أقصى</div><div class="s">والأفضل أقل من ٦. يشمل العسل والعصير.</div></div>'
 '<div><div class="e">🥗</div><div class="v">400 g</div><div class="t">خضار وفاكهة</div><div class="s">خمس حصص في اليوم.</div></div>'
 '<div><div class="e">🫘</div><div class="v">✓</div><div class="t">بقوليات وحبوب كاملة</div><div class="s">عدس، حمّص، فاصوليا جزء من الأكل الصحي.</div></div>'
 '</div>'
 + why("هذه للأصحاء. بعد الزراعة قد يطلب فريقك الطبي ملحاً أقل، أو بوتاسيوماً أقل. «صحي للجميع» ليس دائماً صحياً لك.", "لكن"),
 sub="من منظمة الصحة العالمية (WHO). نقطة البداية قبل أن يعدّلها فريقك الطبي على قياسك.", hero="food_general_plate.jpg", pos="center 62%")

# ---------- 11 myth: red meat ----------
myth("اللحمة الحمرا", "اللحمة الحمرا ممنوعة بعد الزراعة.", badge("less") + ' <span class="sub">ليست ممنوعة عادةً، لكن باعتدال</span>', [
 ("💪", "الجسم يحتاج بروتين أكثر في الأسابيع الأولى ليلتئم الجرح، والكورتيزون يكسر العضل."),
 ("🍖", "مراكز معروفة تضع اللحمة الحمرا على لائحة البروتين بعد الزراعة."),
 ("🥩", "اختر قطعاً قليلة الدهن، مشوية أو مسلوقة. المصنّعة قصّة ثانية."),
], "عندك كوليسترول عالٍ أو وزن زاد بعد الزراعة. فريقك الطبي قد يطلب التخفيف.")

# ---------- 12 myth: beans ----------
myth("الفاصوليا والعدس", "الفاصوليا والحمّص والعدس ممنوعة.", badge("ask") + ' <span class="sub">كانت ممنوعة أيام الغسيل. بعد الزراعة غالباً لا</span>', [
 ("🩺", "أيام الغسيل كانت تُمنع بسبب البوتاسيوم والفوسفور."),
 ("🫘", "بعد الزراعة، مراكز كثيرة تعتبرها بروتيناً جيداً بدل اللحم، ومنظمة الصحة العالمية تضعها في الأكل الصحي."),
 ("🩸", "فحص البوتاسيوم هو اللي بيقرّر، مش العادة القديمة."),
], "البوتاسيوم عندك مرتفع، أو الكلية الجديدة لم تعمل بالكامل بعد.", hero="food_legumes.jpg", pos="center 55%")

# ---------- 14-15 profiles ----------
page("فحوصاتك تقرّر طبقك",
 profile("🍬", "#fde8e8", "سكر مرتفع", "التاكروليموس والكورتيزون قد يرفعان السكر، حتى عند من لم يكن عنده سكري.", "تخفيف العصير والحلو والخبز الأبيض، وثلاث وجبات منتظمة.")
 + profile("🍌", "#fff3d6", "بوتاسيوم مرتفع", "شائع مع التاكروليموس، خصوصاً أول فترة.", "تخفيف الموز والبطاطا والبندورة والملوخية والفاكهة المجفّفة. وتجنّب «ملح بديل» لأن فيه بوتاسيوم.")
 + profile("⚡", "#e6f0fb", "مغنيزيوم منخفض", "أكثر خلل شائع بعد زراعة الكلية. التاكروليموس يسرّبه في البول.", "حبوب مغنيزيوم يصفها الطبيب، لا تشتريها وحدك."),
 sub="نفس الدليل، ثلاثة مرضى، ثلاثة أطباق مختلفة.")
page("وكمان…",
 profile("🦴", "#ece8f7", "فوسفور منخفض", "شائع جداً في الأشهر الأولى. عكس أيام الغسيل.", "أكثر من الحليب واللبن والسمك. نعم، الأطعمة التي كانت ممنوعة.")
 + profile("💧", "#e3f4f1", "صوديوم منخفض", "يعني ماء زائد نسبةً للصوديوم في الجسم. أسبابه كثيرة، منها كثرة الشرب وبعض الأدوية.", "كمية ماء تناسب فحوصاتك، لا أكثر ولا أقل.")
 + profile("❤️", "#fde8e8", "ضغط مرتفع أو تورّم", "الكورتيزون والملح يحبسان الماء.", "ملح أقل: كبيس، زيتون، أجبان مالحة، مكعّبات المرق.")
 + why("قد تكون في أكثر من خانة، وقد تتغيّر خانتك مع الوقت. لهذا الفحص الدوري.", "انتبه"))

# ---------- 16 tiles: hidden salt and sugar ----------
tiles_page("ملح وسكر مخبّأ", "على ورقتي: ملح وسكر أقل، وبلا أكل مصنّع.", [
 ("pickles", "🥒", "no", "كبيس ومخلّلات", "ممنوع على ورقتي"),
 ("olives", "🫒", "no", "زيتون", "ممنوع على ورقتي"),
 ("salty_cheese", "🧀", "less", "أجبان مالحة", "عكاوي، نابلسية، حلّوم"),
 ("stock_cubes", "🧂", "less", "مكعّبات مرق وشيبس", ""),
 ("ramadan_drinks", "🧃", "no", "عصير معلّب", "على ورقتي: سكر كثير. والجلّاب وقمر الدين كذلك"),
 ("arabic_sweets", "🍯", "no", "حلويات عربية", "والحلو بالكريما (على ورقتي)"),
], "الملح يرفع الضغط ويحبس الماء، والسكر يزيد خطر سكري ما بعد الزراعة.")

# ---------- drinks ----------
tiles_page("المشروبات الغازية والمعلّبة", "على ورقتي: مشروبات غازية مسموحة بعبوة فردية. لكن «مسموح» لا يعني «كل يوم».", [
 ("cola", "🥤", "less", "كولا (بيبسي، كوكا)", "سكر، وحمض الفوسفوريك"),
 ("diet_cola", "🥤", "less", "كولا دايت أو زيرو", "بلا سكر، لكنها تبقى كولا"),
 ("energy_drink", "⚡", "ask", "مشروبات الطاقة", "كافيين وسكر. إذا فيها جنسنغ: لا"),
 ("citrus_soda", "🍹", "ask", "مشروبات بنكهة الحمضيات", "اقرأ المكوّنات. إذا فيها جريب فروت: لا"),
 ("iced_tea", "🧋", "no", "شاي مثلّج وعصير بعبوة كبيرة", "ممنوع على ورقتي: يُسكب منه أكثر من مرة"),
 ("water", "💧", "yes", "ماء", "المشروب الأول دائماً"),
], "السكر يزيد خطر سكري ما بعد الزراعة. ودراسة ربطت شرب كولا اثنتين أو أكثر يومياً بأمراض الكلى المزمنة.")

# ---------- 17 alcohol ----------
page("الكحول: نعم أو لا؟",
 '<div class="cols">'
 '<div><div class="e" style="height:62px;line-height:0"><img src="img/liver_small.png" style="height:60px"></div><div class="t">زراعة كبد</div>' + badge("no") + '<div class="s">عادةً لا، خصوصاً إذا كان المرض مرتبطاً بالكحول.</div></div>'
 '<div><div class="e" style="height:62px;line-height:0"><img src="img/newkidney_small.png" style="height:60px"></div><div class="t">زراعة كلية</div>' + badge("ask") + '<div class="s">بعض المراكز تسمح بكمية قليلة بعد موافقتها، وغيرها لا.</div></div>'
 '<div><div class="e" style="height:62px;line-height:62px">📄</div><div class="t">ورقتي أنا</div>' + badge("no") + '<div class="s">«مشروبات روحية» على لائحة الممنوع.</div></div>'
 '</div>'
 + why("الكحول يضيف سعرات ووزناً ويرفع الضغط. لا تقرّر وحدك، ولا تخجل من السؤال.", "لماذا؟"),
 sub="السؤال الذي يخجل كثيرون من طرحه. الجواب يختلف حسب العضو والمركز.",
 hero="food_alcohol.jpg", pos="center 58%")

# ---------- 18 water ----------
page("الماء: كم؟",
 '<div class="big"><div class="v" style="font-size:42px">كميتك غير كميتي</div><div class="l">فريقك الطبي يحدّد كم تشرب</div></div>'
 + omar("بعد الزراعة، وأنا بعدني بالمستشفى، كنت إشرب ٥ ليتر بالنهار. بعدين صاروا ٤، وهلّق ٣. هيدي كميتي أنا، مش كميتك.")
 + '<div class="vs"><div><div class="v">👤</div><div class="l">كميتك تختلف: حسب توازن السوائل والصوديوم بدمك وفحوصاتك</div></div>'
 '<div><div class="v">⚠️</div><div class="l">الكثير جداً قد يخفض الصوديوم</div></div></div>',
 hero="food_water_jug.jpg", pos="center 60%")

# ---------- sample week ----------
W = [
 ("السبت", "بيض مسلوق، خبز أسمر قليل الملح، خيار مغسول", "صدر دجاج مشوي، رز، خضار مطبوخة", "لبن مبستر، تفاحة مغسولة"),
 ("الأحد", "لبنة مبسترة، خبز، بندورة مغسولة", '<span class="fish">🐟 سمك بالفرن</span>، بطاطا مسلوقة، سلطة مغسولة', "شوربة عدس"),
 ("الاثنين", "شوفان بحليب مبستر، موزة صغيرة", "لحمة حمرا قليلة الدهن مشوية، برغل، كوسا مطبوخة", "جبنة بيضاء مبسترة، خبز، خيار"),
 ("الثلاثاء", "بيض مستوي كاملاً، خبز", "فاصوليا مطبوخة، رز", "دجاج بالفرن، خضار مشوية"),
 ("الأربعاء", "لبن مبستر، إجاص مغسول", '<span class="fish">🐟 تونة أو سردين معلّب</span>، معكرونة، خضار', "بطاطا بالفرن، لبن"),
 ("الخميس", "فول مطبوخ، خبز", "كفتة بالفرن، رز، فاصوليا خضرا مطبوخة", "شوربة خضار، بيضة مسلوقة"),
 ("الجمعة", "لبنة مبسترة، خبز، خيار", "مجدّرة، سلطة مغسولة", "دجاج مسلوق، بطاطا مسلوقة"),
]
page("أسبوع نموذجي بعد الفترة الأولى: مثال، مش وصفة",
 '<div class="daily">'
 '<div><span class="e">💧</span><b>ماء</b>الكمية حسب فريقك الطبي</div>'
 '<div><span class="e">🥗</span><b>٥ حصص</b>خضار وفاكهة، مع الوجبات وبينها</div>'
 '<div><span class="e">🍗</span><b>بروتين</b>بكل وجبة</div>'
 '<div><span class="e">🧂</span><b>ملح أقل</b>من ملعقة صغيرة</div>'
 '</div>'
 '<table class="week"><tr><th></th><th>فطور</th><th>غدا</th><th>عشا</th></tr>'
 + "".join(f"<tr><td>{d}</td><td>{a}</td><td>{b}</td><td>{c}</td></tr>" for d, a, b, c in W)
 + '</table>'
 '<div class="tip"><span class="k">الطبخ</span><span>اشوِ أو اسلق أو اخبز بالفرن بدل القلي: دهون أقل. اختر خبزاً قليل الملح والسكر، والأسمر أفضل.</span></div>'
 '<div class="tip"><span class="k">السمك</span><span>مرتين بالأسبوع، غير مقلي (جمعية القلب الأميركية).</span></div>'
 '<div class="tip"><span class="k">الحركة</span><span>مشي ٣٠ دقيقة، ٥ أيام = ١٥٠ دقيقة بالأسبوع (WHO). ابدأ خفيفاً وبموافقة فريقك الطبي.</span></div>'
 '<div class="tip" style="background:#fff8ec;color:var(--ink);border:1.5px dashed var(--amber)"><span class="k" style="color:var(--amber)">انتبه</span><span>البوتاسيوم عالٍ؟ فريقك الطبي قد يبدّل البطاطا والموز والبقوليات. السكر عالٍ؟ قد يخفّف الرز والخبز.</span></div>',
 sub="يجمع إرشادات WHO والمراكز المعروفة مع ورقتي. فريقك الطبي يعدّله على قياسك.")

# ---------- 19 checklist ----------
qs = ["متى أعود إلى الخضار والفاكهة النيّة؟", "هل الرمّان ودبس الرمّان مسموحان مع دوائي؟", "هل اللحمة الحمرا والبقوليات مسموحة لي الآن؟",
      "ما نتيجة السكر والبوتاسيوم والمغنيزيوم والفوسفور عندي؟", "كم ملح وسكر مسموح لي في اليوم؟", "كم ماء أشرب؟",
      "هل أستطيع شرب الزهورات أو حبّة البركة؟", "الكحول: مسموح أو لا؟", "متى أستطيع الأكل في المطعم؟", "هل أستطيع الصيام في رمضان؟", "ما هدفي الغذائي الآن، وكم بروتين أحتاج؟", "آخذ دوائي قبل الأكل أو بعده؟ وبكم ساعة؟"]
page("خذ هذه الأسئلة إلى موعدك", '<div class="chk">' + "".join(f'<p><span class="box"></span><span>{q}</span></p>' for q in qs) + "</div>",
 sub="صوّر هذه الصفحة واسأل طبيبك أو أخصائي التغذية.")

# ---------- my list (fill in) ----------
rows = ["ممنوع عليّ", "مسموح لي", "فواكه أتجنّبها مع دوائي", "كمية الماء في اليوم", "الملح والسكر", "متى أعود إلى الخضار والفاكهة النيّة", "أعشاب أو مكمّلات سألت عنها"]
page("لائحتي أنا", '<div class="chk">' + "".join(f'<p style="min-height:82px"><b style="color:var(--navy);min-width:40%">{r}</b><span></span></p>' for r in rows) + "</div>",
 sub="اكتبها مع فريقك الطبي، واحتفظ بها على البرّاد.")

# ---------- 20 sources ----------
src = [
 ("National Kidney Foundation (USA)", "Diet After Kidney Transplant · Common Nutrient and Herbal Interactions", "الجريب فروت، الرمّان، النارنج، الأعشاب، الملح، سلامة الغذاء"),
 ("World Health Organization", "Healthy diet, Fact sheet No. 394", "القاعدة العامة: الملح، السكر، الخضار والفاكهة، البقوليات"),
 ("WHO 2020 · American Heart Association 2018", "Physical activity guidelines · Seafood advisory", "الحركة ١٥٠ دقيقة، السمك مرتين بالأسبوع"),
 ("FDA / USDA", "Food Safety for Transplant Recipients · Cleaning fruits and vegetables", "الأطعمة النيّة، حرارة الطبخ، غسل الخضار بالماء الجاري"),
 ("Nutrients 2023 · Asian J Surg 2023", "Creatine and kidney function · Vitamin C oxalate nephropathy after transplant", "الكرياتين وفيتامين C"),
 ("NHS Glasgow · Guy's and St Thomas' (UK)", "Diet after kidney transplant", "مدة تجنّب الأطعمة الأكثر جراثيم، الفوسفور، الكحول"),
 ("FDA · Cleveland Clinic (USA) · LHSC (Canada)", "Prograf label · Tacrolimus: patient information", "الجريب فروت، الدواء مع الأكل، الأكل الدسم، التقيّؤ والإسهال"),
 ("Kidney Care UK", "Vitamins and supplements with CKD or a kidney transplant", "الأعشاب والمكمّلات"),
 ("Alberta Health Services · Queensland Health · UHN Toronto", "Eating well after a kidney transplant", "البروتين، البقوليات، الماء، المغنيزيوم"),
 ("Frontiers in Medicine 2018 · IJMS 2025", "Post-transplant electrolyte disorders · Hypomagnesemia in KTR", "البوتاسيوم، المغنيزيوم، الفوسفور"),
 ("Epidemiology 2007", "Carbonated beverages and chronic kidney disease", "الكولا والكلى"),
 ("Pharmaceutics 2022 (PMC9611668) · BioMed Res Int 2013", "Tacrolimus–food interactions · Nigella sativa and cyclosporine", "الفواكه والأعشاب مع الدواء"),
 ("مستشفى في بيروت", "ورقة قسم التغذية التي أعطوني إياها بعد الزراعة", "تجربتي أنا"),
 ("Dietitian Yasmine Osta, LD, MSc · @wellthbyyasmine", "مراجعة الدليل، كانون الأول ٢٠٢٦", "المدد، المطاعم، الغسل، الحرارة، الأقسام، الصوديوم، الماء"),
]
page("المصادر", '<div class="src">' + "".join(f'<p><b class="lat">{a}</b><br><span class="lat">{b}</span><br>{c}</p>' for a, b, c in src) + "</div>",
 sub="معلومات هذا الدليل من هذه المصادر، ومن ورقة مستشفاي، ومن تعليقات متابعيني.")

# ---------- 21 back ----------
P.append('<section class="page cover"><div class="img" style="background-image:url(img/food_end_omar_gym.jpg);background-position:center 14%;height:6.2in"></div><div class="txt">'
 '<p style="font-size:17px;font-weight:700;margin:0 0 6px">الصحة ليست طعاماً فقط، بل أسلوب حياة:<br>حرّك جسمك وابنِ عضلاتك.</p><h1 style="font-size:28px">شاركه مع من يحتاجه</h1><p>عندك سؤال عن الأكل بعد الزراعة؟<br>اكتبه لي على إنستغرام.</p></div>'
 '<div class="handles"><div class="r"><span>من عمر</span>' + handle(["ig","tt","yt"], "omar_organtransplants", 15, "#e8c269") + '</div>'
 '<div class="r"><span>راجعته أخصائية التغذية ياسمين الأسطة</span>' + handle(["ig"], "wellthbyyasmine", 15, "#e8c269") + '</div></div></section>\n')

html = f'<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><style>{CSS}</style></head><body>{"".join(P)}</body></html>'
open(os.path.join(D, "food_after_transplant_ar_v2.html"), "w", encoding="utf-8").write(html)
print(len(P), "pages;", len(MISSING), "photos still needed")
with open(os.path.join(D, "img", "food", "NEEDED.md") if os.path.isdir(os.path.join(D, "img", "food")) else os.path.join(D, "food_photos_needed.md"), "w", encoding="utf-8") as f:
    f.write("# Food photos needed (save as img/food/<key>.jpg, square-ish, real food, plain light background)\n\n")
    for k, t in MISSING: f.write(f"- {k}.jpg: {t}\n")
