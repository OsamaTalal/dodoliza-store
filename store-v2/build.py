#!/usr/bin/env python3
"""Builds the Dodoliza store v2 preview (static HTML). Run: python3 build.py
Edit PRODUCTS / PACKS / ADDONS / prices below, then rebuild.
All prices here are PROPOSALS for testing, not the client's approved prices."""
import json, os, shutil

ROOT = os.path.dirname(os.path.abspath(__file__))
SRC_IMG = os.path.join(ROOT, '..', 'landing', 'site', 'img')
OUT_IMG = os.path.join(ROOT, 'img')

# ---------------- pricing (proposal) ----------------
PACKS = [
    {"boxes": 1, "pairs": 5,  "price": 119, "label": "علبة التجربة",   "badge": "",            "perks": ["5 أزواج بنفس اللون والطول", "شحن 25 ر.س"]},
    {"boxes": 2, "pairs": 10, "price": 179, "label": "باقة الأسبوعين", "badge": "الأكثر طلبًا", "perks": ["زوج نظيف لكل يوم لأسبوعين", "شحن مجاني", "تقدر تضيف ألوان ثانية من السلة"]},
    {"boxes": 4, "pairs": 20, "price": 319, "label": "باقة العائلة",   "badge": "أفضل قيمة",    "perks": ["تكفي شهر كامل أو تتوزع على العائلة", "شحن مجاني", "وفّر 157 ر.س مقابل 4 علب منفصلة"]},
]
SHIPPING = 25
BOXW = {1: "علبة واحدة", 2: "علبتان", 4: "4 علب"}
PAIRW = {5: "5 أزواج", 10: "10 أزواج", 20: "20 زوجًا"}
FREE_SHIPPING = 179
ONLINE_DISCOUNT = 10
CROSS = {"title": "علبة كلاسيك لشخص في البيت", "text": "5 أزواج بـ 79 ر.س بدل 119، مع هذا الطلب فقط", "price": 79, "img": "img/g-colors.webp"}
BUMP  = {"title": "أضف علبة ثانية بسعر خاص", "text": "5 أزواج إضافية بـ 79 ر.س بدل 119. تنضاف لنفس الشحنة.", "price": 79, "img": "img/card-box-1.webp"}
TY_OFFER = {"title": "علبة إضافية بـ 69 ر.س قبل ما نشحن", "price": 69}

COLORS = [
    {"id": "black", "name": "أسود", "hex": "#1d1d1d"},
    {"id": "white", "name": "أبيض", "hex": "#f4f4f2"},
    {"id": "grey",  "name": "رمادي", "hex": "#9a9c9b"},
    {"id": "navy",  "name": "كحلي", "hex": "#1f2a44"},
]

def imgs(*pairs):
    return [{"src": f"img/{f}", "note": n} for f, n in pairs]

PRODUCTS = [
    {"id": "diabetic", "page": "product-diabetic.html", "line": "السكري",
     "name": "شراب البامبو لمرضى السكري بنانو الفضة", "short": "شراب السكري",
     "one": "حافة واسعة ما تضغط على الساق، خياطة ناعمة عند الأصابع، ونسيج بامبو يتنفس طول اليوم.",
     "badge": "الأكثر مبيعًا", "rating": "4.9", "genders": ["رجالي", "نسائي"], "colors": COLORS, "lengths": ["طويل", "متوسط"],
     "images": imgs(("g-black-bench.webp", "حافة واسعة ما تترك علامة"), ("card-black-1.webp", "تتمدد بسهولة وتلبسها بدون شد"),
                    ("g-grey-stretch.webp", "لبس سهل حتى مع صعوبة الانحناء"), ("fabric.webp", "خيوط فضة داخل النسيج"),
                    ("g-navy-sofa.webp", "مريح للبيت والمجلس"), ("card-box-1.webp", "5 أزواج في كل علبة"), ("g-colors.webp", "4 ألوان")),
     "features": [("cuff", "حافة واسعة", "ما تضغط ولا تعلّم"), ("seam", "خياطة ناعمة", "بدون حواف عند الأصابع"), ("leaf", "ألياف بامبو", "تتنفس وتمتص الرطوبة"), ("spark", "نانو الفضة", "ريحة أقل طول اليوم"), ("size", "رجالي ونسائي", "مقاسان")],
     },
    {"id": "classic", "page": "product-classic.html", "line": "الكلاسيك",
     "name": "شراب البامبو الكلاسيك بنانو الفضة", "short": "شراب الكلاسيك",
     "one": "للدوام والمجلس والمسجد: ناعم، يتنفس، وريحته أقل حتى بعد يوم طويل.",
     "badge": "جديد", "rating": "4.9", "genders": ["رجالي", "نسائي"], "colors": COLORS, "lengths": ["طويل", "متوسط"],
     "images": imgs(("g-black-stand.webp", "يناسب الثوب والحذاء الرسمي"), ("g-colors.webp", "4 ألوان"), ("card-black-2.webp", "نعومة البامبو"),
                    ("fabric.webp", "خيوط فضة داخل النسيج"), ("card-white-2.webp", "أبيض للثوب"), ("box-open.webp", "5 أزواج في كل علبة")),
     "features": [("leaf", "ألياف بامبو", "أنعم من القطن"), ("spark", "نانو الفضة", "ريحة أقل"), ("drop", "يمتص الرطوبة", "قدم ناشفة"), ("wind", "يتنفس", "مناسب للحر"), ("size", "رجالي ونسائي", "مقاسان")],
     },
    {"id": "youth", "page": "product-youth.html", "line": "الشبابي",
     "name": "شراب البامبو الشبابي القصير بنانو الفضة", "short": "الشبابي القصير",
     "one": "قصير وخفيف للجامعة والجيم والكوتشي: يمتص العرق، ويتنفس، وريحته أقل بعد التمرين.",
     "badge": "جديد", "rating": None, "genders": ["شباب", "بنات"], "colors": COLORS, "lengths": ["قصير", "متوسط"],
     "images": imgs(("g-black-stand.webp", "قصير يناسب الكوتشي"), ("card-white-2.webp", "أبيض للجيم والجامعة"), ("g-colors.webp", "4 ألوان"),
                    ("fabric.webp", "خيوط فضة داخل النسيج"), ("box-open.webp", "5 أزواج في كل علبة")),
     "features": [("wind", "خفيف ويتنفس", "للتمرين والمشي"), ("drop", "يمتص العرق", "قدم ناشفة"), ("spark", "نانو الفضة", "ريحة أقل بعد الجيم"), ("leaf", "ألياف بامبو", "ناعم على البشرة"), ("size", "مقاسان", "شباب وبنات")],
     },
]

