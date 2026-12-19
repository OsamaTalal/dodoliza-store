#!/usr/bin/env python3
"""Builds the Dodoliza store preview (static HTML). Run: python3 build.py
Third round (19 Dec 2026): no bundles. Products are sold by the box (5 pairs) with a quantity counter.
Product data lives in data.py. All prices here are PROPOSALS for testing, not the client's approved prices."""
import json, os, sys

ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ROOT)
from data import COLORS, PRODUCTS, VIMG, CATS, BEST, ADDONS, REVIEWS, ICONS, TAGLINE, HOVER, SLIDES  # noqa: E402

# ---------------- pricing (proposal) ----------------
BOX_PRICE = 99          # one box = 5 pairs, VAT included
PAIRS = 5
SHIPPING = 25           # one box
FREE_SHIP_BOXES = 2     # free shipping from two boxes
FREE_SHIP_AT = BOX_PRICE * FREE_SHIP_BOXES
OFFER_PRICE = 79  # second box added from the order sheet, optional
COD_FEE = 15    # cash on delivery adds 15; paying online has no fee
TY_OFFER = {"title": "أضف علبة لنفس الشحنة", "text": "تنضاف لطلبك وتوصلك معه، بدون شحن إضافي.", "price": BOX_PRICE}

FAQ = [
    ("هل الشراب مناسب لمرضى السكري؟", "مصمم لراحة القدم الحساسة: حافة واسعة ما تضغط على الساق، وخياطة ناعمة عند الأصابع، ونسيج يتنفس. هو شراب للراحة اليومية وليس منتجًا علاجيًا، ولو عندك جرح أو التهاب في القدم راجع طبيبك."),
    ("وش المقاس؟", "رجالي من 40 إلى 45، ونسائي من 36 إلى 40، والحافة الواسعة تتمدد بدون ما تضغط. (مقاس النسائي يحتاج تأكيد من المصنع.)"),
    ("كم زوج في العلبة؟", "كل علبة فيها 5 أزواج بنفس اللون والطول. تبغى ألوان مختلفة؟ أضف علبة لكل لون."),
    ("هل يخسر خصائصه بعد الغسيل؟", "خيوط الفضة داخل النسيج نفسه وليست طبقة على السطح. اغسله بماء بارد أو فاتر وجففه بالهواء، وتجنب المبيض والمنعم."),
    ("كيف أدفع؟", "Apple Pay ومدى والبطاقات وتابي وتمارا، أو الدفع عند الاستلام. الدفع عند الاستلام عليه رسوم 15 ر.س، والدفع أونلاين بدون رسوم."),
    ("متى يوصل طلبي؟", "من 1 إلى 5 أيام عمل لكل مدن المملكة، ونأكد طلبك على واتساب قبل الشحن. الشحن مجاني من علبتين."),
    ("لو المقاس أو الإحساس ما ناسبني؟", "نستبدل لك العلبة خلال 14 يوم من الاستلام إذا كانت بحالتها. (مقترح: يحتاج اعتماد سياسة الاستبدال)"),
]

def icon(name, size=24):
    return f'<svg viewBox="0 0 24 24" width="{size}" height="{size}" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[name]}</svg>'

def sar(n):
    return f'{n:g} <span class="cur">ر.س</span>'

def prod(pid):
    return next(p for p in PRODUCTS if p["id"] == pid)

def cname(cid):
    return next(c["name"] for c in COLORS if c["id"] == cid)

# ---------------- shell ----------------
def head(title, desc):
    return f'''<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title><meta name="description" content="{desc}"><meta name="robots" content="noindex">
<link rel="icon" href="img/logo-green.webp">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Alexandria:wght@500;600;700&family=IBM+Plex+Sans+Arabic:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/store.css"></head>'''

MARQUEE = ["الشحن مجاني من علبتين", "الدفع عند الاستلام متاح", "نأكد طلبك على واتساب قبل الشحن", "توصيل لكل مدن المملكة خلال 1 إلى 5 أيام", "قسّطها مع تابي وتمارا"]

def header():
    items = "".join(f"<span>{m}</span>" for m in MARQUEE)
    nav = "".join(f'<a href="{c["page"]}">{c["name"]}</a>' for c in CATS)
    return f'''<div class="strip" data-section="announce" aria-label="معلومات الشحن والدفع"><div class="strip-track">{items}{items}</div></div>
<header class="header" data-section="header"><div class="wrap">
<button class="icon-btn menu-btn" id="menu-btn" aria-label="القائمة" aria-expanded="false"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M4 7h16M4 12h16M4 17h16"/></svg></button>
<a class="logo" href="index.html" aria-label="دودوليزا، الصفحة الرئيسية"><img src="img/logo-green.webp" alt="دودوليزا"></a>
<nav class="nav" id="nav">{nav}</nav>
<div class="h-acts"><a class="icon-btn fav-link" href="favorites.html" aria-label="المفضلة">{icon("heart",22)}<span class="fav-count"></span></a><button class="icon-btn cart-btn" data-open-cart aria-label="السلة">{icon("bag",22)}<span class="cart-count">0</span></button></div>
</div></header>'''

