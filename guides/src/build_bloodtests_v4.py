# Builds guides/src/blood_tests_v4_ar.html: lead magnet LM1 "تحاليلك بعد الزراعة" v4 (Arabic, RTL).
# Design: the "Food After Transplant v2" system (see project doc claude/btbtp-guide-design-brief.md
# and the v2 draft PDF Omar sent on 30 Nov 2026). Omar asked for more images and less text.
# Content: every item of the v3.5 guide (post_transplant_ar.html), cut to short blocks, plus sourced
# additions (diarrhoea and tacrolimus, BK screening schedule, PTDM risk, when-to-call list, regional questions).
# Layouts are functions, content lives in the data below. Render: node render.js blood_tests_v4_ar.html out.pdf
import os, html
D = os.path.dirname(os.path.abspath(__file__))
FONTS = "../../tools/node_modules/@fontsource/readex-pro/files"
IMG = "img/bt4"
OUT = os.path.join(D, "blood_tests_v4_ar.html")

NAVY, GOLD, CREAM, RED, GREEN, AMBER, SLATE = "#1f2a44", "#b08a3c", "#f6f1ea", "#c62828", "#2e7d4f", "#c7791a", "#3d4f66"
AR = "٠١٢٣٤٥٦٧٨٩"
def n2(i): return "".join(AR[int(c)] for c in f"{i:02d}")
def L(t): return f'<span class="lat">{t}</span>'          # Latin run inside Arabic text

BADGE = {"y": ("نعم", GREEN), "n": ("لا", RED), "r": ("قلّل", AMBER), "a": ("اسأل فريقك", NAVY)}
def badge(k, cls="pill"): t, c = BADGE[k]; return f'<span class="{cls}" style="background:{c}">{t}</span>'