VIMG = {  # photo per line and color; the youth and women photos are placeholders until the client shoots them
    "diabetic": {"black": "card-black-1.webp", "white": "card-white-1.webp", "grey": "g-grey-stretch.webp", "navy": "g-navy-sofa.webp"},
    "classic":  {"black": "card-black-2.webp", "white": "card-white-2.webp", "grey": "g-grey-stretch.webp", "navy": "g-navy-sofa.webp"},
    "youth":    {"black": "g-black-stand.webp", "white": "box-white.webp", "grey": "g-grey-stretch.webp", "navy": "g-navy-sofa.webp"},
}
CATS = [
    {"id": "best", "page": "collection-best.html", "name": "الأكثر مبيعًا", "img": "card-box-1.webp", "sub": "اختيارات عملائنا"},
    {"id": "diabetic", "page": "collection-diabetic.html", "name": "مرضى السكري", "img": "g-black-bench.webp", "sub": "رجالي ونسائي"},
    {"id": "classic", "page": "collection-classic.html", "name": "الكلاسيك", "img": "card-black-2.webp", "sub": "رجالي ونسائي"},
    {"id": "youth", "page": "collection-youth.html", "name": "الشبابي", "img": "g-black-stand.webp", "sub": "شباب وبنات"},
]
# Ranking for the best-sellers page. Placeholder order: replace with the real top variants from WooCommerce orders.
BEST = [("diabetic", "رجالي", "black"), ("classic", "رجالي", "white"), ("diabetic", "نسائي", "white"), ("classic", "رجالي", "black"),
        ("diabetic", "رجالي", "navy"), ("youth", "شباب", "black"), ("classic", "نسائي", "grey"), ("youth", "بنات", "white")]

# Proposed add-ons. None of these is in the client's socks catalog today; each needs a supplier and a decision.
ADDONS = [
    {"id": "cream", "name": "كريم ترطيب للقدم الجافة", "note": "مقترح: يحتاج مورد", "price": 49, "icon": "drop", "why": "القدم الجافة تتشقق، والترطيب اليومي جزء من روتين العناية."},
    {"id": "bag",   "name": "كيس غسيل شبكي للشرابات", "note": "مقترح: يحتاج مورد", "price": 19, "icon": "bag",  "why": "يحافظ على نعومة البامبو ويمنع ضياع الأزواج في الغسالة."},
    {"id": "slipper","name": "شبشب بيت ناعم بنعل طري", "note": "مقترح: يحتاج مورد", "price": 89, "icon": "home", "why": "يكمل راحة الشراب داخل البيت ويحمي القدم من الأرض الباردة."},
]

REVIEWS = [  # copied from the client's live pages (socks.dodoliza.com and the product page on dodoliza.com); confirm before publishing
    ("Yaser Alharby", "والله أكون من الظالمين لو قلت سيء، بالله إنها ممتازة جدًا وراح أكرر عملية الشراء بإذن الله."),
    ("سلطان خالد", "ولا كأنك لابس شراب، احساس رائع فعلًا ممتاز."),
    ("نوف", "رائع، ثاني مره اطلبه وارشحو للجميع."),
    ("شوق الغامدي", "رهييييب بصراحة، فكرة البامبو عجبتني و الشراب مريح جدا."),
    ("Khadega Abdullah", "كنت متخوفة من التجربة كأول مرة أطلب أونلاين لكن ما ندمت. خامة رائعة وسرعة وسهولة في التوصيل."),
    ("عميل موثّق", "الحمدلله المنتجات ولا غلطة، والخامة قوية جدًا وتتمدد بشكل جيد."),
]

FAQ = [
    ("هل الشراب مناسب لمرضى السكري؟", "مصمم لراحة القدم الحساسة: حافة واسعة ما تضغط على الساق، وخياطة ناعمة عند الأصابع، ونسيج يتنفس. هو شراب للراحة اليومية وليس منتجًا علاجيًا، ولو عندك جرح أو التهاب في القدم راجع طبيبك."),
    ("وش المقاس؟", "رجالي من 40 إلى 45، ونسائي من 36 إلى 40، والحافة الواسعة تتمدد بدون ما تضغط. (مقاس النسائي يحتاج تأكيد من المصنع.)"),
    ("كم زوج في العلبة؟", "كل علبة فيها 5 أزواج بنفس اللون والطول. في الباقات تقدر تختار لون وطول كل علبة."),
    ("هل يخسر خصائصه بعد الغسيل؟", "خيوط الفضة داخل النسيج نفسه وليست طبقة على السطح. اغسله بماء بارد أو فاتر وجففه بالهواء، وتجنب المبيض والمنعم."),
    ("كيف أدفع؟", "Apple Pay ومدى والبطاقات وتمارا وتابي، أو الدفع عند الاستلام. الدفع أونلاين يوفر لك 10 ر.س."),
    ("متى يوصل طلبي؟", "من 1 إلى 5 أيام عمل لكل مدن المملكة، ونأكد طلبك على واتساب قبل الشحن."),
    ("لو المقاس أو الإحساس ما ناسبني؟", "نستبدل لك العلبة خلال 14 يوم من الاستلام إذا كانت بحالتها. (مقترح: يحتاج اعتماد سياسة الاستبدال)"),
]

