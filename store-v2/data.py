"""Product data for the Dodoliza store preview. Photos for women, youth and some colors are placeholders."""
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
     "name": "شراب البامبو لمرضى السكري بنانو الفضة", "name_html": 'شراب البامبو <mark class="hl">لمرضى السكري</mark> بنانو الفضة', "short": "شراب السكري",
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
     "badge": "", "rating": "4.9", "genders": ["رجالي", "نسائي"], "colors": COLORS, "lengths": ["طويل", "متوسط"],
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
BEST = [("diabetic", "رجالي", "black"), ("classic", "رجالي", "white"), ("diabetic", "نسائي", "white"), ("classic", "رجالي", "black"),
        ("diabetic", "رجالي", "navy"), ("youth", "شباب", "black"), ("classic", "نسائي", "grey"), ("youth", "بنات", "white")]
ADDONS = [
    {"id": "cream", "name": "كريم ترطيب للقدم الجافة", "note": "مقترح: يحتاج مورد", "price": 49, "icon": "drop", "why": "القدم الجافة تتشقق، والترطيب اليومي جزء من روتين العناية."},
    {"id": "bag",   "name": "3 أزواج شراب قصير للرياضة والبيت", "note": "مقترح: من نفس خامة البامبو", "price": 39, "icon": "box",  "why": "خفيف وقصير للجيم والمشي ولبس البيت، من نفس الخامة الناعمة."},
    {"id": "slipper","name": "شبشب بيت ناعم بنعل طري", "note": "مقترح: يحتاج مورد", "price": 89, "icon": "home", "why": "يكمل راحة الشراب داخل البيت ويحمي القدم من الأرض الباردة."},
]
# Review text is copied from the client's live pages (socks.dodoliza.com and the product page on dodoliza.com).
# The photos are placeholders from the product shoot and are labelled as such on the page:
# swap each one for the customer's own photo (collected on WhatsApp after delivery, with their permission).
REVIEWS = [
    ("Yaser Alharby", "والله أكون من الظالمين لو قلت سيء، بالله إنها ممتازة جدًا وراح أكرر عملية الشراء بإذن الله.", "g-black-bench.webp", "شراب السكري، أسود"),
    ("سلطان خالد", "ولا كأنك لابس شراب، احساس رائع فعلًا ممتاز.", "card-black-2.webp", "الكلاسيك، أسود"),
    ("نوف", "رائع، ثاني مره اطلبه وارشحو للجميع.", "card-white-1.webp", "شراب السكري، أبيض"),
    ("شوق الغامدي", "رهييييب بصراحة، فكرة البامبو عجبتني و الشراب مريح جدا.", "g-navy-sofa.webp", "شراب السكري، كحلي"),
    ("Khadega Abdullah", "كنت متخوفة من التجربة كأول مرة أطلب أونلاين لكن ما ندمت. خامة رائعة وسرعة وسهولة في التوصيل.", "box-open.webp", "علبة 5 أزواج"),
    ("عميل موثّق", "الحمدلله المنتجات ولا غلطة، والخامة قوية جدًا وتتمدد بشكل جيد.", "g-grey-stretch.webp", "شراب السكري، رمادي"),
]
ICONS = {
 "plus": '<path d="M12 5v14M5 12h14"/>',
 "check": '<path d="M5 12.5l4.5 4.5L19 7.5"/>',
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
 "heart": '<path d="M12 20s-7-4.4-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.6-7 10-7 10z"/>',
 "share": '<circle cx="6" cy="12" r="2.5"/><circle cx="18" cy="6" r="2.5"/><circle cx="18" cy="18" r="2.5"/><path d="M8.2 10.8l7.6-3.6M8.2 13.2l7.6 3.6"/>',
 "arrow": '<path d="M19 12H5M11 6l-6 6 6 6"/>',
 "chev": '<path d="M14 6l-6 6 6 6"/>',
 "shield": '<path d="M12 3l7 3v5c0 5-3.5 8.5-7 10-3.5-1.5-7-5-7-10V6z"/><path d="M9 12l2 2 4-4"/>',
 "box": '<path d="M3 8l9-4 9 4-9 4z"/><path d="M3 8v8l9 4 9-4V8M12 12v8"/>',
 "gift": '<rect x="3" y="9" width="18" height="11" rx="1"/><path d="M3 13h18M12 9v11M12 9c-2-4-6-4-6-1s6 1 6 1 6 2 6-1-4-3-6 1"/>',
}

# one short line under the card name, Zyros-style
TAGLINE = {"diabetic": "حافة واسعة ما تضغط على الساق", "classic": "ناعم ويتنفس من الصبح للمغرب", "youth": "قصير وخفيف للجامعة والجيم"}
# second photo shown when the shopper hovers a card on desktop
HOVER = {"diabetic": "g-black-bench.webp", "classic": "g-black-stand.webp", "youth": "g-colors.webp"}

# extra photos each card cycles through (lifestyle, box, colours)
SLIDES = {"diabetic": ["g-black-bench.webp", "box-open.webp", "g-colors.webp"], "classic": ["g-black-stand.webp", "card-box-1.webp", "g-colors.webp"], "youth": ["g-colors.webp", "box-white.webp", "g-grey-stretch.webp"]}