def drawer():
    return f'''<div class="overlay" id="overlay"></div><aside class="drawer" id="drawer" aria-label="سلة التسوق">
<div class="dh"><b>سلتك</b><button class="icon-btn" id="drawer-close" aria-label="إغلاق السلة">✕</button></div>
<div class="ship-meter" id="ship-meter"></div>
<div class="db" id="drawer-body"></div>
<div class="df"><div class="sum-line"><span>الشحن</span><span id="drawer-ship"></span></div><div class="sum-line total"><span>الإجمالي</span><span id="drawer-total">0</span></div>
<a class="btn btn-primary btn-block" href="checkout.html">إتمام الطلب</a>
<p class="note">ادفع أونلاين بدون رسوم، أو عند الاستلام برسوم {COD_FEE} ر.س</p></div></aside>'''

def footer():
    shop = "".join(f'<a href="{c["page"]}">{c["name"]}</a>' for c in CATS)
    return f'''<footer class="footer" data-section="footer"><div class="wrap"><div class="cols">
<div class="about"><img src="img/logo-white.webp" alt="دودوليزا" width="120"><p>شرابات بامبو بخيوط الفضة، مصممة لراحة القدم في اليوم الطويل. متجر سعودي مسجّل.</p>
<h4 class="pay-h">طرق الدفع</h4>{paymarks()}</div>
<div><h4>تسوّق</h4>{shop}<a href="index.html#gift">هدية للأهل</a></div>
<div><h4>المساعدة</h4><a href="#">تتبع طلبك</a><a href="#">الشحن والتوصيل</a><a href="#">الاستبدال والاسترجاع</a><a href="#">الخصوصية</a></div>
<div><h4>تواصل معنا</h4><a href="#">واتساب خدمة العملاء</a><a href="#">من نحن</a><a href="index.html#faq">الأسئلة الشائعة</a></div>
</div><div class="legal"><span>© 2026 دودوليزا. الرقم الضريبي ووثيقة المركز السعودي للأعمال تظهر هنا.</span><span>نسخة معاينة، والأسعار مقترحة للاختبار.</span></div></div></footer>'''

def page(name, title, desc, body, sticky=False, extra_cls=""):
    data = {"products": PRODUCTS, "colors": COLORS, "vimg": VIMG, "addons": ADDONS, "boxPrice": BOX_PRICE, "pairs": PAIRS,
            "shipping": SHIPPING, "freeShipAt": FREE_SHIP_AT, "freeShipBoxes": FREE_SHIP_BOXES, "codFee": COD_FEE, "offerPrice": OFFER_PRICE}
    cls = " ".join(x for x in [("has-sticky" if sticky else ""), extra_cls] if x)
    html = head(title, desc) + f'<body class="{cls}">' + header() + f'<main>{body}</main>' + footer() + drawer() + quick_sheet() + added_toast()
    html += f'<script>window.DODO={json.dumps(data, ensure_ascii=False)};</script><script src="assets/store.js"></script></body></html>'
    with open(os.path.join(ROOT, name), "w", encoding="utf-8") as f:
        f.write(html)

def quick_sheet():
    """Order sheet that slides up when a card's button is pressed: pick colour, size and length before adding."""
    return f'''<div class="qs-overlay" id="qs-overlay"></div>
<div class="qsheet" id="qsheet" role="dialog" aria-modal="true" aria-labelledby="qs-name" hidden>
<span class="qs-grab" aria-hidden="true"></span>
<div class="qs-head"><img id="qs-img" src="" alt=""><div><b id="qs-name"></b><span class="qs-price">{sar(BOX_PRICE)}</span><small>شامل الضريبة، علبة فيها 5 أزواج</small></div>
<button class="icon-btn" id="qs-close" aria-label="إغلاق">✕</button></div>
<div class="qs-body">
<div class="opt-label">اللون<b id="qs-color-name"></b></div><div class="qs-colors" id="qs-colors"></div>
<div class="opt-label">المقاس<small id="qs-size-hint"></small></div><div class="seg" id="qs-gender"></div>
<div class="opt-label">الطول<small class="req" id="qs-len-req">اختر الطول</small></div><div class="seg" id="qs-length"></div>
<div class="opt-label">عدد العلب<small id="qs-pairs"></small></div>
<div class="qty-row"><div class="qty" role="group" aria-label="عدد العلب"><button type="button" id="qs-plus" aria-label="زيادة">+</button><output id="qs-qty">1</output><button type="button" id="qs-minus" aria-label="نقص">−</button></div><p class="ship-hint" id="qs-ship"></p></div>
<div class="opt-label">عروض لهذا الطلب<small>اختيارية</small></div>
<div class="qs-offers">
<label class="offer-row" id="qs-offer"><input type="checkbox" id="qs-offer-cb"><span class="ai">{icon("plus",22)}</span><span class="ot"><b>زوّد علبة ثانية بـ {OFFER_PRICE} ر.س</b><small>بنفس المقاس والطول، والشحن يصير مجاني. اختر لونها:</small><span class="mini-sw" id="qs-offer-colors"></span></span></label>
<label class="addon" id="qs-bag-row"><input type="checkbox" id="qs-bag"><span class="ai">{icon(ADDONS[1]["icon"],24)}</span><span class="at"><b>{ADDONS[1]["name"]}</b><small>{ADDONS[1]["note"]}</small></span><span class="ap">+{ADDONS[1]["price"]} ر.س</span></label>
</div>
</div>
<div class="qs-foot"><button class="btn btn-primary btn-block btn-order" id="qs-add" disabled><span id="qs-add-label">اختر الطول</span><span id="qs-total"></span></button>
<a class="qs-more" id="qs-more" href="#">شوف كل تفاصيل المنتج</a></div>
</div>'''