ICONS = {
 "cuff": '<path d="M7 3h10v5c0 1-1 2-2 2H9c-1 0-2-1-2-2z"/><path d="M9 10v6a4 4 0 0 0 4 4h4"/>',
 "seam": '<path d="M4 14c3-4 13-4 16 0"/><path d="M6 12l1 2M10 10.6l.5 2.2M14 10.6l-.5 2.2M18 12l-1 2"/>',
 "leaf": '<path d="M5 19c0-8 6-14 14-14 0 8-6 14-14 14z"/><path d="M5 19L14 10"/>',
 "spark": '<path d="M12 3v4M12 17v4M3 12h4M17 12h4M6 6l2.5 2.5M15.5 15.5L18 18M18 6l-2.5 2.5M8.5 15.5L6 18"/>',
 "size": '<rect x="3" y="8" width="18" height="8" rx="2"/><path d="M7 8v3M11 8v4M15 8v3M19 8v4"/>',
 "drop": '<path d="M12 3s6 7 6 11a6 6 0 0 1-12 0c0-4 6-11 6-11z"/>',
 "wind": '<path d="M3 8h11a3 3 0 1 0-3-3M3 12h15a3 3 0 1 1-3 3M3 16h7"/>',
 "bag":  '<path d="M6 8h12l-1 12H7z"/><path d="M9 8a3 3 0 0 1 6 0"/>',
 "home": '<path d="M3 11l9-7 9 7"/><path d="M5 10v10h14V10"/>',
 "cod":  '<rect x="3" y="6" width="18" height="12" rx="2"/><circle cx="12" cy="12" r="3"/>',
 "truck":'<path d="M3 7h11v9H3zM14 10h4l3 3v3h-7"/><circle cx="7" cy="17" r="2"/><circle cx="17" cy="17" r="2"/>',
 "swap": '<path d="M4 8h14l-3-3M20 16H6l3 3"/>',
 "card": '<rect x="3" y="6" width="18" height="12" rx="2"/><path d="M3 10h18"/>',
 "chat": '<path d="M4 5h16v11H8l-4 4z"/>',
 "gift": '<rect x="3" y="9" width="18" height="11" rx="1"/><path d="M3 13h18M12 9v11M12 9c-2-4-6-4-6-1s6 1 6 1 6 2 6-1-4-3-6 1"/>',
}
def icon(name, size=28):
    return f'<svg viewBox="0 0 24 24" width="{size}" height="{size}" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[name]}</svg>'

def head(title, desc):
    return f'''<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title><meta name="description" content="{desc}"><meta name="robots" content="noindex">
<link rel="icon" href="img/logo-green.webp">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cairo:wght@400;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/store.css"></head>'''

def header():
    return f'''<div class="announce" data-section="announce">الشحن مجاني من <b>{FREE_SHIPPING} ر.س</b> · الدفع عند الاستلام · نأكد طلبك على واتساب قبل الشحن</div>
<header class="header" data-section="header"><div class="wrap">
<button class="icon-btn menu-btn" aria-label="القائمة"><svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 7h16M4 12h16M4 17h16"/></svg></button>
<a class="logo" href="index.html" aria-label="دودوليزا"><img src="img/logo-green.webp" alt="دودوليزا Bamboo Socks"></a>
<nav class="nav"><a href="collection-best.html">الأكثر مبيعًا</a><a href="collection-diabetic.html">مرضى السكري</a><a href="collection-classic.html">الكلاسيك</a><a href="collection-youth.html">الشبابي</a><a href="index.html#packs">الباقات</a></nav>
<button class="icon-btn" data-open-cart aria-label="السلة">{icon("bag",24)}<span class="cart-count">0</span></button>
</div></header>'''

def drawer():
    return '''<div class="overlay" id="overlay"></div><aside class="drawer" id="drawer" aria-label="سلة التسوق">
<div class="dh">سلتك <button class="icon-btn" id="drawer-close" aria-label="إغلاق">✕</button></div>
<div class="db" id="drawer-body"></div>
<div class="df"><div class="sum-line total"><span>الإجمالي</span><span id="drawer-total">0</span></div>
<a class="btn btn-primary btn-block" href="checkout.html">إتمام الطلب</a>
<p class="note">ادفع عند الاستلام أو أونلاين ووفّر 10 ر.س</p></div></aside>'''

def footer():
    return f'''<footer class="footer" data-section="footer"><div class="wrap"><div class="cols">
<div><img src="img/logo-white.webp" alt="دودوليزا" style="height:40px"><p style="opacity:.8;margin-top:10px">شرابات بامبو بنانو الفضة، مصممة لراحة يومك الطويل. متجر سعودي مسجل.</p>
<div class="pays"><img src="img/pay-applepay.webp" alt="Apple Pay"><img src="img/pay-visa.webp" alt="Visa"><img src="img/pay-mastercard.webp" alt="Mastercard"></div></div>
<div><h4>تسوّق</h4><a href="collection-best.html">الأكثر مبيعًا</a><a href="collection-diabetic.html">مرضى السكري</a><a href="collection-classic.html">الكلاسيك</a><a href="collection-youth.html">الشبابي</a><a href="index.html#packs">الباقات</a><a href="index.html#gift">هدية للأهل</a></div>
<div><h4>المساعدة</h4><a href="#">تتبع طلبك</a><a href="#">سياسة الشحن</a><a href="#">الاستبدال والاسترجاع</a><a href="#">الخصوصية</a></div>
<div><h4>تواصل معنا</h4><a href="#">واتساب خدمة العملاء</a><a href="#">من نحن</a><a href="index.html#faq">الأسئلة الشائعة</a></div>
</div><div class="legal"><span>© 2026 دودوليزا · الرقم الضريبي ووثيقة المركز السعودي للأعمال تظهر هنا</span><span>نسخة معاينة · الأسعار مقترحة للاختبار</span></div></div></footer>'''