CSS = """
@font-face{font-family:RP;font-weight:400;src:url(FONTS/readex-pro-arabic-400-normal.woff2) format('woff2');unicode-range:U+0600-06FF,U+0750-077F,U+08A0-08FF,U+FB50-FDFF,U+FE70-FEFF,U+200C-200F,U+060C,U+061B,U+061F}
@font-face{font-family:RP;font-weight:600;src:url(FONTS/readex-pro-arabic-600-normal.woff2) format('woff2');unicode-range:U+0600-06FF,U+0750-077F,U+08A0-08FF,U+FB50-FDFF,U+FE70-FEFF,U+200C-200F,U+060C,U+061B,U+061F}
@font-face{font-family:RP;font-weight:400;src:url(FONTS/readex-pro-latin-400-normal.woff2) format('woff2')}
@font-face{font-family:RP;font-weight:600;src:url(FONTS/readex-pro-latin-600-normal.woff2) format('woff2')}
@page{size:5.625in 10in;margin:0}
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:RP,'Noto Color Emoji',sans-serif;direction:rtl;color:NAVY;background:#ddd}
.page{width:5.625in;height:10in;background:CREAM;position:relative;overflow:hidden;page-break-after:always}
.in{padding:0 20px}
.band{flex:1 1 2.45in;min-height:2.45in;max-height:4.6in;background-size:cover;border-radius:0 0 22px 22px}
.page.fx{display:flex;flex-direction:column;padding-bottom:58px}
.page.fx .in{flex:0 0 auto}
.num{color:GOLD;font-weight:600;font-size:11px;margin-top:18px}
h1{font-size:27px;line-height:1.3;font-weight:600;color:NAVY;margin-top:2px}
.sub{font-size:13.6px;line-height:1.65;color:#4a4f5c;margin-top:4px}
.lat{direction:ltr;unicode-bidi:isolate;display:inline-block}
.card{background:#fff;border-radius:15px;box-shadow:0 2px 10px rgba(31,42,68,.07)}
.g2{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:12px}
.hc{padding:14px 10px 12px;text-align:center}
.hc .e{font-size:30px;line-height:1.2}
.hc b{display:block;font-size:14.5px;font-weight:600;margin-top:8px}
.hc p{font-size:12.2px;line-height:1.6;color:#5a5f6b;margin-top:5px}
.hc .v{font-size:12px;color:GOLD;font-weight:600;margin-top:6px}
.hc .pill{margin-top:6px}
.strip{background:NAVY;color:#fff;border-radius:14px;padding:12px 16px;font-size:13px;line-height:1.7;margin-top:12px}
.strip b{color:#e3c27a;font-weight:600;margin-left:6px}
.quote{background:SLATE;color:#fff;border-radius:14px;padding:12px 16px 8px;margin-top:12px;font-size:13.6px;line-height:1.75}
.quote .w{color:#e3c27a;font-size:11px;margin-top:2px}
.pill{display:inline-block;color:#fff;font-size:11.5px;font-weight:600;border-radius:20px;padding:2px 11px;line-height:1.6}
.legend{display:flex;gap:6px;align-items:center;margin-top:14px;font-size:13px;color:NAVY}
.legend span.t{margin-left:4px}
/* tiles */
.tiles{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:12px}
.tile{background:#fff;border-radius:15px;box-shadow:0 2px 10px rgba(31,42,68,.07);overflow:hidden}
.tile .ph{height:var(--ph,112px);position:relative;display:flex;align-items:center;justify-content:center;font-size:calc(var(--ph,112px) * .42);
 background:repeating-linear-gradient(135deg,#f3ebdf 0 12px,#ece2d3 12px 24px);background-size:cover;background-position:center}
.tile .ph.red{background:repeating-linear-gradient(135deg,#fbecea 0 12px,#f6dedb 12px 24px)}
.tile .ph .k{position:absolute;top:8px;left:8px;background:rgba(31,42,68,.75);color:#fff;font-size:9px;border-radius:6px;padding:1px 6px;direction:rtl}
.tile .ph .pill{position:absolute;top:8px;right:8px;font-size:10.5px;padding:1px 9px}
.tile .tx{padding:8px 12px 10px}
.tile b{display:block;font-size:14px;font-weight:600;line-height:1.4}
.tile p{font-size:11.6px;color:#6a6f7b;line-height:1.5;margin-top:2px}
/* big number */
.big{text-align:center;margin-top:16px}
.big .n{font-size:70px;font-weight:600;line-height:1.05;color:NAVY}
.big .n.s{font-size:54px}
.big .l{font-size:13.5px;color:#5a5f6b;margin-top:6px}
.cmp{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:16px}
.cmp .card{padding:16px 10px;text-align:center}
.cmp .x{font-size:26px;font-weight:600;color:GOLD;line-height:1.2}
.cmp p{font-size:12.4px;color:#5a5f6b;line-height:1.6;margin-top:6px}
/* myth */
.myth{padding:16px 18px;margin-top:14px}
.myth .h{font-size:12.5px;color:GOLD;font-weight:600}
.myth .m{font-size:19px;font-weight:600;line-height:1.5;margin:4px 0 8px}
.fact{display:flex;gap:10px;align-items:flex-start;padding:11px 14px;margin-top:8px}
.fact .e{font-size:22px;line-height:1.2}
.fact p{font-size:13px;line-height:1.65}
.amber{border:1.6px dashed AMBER;border-radius:14px;padding:11px 16px;margin-top:12px;font-size:13px;line-height:1.7;background:#fffaf2}
.amber b{color:AMBER;font-weight:600}
/* profiles */
.prof{display:flex;gap:14px;padding:13px 16px;margin-top:10px;align-items:flex-start}
.prof .ic{flex:0 0 52px;height:52px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:26px}
.prof h3{font-size:16px;font-weight:600}
.prof .v{font-size:11.8px;color:#6a6f7b}
.prof p{font-size:12.6px;line-height:1.65;margin-top:3px}
.prof p i{font-style:normal;color:GOLD;font-weight:600}
/* dictionary */
.dict{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-top:12px}
.dict .card{padding:9px 12px}
.dict .la{direction:ltr;text-align:right;font-size:11.2px;font-weight:600;color:NAVY;line-height:1.45}
.dict .ar{font-size:12.6px;color:#5a5f6b;margin-top:2px;line-height:1.5}
/* checklist */
.chk{display:flex;gap:12px;align-items:center;padding:10px 14px;margin-top:7px;font-size:13.2px;line-height:1.55}
.chk .box{flex:0 0 18px;height:18px;border:2px solid GOLD;border-radius:5px}
/* notebook */
table.nb{width:100%;border-collapse:separate;border-spacing:3px;margin-top:10px;font-size:11.5px}
table.nb th{background:NAVY;color:#fff;font-weight:600;border-radius:7px;padding:5px 2px;font-size:10.5px}
table.nb td{background:#fff;border-radius:7px;height:33px}
table.nb td:first-child{font-weight:600;padding:0 8px;width:30%;font-size:11.8px}
.fill{padding:12px 16px;margin-top:8px;height:58px;font-size:14px;font-weight:600}
/* sources */
.src{padding:7px 14px;margin-top:6px}
.src .a{direction:ltr;text-align:right;font-size:11px;font-weight:600;line-height:1.45}
.src .t{direction:ltr;text-align:right;font-size:10.4px;color:#5a5f6b;line-height:1.45}
.src .r{font-size:11.6px;color:NAVY;line-height:1.5;margin-top:1px}
/* cover / back */
.cv .img{height:6in;background-size:cover;background-position:center 45%}
.cv .nv{position:absolute;bottom:0;left:0;right:0;top:6in;background:NAVY;color:#fff;padding:22px 24px}
.cv .kick{color:#e3c27a;font-size:12.5px;font-weight:600}
.cv h1{color:#fff;font-size:31px;margin-top:6px}
.cv .pr{font-size:14px;line-height:1.7;margin-top:6px;color:#eef0f5}
.cv .up{font-size:11.5px;color:#a9b0c2;margin-top:12px}
.cv .st{font-size:12.5px;color:#e3c27a;margin-top:4px;line-height:1.6}
.foot{position:absolute;bottom:14px;left:20px;right:20px;display:flex;justify-content:space-between;font-size:9.5px;color:#8a8f9b}
.foot .h{direction:ltr}
""".replace("FONTS", FONTS).replace("NAVY", NAVY).replace("GOLD", GOLD).replace("CREAM", CREAM).replace("SLATE", SLATE).replace("AMBER", AMBER)

FOOT = '<div class="foot"><span>للتوعية فقط. فريقك الطبي هو من يقرّر.</span><span class="h">@omar_organtransplants</span></div>'
NEEDED = []   # tiles still waiting for a real photo