def added_toast():
    """Zyros-style confirmation that drops in from the top after adding, with a timer bar."""
    return f'''<div class="added" id="added" role="status" aria-live="polite" hidden>
<span class="added-bar"><i></i></span>
<div class="added-head">{icon("check",20)}<b>تمت الإضافة إلى السلة</b><button class="icon-btn" id="added-close" aria-label="إغلاق">✕</button></div>
<div class="added-item"><img id="added-img" src="" alt=""><div><b id="added-name"></b><small id="added-detail"></small></div><b class="lp" id="added-price"></b></div>
<p class="added-ship" id="added-ship"></p>
<div class="added-btns"><a class="btn btn-primary" href="checkout.html">إتمام الطلب</a><button type="button" class="btn btn-ghost" id="added-cart">عرض السلة</button></div>
</div>'''

# ---------------- pieces ----------------
PAYMARKS = {
    "mada": '<span class="pmk pmk-mada" aria-label="مدى"><i>مدى</i><em>mada</em></span>',
    "apple": '<img class="pmk-img" src="img/pay-applepay.webp" alt="Apple Pay">',
    "visa": '<img class="pmk-img" src="img/pay-visa.webp" alt="Visa">',
    "mc": '<img class="pmk-img" src="img/pay-mastercard.webp" alt="Mastercard">',
    "tabby": '<span class="pmk pmk-tabby" aria-label="تابي">tabby</span>',
    "tamara": '<span class="pmk pmk-tamara" aria-label="تمارا">tamara</span>',
    "cod": '<span class="pmk pmk-cod" aria-label="الدفع عند الاستلام">COD</span>',
}
def paymarks(keys=("mada", "apple", "visa", "mc", "tabby", "tamara", "cod")):
    return '<span class="pmks">' + "".join(PAYMARKS[k] for k in keys) + '</span>'

def badge(text, kind="solid"):
    return f'<span class="badge badge-{kind}">{text}</span>' if text else ""

def product_card(p, gender, color, rank=None):
    best = (p["id"], gender, color) in BEST
    if rank:
        tag = f'<span class="rank" aria-label="الترتيب {rank}">{rank}</span>' + (badge("جديد", "line") if p["id"] == "youth" else "")
    elif best:
        tag = badge("الأكثر مبيعًا")
    elif p["id"] == "youth":
        tag = badge("جديد", "line")
    else:
        tag = ""
    stars = f'<span class="stars" aria-label="التقييم {p["rating"]} من 5">★★★★★<small>{p["rating"]}</small></span>' if p["rating"] else '<span class="stars muted">خط جديد</span>'
    href = f'{p["page"]}?g={gender}&c={color}'
    extra = [x for x in SLIDES[p["id"]] if x != VIMG[p["id"]][color]][:3]
    hover = "".join(f'<img class="sl" src="img/{x}" alt="" aria-hidden="true" loading="lazy">' for x in extra)
    hover += '<span class="pdots" aria-hidden="true">' + "".join(f'<i{" class=on" if k == 0 else ""}></i>' for k in range(len(extra) + 1)) + '</span>'

    sw = "".join(f'<button type="button" data-sw="{c["id"]}" style="--c:{c["hex"]}" aria-label="{c["name"]}" aria-pressed="{str(c["id"]==color).lower()}"{" class=on" if c["id"]==color else ""}></button>' for c in COLORS)
    return f'''<article class="pcard ln-{p["id"]}" data-pid="{p["id"]}" data-gender="{gender}" data-color="{color}">
<div class="pmedia"><a class="pimg" href="{href}" data-slides><img class="i1" src="img/{VIMG[p["id"]][color]}" alt="{p["short"]} {gender} {cname(color)}" loading="lazy">{hover}{tag}</a><button type="button" class="fav-c" data-fav="{p["id"]}|{gender}" aria-label="أضف للمفضلة" aria-pressed="false">{icon("heart",18)}</button></div>
<div class="pbody"><a class="pname" href="{href}">{p["short"].replace(p["line"], f'<span class="kw">{p["line"]}</span>', 1)} {gender}، <span class="pcol">{cname(color)}</span></a>
<span class="ptag">{TAGLINE[p["id"]]}</span>
<div class="prow"><div class="pprice"><b>{BOX_PRICE}</b><span>ر.س</span></div><span class="ppill">5 أزواج</span></div>
<div class="pfoot">{stars}<span class="dots" role="group" aria-label="الألوان">{sw}</span></div></div>
<button class="btn-add" data-quick="{p["id"]}|{gender}|{color}"><span class="ba-t">اطلب الآن</span><span class="ba-i">{icon("plus",18)}</span></button>
</article>'''

def section_head(title, sub=""):
    return f'<div class="sec-head"><h2>{title}</h2>{f"<p>{sub}</p>" if sub else ""}<span class="stitch" aria-hidden="true"></span></div>'

def trust_row():
    items = [("cod", "الدفع عند الاستلام", "برسوم 15 ر.س عند التوصيل"), ("truck", "شحن مجاني من علبتين", "وتوصيل 1 إلى 5 أيام"),
             ("card", "تابي وتمارا", "قسّطها على 4 دفعات"), ("swap", "استبدال سهل", "خلال 14 يوم")]
    return '<section class="trust" data-section="trust"><div class="wrap">' + "".join(
        f'<div>{icon(i,26)}<span><b>{a}</b><small>{b}</small></span></div>' for i, a, b in items) + '</div></section>'