def page(name, title, desc, body, sticky=False, extra_js=""):
    data = {"products": PRODUCTS, "packs": PACKS, "shipping": SHIPPING, "freeShipping": FREE_SHIPPING,
            "onlineDiscount": ONLINE_DISCOUNT, "cross": CROSS, "bump": BUMP, "addons": ADDONS, "vimg": VIMG}
    html = head(title, desc) + f'<body{" class=\"has-sticky\"" if sticky else ""}>' + header() + body + footer() + drawer()
    html += f'<script>window.DODO={json.dumps(data, ensure_ascii=False)};</script><script src="assets/store.js"></script>{extra_js}</body></html>'
    with open(os.path.join(ROOT, name), "w", encoding="utf-8") as f:
        f.write(html)

def product_card(p, img2, tag_gold=False):
    pk = PACKS[1]
    return f'''<a class="card" href="{p["page"]}"><div class="card-img"><img src="{p["images"][0]["src"]}" alt="{p["name"]}" loading="lazy"><img class="alt" src="{img2}" alt="" loading="lazy">
<span class="tag{' gold' if tag_gold else ''}">{p["badge"]}</span></div>
<span class="stars">★★★★★ <small style="color:var(--muted)">{p["rating"]}</small></span><h3>{p["name"]}</h3>
<span class="sub">{p["one"]}</span><span class="price">من {PACKS[0]["price"]} ر.س</span><small style="color:var(--muted)">{pk["label"]}: 10 أزواج بـ {pk["price"]} ر.س</small></a>'''

def variant_card(p, gender, color, rank=None):
    c = next(x for x in COLORS if x["id"] == color)
    best = (p["id"], gender, color) in BEST
    tag = f'<span class="tag gold">#{rank} الأكثر مبيعًا</span>' if rank else ('<span class="tag">الأكثر مبيعًا</span>' if best else ('<span class="tag">جديد</span>' if p["id"] == "youth" else ""))
    sw = "".join(f'<i style="background:{x["hex"]}"{" class=on" if x["id"]==color else ""}></i>' for x in COLORS)
    return f'''<a class="card" data-gender="{gender}" data-color="{color}" href="{p["page"]}?g={gender}&c={color}"><div class="card-img"><img src="img/{VIMG[p["id"]][color]}" alt="{p["short"]} {gender} {c["name"]}" loading="lazy">{tag}</div>
{f'<span class="stars">★★★★★ <small style="color:var(--muted)">{p["rating"]}</small></span>' if p["rating"] else '<span class="sub">خط جديد</span>'}<h3>{p["short"]} · {gender} · {c["name"]}</h3>
<span class="swatches">{sw}</span><span class="price">من {PACKS[0]["price"]} ر.س <small>· 10 أزواج بـ {PACKS[1]["price"]}</small></span></a>'''

def cat_tiles():
    return '<div class="cats">' + "".join(f'<a class="cat" href="{c["page"]}"><span class="ci"><img src="img/{c["img"]}" alt="" loading="lazy"></span><b>{c["name"]}</b><small>{c["sub"]}</small></a>' for c in CATS) + '</div>'

def filters(genders):
    g = "".join(f'<button class="opt" data-f="gender" data-v="{x}">{x}</button>' for x in genders)
    c = "".join(f'<button class="sw" data-f="color" data-v="{x["id"]}" style="background:{x["hex"]}" title="{x["name"]}" aria-label="{x["name"]}"></button>' for x in COLORS)
    return f'''<div class="filters" data-section="collection-filters"><div class="chips"><button class="opt on" data-f="gender" data-v="">الكل</button>{g}</div>
<div class="chips"><span class="fl">اللون</span><button class="opt on sm" data-f="color" data-v="">الكل</button>{c}</div>
<div class="cat-tabs">{"".join(f'<a href="{x["page"]}">{x["name"]}</a>' for x in CATS)}</div></div>'''

def ladder():
    out = ['<div class="ladder">']
    for pk in PACKS:
        hot = pk["boxes"] == 2
        badge = f'<span class="badge{" gold" if pk["boxes"]==4 else ""}">{pk["badge"]}</span>' if pk["badge"] else ""
        out.append(f'''<div class="rung{' hot' if hot else ''}">{badge}<h3>{pk["label"]}</h3><div class="pairs">{BOXW[pk["boxes"]]} · {PAIRW[pk["pairs"]]}</div>
<div class="big">{pk["price"]} ر.س</div><div class="pp">{pk["price"]/pk["pairs"]:.1f} ر.س للزوج</div>
<ul>{''.join(f'<li>{x}</li>' for x in pk["perks"])}</ul><a class="btn {'btn-primary' if hot else 'btn-ghost'} btn-block" href="product-diabetic.html">اختر الباقة</a></div>''')
    out.append('</div>')
    return "".join(out)

def reviews_block():
    cards = "".join(f'<div class="rv"><div class="who"><span class="av">{n[0]}</span><div>{n}<small>✓ تم الشراء</small></div></div><div class="stars" style="margin-top:8px">★★★★★</div><p>{t}</p></div>' for n, t in REVIEWS)
    return f'''<section class="sec" id="reviews" data-section="reviews" style="background:var(--sage)"><div class="wrap">
<div class="sec-head"><span class="eyebrow">تجارب حقيقية</span><h2>وش قالوا عملاء دودوليزا</h2><div class="rating-head"><span class="stars">★★★★★</span> 4.9 من 5 · تقييمات موثقة بعد الشراء</div></div>
<div class="reviews">{cards}</div></div></section>'''

def faq_block():
    items = "".join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in FAQ)
    return f'<section class="sec" id="faq" data-section="faq"><div class="wrap"><div class="sec-head"><h2>أسئلة تتكرر</h2></div><div class="faq">{items}</div></div></section>'