def band(img, pos="center 45%", minh=None):
    mh = f";min-height:{minh}" if minh else ""
    return f'<div class="band" style="background-image:url({IMG}/{img}.jpg);background-position:{pos}{mh}"></div>' if img else ""
def head(num, title, sub=None):
    s = f'<div class="sub">{sub}</div>' if sub else ""
    return f'<div class="num">{n2(num)}</div><h1>{title}</h1>{s}'
def strip(k, t): return f'<div class="strip"><b>{k}</b>{t}</div>' if t else ""
def quote(t): return f'<div class="quote">«{t}»<div class="w">عمر</div></div>' if t else ""
def page(inner, cls=""):
    if 'class="band"' in inner: cls += " fx"
    return f'<section class="page {cls}">{inner}{FOOT}</section>\n'

# ---------- layouts ----------
def cover(img, kick, title, promise, updated, story):
    return f'''<section class="page cv"><div class="img" style="background-image:url({IMG}/{img}.jpg)"></div>
<div class="nv"><div class="kick">{kick}</div><h1>{title}</h1><div class="pr">{promise}</div>
<div class="up">{updated}</div><div class="st">{story}<br><span class="lat">@omar_organtransplants</span></div></div></section>\n'''

def hero(num, img, title, sub, cards, strip_=None, quote_=None, legend=False, pos="center 45%", tail=""):
    cs = ""
    for c in cards:
        e, t, p = c[:3]; extra = c[3] if len(c) > 3 else ""
        if extra in BADGE: extra = badge(extra)
        elif extra: extra = f'<div class="v">{extra}</div>'
        cs += f'<div class="card hc"><div class="e">{e}</div><b>{t}</b><p>{p}</p>{extra}</div>'
    lg = ('<div class="legend"><span class="t">كيف تقرأ الدليل:</span>' + "".join(badge(k) for k in "ynra") + "</div>") if legend else ""
    q = quote(quote_) if quote_ else ""
    return page(band(img, pos) + f'<div class="in">{head(num, title, sub)}{q}<div class="g2">{cs}</div>{lg}{strip(*strip_) if strip_ else ""}{tail}</div>')

def tiles(num, title, sub, items, strip_=None, ph=112, red=False, after=""):
    ts = ""
    for key, emo, b, name, det in items:
        bd = badge(b) if b else ""
        if os.path.exists(os.path.join(D, IMG, "tiles", key + ".jpg")):   # real photo in place: no stripes, label or emoji
            ts += f'<div class="tile"><div class="ph" style="--ph:{ph}px;background:url({IMG}/tiles/{key}.jpg) center/cover">{bd}</div>'
        else:
            NEEDED.append((key, name))
            ts += f'<div class="tile"><div class="ph{" red" if red else ""}" style="--ph:{ph}px"><span class="k">صورة: {key}</span>{bd}{emo}</div>'
        ts += f'<div class="tx"><b>{name}</b><p>{det}</p></div></div>'
    return page(f'<div class="in" style="padding-top:22px">{head(num, title, sub)}<div class="tiles">{ts}</div>{after}{strip(*strip_) if strip_ else ""}</div>')

def bignum(num, img, title, sub, big, label, cmp, strip_=None, after="", small=False, pos="center 45%"):
    cs = "".join(f'<div class="card"><div class="x">{x}</div><p>{p}</p></div>' for x, p in cmp)
    return page(band(img, pos) + f'<div class="in">{head(num, title, sub)}<div class="big"><div class="n{" s" if small else ""}">{big}</div><div class="l">{label}</div></div>'
                f'<div class="cmp">{cs}</div>{strip(*strip_) if strip_ else ""}{after}</div>')

def myth(num, img, title, myth_, verdict, facts, quote_=None, amber=None, pos="center 45%"):
    fs = "".join(f'<div class="card fact"><div class="e">{e}</div><p>{t}</p></div>' for e, t in facts)
    am = f'<div class="amber"><b>ينطبق عليك أكثر إذا: </b>{amber}</div>' if amber else ""
    return page(band(img, pos) + f'<div class="in">{head(num, title)}<div class="card myth"><div class="h">سمعت إنّو…</div><div class="m">{myth_}</div>{badge(verdict)}</div>'
                f'{fs}{quote(quote_) if quote_ else ""}{am}</div>')

def profiles(num, img, title, sub, items, quote_=None, pos="center 45%"):
    ps = "".join(f'<div class="card prof"><div class="ic" style="background:{tint}">{e}</div><div><h3>{t}</h3><div class="v">{v}</div>'
                 f'<p><i>ليش؟ </i>{why}</p><p><i>قد يطلب فريقك: </i>{ask}</p></div></div>' for e, tint, t, v, why, ask in items)
    return page(band(img, pos) + f'<div class="in">{head(num, title, sub)}{ps}{quote(quote_) if quote_ else ""}</div>')

def dictionary(num, img, title, sub, rows, strip_=None, pos="center 45%", minh=None, tail=""):
    rs = "".join(f'<div class="card"><div class="la">{la}</div><div class="ar">{ar}</div></div>' for la, ar in rows)
    top = band(img, pos, minh) if img else ""
    pad = "" if img else ' style="padding-top:22px"'
    return page(top + f'<div class="in"{pad}>{head(num, title, sub)}<div class="dict">{rs}</div>{strip(*strip_) if strip_ else ""}{tail}</div>')