def reviews_block():
    cards = "".join(f'<figure class="rv"><div class="rv-photo"><img src="img/{im}" alt="" loading="lazy"><span class="rv-tag">صورة توضيحية</span></div><div class="rv-in"><span class="rv-q" aria-hidden="true">”</span><blockquote>{t}</blockquote><div class="stars" aria-label="5 من 5">★★★★★</div><figcaption>{n}<small>اشترى {what}</small></figcaption></div></figure>' for n, t, im, what in REVIEWS)
    return f'''<section class="sec reviews-sec" id="reviews" data-section="reviews"><div class="wrap">
{section_head("وش قالوا اللي جربوه", "تقييمات من عملاء دودوليزا بعد الاستلام.")}
<div class="reviews">{cards}</div></div></section>'''

def faq_block():
    items = "".join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in FAQ)
    return f'<section class="sec" id="faq" data-section="faq"><div class="wrap narrow">{section_head("أسئلة تتكرر")}<div class="acc">{items}</div></div></section>'

# ---------------- home ----------------
def build_home():
    cats = "".join(f'<a class="cat" href="{c["page"]}"><span class="cimg"><img src="img/{c["img"]}" alt="" loading="lazy"></span><b>{c["name"]}</b><small>{c["sub"]}</small></a>' for c in CATS)
    bests = "".join(product_card(prod(l), g, c, i + 1) for i, (l, g, c) in enumerate(BEST[:4]))
    feats = [("cuff", "حافة واسعة ما تضغط", "ما تترك خط على الساق حتى بعد ساعات من اللبس."),
             ("seam", "خياطة ناعمة عند الأصابع", "بدون حواف بارزة تحتك بالقدم الحساسة."),
             ("leaf", "ألياف بامبو", "أنعم من القطن، تمتص الرطوبة وتخلي القدم ناشفة."),
             ("spark", "خيوط الفضة في النسيج", "داخل الخيط نفسه، تقلل الريحة طول اليوم."),
             ("wind", "يتنفس في الحر", "مناسب لصيف المملكة والمشاوير الطويلة."),
             ("size", "رجالي ونسائي وشبابي", "مقاسات تلبسها بدون ما تشد.")]
    feat_html = "".join(f'<div class="feat">{icon(i,30)}<h3>{a}</h3><p>{b}</p></div>' for i, a, b in feats)
    body = f'''
<section class="hero" data-section="hero">
<div class="hero-slides" id="hero-slides" aria-roledescription="عرض صور"><img class="hero-img on" src="img/g-black-bench.webp" alt="رجل بثوب أبيض يلبس شراب دودوليزا الأسود" style="--op:35% 78%;--opm:38% 82%"><img class="hero-img" src="img/g-navy-sofa.webp" alt="شراب دودوليزا الكحلي في المجلس" loading="lazy" style="--op:50% 72%;--opm:62% 72%"><img class="hero-img" src="img/g-grey-stretch.webp" alt="شراب دودوليزا الرمادي يتمدد بسهولة" loading="lazy" style="--op:40% 55%;--opm:42% 58%"><div class="hero-dots" role="tablist" aria-label="صور الهيرو"><button type="button" class="on" aria-label="الصورة 1"></button><button type="button" aria-label="الصورة 2"></button><button type="button" aria-label="الصورة 3"></button></div></div>
<div class="hero-shade"></div>
<div class="wrap hero-in">
<h1>لأن قدمك تستاهل، صمّمنا لك شراب <mark class="hl">مصمَّم خصيصًا</mark> لراحتها</h1>
<p class="lead">للقدم الحساسة ومرضى السكري: حافة لا تضغط، وبامبو يتنفس، وخياطة ناعمة عند الأصابع.</p>
<div class="ctas hero-ctas"><a class="hbtn hbtn-main" href="collection-diabetic.html"><span>شراب مرضى السكري، اطلبه الآن</span><i>{icon("arrow",18)}</i></a><a class="hbtn hbtn-glass" href="collection-best.html">الأكثر مبيعًا</a><a class="hbtn hbtn-glass" href="collection-classic.html">الكلاسيك</a></div>
<p class="hero-badges"><span class="hb hb-doc"><span class="ht-ic">{icon("shield",17)}</span>مواصفات ينصح بها الأطباء</span><span class="hb"><i>★</i><b>4.9</b> - تقييمات عملائنا</span></p>
</div></section>
{trust_row()}
<section class="sec" data-section="categories"><div class="wrap">{section_head("اختر شرابك حسب احتياجك")}<div class="cats">{cats}</div></div></section>
<section class="sec tint" id="best" data-section="bestsellers"><div class="wrap">
{section_head("الأكثر مبيعًا", "الموديلات اللي يطلبها عملاؤنا أكثر.")}
<div class="grid">{bests}</div>
<div class="more"><a class="btn btn-ghost" href="collection-best.html">شوف كل الأكثر مبيعًا</a></div></div></section>
<section class="sec" data-section="collections"><div class="wrap split">
<a class="banner" href="collection-diabetic.html"><img src="img/g-grey-stretch.webp" alt="" loading="lazy"><span class="bshade"></span><span class="bin"><small>مصمم خصيصًا لمرضى السكري</small><b>حافة ما تضغط، لقدم تستاهل عناية أكثر</b><span class="btn btn-light btn-sm">شوف شراب السكري</span></span></a>
<a class="banner" href="collection-classic.html"><img src="img/g-black-stand.webp" alt="" loading="lazy"><span class="bshade"></span><span class="bin"><small>الكلاسيك لكل يوم</small><b>اخلع حذاءك في المجلس وأنت مطمّن</b><span class="btn btn-light btn-sm">شوف الكلاسيك</span></span></a>
</div></section>
<section class="sec" data-section="why"><div class="wrap">{section_head("ليش تحس بالفرق من أول يوم؟")}<div class="feats">{feat_html}</div></div></section>
<section class="sec tint" data-section="compare"><div class="wrap narrow">{section_head("الشراب العادي يضغط ويعلّم، ودودوليزا لا")}
<table class="compare"><thead><tr><th scope="col"></th><th scope="col">دودوليزا</th><th scope="col">قطن عادي</th></tr></thead><tbody>
<tr><th scope="row">الخامة</th><td>بامبو مع خيوط الفضة</td><td>قطن</td></tr><tr><th scope="row">الحافة</th><td>واسعة وما تضغط</td><td>أستك يشد ويعلّم</td></tr>
<tr><th scope="row">الرطوبة</th><td>يسحبها ويجف بسرعة</td><td>يحتفظ بها</td></tr><tr><th scope="row">الريحة</th><td>أقل طول اليوم</td><td>تبان مع العرق</td></tr><tr><th scope="row">الخياطة</th><td>ناعمة بدون حواف</td><td>بارزة عند الأصابع</td></tr>
</tbody></table></div></section>
<section class="sec" data-section="box"><div class="wrap boxsec">
<img src="img/box-open.webp" alt="علبة دودوليزا مفتوحة فيها 5 أزواج" loading="lazy">
<div><h2>علبة فيها 5 أزواج، زوج لكل يوم عمل</h2>
<p>كل علبة بلون وطول واحد، بسعر {BOX_PRICE} ر.س شامل الضريبة. تبغى أكثر من لون؟ أضف علبة لكل لون، والشحن يصير مجاني من علبتين.</p>
<a class="btn btn-primary" href="collection-best.html">اختر علبتك</a></div></div></section>
{reviews_block()}
<section class="sec" id="gift" data-section="gift"><div class="wrap gift">
<div><h2>اهتمامك براحة أهلك يبان في التفاصيل</h2><p>علبة مرتبة فيها 5 أزواج، تقدر تهديها للوالد أو الوالدة، ونوصلها باسمك مع بطاقة.</p>
<a class="btn btn-light" href="collection-diabetic.html">جهّز الهدية</a></div><img src="img/g-gift-box.webp" alt="علبة دودوليزا الهدية" loading="lazy"></div></section>
{faq_block()}'''
    page("index.html", "دودوليزا | شرابات بامبو بخيوط الفضة", "شرابات بامبو بخيوط الفضة بحافة واسعة ما تضغط. شراب السكري والكلاسيك والشبابي.", body)