def trust_bar():
    t = [("cod", "الدفع عند الاستلام", "أو أونلاين ووفّر 10 ر.س"), ("card", "تمارا وتابي", "قسّطها بدون فوائد"), ("truck", "توصيل 1 إلى 5 أيام", "لكل مدن المملكة"), ("swap", "استبدال سهل", "خلال 14 يوم")]
    return '<section class="trust" data-section="trust"><div class="wrap">' + "".join(f'<div class="t">{icon(i)}<span>{a}</span><small>{b}</small></div>' for i, a, b in t) + '</div></section>'

# ---------------- pages ----------------
def build_home():
    d, c = PRODUCTS[0], PRODUCTS[1]
    body = f'''
<section class="hero" data-section="hero"><div class="hero-bg"><img src="img/hero-gen.webp" alt="شراب دودوليزا الأسود مع علبة 5 أزواج"></div>
<div class="wrap"><div class="hero-copy"><span class="eyebrow">صُنع لراحتك</span>
<h1>قدمك تستاهل شراب ما يضغط عليها</h1>
<p class="lead">مصمَّم خصيصًا لك: حافة واسعة ما تعلّم على الساق، خياطة ناعمة عند الأصابع، وبامبو يتنفس طول اليوم.</p>
<div class="ctas"><a class="btn btn-light" href="collection-diabetic.html">تسوّق شراب السكري</a><a class="btn btn-outline-light" href="collection-classic.html">تسوّق الكلاسيك</a></div>
<div class="hero-points"><span>5 أزواج في كل علبة</span><span>4 ألوان</span><span>الدفع عند الاستلام</span></div></div></div>
</section>
{trust_bar()}
<section class="sec" style="padding-bottom:10px" data-section="categories"><div class="wrap"><div class="sec-head"><h2>اختر شرابك حسب احتياجك</h2></div>{cat_tiles()}</div></section>
<section class="sec" id="best" data-section="bestsellers"><div class="wrap"><div class="sec-head"><span class="eyebrow">اختيار عملائنا</span><h2>الأكثر مبيعًا</h2><p>الموديلات اللي يطلبها عملاؤنا أكثر، وأغلبهم ياخذون باقة الأسبوعين.</p></div>
<div class="grid4">{"".join(variant_card(next(x for x in PRODUCTS if x["id"]==l), g, c, i+1) for i,(l,g,c) in enumerate(BEST[:4]))}</div>
<div style="text-align:center;margin-top:22px"><a class="btn btn-ghost" href="collection-best.html">شوف كل الأكثر مبيعًا</a></div></div></section>
<section class="sec" style="padding-top:0" data-section="collections"><div class="wrap split">
<a class="banner" href="collection-diabetic.html"><img src="img/g-black-bench.webp" alt=""><div class="in"><span class="eyebrow" style="color:var(--gold-soft)">مصمم خصيصًا لمرضى السكري</span><h3>حافة ما تضغط، لقدم تستاهل عناية أكثر</h3><p>حافة بدون أستك ضاغط، وخياطة ناعمة، ونسيج يحافظ على القدم ناشفة.</p><span class="btn btn-light">تسوّق المجموعة</span></div></a>
<a class="banner" href="collection-classic.html"><img src="img/g-black-stand.webp" alt=""><div class="in"><span class="eyebrow" style="color:var(--gold-soft)">الكلاسيك لكل يوم</span><h3>اخلع حذاءك في المجلس وأنت مطمّن</h3><p>ناعم مع الثوب والحذاء الرسمي، وريحته أقل حتى لما تخلع الحذاء.</p><span class="btn btn-light">تسوّق الكلاسيك</span></div></a>
</div></section>
<section class="sec" style="background:var(--sage)" data-section="why"><div class="wrap"><div class="sec-head"><span class="eyebrow">ليش دودوليزا</span><h2>ليش تحس بالفرق من أول يوم؟</h2></div>
<div class="features">
<div class="feat"><div class="ic">{icon("cuff")}</div><h3>حافة واسعة ما تضغط</h3><p>ما تترك خط على الساق حتى بعد ساعات من اللبس.</p></div>
<div class="feat"><div class="ic">{icon("seam")}</div><h3>خياطة ناعمة عند الأصابع</h3><p>بدون حواف بارزة تحتك بالقدم الحساسة.</p></div>
<div class="feat"><div class="ic">{icon("leaf")}</div><h3>ألياف بامبو</h3><p>أنعم من القطن، تمتص الرطوبة وتخلي القدم ناشفة.</p></div>
<div class="feat"><div class="ic">{icon("spark")}</div><h3>خيوط نانو الفضة</h3><p>داخل النسيج نفسه، تقلل الريحة طول اليوم.</p></div>
<div class="feat"><div class="ic">{icon("wind")}</div><h3>يتنفس في الحر</h3><p>مناسب لصيف المملكة والمشاوير الطويلة.</p></div>
<div class="feat"><div class="ic">{icon("size")}</div><h3>مقاسات تناسب الكل</h3><p>رجالي ونسائي وشبابي، بدون ما يشد.</p></div>
</div></div></section>
<section class="sec" data-section="compare"><div class="wrap"><div class="sec-head"><h2>الشراب العادي يضغط ويعلّم… دودوليزا لا</h2></div>
<div class="compare"><table><thead><tr><th></th><th>دودوليزا</th><th>قطن عادي</th></tr></thead><tbody>
<tr><td>الخامة</td><td>بامبو مع نانو الفضة</td><td>قطن</td></tr><tr><td>الحافة</td><td>واسعة وما تضغط</td><td>أستك يشد ويعلّم</td></tr>
<tr><td>الرطوبة</td><td>يسحبها ويجف بسرعة</td><td>يحتفظ بها</td></tr><tr><td>الريحة</td><td>أقل طول اليوم</td><td>تبان مع العرق</td></tr><tr><td>الخياطة</td><td>ناعمة بدون حواف</td><td>بارزة عند الأصابع</td></tr>
</tbody></table></div></div></section>
<section class="sec" id="packs" style="background:var(--sage)" data-section="pricing"><div class="wrap"><div class="sec-head"><span class="eyebrow">اختر على قد احتياجك</span><h2>اطلب مرة، وارتاح شهر كامل</h2><p>زوج نظيف لكل يوم بدل ما تغسل كل ليلة، وكل ما زادت العلب قلّ سعر الزوج.</p></div>
{ladder()}</div></section>
{reviews_block()}
<section class="sec" id="gift" data-section="gift"><div class="wrap"><div class="gift"><div class="in"><span class="eyebrow" style="color:var(--gold-soft)">هدية تفرق</span><h2>اهتمامك براحة أهلك يبان في التفاصيل</h2>
<p>علبة مرتبة فيها 5 أزواج، تقدر تهديها للوالد أو الوالدة. اختر باقة العائلة ووزّع العلب بالألوان اللي تناسب كل واحد.</p>
<a class="btn btn-light" href="product-diabetic.html">جهّز الهدية</a></div><img src="img/g-gift-box.webp" alt="علبة دودوليزا الهدية"></div></div></section>
{faq_block()}'''
    page("index.html", "دودوليزا | شرابات بامبو بنانو الفضة", "شرابات بامبو بنانو الفضة بحافة واسعة ما تضغط. شراب السكري والكلاسيك. الدفع عند الاستلام.", body)