def checklist(num, img, title, sub, items, pos="center 45%"):
    cs = "".join(f'<div class="card chk"><div class="box"></div><div>{t}</div></div>' for t in items)
    return page(band(img, pos) + f'<div class="in">{head(num, title, sub)}<div style="margin-top:8px">{cs}</div></div>')

def notebook(num, title, sub, rows, cols, goals):
    th = "<tr><th>التحليل</th>" + "".join(f"<th>{c}</th>" for c in cols) + "</tr>"
    tr = "".join(f"<tr><td>{r}</td>" + "<td></td>" * len(cols) + "</tr>" for r in rows)
    gs = "".join(f'<div class="card fill">{g}</div>' for g in goals)
    return page(f'<div class="in" style="padding-top:22px">{head(num, title, sub)}<table class="nb">{th}{tr}</table>'
                f'<div style="margin-top:12px;font-size:14px;font-weight:600">أهدافي التي حدّدها فريقي الطبي</div>{gs}</div>')

def sources(num, title, sub, items):
    ss = "".join(f'<div class="card src"><div class="a">{a}</div><div class="t">{t}</div><div class="r">{r}</div></div>' for a, t, r in items)
    return page(f'<div class="in" style="padding-top:22px">{head(num, title, sub)}{ss}</div>')

def back(img, title, text, gold):
    return f'''<section class="page cv"><div class="img" style="height:6.4in;background-image:url({IMG}/{img}.jpg)"></div>
<div class="nv" style="top:6.4in"><h1>{title}</h1><div class="pr">{text}</div><div class="st" style="margin-top:12px">{gold}<br><span class="lat">@omar_organtransplants</span></div></div></section>\n'''

# ---------- content ----------
P = []
P.append(cover("cover", "دليل توعية مجاني · بعد زراعة الكلية", "تحاليلك بعد الزراعة… بلا هلع",
    "ماذا يقيس كل سطر في ورقة المختبر، ومتى تتصل بفريقك اليوم.",
    "آخر تحديث: كانون الأول ٢٠٢٦", "من عمر · كبد من أبي في ٢٠٠٦، وكلية من أخي أمين في ٢٠٢٤"))

P.append(hero(1, "readfirst", "اقرأ هذا أولاً", "كتبت هذا الدليل كمريض، لا كطبيب. فيه ما تعلّمته من أوراق مختبري، وما تقوله مراكز معروفة.", [
    ("🧭", "للتوعية", "يساعدك تفهم ورقتك وتعرف ماذا تسأل."),
    ("📄", "مختبرك هو المرجع", "المعدّل المطبوع بجانب نتيجتك هو الأساس."),
    ("📈", "الاتجاه أهم", "رقم واحد ليس القصة كلها."),
    ("🎯", "أهدافك خاصة بك", "بعض الأرقام يحدّدها فريقك لك وحدك."),
], ("مهم", "لا تغيّر أي دواء أو جرعة وحدك، مهما قالت الورقة. خذ الدليل معك إلى موعدك."), legend=True, pos="center 40%"))

P.append(hero(2, "why", "لماذا رقمك غير رقم غيرك؟", None, [
    ("🏥", "مختبرك", "كل مختبر له معدّل ووحدة قياس."),
    ("💧", "كم شربت", "كمية الماء تحرّك الكرياتينين قليلاً."),
    ("💪", "جسمك", "كتلة العضلات وتركيبة الجسم تغيّر الرقم."),
    ("⏰", "الأدوية والتوقيت", "بعض الأدوية وساعة التحليل تحرّك الرقم."),
], ("الخلاصة", "فريقك يقارن رقمك برقمك أنت، لا برقم غيرك."),
    quote_="الكرياتينين عندي كان ١، بعدين ١٫١، بعدين ٠٫٩٥. وكل مرّة كنت إسأل حالي: لازم إقلق؟", pos="center 50%"))

P.append(dictionary(3, "sheet", "اقرأ ورقة المختبر", "مختبرات كثيرة تطبع الأسماء بالفرنسية أو الإنجليزية.", [
    ("Créatinine / Creatinine", "الكرياتينين"),
    ("DFG / eGFR", "معدّل الترشيح (عمل الكلية)"),
    ("Tacrolimus (FK506) · trough", "مستوى البروغراف في الدم"),
    ("Kaliémie / Potassium (K)", "البوتاسيوم"),
    ("Magnésium / Magnesium (Mg)", "المغنيسيوم"),
    ("Glycémie à jeun · HbA1c", "السكر الصيامي · التراكمي"),
    ("NFS / CBC", "تعداد الدم الكامل"),
    ("Leucocytes / WBC · Neutrophiles", "الكريات البيضاء · العدلات"),
    ("Hémoglobine (Hb) · Plaquettes", "الهيموغلوبين · الصفائح"),
    ("ASAT-ALAT / AST-ALT · Bilirubine", "إنزيمات الكبد · البيليروبين"),
    ("ECBU / Urine · ACR", "تحليل البول · بروتين البول"),
    ("BK virus PCR", "فحص فيروس BK في الدم"),
], ("انتبه للوحدة", f"الرقم نفسه قد يُكتب بوحدتين: الكرياتينين {L('0.9 mg/dL ≈ 80 µmol/L')}، والسكر {L('100 mg/dL ≈ 5.6 mmol/L')}."), pos="center 55%"))

