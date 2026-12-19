#!/usr/bin/env python3
"""Builds the Dodoliza store preview (static HTML). Run: python3 build.py
Third round (19 Dec 2026): no bundles. Products are sold by the box (5 pairs) with a quantity counter.
Product data lives in data.py. All prices here are PROPOSALS for testing, not the client's approved prices."""
import json, os, sys

ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ROOT)
from data import COLORS, PRODUCTS, VIMG, CATS, BEST, ADDONS, REVIEWS, ICONS  # noqa: E402

# ---------------- pricing (proposal) ----------------
BOX_PRICE = 99          # one box = 5 pairs, VAT included
PAIRS = 5
SHIPPING = 25           # one box
FREE_SHIP_BOXES = 2     # free shipping from two boxes
FREE_SHIP_AT = BOX_PRICE * FREE_SHIP_BOXES
OFFER_PRICE = 79  # second box added from the order sheet, optional
ONLINE_DISCOUNT = 10    # no cash-on-delivery fee; paying online saves 10
TY_OFFER = {"title": "أضف علبة لنفس الشحنة", "text": "تنضاف لطلبك وتوصلك معه، بدون شحن إضافي.", "price": BOX_PRICE}

FAQ = [
    ("هل الشراب مناسب لمرضى السكري؟", "مصمم لراحة القدم الحساسة: حافة واسعة ما تضغط على الساق، وخياطة ناعمة عند الأصابع، ونسيج يتنفس. هو شراب للراحة اليومية وليس منتجًا علاجيًا، ولو عندك جرح أو التهاب في القدم راجع طبيبك."),
    ("وش المقاس؟", "رجالي من 40 إلى 45، ونسائي من 36 إلى 40، والحافة الواسعة تتمدد بدون ما تضغط. (مقاس النسائي يحتاج تأكيد من المصنع.)"),
    ("كم زوج في العلبة؟", "كل علبة فيها 5 أزواج بنفس اللون والطول. تبغى ألوان مختلفة؟ أضف علبة لكل لون."),
    ("هل يخسر خصائصه بعد الغسيل؟", "خيوط الفضة داخل النسيج نفسه وليست طبقة على السطح. اغسله بماء بارد أو فاتر وجففه بالهواء، وتجنب المبيض والمنعم."),
    ("كيف أدفع؟", "Apple Pay ومدى والبطاقات وتابي وتمارا، أو الدفع عند الاستلام. الدفع أونلاين يوفر لك 10 ر.س."),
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
<button class="icon-btn cart-btn" data-open-cart aria-label="السلة">{icon("bag",22)}<span class="cart-count">0</span></button>
</div></header>'''

def drawer():
    return f'''<div class="overlay" id="overlay"></div><aside class="drawer" id="drawer" aria-label="سلة التسوق">
<div class="dh"><b>سلتك</b><button class="icon-btn" id="drawer-close" aria-label="إغلاق السلة">✕</button></div>
<div class="ship-meter" id="ship-meter"></div>
<div class="db" id="drawer-body"></div>
<div class="df"><div class="sum-line"><span>الشحن</span><span id="drawer-ship"></span></div><div class="sum-line total"><span>الإجمالي</span><span id="drawer-total">0</span></div>
<a class="btn btn-primary btn-block" href="checkout.html">إتمام الطلب</a>
<p class="note">ادفع عند الاستلام، أو أونلاين ووفّر {ONLINE_DISCOUNT} ر.س</p></div></aside>'''

def footer():
    shop = "".join(f'<a href="{c["page"]}">{c["name"]}</a>' for c in CATS)
    return f'''<footer class="footer" data-section="footer"><div class="wrap"><div class="cols">
<div class="about"><img src="img/logo-white.webp" alt="دودوليزا" width="120"><p>شرابات بامبو بخيوط الفضة، مصممة لراحة القدم في اليوم الطويل. متجر سعودي مسجّل.</p>
<div class="pays"><img src="img/pay-applepay.webp" alt="Apple Pay"><img src="img/pay-visa.webp" alt="Visa"><img src="img/pay-mastercard.webp" alt="Mastercard"></div></div>
<div><h4>تسوّق</h4>{shop}<a href="index.html#gift">هدية للأهل</a></div>
<div><h4>المساعدة</h4><a href="#">تتبع طلبك</a><a href="#">الشحن والتوصيل</a><a href="#">الاستبدال والاسترجاع</a><a href="#">الخصوصية</a></div>
<div><h4>تواصل معنا</h4><a href="#">واتساب خدمة العملاء</a><a href="#">من نحن</a><a href="index.html#faq">الأسئلة الشائعة</a></div>
</div><div class="legal"><span>© 2026 دودوليزا. الرقم الضريبي ووثيقة المركز السعودي للأعمال تظهر هنا.</span><span>نسخة معاينة، والأسعار مقترحة للاختبار.</span></div></div></footer>'''

def page(name, title, desc, body, sticky=False, extra_cls=""):
    data = {"products": PRODUCTS, "colors": COLORS, "vimg": VIMG, "addons": ADDONS, "boxPrice": BOX_PRICE, "pairs": PAIRS,
            "shipping": SHIPPING, "freeShipAt": FREE_SHIP_AT, "freeShipBoxes": FREE_SHIP_BOXES, "onlineDiscount": ONLINE_DISCOUNT, "offerPrice": OFFER_PRICE}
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
    sw = "".join(f'<i style="background:{c["hex"]}"{" class=on" if c["id"]==color else ""} title="{c["name"]}"></i>' for c in COLORS)
    return f'''<article class="pcard" data-gender="{gender}" data-color="{color}">
<a class="pimg" href="{href}"><img src="img/{VIMG[p["id"]][color]}" alt="{p["short"]} {gender} {cname(color)}" loading="lazy">{tag}</a>
<div class="pbody"><a class="pname" href="{href}">{p["short"]} {gender}، {cname(color)}</a>
{stars}<div class="pprice">{sar(BOX_PRICE)}<small>علبة 5 أزواج</small></div><span class="dots">{sw}</span></div>
<button class="btn-add" data-quick="{p["id"]}|{gender}|{color}"><span>اطلب الآن</span>{icon("plus",18)}</button>
</article>'''

def section_head(title, sub=""):
    return f'<div class="sec-head"><h2>{title}</h2>{f"<p>{sub}</p>" if sub else ""}<span class="stitch" aria-hidden="true"></span></div>'

def trust_row():
    items = [("cod", "الدفع عند الاستلام", "ادفع لما يوصلك طلبك"), ("truck", "شحن مجاني من علبتين", "وتوصيل 1 إلى 5 أيام"),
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
<img class="hero-img" src="img/g-black-bench.webp" alt="رجل بثوب أبيض يلبس شراب دودوليزا الأسود">
<div class="hero-shade"></div>
<div class="wrap hero-in">
<h1>لأن قدمك تستاهل، صمّمنا لك شراب <mark class="hl">مصمَّم خصيصًا</mark> لراحتها</h1>
<p class="lead">بامبو يتنفس، وحافة واسعة ما تضغط على الساق، وخياطة ناعمة عند الأصابع. راحة تحسها من أول لبسة، ولآخر اليوم.</p>
<div class="ctas hero-ctas"><a class="btn btn-light cta-main" href="collection-diabetic.html">{icon("check",18)}شراب مرضى السكري، اطلبه الآن</a><a class="btn btn-outline-light" href="collection-best.html">الأكثر مبيعًا</a><a class="btn btn-outline-light" href="collection-classic.html">الكلاسيك</a></div>
<p class="hero-note">{icon("check",16)}5 أزواج في العلبة · الدفع عند الاستلام · الشحن مجاني من علبتين</p>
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
    feats = "".join(f'<li>{icon(i,22)}<span><b>{a}</b><small>{b}</small></span></li>' for i, a, b in p["features"])
    addons = "".join(f'''<label class="addon"><input type="checkbox" data-addon-pick="{a["id"]}"><span class="ai">{icon(a["icon"],26)}</span><span class="at"><b>{a["name"]}</b><small>{a["note"]}</small></span><span class="ap">+{a["price"]} ر.س</span></label>''' for a in ADDONS)
    rating = (f'<a class="rate" href="#reviews"><span class="stars">★★★★★</span><b>{p["rating"]}</b><span>تقييمات العملاء</span></a>' if p["rating"] else '<p class="rate">' + badge("جديد", "line") + ' كن أول من يقيّم بعد الاستلام</p>')
    other = {"diabetic": PRODUCTS[1], "classic": PRODUCTS[0], "youth": PRODUCTS[1]}[p["id"]]
    forwho = {
        "diabetic": [("لمرضى السكري", "قدم حساسة تحتاج حافة ما تضغط وخياطة ناعمة."), ("لكبار السن", "لبس سهل بدون شد، حتى مع صعوبة الانحناء."), ("للوقفة الطويلة", "دوام طويل أو مشي كثير، والقدم تحتاج تتنفس."), ("هدية للأهل", "علبة مرتبة تقدر تهديها للوالد أو الوالدة.")],
        "classic": [("الدوام", "من الصبح للمغرب مع الحذاء الرسمي."), ("المسجد والمجلس", "تخلع الحذاء وأنت مطمّن."), ("السفر", "ساعات طيران وجلوس طويل."), ("المشي اليومي", "نسيج يمتص الرطوبة.")],
        "youth": [("الجامعة والمدرسة", "يوم كامل بالكوتشي وقدم ناشفة."), ("الجيم والمشي", "يمتص العرق ويقلل الريحة بعد التمرين."), ("الطلعات", "قصير ما يبان مع البنطلون."), ("هدية للأخ أو الأخت", "علبة ألوان تناسب كل يوم.")],
    }[p["id"]]
    fw = "".join(f'<div><b>{a}</b><span>{b}</span></div>' for a, b in forwho)
    size = "شباب من 40 إلى 45، وبنات من 36 إلى 40 (يحتاج تأكيد من المصنع). قصير أو متوسط." if p["id"] == "youth" else "رجالي من 40 إلى 45، ونسائي من 36 إلى 40 (يحتاج تأكيد من المصنع). طويل أو متوسط."
    cross = product_card(other, other["genders"][0], "black") + product_card(other, other["genders"][0], "white") + product_card(p, p["genders"][1], "white") + product_card(p, p["genders"][0], "navy")
    gbadge = badge(p["badge"]) if p["badge"] == "الأكثر مبيعًا" else badge(p["badge"], "line")
    body = f'''<div class="wrap"><nav class="crumb" aria-label="مسار الصفحة"><a href="index.html">الرئيسية</a><span>/</span><a href="collection-{p["id"]}.html">{p["line"]}</a></nav>
<div class="pdp" id="pdp" data-product="{p["id"]}">
<div class="gallery" data-section="pdp-gallery"><div class="gmain"><img id="g-main" src="{p["images"][0]["src"]}" alt="{p["name"]}">{gbadge}</div><div class="thumbs" id="g-thumbs">{thumbs}</div></div>
<div class="buy">
<div data-section="pdp-title"><div class="name-row"><h1>{p.get("name_html", p["name"])}</h1><div class="price-now" id="pdp-price">{sar(BOX_PRICE)}</div></div>
<p class="vat">شامل الضريبة، علبة فيها 5 أزواج</p>{rating}</div>
<ul class="pfeats" data-section="pdp-features">{feats}</ul>
<div data-section="pdp-buybox">
<div class="opt-label">اللون<b id="sel-color"></b></div><div class="color-photos" id="color-photos"></div>
<div class="opt-label">المقاس</div><div class="seg" id="seg-gender"></div>
<div class="opt-label">الطول</div><div class="seg" id="seg-length"></div>
<div class="opt-label">عدد العلب<small id="pairs-note"></small></div>
<div class="qty-row"><div class="qty" role="group" aria-label="عدد العلب"><button type="button" id="q-plus" aria-label="زيادة">+</button><output id="q-val">1</output><button type="button" id="q-minus" aria-label="نقص">−</button></div><p class="ship-hint" id="ship-hint"></p></div>
<div class="opt-label">منتجات تكمّل راحتك<small>اللي تختاره ينضاف لطلبك</small></div><div class="addons">{addons}</div>
<button class="btn btn-primary btn-block btn-order" data-buy>اطلب الآن<span class="js-btn-total"></span></button>
<button class="btn btn-ghost btn-block" data-add>أضف للسلة</button>
<p class="inst">أو قسّطها على 4 دفعات بـ <b id="pdp-inst"></b> مع تابي أو تمارا</p>
<a class="gift-row" href="#">{icon("gift",22)}<span><b>أرسلها هدية</b><small>نغلّفها ونوصلها باسمك لمن تحب</small></span></a>
<ul class="assure"><li>{icon("cod",18)}الدفع عند الاستلام</li><li>{icon("truck",18)}توصيل 1 إلى 5 أيام</li><li>{icon("swap",18)}استبدال خلال 14 يوم</li><li>{icon("chat",18)}نأكد طلبك على واتساب</li></ul>
</div></div></div>
<section class="sec" data-section="pdp-forwho">{section_head("لمين هذا الشراب؟")}<div class="forwho">{fw}</div></section>
<section class="narrow acc" data-section="pdp-details">
<details open><summary>الخامة والتصميم</summary><p>ألياف بامبو مع خيوط الفضة داخل النسيج، وحافة واسعة بدون أستك ضاغط، وخياطة ناعمة عند الأصابع. (نسبة الخامة تحتاج تأكيد من المصنع: المكتوب في المتجر الحالي مجموعه 102%.)</p></details>
<details><summary>المقاس</summary><p>{size}</p></details>
<details><summary>العناية</summary><p>غسيل بماء بارد أو فاتر حتى 30 درجة، وتجفيف بالهواء، وبدون مبيض أو منعم.</p></details>
<details><summary>الشحن والاستبدال</summary><p>توصيل خلال 1 إلى 5 أيام عمل لكل مدن المملكة. الشحن {SHIPPING} ر.س للعلبة الواحدة، ومجاني من علبتين. استبدال خلال 14 يوم للعلبة بحالتها.</p></details>
</section>
<section class="sec" data-section="pdp-retention"><div class="remind"><div><h2>نذكّرك تجدد شراباتك كل 3 شهور</h2><p>الشراب اليومي يتعب مع الغسيل. فعّل التذكير على واتساب، ونرسل لك رسالة وقت التجديد.</p></div><a class="btn btn-light" href="#">فعّل التذكير على واتساب</a></div></section>
</div>
{reviews_block()}
<section class="sec" data-section="pdp-cross"><div class="wrap">{section_head("يكمّل طلبك", "علبة لكل فرد في البيت، والشحن مجاني من علبتين.")}<div class="grid">{cross}</div></div></section>
{faq_block()}
<div class="sticky-buy" data-section="pdp-sticky"><div class="sp"><b class="js-sticky-price"></b><small class="js-sticky-sub"></small></div><button class="btn btn-primary" data-buy>اطلب الآن</button></div>'''
    page(p["page"], f'{p["name"]} | دودوليزا', p["one"], body, sticky=True)

# ---------------- checkout / thank you ----------------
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
<button type="button" class="pm" data-pay="card">{icon("card",20)}<span>Apple Pay أو مدى أو بطاقة</span><em>وفّر {ONLINE_DISCOUNT} ر.س</em></button>
<button type="button" class="pm" data-pay="tamara">{icon("card",20)}<span>قسّطها مع تابي أو تمارا</span><em>وفّر {ONLINE_DISCOUNT} ر.س</em></button>
<button type="button" class="pm" data-pay="cod">{icon("cod",20)}<span>الدفع عند الاستلام</span></button>
</div>
<button class="btn btn-primary btn-block btn-order" id="co-btn">تأكيد الطلب</button>
<p class="note">في نسخة المعاينة ما يُخصم أي مبلغ. نأكد طلبك على واتساب قبل الشحن.</p>
</form></div>
<aside class="co-side"><div class="panel" data-section="co-summary"><h2>ملخص طلبك</h2><div id="co-lines"></div>
<button type="button" class="more-box" id="co-more" hidden>{icon("truck",22)}<span><b>أضف علبة ثانية بنفس الموديل</b><small>+{BOX_PRICE} ر.س، والشحن يصير مجاني فتوفّر {SHIPPING} ر.س</small></span></button>
<label class="bump" data-section="co-bump"><input type="checkbox" id="bump"><span class="ai">{icon(bag["icon"],24)}</span><span><b>أضف {bag["name"]}</b><small>{bag["why"]} +{bag["price"]} ر.س</small></span></label>
<div class="sum-line"><span>المجموع</span><span id="co-sub"></span></div>
<div class="sum-line"><span>الشحن</span><span id="co-ship"></span></div>
<div class="sum-line" id="co-disc-row"><span>خصم الدفع أونلاين</span><span id="co-disc"></span></div>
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
    build_thanks()
    print("built")

if __name__ == "__main__":
    main()