def build_collection(fname, title, lead, cards, genders, cur):
    tabs = "".join(f'<a class="{"on" if x["id"]==cur else ""}" href="{x["page"]}">{x["name"]}</a>' for x in CATS)
    body = f'''<section class="col-hero" data-section="collection-hero"><div class="wrap"><div class="cat-tabs top">{tabs}</div><h1>{title}</h1><p>{lead}</p>
{filters(genders).replace('<div class="cat-tabs">'+"".join(f'<a href="{x["page"]}">{x["name"]}</a>' for x in CATS)+'</div>','')}</div></section>
<section class="sec" data-section="collection-grid"><div class="wrap"><p class="count" id="f-count"></p><div class="grid4" id="f-grid">{cards}</div></div></section>
<section class="sec" style="background:var(--sage)" data-section="collection-packs"><div class="wrap"><div class="sec-head"><h2>وفّر مع الباقات</h2><p>تقدر تخلط علب من أكثر من فئة في باقة العائلة.</p></div>{ladder()}</div></section>'''
    page(fname, f"{title} | دودوليزا", lead, body)

def build_product(p):
    thumbs = "".join(f'<button data-src="{im["src"]}" data-note="{im["note"]}"><img src="{im["src"]}" alt="{im["note"]}"></button>' for im in p["images"])
    feats = "".join(f'<div>{icon(i,30)}<span>{a}</span><small style="color:var(--muted);font-weight:500">{b}</small></div>' for i, a, b in p["features"])
    packs = ""
    for pk in PACKS:
        badge = f'<span class="badge{" gold" if pk["boxes"]==4 else ""}">{pk["badge"]}</span>' if pk["badge"] else ""
        packs += f'''<button type="button" class="pack" data-boxes="{pk["boxes"]}">{badge}<b>{BOXW[pk["boxes"]]}</b><span class="meta">{PAIRW[pk["pairs"]]}</span><span class="p">{pk["price"]} ر.س</span><small>{pk["price"]/pk["pairs"]:.1f} للزوج</small></button>'''
    addons = "".join(f'''<label class="addon"><input type="checkbox" data-addon-pick="{a["id"]}"><span class="ai">{icon(a["icon"],30)}</span><b>{a["name"]}</b><span class="ap">+ {a["price"]} ر.س</span><small>{a["note"]}</small></label>''' for a in ADDONS)
    rating = (f'<div class="rate"><span class="stars">★★★★★</span><b>{p["rating"]}</b><a href="#reviews">تقييمات العملاء</a></div>' if p["rating"] else '<div class="rate"><span class="tag" style="position:static">جديد</span> كن أول من يقيّم بعد الاستلام</div>')
    other = {"diabetic": PRODUCTS[1], "classic": PRODUCTS[0], "youth": PRODUCTS[1]}[p["id"]]
    forwho = ('<div><b>لمرضى السكري</b><span>قدم حساسة تحتاج حافة ما تضغط وخياطة ناعمة.</span></div><div><b>لكبار السن</b><span>لبس سهل بدون شد، حتى مع صعوبة الانحناء.</span></div>'
              '<div><b>للوقفة الطويلة</b><span>دوام طويل أو مشي كثير، والقدم تحتاج تتنفس.</span></div><div><b>هدية للأهل</b><span>علبة مرتبة تقدر تهديها للوالد أو الوالدة.</span></div>') if p["id"] == "diabetic" else (
              '<div><b>الدوام</b><span>من الصبح للمغرب مع الحذاء الرسمي.</span></div><div><b>المسجد والمجلس</b><span>تخلع الحذاء وأنت مطمّن.</span></div>'
              '<div><b>السفر</b><span>ساعات طيران وجلوس طويل.</span></div><div><b>الرياضة الخفيفة</b><span>مشي يومي ونسيج يمتص الرطوبة.</span></div>')
    if p["id"] == "youth":
        forwho = ('<div><b>الجامعة والمدرسة</b><span>يوم كامل بالكوتشي وقدم ناشفة.</span></div><div><b>الجيم والمشي</b><span>يمتص العرق ويقلل الريحة بعد التمرين.</span></div>'
                  '<div><b>الطلعات</b><span>قصير ما يبان مع البنطلون والجينز.</span></div><div><b>هدية للأخ أو الأخت</b><span>علبة ألوان تناسب كل يوم.</span></div>')
    body = f'''<div class="wrap"><div class="crumb"><a href="index.html">الرئيسية</a> / <a href="collection-{p["id"]}.html">{p["line"]}</a> / {p["short"]}</div>
<div class="pdp" id="pdp" data-product="{p["id"]}">
<div class="gallery" data-section="pdp-gallery"><div class="main"><img id="g-main" src="{p["images"][0]["src"]}" alt="{p["name"]}"><span class="tag" style="top:14px;right:14px">{p["badge"]}</span><span class="callout" id="g-callout"></span></div><div class="thumbs" id="g-thumbs">{thumbs}</div></div>
<div class="buy">
<div data-section="pdp-title"><div class="name-row"><h1>{p["name"]}</h1><div class="price-now"><b id="pdp-total"></b></div></div>
<div class="vat">شامل الضريبة · <span id="pdp-pp"></span></div>
{rating}
<p class="one">{p["one"]}</p></div>
<div class="icons-row" data-section="pdp-features">{feats}</div>
<div data-section="pdp-buybox">
<div class="label">اللون: <b id="sel-color"></b></div><div class="color-photos" id="color-photos"></div>
<div class="label">المقاس</div><div class="seg" id="seg-gender"></div>
<div class="label">الطول</div><div class="seg" id="seg-length"></div>
<div class="label">الكمية <small>كل علبة 5 أزواج</small></div><div class="pack-tiles">{packs}</div>
<div class="label">منتجات تكمّل راحتك <small>اللي تختاره ينضاف لطلبك</small></div><div class="addon-row">{addons}</div>
<button class="btn btn-primary btn-block btn-order" data-buy>اطلب الآن · <span class="js-btn-total"></span></button>
<button class="btn btn-ghost btn-block" data-add style="margin-top:8px">أضف للسلة</button>
<div class="inst">أو قسّطها على 4 دفعات بـ <b id="pdp-inst"></b> مع تمارا أو تابي، بدون فوائد</div>
<a class="gift-row" href="#">{icon("gift",22)}<span><b>أرسلها هدية</b><small>نغلّفها ونوصلها باسمك لمن تحب</small></span><span>‹</span></a>
<div class="assure"><div>{icon("cod",18)} الدفع عند الاستلام</div><div>{icon("truck",18)} توصيل 1 إلى 5 أيام</div><div>{icon("swap",18)} استبدال خلال 14 يوم</div><div>{icon("card",18)} أونلاين ووفّر 10 ر.س</div></div>
</div>
</div></div>
<section class="sec" data-section="pdp-forwho"><div class="sec-head"><h2>لمين هذا الشراب؟</h2></div><div class="forwho">{forwho}</div></section>
<section data-section="pdp-details" class="acc" style="max-width:780px;margin:0 auto">
<details open><summary>الخامة والتصميم</summary><p>ألياف بامبو مع خيوط نانو الفضة داخل النسيج، وحافة واسعة بدون أستك ضاغط، وخياطة ناعمة عند الأصابع. (تحتاج نسبة الخامة الصحيحة من المصنع: المكتوب حاليًا في المتجر مجموعه 102%.)</p></details>
<details><summary>المقاس</summary><p>{"مقاسان: شباب من 40 إلى 45، وبنات من 36 إلى 40 (يحتاج تأكيد من المصنع). متوفر قصير ومتوسط." if p["id"]=="youth" else "رجالي من 40 إلى 45، ونسائي من 36 إلى 40 (يحتاج تأكيد من المصنع). متوفر طويل ومتوسط."}</p></details>
<details><summary>العناية</summary><ul><li>غسيل بماء بارد أو فاتر حتى 30 درجة</li><li>تجفيف بالهواء</li><li>بدون مبيض أو منعم</li></ul></details>
<details><summary>الشحن والاستبدال</summary><p>توصيل خلال 1 إلى 5 أيام عمل لكل مدن المملكة. الشحن مجاني من {FREE_SHIPPING} ر.س. استبدال خلال 14 يوم للعلبة بحالتها.</p></details>
</section>
<section class="sec" data-section="pdp-retention"><div class="gift" style="grid-template-columns:1fr"><div class="in" style="text-align:center">
<span class="eyebrow" style="color:var(--gold-soft)">لا تشيل هم التجديد</span><h2>نذكّرك تجدد شراباتك كل 3 شهور</h2>
<p>الشراب اليومي يتعب مع الغسيل. فعّل التذكير على واتساب، ونرسل لك عرض العملاء الحاليين وقت التجديد.</p>
<a class="btn btn-light" href="#">فعّل التذكير على واتساب</a></div></div></section>
</div>
{reviews_block()}
<section class="sec" data-section="pdp-cross"><div class="wrap"><div class="sec-head"><h2>كمّل للعائلة</h2><p>تقدر تخلط علب {other["line"]} مع طلبك في باقة العائلة.</p></div>
<div class="grid4">{variant_card(other, other["genders"][0], "black")}{variant_card(other, other["genders"][0], "white")}{variant_card(p, p["genders"][1], "white")}{variant_card(p, p["genders"][1], "grey")}</div></div></section>
{faq_block()}
<div class="sticky-buy"><div class="sp js-sticky-price"></div><button class="btn btn-primary" data-buy>اشترِ الآن</button></div>'''
    page(p["page"], f'{p["name"]} | دودوليزا', p["one"], body, sticky=True)