# ---------------- collections ----------------
def build_collection(fname, title, lead, cards, genders, cur, title_html=None):
    tabs = "".join(f'<a class="{"on" if x["id"]==cur else ""}" href="{x["page"]}">{x["name"]}</a>' for x in CATS)
    g = "".join(f'<button class="chip" data-f="gender" data-v="{x}">{x}</button>' for x in genders)
    c = "".join(f'<button class="swatch" data-f="color" data-v="{x["id"]}" style="background:{x["hex"]}" title="{x["name"]}" aria-label="{x["name"]}"></button>' for x in COLORS)
    body = f'''<section class="col-head" data-section="collection-hero"><div class="wrap">
<nav class="tabs" aria-label="الفئات">{tabs}</nav><h1>{title_html or title}</h1><p>{lead}</p></div></section>
<section class="filters" data-section="collection-filters"><div class="wrap">
<div class="frow"><span>المقاس</span><button class="chip on" data-f="gender" data-v="">الكل</button>{g}</div>
<div class="frow"><span>اللون</span><button class="chip on" data-f="color" data-v="">الكل</button>{c}</div>
<p class="count" id="f-count"></p></div></section>
<section class="sec" style="padding-top:8px" data-section="collection-grid"><div class="wrap"><div class="grid" id="f-grid">{cards}</div></div></section>'''
    page(fname, f"{title} | دودوليزا", lead, body)