P.append(tiles(4, "يوم التحليل", "لائحة صغيرة قبل أن تخرج من البيت.", [
    ("prograf_before", "💊", "n", "البروغراف قبل سحب الدم", "خذه بعده، إلا إذا قال فريقك غير ذلك."),
    ("water", "💧", "y", "اشرب كعادتك", "كمية الماء تحرّك الكرياتينين."),
    ("fasting", "🍽️", "a", "الصيام", "فقط إذا طُلب، مثل السكر الصيامي."),
    ("same_lab", "🏥", "y", "المختبر نفسه", "لتكون النتائج قابلة للمقارنة."),
    ("photo_sheet", "📸", "y", "صوّر الورقة", "واحفظها في ألبوم واحد على هاتفك."),
    ("notebook", "📒", "y", "دفتر نتائجي", "اكتب الأرقام في آخر الدليل."),
], ("لماذا؟", "مستوى البروغراف يُقاس عند أدنى نقطة، أي قبل الجرعة التالية مباشرة."), ph=170))

P.append(bignum(5, "creat", "الكرياتينين: أول سطر يقرؤه الجميع",
    "فضلات من العضلات تنظّفها الكلية. يُطلب في كل زيارة، لأن الرفض يظهر فيه غالباً قبل أي عارض.",
    L("0.6 – 1.3"), f"{L('mg/dL')} · معدّل شائع للبالغين، لا هدفك أنت", [
    (L("1.0"), f"عمر: يتأرجح بين {L('0.95')} و{L('1.1')}"),
    (L("1.5"), "مريض آخر: رقمه المستقرّ، وطبيعي له"),
], ("متى تتصل؟", "ارتفاع مستمرّ عبر أكثر من تحليل، أو قفزة واضحة، أو ارتفاع مع عارض من صفحة «اتصل اليوم»."), pos="center 40%"))

P.append(hero(6, "prograf", "مستوى البروغراف (التاكروليموس)", "كمية الدواء المضادّ للرفض في دمك. نافذته ضيّقة: كثيره قد يضرّ الكلية التي يحميها.", [
    ("🎯", "الهدف", "يحدّده فريقك، وقد يتغيّر مع الوقت."),
    ("⏰", "التوقيت", "يُسحب الدم قبل الجرعة التالية مباشرة."),
    ("📋", "كل طبيب", "يحتاج لائحة أدويتك كاملة."),
    ("🚫", "الجرعة", "لا تغيّرها أبداً من دون فريق الزراعة."),
], ("لماذا يُراقَب؟", "يُراقَب طالما تتناوله، لأن مستواه يتحرّك مع الأكل والأدوية والمرض."), pos="center 40%"))

P.append(tiles(7, "ما الذي يحرّك مستوى البروغراف؟", "على ورقتي، وعلى لوائح مراكز معروفة.", [
    ("grapefruit", "🍊", "n", "جريب فروت وبوملي", "وعصيرهما. قد يرفعان مستوى الدواء."),
    ("pomegranate", "🔴", "n", "رمّان وعصيره", "ممنوع على ورقتي."),
    ("pom_molasses", "🫙", "n", "دبس الرمّان", "حتى في الفتّوش والمحمّرة (على ورقتي)."),
    ("st_johns_wort", "🌿", "n", "نبتة سانت جون", "عشبة قد تخفّض مستوى الدواء."),
    ("new_medicine", "💊", "a", "مضاد حيوي أو فطري جديد", "وبعض أدوية الضغط. قل إنك على تاكروليموس."),
    ("diarrhoea", "🚽", "a", "إسهال أو قيء", "الإسهال قد يرفع المستوى، والقيء قد يُضيع الجرعة."),
], ("لاحظ", "وجبة دسمة جداً قد تخفّض امتصاصه. اسأل فريقك كيف تأخذه مع الأكل."), ph=148,
    after=quote("الغريب فروت والرمّان، وحتى دبس الرمّان، ممنوعين عليّ.")))

P.append(hero(8, "k", "البوتاسيوم والمغنيسيوم", "التاكروليموس قد يرفع البوتاسيوم ويخفّض المغنيسيوم، لذلك يُراقَبان مع باقي التحاليل.", [
    ("🍌", "البوتاسيوم", "معدن يحتاجه القلب والعضلات.", f"معدّل شائع {L('3.7 – 5.2 mmol/L')}"),
    ("⚡", "المغنيسيوم", "للعضلات والأعصاب.", f"معدّل شائع {L('1.7 – 2.2 mg/dL')}"),
    ("🧂", "ملح بديل؟", "كثير منه فيه بوتاسيوم.", "a"),
    ("💊", "حبوب مغنيسيوم؟", "فقط إذا وصفها فريقك.", "a"),
], pos="center 45%", tail=quote("المغنيسيوم من حبوبي اليومية، مع الفيتامين د.")))