def build_checkout():
    cities = ["الرياض", "جدة", "مكة المكرمة", "المدينة المنورة", "الدمام", "الخبر", "الطائف", "تبوك", "بريدة", "أبها", "خميس مشيط", "حائل", "جازان", "نجران", "الأحساء", "مدينة أخرى"]
    body = f'''<div class="wrap"><div class="co" id="checkout">
<div><h1 data-section="co-title">إتمام الطلب</h1><p style="color:var(--muted);margin-top:4px">صفحة واحدة. خمس خانات بس.</p>
<form id="co-form" class="panel" novalidate data-section="co-form" style="margin-top:14px">
<h2>بيانات التوصيل</h2>
<label class="field">الاسم الكامل<input required name="name" autocomplete="name" placeholder="مثال: عبدالله محمد"></label>
<label class="field">رقم الجوال<div class="phone"><span>+966</span><input required name="phone" inputmode="numeric" pattern="5[0-9]{{8}}" placeholder="5XXXXXXXX" autocomplete="tel-national"></div><small>نرسل لك تأكيد الطلب على واتساب</small></label>
<div class="row2"><label class="field">المدينة<select required name="city"><option value="">اختر المدينة</option>{"".join(f"<option>{c}</option>" for c in cities)}</select></label>
<label class="field">الحي<input required name="district" placeholder="مثال: الملقا"></label></div>
<label class="field">العنوان المختصر أو وصف الموقع<input name="address" placeholder="الرمز الوطني المختصر مثل RRRD2929 أو اسم الشارع"><small>اختياري، يسرّع التوصيل</small></label>
<h2 style="margin-top:8px" data-section="co-payment">طريقة الدفع</h2>
<div class="paym">
<div class="pm" data-pay="card">{icon("card",20)} Apple Pay أو مدى أو بطاقة<span class="save">وفّر 10 ر.س</span></div>
<div class="pm" data-pay="tamara">{icon("card",20)} قسّطها مع تمارا أو تابي<span class="save">وفّر 10 ر.س</span></div>
<div class="pm" data-pay="cod">{icon("cod",20)} الدفع عند الاستلام<span class="save" style="color:var(--muted)">بدون رسوم إضافية</span></div>
</div>
<button class="btn btn-primary btn-block" id="co-btn" style="margin-top:16px;min-height:56px">تأكيد الطلب</button>
<p class="note">بالضغط على تأكيد الطلب ما يُخصم أي مبلغ في نسخة المعاينة. نأكد طلبك على واتساب قبل الشحن.</p>
</form></div>
<div><div class="panel" data-section="co-summary"><h2>ملخص طلبك</h2><div id="co-lines"></div>
<label class="bump" data-section="co-bump"><input type="checkbox" id="bump"><img src="{BUMP["img"]}" alt=""><span><b>{BUMP["title"]}</b><br>{BUMP["text"]}</span></label>
<div class="sum-line"><span>المجموع</span><span id="co-sub"></span></div>
<div class="sum-line"><span>الشحن</span><span id="co-ship"></span></div>
<div class="sum-line" id="co-disc-row"><span>خصم الدفع أونلاين</span><span id="co-disc"></span></div>
<div class="sum-line total"><span>الإجمالي</span><span id="co-total"></span></div>
<div class="assure" style="margin-top:14px"><div>{icon("swap",18)} استبدال خلال 14 يوم</div><div>{icon("chat",18)} تأكيد على واتساب</div></div></div></div>
</div></div>'''
    page("checkout.html", "إتمام الطلب | دودوليزا", "إتمام الطلب في صفحة واحدة", body)