# ---------------- product ----------------
def build_product(p):
    thumbs = "".join(f'<button data-src="{im["src"]}" aria-label="{im["note"]}"><img src="{im["src"]}" alt=""></button>' for im in p["images"])
    rating = (f'<a class="rate zrate" href="#reviews"><span class="stars">★★★★★</span><b>{p["rating"]}</b><span class="of">من 5</span><span class="rl">تقييمات العملاء</span></a>' if p["rating"] else '<p class="rate">' + badge("جديد", "line") + ' كن أول من يقيّم بعد الاستلام</p>')
    other = {"diabetic": PRODUCTS[1], "classic": PRODUCTS[0], "youth": PRODUCTS[1]}[p["id"]]
    gbadge = badge(p["badge"]) if p["badge"] == "الأكثر مبيعًا" else badge(p["badge"], "line")
    size = "شباب من 40 إلى 45، وبنات من 36 إلى 40 (يحتاج تأكيد من المصنع). قصير أو متوسط." if p["id"] == "youth" else "رجالي من 40 إلى 45، ونسائي من 36 إلى 40 (يحتاج تأكيد من المصنع). طويل أو متوسط."
    ups = f'<label class="ucard" data-up="offer"><input type="checkbox" data-offer-pick><span class="uimg"><img id="up-offer-img" src="" alt=""></span><b>علبة ثانية بلون ثاني</b><span class="up"><b>{OFFER_PRICE}</b> ر.س</span><small>والشحن يصير مجاني</small></label>'
    ups += "".join(f'<label class="ucard" data-up="{a["id"]}"><input type="checkbox" data-addon-pick="{a["id"]}"><span class="uimg ic">{icon(a["icon"],34)}</span><b>{a["name"]}</b><span class="up"><b>{a["price"]}</b> ر.س</span><small>{a["note"]}</small></label>' for a in ADDONS)
    promise = [("cod", "الدفع عند الاستلام", "برسوم 15 ر.س، والأونلاين بدون رسوم"), ("swap", "استبدال سهل", "خلال 14 يوم"), ("truck", "توصيل سريع", "من 1 إلى 5 أيام"), ("chat", "نأكد طلبك", "على واتساب قبل الشحن")]
    prom = "".join(f'<div>{icon(i,26)}<span><b>{a}</b><small>{b}</small></span></div>' for i, a, b in promise)
    # Zyros-style "made to last" picture with callouts
    callouts = [("c1", "حافة واسعة", "تتمدد وما تضغط على الساق"), ("c2", "ألياف بامبو", "أنعم من القطن وتتنفس"), ("c3", "خيوط نانو الفضة", "داخل النسيج، ريحة أقل"), ("c4", "خياطة ناعمة", "بدون حواف عند الأصابع")]
    co = "".join(f'<span class="call {k}"><b>{a}</b><small>{b}</small></span>' for k, a, b in callouts)
    cross = "".join(product_card(x, g, c) for x, g, c in [(other, other["genders"][0], "black"), (other, other["genders"][0], "white"), (p, p["genders"][1], "white"), (p, p["genders"][0], "navy"), (p, p["genders"][0], "grey")])
    body = f'''<div class="wrap"><nav class="crumb zc" aria-label="مسار الصفحة"><a href="index.html">الرئيسية</a>{icon("chev",14)}<a href="collection-{p["id"]}.html">{p["line"]}</a>{icon("chev",14)}<span>{p["short"]}</span></nav>
<div class="pdp zp" id="pdp" data-product="{p["id"]}">
<div class="gallery zg" data-section="pdp-gallery"><div class="gmain"><img id="g-main" src="{p["images"][0]["src"]}" alt="{p["name"]}">{gbadge}
<div class="gtools"><button type="button" class="circ" id="fav" aria-label="أضف للمفضلة" aria-pressed="false">{icon("heart",20)}</button><button type="button" class="circ" aria-label="مشاركة">{icon("share",19)}</button></div>
<span class="gcount" id="g-count"></span></div><div class="thumbs" id="g-thumbs">{thumbs}</div></div>
<div class="buy zb">
<div data-section="pdp-title"><div class="trow"><h1>{p.get("name_html", p["name"])}</h1><div class="tprice"><b id="pdp-price">{BOX_PRICE}</b><span>ر.س</span></div></div>
<p class="vat">السعر شامل الضريبة · علبة فيها 5 أزواج</p>{rating}
<p class="perk">{icon("truck",20)}<span>اطلب <b>علبتين</b> والشحن عليك <mark class="u">مجاني</mark>، وتوفّر <b>{SHIPPING} ر.س</b></span></p></div>
<div class="zopts" data-section="pdp-buybox">
<div class="opt-label">اللون: <b id="sel-color"></b></div><div class="color-photos" id="color-photos"></div>
<div class="opt-label">المقاس<small id="size-hint"></small></div><div class="seg" id="seg-gender"></div>
<div class="opt-label">الطول</div><div class="seg" id="seg-length"></div></div>
<div class="zsec" data-section="pdp-upsell"><h2>كمّل راحتك <span aria-hidden="true">✨</span></h2><p>إضافات مختارة تنضاف لنفس الطلب، واللي تعلّم عليه يدخل في السعر</p><div class="upsell" id="upsell">{ups}</div></div>
<a class="zgift" href="#">{icon("gift",24)}<span><b>أرسلها كهدية</b><small>نغلّفها ونوصلها باسمك لمن تحب</small></span>{icon("chev",18)}</a>
<div class="zsec" data-section="pdp-promise"><h2>وعد دودوليزا لك</h2><div class="pgrid">{prom}</div></div>
<div class="insts" data-section="pdp-installments">
<div class="instbox"><p><b class="em js-inst"></b> شهريًا لمدة <b>4 أشهر</b>، <mark class="u">بدون فوائد</mark>. <a href="#">تعرّف على خياراتك</a></p>{PAYMARKS["tamara"]}</div>
<div class="instbox"><p>قسّمها على <b>4 دفعات</b> بقيمة <b class="em js-inst"></b> بدون رسوم إضافية. <a href="#">لمعرفة المزيد</a></p>{PAYMARKS["tabby"]}</div>
<div class="paysline"><small>طرق الدفع</small>{paymarks()}</div></div>
<div class="buybar" id="buybar" data-section="pdp-sticky"><div class="qty zq" role="group" aria-label="عدد العلب"><button type="button" id="q-plus" aria-label="زيادة">{icon("plus",18)}</button><output id="q-val">1</output><button type="button" id="q-minus" aria-label="نقص"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M5 12h14"/></svg></button></div>
<button class="btn btn-ink btn-block" data-add><span>أضف إلى السلة</span><span class="js-btn-total"></span></button></div>
<p class="ship-hint" id="ship-hint"></p>
</div></div>
<section class="zband" data-section="pdp-craft"><h2 class="divh"><span>صُنع ليريح قدمك</span></h2>
<figure class="craft"><img src="img/card-black-1.webp" alt="شراب دودوليزا الأسود مشدود باليدين" loading="lazy">{co}</figure></section>
<section class="zband" data-section="pdp-inbox"><h2 class="divh"><span>داخل كل علبة</span></h2>
<div class="inbox"><img src="img/card-box-1.webp" alt="علبة دودوليزا وفيها 5 أزواج" loading="lazy"><ul><li>{icon("box",26)}<b>5 أزواج</b><small>بنفس اللون والطول</small></li><li>{icon("gift",26)}<b>علبة مرتبة</b><small>تنفع هدية للأهل</small></li><li>{icon("shield",26)}<b>استبدال 14 يوم</b><small>لو المقاس ما ناسبك</small></li></ul></div></section>
<section class="narrow acc zacc" data-section="pdp-details">
<details open><summary>المواصفات</summary><ul class="specs"><li><b>الخامة:</b> ألياف بامبو مع خيوط الفضة داخل النسيج (النسبة تحتاج تأكيد من المصنع: المكتوب حاليًا مجموعه 102%).</li><li><b>الحافة:</b> واسعة بدون أستك ضاغط، ما تترك علامة على الساق.</li><li><b>الخياطة:</b> ناعمة عند الأصابع بدون حواف بارزة.</li><li><b>العلبة:</b> 5 أزواج بنفس اللون والطول.</li></ul><p class="znote"><b>ملاحظة:</b> شراب للراحة اليومية وليس منتجًا علاجيًا، ولو عندك جرح أو التهاب في القدم راجع طبيبك.</p></details>
<details><summary>المقاس</summary><p>{size}</p></details>
<details><summary>العناية</summary><p>غسيل بماء بارد أو فاتر حتى <b>30 درجة</b>، وتجفيف بالهواء، وبدون مبيض أو منعم.</p></details>
<details><summary>الشحن والاستبدال</summary><p>توصيل خلال <b>1 إلى 5 أيام عمل</b> لكل مدن المملكة. الشحن <b>{SHIPPING} ر.س</b> للعلبة الواحدة، و<mark class="u">مجاني من علبتين</mark>. استبدال خلال <b>14 يوم</b> للعلبة بحالتها.</p></details>
</section>
</div>
{reviews_block()}
<section class="sec" data-section="pdp-cross"><div class="wrap"><h2 class="rail-h">قد يعجبك أيضًا</h2><div class="rail">{cross}</div></div></section>
<section class="sec" data-section="pdp-retention"><div class="wrap"><div class="remind"><div><h2>نذكّرك تجدد شراباتك كل 3 شهور</h2><p>الشراب اليومي يتعب مع الغسيل. فعّل التذكير على واتساب، ونرسل لك رسالة وقت التجديد.</p></div><a class="btn btn-light" href="#">فعّل التذكير على واتساب</a></div></div></section>
{faq_block()}'''
    page(p["page"], f'{p["name"]} | دودوليزا', p["one"], body, sticky=True, extra_cls="zpdp")