P.append(myth(9, "sugar", "السكر والدهون: تحليل لا يتوقّعه كثيرون",
    "ما عندي سكري، فما بحتاج فحص سكر.", "n", [
    ("💊", "التاكروليموس والكورتيزون قد يرفعان السكر، حتى عند من لم يكن عنده سكري."),
    ("🩸", f"السكر الصيامي صباحاً قبل الأكل، والتراكمي ({L('HbA1c')}) يعطي صورة الأشهر الأخيرة."),
    ("🧈", "ويُفحص الكوليسترول والدهون، لأن التاكروليموس قد يرفعها."),
], "بعد الزراعة صرت آكل خبز أسمر، وخفّفت الملح والسكر، وبطّلت الأكل المصنّع.",
    "في عائلتك سكري، أو وزنك زائد، أو تأخذ الكورتيزون بجرعة عالية.", pos="center 50%"))

P.append(profiles(10, "cbc", "تعداد الدم الكامل", "أدوية منع الرفض، ومنها المايفورتيك والسلسبت، قد تخفّض الكريات وتجعل الالتهاب أسهل.", [
    ("🛡️", "#e8eef8", "عدلات منخفضة", f"البيضاء {L('4,500 – 11,000')} · العدلات منخفضة تحت {L('1,000')}، وجداً تحت {L('500 /µL')}",
     "العدلات خط الدفاع الأول ضد البكتيريا.", "تعديل الجرعة، أو إبراً ترفع المناعة."),
    ("🔋", "#fbe9e7", "هيموغلوبين منخفض", f"رجال {L('13 – 18')} · نساء {L('12 – 16 g/dL')}",
     "يحمل الأكسجين، وانخفاضه يعني تعباً أكثر.", "فحص مخزون الحديد (الفيريتين)."),
    ("🩹", "#fdf1df", "صفائح منخفضة", f"معدّل شائع {L('150,000 – 400,000 /µL')}",
     "خلايا صغيرة تساعد الدم على التجلّط.", "إعادة التحليل ومراجعة أدويتك."),
], "بعد الزراعة نزلت العدلات عندي لـ٥٠٠ بالميكروليتر، وأعطوني إبر نيوبوجين (Neupogen) لترفع المناعة.", pos="center 40%"))

P.append(hero(11, "liver", "الكبد: سطر في كل تحليل شهري", None, [
    ("🧪", f"{L('ALT')} و {L('AST')}", "إنزيمات تظهر في الدم أكثر حين يتأذّى الكبد.", L("ALT 4–36 · AST 8–33 U/L")),
    ("🟡", "البيليروبين", "صبغة صفراء. ارتفاعها الكبير قد يصفّر العينين.", L("0.1 – 1.2 mg/dL")),
    ("💊", "الأدوية", "أدوية كثيرة تُعطى بجرعات عالية بعد الزراعة وتمرّ بالكبد، فقد ترفع الإنزيمات."),
    ("📈", "الاتجاه", "فريقك يراقب الاتجاه، لا رقماً واحداً."),
], ("لاحظ", "قد ترتفع الإنزيمات عندك أيضاً. غالباً يكون الارتفاع خفيفاً ويزول وحده، وفريقك يقرّر إن كان يحتاج علاجاً أو مراقبة."),
    quote_="قبل الكلية، عملت زراعتين كبد: الأولى من بيّي سنة ٢٠٠٦، والتانية من متبرّع.", pos="center 45%",
    tail=quote("بعد الزراعة، ارتفعت إنزيمات الكبد عندي وضلّت عالية أشهر. وبعدين رجعت لطبيعتها لحالها، بلا أي علاج.")))

P.append(hero(12, "bone", "العظام: كالسيوم وفوسفور وفيتامين د", "الفشل الكلوي الطويل وجرعات الكورتيزون العالية قد يرقّقان العظام. هذا لا يحدث عند الجميع.", [
    ("🦴", "الكالسيوم", "للعظام والأعصاب والقلب.", f"معدّل شائع {L('8.5 – 10.2 mg/dL')}"),
    ("🔋", "الفوسفور", "والكلية تتخلّص من الزائد منه.", f"معدّل شائع {L('2.8 – 4.5 mg/dL')}"),
    ("☀️", "فيتامين د", "يساعد على امتصاص الكالسيوم.", "الهدف يحدّده فريقك"),
    ("🩻", "كثافة العظم", "صورة يطلبها فريقك أحياناً."),
], None, pos="center 45%", tail=quote("عملت صورة كثافة العظم، وفيتامين د من حبوبي اليومية.")))

P.append(bignum(13, "urine", "تحليل البول", "يبحث عن الالتهاب والدم والبروتين.",
    L("&lt; 30"), f"{L('mg/g')} · بروتين البول ({L('ACR')}) الطبيعي", [
    ("🔁", "نتيجة مرتفعة واحدة؟ تُعاد عادةً للتأكّد قبل أي استنتاج."),
    ("📞", "دم في البول، أو بول أقل؟ أبلغ فريقك."),
], ("لماذا؟", "البروتين في البول قد يكون علامة مبكرة على أن الكلية تتأذّى."), pos="center 45%"))

