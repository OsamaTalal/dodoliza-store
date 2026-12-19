# Dodoliza store v2 (value-first preview)

Static preview of a multi-product socks store for Saudi Arabia. Arabic, RTL, mobile first.
Front-end only: no order is sent anywhere. Built from `build.py` (edit prices and copy there, then `python3 build.py`).

## Pages
- `index.html`: announcement bar, header, hero, trust bar, best sellers with badges, two collection banners (diabetic, classic), why Dodoliza, comparison, pack ladder, reviews, gift block, FAQ, footer
- `collection-diabetic.html`, `collection-classic.html`
- `product-diabetic.html`, `product-classic.html`: name + rating, features row, buy box (3 packs, per-box choices with defaults), add-ons ("قد تحتاجه مع الشراب"), who it is for, details, refill reminder (retention), reviews, cross-sell, FAQ, sticky buy bar on mobile
- `checkout.html`: one page, 5 fields, order bump, online-payment discount, no surprise COD fee
- `thank-you.html`: next steps + one-click add-a-box offer before shipping

## Open points for the client
- Prices (119 / 179 / 319, add-on 79, thank-you offer 69, shipping 25, free from 179, online discount 10) are proposals to test.
- Add-on products (foot cream, laundry bag, slippers) are proposals; none is in the catalog yet.
- 14-day exchange is a proposal; the current store policy excludes socks from returns.
- Reviews are copied from the client's own live pages; confirm before going live.
- Classic product photos are placeholders from the diabetic line.
- Material composition on the live product page adds up to 102%; needs the factory figure.


## الفئات (أضيفت 19 ديسمبر)
- `collection-best.html` الأكثر مبيعًا: ترتيب مؤقت، يتبدل بأعلى الموديلات مبيعًا من طلبات WooCommerce.
- `collection-diabetic.html` مرضى السكري: رجالي ونسائي، 4 ألوان، مع فلتر للجنس واللون.
- `collection-classic.html` الكلاسيك: رجالي ونسائي، 4 ألوان.
- `collection-youth.html` و `product-youth.html` الشبابي القصير: شباب وبنات. خط مقترح، يحتاج تأكيد إن الموديل الرياضي موجود عند المصنع وصور حقيقية له.
- كل كارت يفتح صفحة المنتج باللون والجنس مختارين مسبقًا.
- مقاسات النسائي والبنات (36 إلى 40) تحتاج تأكيد من المصنع.