# ---------------- checkout / thank you ----------------
def build_favorites():
    cards = "".join(product_card(p, g, "black") for p in PRODUCTS for g in p["genders"])
    body = f'''<section class="sec fav-page"><div class="wrap">
<div class="fav-head"><h1>المفضلة</h1><p>الموديلات اللي حفظتها، وتفضل محفوظة على جهازك.</p><span class="fav-n" id="fav-n"></span></div>
<div class="fav-empty" id="fav-empty"><span class="fe-ic">{icon("heart",30)}</span><h2>ما حفظت أي منتج لسه</h2><p>اضغط على القلب في أي منتج، وتلاقيه هنا وقت ما تحتاجه.</p><a class="btn btn-primary" href="collection-best.html">تسوّق الأكثر مبيعًا</a></div>
<div class="grid fav-grid" id="fav-grid">{cards}</div>
</div></section>'''
    page("favorites.html", "المفضلة | دودوليزا", "المنتجات المحفوظة في المفضلة", body)

def build_checkout():
    cities = ["الرياض", "جدة", "مكة المكرمة", "المدينة المنورة", "الدمام", "الخبر", "الطائف", "تبوك", "بريدة", "أبها", "خميس مشيط", "حائل", "جازان", "نجران", "الأحساء", "مدينة أخرى"]
    bag = ADDONS[1]
    body = f'''<div class="wrap"><div class="co-head" data-section="co-title"><h1>إتمام الطلب</h1><p class="sub">خمس خانات، ونأكد طلبك معك على واتساب قبل الشحن.</p></div><div class="co" id="checkout">
<div class="co-main">
<form id="co-form" class="panel" novalidate data-section="co-form">
<h2>بيانات التوصيل</h2>
<label class="field">الاسم الكامل<input required name="name" autocomplete="name" placeholder="مثال: عبدالله محمد"></label>
<label class="field">رقم الجوال<span class="phone"><span>+966</span><input required name="phone" inputmode="numeric" pattern="5[0-9]{{8}}" placeholder="5XXXXXXXX" autocomplete="tel-national"></span><small>نرسل لك تأكيد الطلب على واتساب</small></label>
<div class="row2"><label class="field">المدينة<select required name="city"><option value="">اختر المدينة</option>{"".join(f"<option>{c}</option>" for c in cities)}</select></label>
<label class="field">الحي<input required name="district" placeholder="مثال: الملقا"></label></div>
<label class="field">العنوان المختصر أو وصف الموقع<input name="address" placeholder="مثل RRRD2929 أو اسم الشارع"><small>اختياري، ويسرّع التوصيل</small></label>
<h2 data-section="co-payment">طريقة الدفع</h2>
<div class="paym">
<button type="button" class="pm" data-pay="card">{icon("card",20)}<span>Apple Pay أو مدى أو بطاقة</span><em>بدون رسوم</em></button>
<button type="button" class="pm" data-pay="tamara">{icon("card",20)}<span>قسّطها مع تابي أو تمارا</span><em>بدون رسوم</em></button>
<button type="button" class="pm" data-pay="cod">{icon("cod",20)}<span>الدفع عند الاستلام</span><em>+{COD_FEE} ر.س</em></button>
</div>
<button class="btn btn-primary btn-block btn-order" id="co-btn">تأكيد الطلب</button>
<p class="note">في نسخة المعاينة ما يُخصم أي مبلغ. نأكد طلبك على واتساب قبل الشحن.</p>
</form></div>
<aside class="co-side"><div class="panel" data-section="co-summary"><h2>ملخص طلبك</h2><div id="co-lines"></div>
<button type="button" class="more-box" id="co-more" hidden><span class="mb-ic">{icon("plus",18)}</span><span class="mb-t"><b>أضف علبة ثانية</b><small>من نفس المنتج، مع شحن مجاني لطلبك</small></span><span class="mb-p">+{BOX_PRICE} ر.س</span></button>
<label class="bump" data-section="co-bump"><input type="checkbox" id="bump"><span class="ai">{icon(bag["icon"],24)}</span><span><b>أضف {bag["name"]}</b><small>{bag["why"]} +{bag["price"]} ر.س</small></span></label>
<div class="sum-line"><span>المجموع</span><span id="co-sub"></span></div>
<div class="sum-line"><span>الشحن</span><span id="co-ship"></span></div>
<div class="sum-line" id="co-disc-row"><span>رسوم الدفع عند الاستلام</span><span id="co-disc"></span></div>
<div class="sum-line total"><span>الإجمالي</span><span id="co-total"></span></div></div></aside>
</div></div>'''
    page("checkout.html", "إتمام الطلب | دودوليزا", "إتمام الطلب في صفحة واحدة", body, extra_cls="checkout-page")