def build_thanks():
    body = f'''<div class="wrap"><div class="ty" data-section="thankyou"><div class="ok">✓</div><h1>استلمنا طلبك، شكرًا لك</h1>
<p style="color:var(--muted)">رقم الطلب يوصلك على واتساب خلال دقائق.</p>
<ol class="steps"><li>نرسل لك رسالة واتساب لتأكيد الطلب والعنوان.</li><li>نجهز الطلب ونشحنه خلال 24 ساعة من التأكيد.</li><li>يوصلك خلال 1 إلى 5 أيام عمل.</li></ol>
<div class="offer" data-section="thankyou-upsell"><img src="img/box-open.webp" alt=""><div><h3>{TY_OFFER["title"]}</h3><p style="margin:6px 0 12px;color:var(--muted)">تنضاف لنفس الشحنة، وتدفعها مع طلبك. العرض لهذه الصفحة فقط.</p>
<button class="btn btn-primary" id="ty-add">أضف علبة لطلبي · {TY_OFFER["price"]} ر.س</button></div></div>
</div></div>'''
    page("thank-you.html", "شكرًا لطلبك | دودوليزا", "تم استلام طلبك", body)

def main():
    os.makedirs(OUT_IMG, exist_ok=True)
    for f in (os.listdir(SRC_IMG) if os.path.isdir(SRC_IMG) else []):
        if f.endswith(".webp") and not f.startswith("offer-"):
            shutil.copy(os.path.join(SRC_IMG, f), os.path.join(OUT_IMG, f))
    build_home()
    D, C, Y = PRODUCTS
    def grid(p): return "".join(variant_card(p, g, c["id"]) for g in p["genders"] for c in COLORS)
    build_collection("collection-best.html", "الأكثر مبيعًا", "الأكثر طلبًا من عملائنا في كل الفئات: السكري والكلاسيك والشبابي.",
                     "".join(variant_card(next(x for x in PRODUCTS if x["id"]==l), g, c, i+1) for i,(l,g,c) in enumerate(BEST)), ["رجالي","نسائي","شباب","بنات"], "best")
    build_collection("collection-diabetic.html", "مصمم خصيصًا لراحة أقدام مرضى السكري", "حافة واسعة ما تضغط، وخياطة ناعمة، ونسيج بامبو يتنفس. رجالي ونسائي، بـ 4 ألوان.", grid(D), D["genders"], "diabetic")
    build_collection("collection-classic.html", "الكلاسيك: لكل يوم", "للدوام والمجلس والمسجد والسفر. ناعم، يتنفس، وريحته أقل. رجالي ونسائي.", grid(C), C["genders"], "classic")
    build_collection("collection-youth.html", "الشبابي: قصير وخفيف", "للجامعة والجيم والطلعات. شباب وبنات، بـ 4 ألوان.", grid(Y), Y["genders"], "youth")
    for p in PRODUCTS:
        build_product(p)
    build_checkout()
    build_thanks()
    print("built")

if __name__ == "__main__":
    main()