P.append(bignum(14, "bk", f"فيروس {L('BK')}: اسم جديد عليك",
    "فيروس نائم عند معظم الناس. أدوية المناعة قد توقظه، وغالباً بلا عوارض. يُفحص بالدم، وأحياناً بالبول.",
    "سنتان", "«بعد سنتين، فحص فيروس BK ما عاد إلو لزوم عندي، ووقفوا يعملوه.» عمر", [
    ("شهرياً", "حتى الشهر التاسع (توصية دولية، ٢٠٢٤)"),
    ("كل ٣ أشهر", "ثم حتى نهاية السنة الثانية"),
], ("وإذا ظهر؟", "الخطوة الأولى عادةً تعديل أدوية منع الرفض، وقد يحتاج الأمر خزعة."), small=True,
    after='<div class="amber">مراكز أخرى تفحصه فقط إذا تراجع عمل الكلية. اسأل فريقك متى يتوقّف الفحص عندك.</div>', pos="center 40%"))

P.append(tiles(15, "اتصل بفريقك اليوم، لا في الموعد القادم", "علامات قد ترافق الرفض أو الالتهاب.", [
    ("fever", "🌡️", None, "حرارة ٣٨ أو أكثر", "أو أعراض تشبه الإنفلونزا"),
    ("urine_less", "🚽", None, "بول أقل أو أغمق", "أو دم في البول"),
    ("swelling", "🦵", None, "تورّم", "في الساقين أو حول العينين"),
    ("breath", "🫁", None, "ضيق في التنفّس", "حتى لو كان خفيفاً"),
    ("graft_pain", "🤕", None, "ألم فوق الكلية", "أو حساسية مكان الزراعة"),
    ("weight", "⚖️", None, "وزن يزيد فجأة", "أو ضغط مرتفع"),
    ("creat_high", "🧪", None, "كرياتينين مرتفع", "في التحليل"),
    ("vomit", "🤢", None, "قيء أو إسهال شديد", "ولا تستطيع أخذ أدويتك"),
], None, ph=102, red=True,
    after='<div class="card" style="padding:12px 16px;margin-top:12px;font-size:13px;line-height:2.1">اكتب الرقم هنا:<br>الفريق الطبي: ..............................<br>خارج الدوام: ..............................</div>'))

P.append(hero(16, "night", "الليلة التي قبل النتيجة", "سألت على تيك توك عن قلق النتائج، فوصلتني أكثر من مئة إجابة. لست وحدك.", [
    ("📞", "متى؟", "اسأل فريقك متى وكيف ستصلك النتيجة."),
    ("🎯", "ماذا يهمّهم؟", "اسألهم أي تغيّر يريدون أن يسمعوا به منك."),
    ("📈", "رقم واحد", "ليس القصة كلها."),
    ("🔍", "غوغل ليلاً", "ورقتك تحتاج فريقك، لا محرّك بحث.", "r"),
], ("مهم", "إذا صار القلق يأخذ نومك وأيامك، احكِ مع اختصاصي. القلق المزمن حالة تُعالَج."),
    quote_="القلق بيسرق منك الوقت. أنا مرقت فيه، واختصاصي ساعدني.", pos="center 55%"))

P.append(bignum(17, "sched", "كم مرّة؟ جدولي أنا", "بعد الزراعة: كل أسبوع ← كل أسبوعين ← كل شهر ← ثم:",
    "٣ أشهر", "بين التحليل والآخر عندي اليوم", [
    ("كل مرّة", "البروغراف، الكرياتينين، البول، تعداد الدم، الكبد"),
    ("كل سنة", "صورة صدر، إيكو للبطن، فحص للجلد، وتحاليل شاملة"),
], ("لاحظ", "بعض المرضى تستقرّ نتائجهم أبطأ، وهذا لا يعني بالضرورة مشكلة. جدولك قد يختلف."), small=True,
    after='<div class="card fact"><div class="e">🩺</div><p><b>وضغط الدم؟</b> قِسه كما يطلب فريقك، لا أكثر. لا تجعل الجهاز مصدر قلق جديد.</p></div>', pos="center 45%"))

P.append(dictionary(18, "baydat", "التحاليل الشاملة: لائحتي أنا", "ما يطلبه فريقي مرّة في السنة، كما يُطبع على الورقة. لائحتك قد تختلف.", [
    ("PCR BK virus", "فيروس BK"), ("Tacrolimus", "مستوى البروغراف"),
    ("Créatinine", "الكرياتينين"), ("Formule numération + plaquettes (NFS)", "تعداد الدم الكامل"),
    ("Sodium · Potassium · Chlorure", "الصوديوم · البوتاسيوم · الكلور"), ("Magnésium · Calcium · Phosphore", "المغنيسيوم · الكالسيوم · الفوسفور"),
    ("Glucose · Hémoglobine A1C", "السكر الصيامي · التراكمي"), ("Cholestérol · HDL · LDL · Triglycérides", "الكوليسترول والدهون"),
    ("Transaminase pyruvique (ALT) · GGT · Bilirubine totale", "الكبد"), ("Acide urique", "حمض البوليك"),
    ("Ferritine", "الفيريتين (مخزون الحديد)"), ("Vitamine D", "فيتامين د"),
    ("Urines: analyse biochimique", "تحليل البول"), ("Spermogramme", "تحليل السائل المنوي"),
], ("والخصوبة؟", "بعد سنوات مع الفشل الكلوي، قد يطلب فريقك تحليلاً للخصوبة. وللنساء: اسألي فريقك وطبيبة النساء."),
    pos="center 88%", minh="1.3in",
    tail=strip("للرجال", "قد يظهر عدد الحيوانات المنوية صفراً أو قريباً منه بعد الزراعة. الجسم يحتاج وقتاً ليتعافى من العملية والأدوية وتعود الهرمونات، وغالباً يتحسّن. اسأل فريقك متى تعيد التحليل.")))