def build_thanks():
    body = f'''<div class="wrap narrow"><div class="ty" data-section="thankyou"><div class="ok" aria-hidden="true">✓</div><h1>استلمنا طلبك، شكرًا لك</h1>
<p>رقم الطلب يوصلك على واتساب خلال دقائق.</p>
<ol class="steps"><li>نرسل لك رسالة واتساب لتأكيد الطلب والعنوان.</li><li>نجهز الطلب ونشحنه خلال يوم عمل من التأكيد.</li><li>يوصلك خلال 1 إلى 5 أيام عمل.</li></ol>
<div class="offer" data-section="thankyou-upsell"><img src="img/box-open.webp" alt=""><div><h3>{TY_OFFER["title"]}</h3><p>{TY_OFFER["text"]}</p>
<button class="btn btn-primary" id="ty-add">أضف علبة لطلبي، {TY_OFFER["price"]} ر.س</button></div></div>
</div></div>'''
    page("thank-you.html", "شكرًا لطلبك | دودوليزا", "تم استلام طلبك", body)

def main():
    build_home()
    D, C, Y = PRODUCTS
    def grid(p): return "".join(product_card(p, g, c["id"]) for g in p["genders"] for c in COLORS)
    build_collection("collection-best.html", "الأكثر مبيعًا", "الأكثر طلبًا من عملائنا في كل الفئات.",
                     "".join(product_card(prod(l), g, c, i + 1) for i, (l, g, c) in enumerate(BEST)), ["رجالي", "نسائي", "شباب", "بنات"], "best")
    build_collection("collection-diabetic.html", "مصمم خصيصًا لراحة أقدام مرضى السكري", "حافة واسعة ما تضغط، وخياطة ناعمة، وبامبو يتنفس. رجالي ونسائي، بأربعة ألوان.", grid(D), D["genders"], "diabetic", '<mark class="hl">مصمم خصيصًا</mark> لراحة أقدام مرضى السكري')
    build_collection("collection-classic.html", "الكلاسيك لكل يوم", "للدوام والمجلس والمسجد والسفر. ناعم، يتنفس، وريحته أقل.", grid(C), C["genders"], "classic")
    build_collection("collection-youth.html", "الشبابي القصير", "للجامعة والجيم والطلعات. شباب وبنات، بأربعة ألوان.", grid(Y), Y["genders"], "youth")
    for p in PRODUCTS:
        build_product(p)
    build_checkout()
    build_favorites()
    build_thanks()
    print("built")

if __name__ == "__main__":
    main()