P.append(checklist(19, "questions", "خذ هذه الأسئلة إلى موعدك", "صوّر الصفحة، واسأل فريقك.", [
    "ما «رقمي الأساسي» للكرياتينين؟ وأي تغيّر تريدون أن تسمعوا به منّي؟",
    "ما المستوى الذي تستهدفونه للبروغراف عندي؟",
    "يوم التحليل: آخذ الدواء قبل سحب الدم أم بعده؟",
    "ما الأطعمة والمشروبات الممنوعة مع أدويتي؟",
    "هل أفحص السكر في البيت؟ وعند أي رقم أتصل؟",
    "هل يتغيّر ذلك عندما تنخفض جرعة الكورتيزون؟",
    f"متى يتوقّف فحص {L('BK')} عندي؟",
    "هل أحتاج أن أقيس الضغط كل يوم؟",
    "هل أفحص في مختبر قريب من بيتي وأرسل لكم النتيجة؟",
    "إذا صمت رمضان: كيف أرتّب الدواء ويوم التحليل؟",
    "كيف أحصل على نسخة من نتائجي؟",
], pos="center 50%"))

P.append(notebook(20, "دفتر نتائجي", "اكتب نتيجتك كل مرّة. بعد ثلاثة أو أربعة تحاليل، سترى الاتجاه بنفسك.",
    ["الكرياتينين", "مستوى البروغراف", "البوتاسيوم", "المغنيسيوم", "السكر الصيامي", "الكريات البيضاء", "الهيموغلوبين", "إنزيمات الكبد", "بروتين البول", "ضغط الدم", "الوزن"],
    ["التاريخ"] * 5, ["الكرياتينين:", "البروغراف:", "السكر:"]))

P.append(sources(21, "المصادر", "كل معلومة هنا من أحد هذه المصادر، أو من أوراق مختبري. تم التحقّق في ٣٠ تشرين الثاني ٢٠٢٦.", [
    ("MedlinePlus (U.S. National Library of Medicine)", "Creatinine · Potassium · Magnesium · CBC · Liver function · Urine albumin", "المعدّلات الشائعة للبالغين"),
    ("Lab Tests Online UK · Michigan Medicine", "Tacrolimus · Kidney transplant patient education", "مستوى البروغراف، والدواء بعد سحب الدم"),
    ("UCLA Health · CORE Kidney", "Tacrolimus drug and food interactions", "الجريب فروت، الأعشاب، الأدوية الأخرى"),
    ("My Health Alberta · The Ottawa Hospital", "Medicines after kidney transplant · Post-transplant clinic", "الأدوية، السكر، جدول التحاليل"),
    ("Massachusetts General Hospital (2024)", "Transplant after care: who to call and when", "متى تتصل بفريقك اليوم"),
    ("Kotton et al., Transplantation 2024 · National Kidney Federation (UK)", "Second International Consensus on BK polyomavirus · BK virus", "فيروس BK وجدول فحصه"),
    ("Hochleitner et al., Transpl Int 2001 · Lemahieu et al., Am J Transplant 2005", "Tacrolimus levels during diarrhoea", "الإسهال ومستوى البروغراف"),
    ("Johns Hopkins Diabetes Guide", "Kidney transplantation: post-transplant diabetes", "السكر بعد الزراعة ومن هم الأكثر عرضة"),
    ("LiverTox (NIDDK, U.S. National Institutes of Health)", "Tacrolimus · Transplant agents", "أدوية الزراعة وارتفاع إنزيمات الكبد"),
    ("Hazir et al., systematic review · PMC8066254 (review)", "Kidney transplantation, sex hormones and sperm parameters in males", "الحيوانات المنوية والهرمونات بعد الزراعة"),
    ("أوراق مختبري · تجربتي أنا", "", "اللائحة السنوية، جدولي، والاقتباسات"),
]))

P.append(back("back", "شاركه مع من يحتاجه", "مريض جديد، أهل مريض، أو شخص ينتظر نتيجته الليلة.",
    "قريباً: دليل تحاليل ما قبل الزراعة، ودليل تحاليل الغسيل. تابعني لتصلك.<br>قصّتي كاملة في كتابي «<span class=\"lat\">Beyond The Body, Beyond The Pain</span>»"))

doc = f'<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><title>تحاليلك بعد الزراعة · v4</title><style>{CSS}</style></head><body>\n{"".join(P)}</body></html>'
open(OUT, "w", encoding="utf-8").write(doc)
need = "# Photos still needed for blood_tests_v4_ar (tiles)\n\nPut each photo at guides/src/img/bt4/tiles/<key>.jpg (square-ish, real object, no names or labels).\n\n" + \
       "\n".join(f"- [ ] {k}.jpg · {html.unescape(n)}" for k, n in NEEDED) + "\n"
open(os.path.join(D, "img/bt4/NEEDED.md"), "w", encoding="utf-8").write(need)
print("pages:", len(P), "->", OUT)
