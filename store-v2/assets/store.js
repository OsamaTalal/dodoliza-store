/* Dodoliza store preview: cart by the box, product page, filters, checkout. No order is sent anywhere. */
(function () {
  if (location.hash.indexOf('shot') > -1) { document.body.classList.add('shot'); document.querySelectorAll('img[loading=lazy]').forEach(function (i) { i.loading = 'eager'; }); }
  const D = window.DODO;
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => Array.from(r.querySelectorAll(s));
  const fmt = n => (Math.round(n * 100) / 100).toLocaleString('ar-SA-u-nu-latn') + ' ر.س';
  const KEY = 'dodo_v3_cart';
  const load = () => { try { return JSON.parse(localStorage.getItem(KEY)) || []; } catch (e) { return []; } };
  const store = c => { try { localStorage.setItem(KEY, JSON.stringify(c)); } catch (e) {} renderCart(); };
  const productById = id => D.products.find(p => p.id === id);
  const addonById = id => D.addons.find(a => a.id === id);
  const colorName = id => D.colors.find(c => c.id === id).name;
  const boxWord = n => n === 1 ? 'علبة' : n === 2 ? 'علبتين' : n + (n <= 10 ? ' علب' : ' علبة');

  function totals(lines) {
    let sub = 0, boxes = 0;
    lines.forEach(l => { sub += l.unit * l.qty; if (l.kind === 'box') boxes += l.qty; });
    const ship = !lines.length || boxes >= D.freeShipBoxes ? 0 : D.shipping;
    return { sub, boxes, ship, total: sub + ship };
  }

  function boxLine(pid, gender, color, length, qty) {
    const p = productById(pid);
    return { key: [pid, gender, color, length].join('|'), kind: 'box', product: pid, name: `${p.short} ${gender}، ${colorName(color)}`,
      detail: `${length}، 5 أزواج في العلبة`, unit: D.boxPrice, qty, img: 'img/' + D.vimg[pid][color] };
  }
  function addonLine(id) {
    const a = addonById(id);
    if (a.line) { const lp = productById(a.line); return boxLine(a.line, lp.genders[0], 'black', lp.lengths[0], 1); }
    return { key: 'addon|' + id, kind: 'addon', name: a.name, detail: a.note, unit: a.price, qty: 1, img: '' };
  }
  function offerFrom(l) {
    const [pid, g, c, len] = l.key.split('|');
    const o = boxLine(pid, g, c, len, 1); o.key += '|offer'; o.unit = D.offerPrice; o.detail = `${len}، علبة العرض مع طلبك`; return o;
  }
  function addLines(lines) {
    const c = load();
    lines.forEach(n => { const ex = c.find(l => l.key === n.key); if (ex) ex.qty += n.qty; else c.push(n); });
    store(c);
  }

  /* ---------- menu ---------- */
  const mb = $('#menu-btn');
  if (mb) mb.onclick = () => { const open = document.body.classList.toggle('nav-open'); mb.setAttribute('aria-expanded', open); };

  /* ---------- cart drawer ---------- */
  const drawer = $('#drawer'), overlay = $('#overlay');
  const openCart = () => { drawer.classList.add('on'); overlay.classList.add('on'); };
  const closeCart = () => { drawer.classList.remove('on'); overlay.classList.remove('on'); };
  function renderCart() {
    const c = load(), t = totals(c);
    $$('.cart-count').forEach(el => { el.textContent = t.boxes || c.length; el.style.display = c.length ? 'grid' : 'none'; });
    const body = $('#drawer-body'); if (!body) return;
    const meter = $('#ship-meter');
    if (!c.length) { body.innerHTML = '<p class="empty">سلتك فاضية. اختر علبتك من <a href="collection-best.html">الأكثر مبيعًا</a>.</p>'; meter.innerHTML = ''; $('#drawer-ship').textContent = ''; $('#drawer-total').textContent = fmt(0); return; }
    const left = Math.max(0, D.freeShipBoxes - t.boxes);
    meter.innerHTML = left ? `<p>أضف ${boxWord(left)} والشحن يصير مجاني</p><span><i style="width:${Math.min(100, t.boxes / D.freeShipBoxes * 100)}%"></i></span>` : '<p class="ok">الشحن مجاني لطلبك</p><span><i style="width:100%"></i></span>';
    body.innerHTML = c.map((l, i) => `<div class="line">${l.img ? `<img src="${l.img}" alt="">` : '<span class="ph"></span>'}<div><b>${l.name}</b><small>${l.detail}</small>
      <div class="qty sm"><button data-i="${i}" data-d="1" aria-label="زيادة">+</button><output>${l.qty}</output><button data-i="${i}" data-d="-1" aria-label="نقص">−</button></div></div><b class="lp">${fmt(l.unit * l.qty)}</b></div>`).join('');
    const bi = c.findIndex(l => l.kind === 'box');
    if (t.boxes === 1 && bi > -1) body.insertAdjacentHTML('beforeend', `<button type="button" class="more-box" data-offer="${bi}"><span class="mb-img"><img src="${c[bi].img}" alt=""></span><span class="mb-t"><b>أضف علبة ثانية</b><small>العلبتين بـ 149 والشحن مجاني</small></span><span class="mb-p">+${fmt(D.offerPrice)}</span><span class="mb-chk" aria-hidden="true"></span></button>`);
    $$('[data-offer]', body).forEach(b => b.onclick = () => { const cc = load(); cc.push(offerFrom(cc[+b.dataset.offer])); store(cc); });
    $$('[data-d]', body).forEach(b => b.onclick = () => { const cc = load(); const l = cc[+b.dataset.i]; l.qty += +b.dataset.d; if (l.qty <= 0) cc.splice(+b.dataset.i, 1); store(cc); });
    $('#drawer-ship').textContent = t.ship ? fmt(t.ship) : 'مجاني';
    $('#drawer-total').textContent = fmt(t.total);
  }
  $$('[data-open-cart]').forEach(b => b.onclick = openCart);
  if (overlay) overlay.onclick = closeCart;
  const cl = $('#drawer-close'); if (cl) cl.onclick = closeCart;
  document.addEventListener('keydown', e => { if (e.key === 'Escape') closeCart(); });

  /* ---------- "added" confirmation (drops in from the top, like Zyros) ---------- */
  const toast = $('#added');
  let toastTimer = null;
  function hideAdded() {
    if (!toast) return;
    toast.classList.remove('on');
    clearTimeout(toastTimer);
    setTimeout(() => { if (!toast.classList.contains('on')) toast.hidden = true; }, 300);
  }
  function showAdded(line, extra = []) {
    if (!toast) { openCart(); return; }
    $('#added-img').src = line.img; $('#added-name').textContent = line.name;
    $('#added-detail').textContent = line.qty > 1 ? `${boxWord(line.qty)}، ${line.detail}` : line.detail;
    $('#added-price').textContent = fmt([line].concat(extra).reduce((a, l) => a + l.unit * l.qty, 0));
    const t = totals(load()); const left = Math.max(0, D.freeShipBoxes - t.boxes);
    const withTxt = extra.length ? `ومعاه: ${extra.map(e => e.kind === 'box' ? 'علبة ثانية ' + e.name.split('، ')[1] : e.name).join('، ')}. ` : '';
    $('#added-ship').innerHTML = withTxt + (left ? `أضف ${boxWord(left)} والشحن يصير مجاني` : '<b>الشحن مجاني لطلبك</b>');
    toast.hidden = false;
    const bar = $('.added-bar i', toast); bar.style.animation = 'none'; void bar.offsetWidth; bar.style.animation = '';
    requestAnimationFrame(() => toast.classList.add('on'));
    clearTimeout(toastTimer); toastTimer = setTimeout(hideAdded, 6000);
  }
  if (toast) {
    $('#added-close').onclick = hideAdded;
    $('#added-cart').onclick = () => { hideAdded(); openCart(); };
    toast.onmouseenter = () => clearTimeout(toastTimer);
    toast.onmouseleave = () => { toastTimer = setTimeout(hideAdded, 3000); };
  }


  /* ---------- product cards: tap a colour dot to switch the card ---------- */
  $$('.pcard').forEach(card => {
    const pid = card.dataset.pid; if (!pid) return;
    $$('[data-sw]', card).forEach(b => b.onclick = () => {
      const c = b.dataset.sw, g = card.dataset.gender, p = productById(pid);
      const img = $('.i1', card);
      img.classList.remove('swap'); void img.offsetWidth; img.classList.add('swap');
      img.src = 'img/' + D.vimg[pid][c];
      $('.pcol', card).textContent = colorName(c);
      $$('a', card).forEach(a => a.href = `${p.page}?g=${encodeURIComponent(g)}&c=${c}`);
      const q = $('[data-quick]', card); q.dataset.quick = `${pid}|${g}|${c}`;
      card.dataset.color = c;
      $$('[data-sw]', card).forEach(x => { x.classList.toggle('on', x === b); x.setAttribute('aria-pressed', x === b); });
    });
  });

  /* ---------- small motion helpers ---------- */
  const reduce = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  function flyToCart(fromImg) {
    const cart = $('.cart-btn'); if (!cart || !fromImg || reduce) { bumpCart(); return; }
    const a = fromImg.getBoundingClientRect(), b = cart.getBoundingClientRect();
    const ghost = fromImg.cloneNode(); ghost.className = 'fly'; ghost.removeAttribute('id');
    const size = Math.min(a.width, 120);
    Object.assign(ghost.style, { left: (a.left + a.width / 2 - size / 2) + 'px', top: (a.top + a.height / 2 - size / 2) + 'px', width: size + 'px', height: size + 'px' });
    document.body.appendChild(ghost);
    const dx = b.left + b.width / 2 - (a.left + a.width / 2), dy = b.top + b.height / 2 - (a.top + a.height / 2);
    ghost.animate([{ transform: 'translate(0,0) scale(1)', opacity: 1 }, { transform: `translate(${dx * .5}px,${dy * .5 - 60}px) scale(.55)`, opacity: .95, offset: .55 }, { transform: `translate(${dx}px,${dy}px) scale(.12)`, opacity: .2 }], { duration: 700, easing: 'cubic-bezier(.5,0,.3,1)' }).onfinish = () => { ghost.remove(); bumpCart(); };
  }
  function bumpCart() { $$('.cart-count').forEach(el => { el.classList.remove('bump'); void el.offsetWidth; el.classList.add('bump'); }); }
  /* ---------- order sheet: pick colour, size and length before adding ---------- */
  const sheet = $('#qsheet'), sheetBg = $('#qs-overlay');
  const q = { pid: '', gender: '', color: '', length: '', qty: 1, src: null, offer: false, offerColor: '', bag: false };
  const bag = D.addons[1];
  const sizeHint = g => ({ 'رجالي': 'يناسب 40 إلى 45', 'نسائي': 'يناسب 36 إلى 40', 'شباب': 'يناسب 40 إلى 45', 'بنات': 'يناسب 36 إلى 40' })[g] || '';
  function renderSheet() {
    const p = productById(q.pid);
    $('#qs-img').src = 'img/' + D.vimg[q.pid][q.color];
    $('#qs-name').textContent = `${p.short} ${q.gender}، ${colorName(q.color)}`;
    $('#qs-color-name').textContent = colorName(q.color);
    $('#qs-colors').innerHTML = p.colors.map(c => `<button type="button" class="cp ${c.id === q.color ? 'on' : ''}" data-c="${c.id}" aria-label="${c.name}" aria-pressed="${c.id === q.color}"><img src="img/${D.vimg[q.pid][c.id]}" alt=""><span style="background:${c.hex}"></span></button>`).join('');
    $('#qs-gender').innerHTML = p.genders.map(g => `<button type="button" class="${g === q.gender ? 'on' : ''}" data-g="${g}" aria-pressed="${g === q.gender}">${g}</button>`).join('');
    $('#qs-size-hint').textContent = sizeHint(q.gender);
    $('#qs-length').innerHTML = p.lengths.map(l => `<button type="button" class="${l === q.length ? 'on' : ''}" data-l="${l}" aria-pressed="${l === q.length}">${l}</button>`).join('');
    $('#qs-len-req').hidden = !!q.length;
    $('#qs-length').classList.toggle('need', !q.length);
    $('#qs-qty').textContent = q.qty;
    const n = q.qty * D.pairs; $('#qs-pairs').textContent = `${n} ${n <= 10 ? 'أزواج' : 'زوجًا'}`;
    const boxes = q.qty + (q.offer ? 1 : 0);
    const left = D.freeShipBoxes - boxes;
    $('#qs-ship').innerHTML = left > 0 ? `أضف ${boxWord(left)} والشحن يصير مجاني` : '<b>الشحن مجاني لطلبك</b>';
    const add = $('#qs-add');
    add.disabled = !q.length;
    $('#qs-add-label').textContent = q.length ? 'أضف إلى السلة' : 'اختر الطول';
    const total = q.qty * D.boxPrice + (q.offer ? D.offerPrice : 0) + (q.bag ? bag.price : 0);
    $('#qs-total').textContent = q.length ? fmt(total) : '';
    $('#qs-offer-cb').checked = q.offer; $('#qs-offer').classList.toggle('on', q.offer);
    $('#qs-offer-colors').innerHTML = p.colors.map(c => `<button type="button" class="${c.id === q.offerColor ? 'on' : ''}" data-oc="${c.id}" style="background:${c.hex}" aria-label="${c.name}" aria-pressed="${c.id === q.offerColor}"></button>`).join('');
    $$('#qs-offer-colors [data-oc]').forEach(x => x.onclick = e => { e.preventDefault(); q.offerColor = x.dataset.oc; q.offer = true; renderSheet(); });
    $('#qs-more').href = `${p.page}?g=${encodeURIComponent(q.gender)}&c=${q.color}`;
    $$('#qs-colors [data-c]').forEach(b => b.onclick = () => { q.color = b.dataset.c; renderSheet(); });
    $$('#qs-gender [data-g]').forEach(b => b.onclick = () => { q.gender = b.dataset.g; renderSheet(); });
    $$('#qs-length [data-l]').forEach(b => b.onclick = () => { const first = !q.length; q.length = b.dataset.l; renderSheet(); if (first) { const a = $('#qs-add'); a.classList.remove('ready'); void a.offsetWidth; a.classList.add('ready'); } });
  }
  function openSheet(pid, gender, color, src) {
    Object.assign(q, { pid, gender, color, length: '', qty: 1, src, offer: false, bag: false, offerColor: color === 'black' ? 'white' : 'black' });
    renderSheet();
    sheet.hidden = false; sheetBg.classList.add('on');
    $$('.qs-body > *', sheet).forEach((el, n) => el.style.setProperty('--i', n));
    requestAnimationFrame(() => sheet.classList.add('on'));
    document.body.classList.add('locked');
    setTimeout(() => { const first = $('#qs-length button'); if (first) first.focus({ preventScroll: true }); }, 250);
  }
  function closeSheet() {
    if (!sheet || sheet.hidden) return;
    sheet.classList.remove('on'); sheetBg.classList.remove('on'); document.body.classList.remove('locked');
    setTimeout(() => { if (!sheet.classList.contains('on')) sheet.hidden = true; }, 300);
    if (q.src) q.src.focus({ preventScroll: true });
  }
  if (sheet) {
    $('#qs-close').onclick = closeSheet; sheetBg.onclick = closeSheet;
    document.addEventListener('keydown', e => { if (e.key === 'Escape') { closeSheet(); hideAdded(); } });
    $('#qs-plus').onclick = () => { q.qty = Math.min(20, q.qty + 1); renderSheet(); };
    $('#qs-minus').onclick = () => { q.qty = Math.max(1, q.qty - 1); renderSheet(); };
    $('#qs-offer-cb').onchange = e => { q.offer = e.target.checked; renderSheet(); };
    $('#qs-add').onclick = () => {
      if (!q.length) return;
      const line = boxLine(q.pid, q.gender, q.color, q.length, q.qty);
      const extra = [];
      if (q.offer) { const o = boxLine(q.pid, q.gender, q.offerColor, q.length, 1); o.key += '|offer'; o.unit = D.offerPrice; o.detail = `${q.length}، علبة العرض مع طلبك`; extra.push(o); }
      if (q.bag) extra.push(addonLine(bag.id));
      addLines([line].concat(extra));
      const fromImg = q.src && q.src.closest('.pcard') ? $('.i1', q.src.closest('.pcard')) : $('#qs-img');
      if (q.src && q.src.classList.contains('btn-add')) { q.src.classList.add('is-added'); const t = $('.ba-t', q.src); if (t) { t.textContent = 'تمت الإضافة'; setTimeout(() => { t.textContent = 'اطلب الآن'; q.src.classList.remove('is-added'); }, 2600); } }
      closeSheet(); flyToCart(fromImg); showAdded(line, extra);
    };
  }
  $$('[data-quick]').forEach(b => b.onclick = () => { const [pid, g, c] = b.dataset.quick.split('|'); openSheet(pid, g, c, b); });

  /* ---------- collection filters ---------- */
  const fgrid = $('#f-grid');
  if (fgrid) {
    const st = { gender: '', color: '' };
    const apply = () => {
      let n = 0;
      $$('.pcard', fgrid).forEach(c => { const ok = (!st.gender || c.dataset.gender === st.gender) && (!st.color || c.dataset.color === st.color); c.hidden = !ok; if (ok) n++; });
      $('#f-count').textContent = n === 1 ? 'منتج واحد' : n === 2 ? 'منتجان' : n + ' منتجات';
    };
    $$('[data-f]').forEach(b => b.onclick = () => { st[b.dataset.f] = b.dataset.v; $$(`[data-f="${b.dataset.f}"]`).forEach(x => x.classList.toggle('on', x === b)); apply(); });
    apply();
  }

  /* ---------- product page (Zyros layout) ---------- */
  const pdp = $('#pdp');
  if (pdp) {
    const prod = productById(pdp.dataset.product);
    const qs = new URLSearchParams(location.search);
    const st = {
      gender: prod.genders.includes(qs.get('g')) ? qs.get('g') : prod.genders[0],
      color: prod.colors.some(c => c.id === qs.get('c')) ? qs.get('c') : prod.colors[0].id,
      length: prod.lengths[0], qty: 1, offer: false
    };
    pdp._st = st;
    const picked = new Set();
    const main = $('#g-main');
    const thumbs = $$('#g-thumbs button');
    const count = $('#g-count');
    let gi = 0;
    const showImg = (src, btn) => {
      main.classList.remove('swap'); void main.offsetWidth; main.classList.add('swap');
      main.src = src;
      thumbs.forEach(t => t.classList.toggle('on', t === btn));
      gi = Math.max(0, thumbs.indexOf(btn));
      if (count) count.textContent = btn ? `${gi + 1} / ${thumbs.length}` : '';
    };
    thumbs.forEach(t => t.onclick = () => showImg(t.dataset.src, t));
    if (qs.get('c')) showImg('img/' + D.vimg[prod.id][st.color]); else if (thumbs[0]) showImg(thumbs[0].dataset.src, thumbs[0]);
    let sx = null;
    main.addEventListener('touchstart', e => { sx = e.touches[0].clientX; }, { passive: true });
    main.addEventListener('touchend', e => {
      if (sx === null) return; const dx = e.changedTouches[0].clientX - sx; sx = null;
      if (Math.abs(dx) < 40 || !thumbs.length) return;
      const n = (gi + (dx > 0 ? 1 : -1) + thumbs.length) % thumbs.length; showImg(thumbs[n].dataset.src, thumbs[n]);
    });
    const offerColor = () => st.color === 'black' ? 'white' : 'black';
    const sizeHint = g => ({ 'رجالي': 'يناسب 40 إلى 45', 'نسائي': 'يناسب 36 إلى 40', 'شباب': 'يناسب 40 إلى 45', 'بنات': 'يناسب 36 إلى 40' })[g] || '';

    function render() {
      document.dispatchEvent(new Event('favpaint'));
      $('#color-photos').innerHTML = prod.colors.map(c => `<button type="button" class="cp ${c.id === st.color ? 'on' : ''}" data-color="${c.id}" aria-label="${c.name}" aria-pressed="${c.id === st.color}"><img src="img/${D.vimg[prod.id][c.id]}" alt=""><span style="background:${c.hex}"></span></button>`).join('');
      $('#sel-color').textContent = colorName(st.color);
      $('#size-hint').textContent = sizeHint(st.gender);
      $('#seg-gender').innerHTML = prod.genders.map(g => `<button type="button" class="${g === st.gender ? 'on' : ''}" data-g="${g}" aria-pressed="${g === st.gender}">${g}</button>`).join('');
      $('#seg-length').innerHTML = prod.lengths.map(l => `<button type="button" class="${l === st.length ? 'on' : ''}" data-l="${l}" aria-pressed="${l === st.length}">${l}</button>`).join('');
      $$('#color-photos [data-color]').forEach(b => b.onclick = () => { st.color = b.dataset.color; showImg('img/' + D.vimg[prod.id][st.color], thumbs.find(t => t.dataset.src === 'img/' + D.vimg[prod.id][st.color])); render(); });
      $$('#seg-gender [data-g]').forEach(b => b.onclick = () => { st.gender = b.dataset.g; render(); });
      $$('#seg-length [data-l]').forEach(b => b.onclick = () => { st.length = b.dataset.l; render(); });
      const oi = $('#up-offer-img'); if (oi) oi.src = 'img/' + D.vimg[prod.id][offerColor()];
      $('#q-val').textContent = st.qty;
      const boxes = st.qty + (st.offer ? 1 : 0) + picked.size;
      const left = D.freeShipBoxes - boxes;
      $('#ship-hint').innerHTML = left > 0 ? `أضف <b>${boxWord(left)}</b> والشحن يصير <mark class="u">مجاني</mark>` : '<b>الشحن مجاني لطلبك</b>';
      let total = st.qty * D.boxPrice + (st.offer ? D.offerPrice : 0); picked.forEach(id => { total += addonById(id).price; });
      $$('.js-btn-total').forEach(el => el.textContent = fmt(total));
      $$('.js-inst').forEach(el => el.textContent = fmt(total / 4));
      const pp = $('#pdp-price'); if (pp) pp.textContent = st.qty * D.boxPrice;
    }
    const bump = el => { el.classList.remove('bump'); void el.offsetWidth; el.classList.add('bump'); };
    $('#q-plus').onclick = () => { st.qty = Math.min(20, st.qty + 1); render(); bump($('#q-val')); };
    $('#q-minus').onclick = () => { st.qty = Math.max(1, st.qty - 1); render(); bump($('#q-val')); };
    $$('[data-addon-pick]').forEach(cb => cb.onchange = () => {
      if (cb.checked) picked.add(cb.dataset.addonPick); else picked.delete(cb.dataset.addonPick);
      cb.closest('.ucard').classList.toggle('on', cb.checked); render();
    });
    const ob = $('[data-offer-pick]');
    if (ob) ob.onchange = () => { st.offer = ob.checked; ob.closest('.ucard').classList.toggle('on', ob.checked); render(); };
    render();
    $$('[data-add]').forEach(b => b.onclick = () => {
      const line = boxLine(prod.id, st.gender, st.color, st.length, st.qty);
      const extra = [];
      if (st.offer) { const o = boxLine(prod.id, st.gender, offerColor(), st.length, 1); o.key += '|offer'; o.unit = D.offerPrice; o.detail = `${st.length}، علبة العرض مع طلبك`; extra.push(o); }
      picked.forEach(id => extra.push(addonLine(id)));
      addLines([line].concat(extra));
      flyToCart(main);
      b.classList.add('done'); setTimeout(() => b.classList.remove('done'), 1400);
      showAdded(line, extra);
    });
  }


  /* ---------- favourites (hearts on cards and the product page), kept on this device ---------- */
  const FKEY = 'dodo_favs';
  const favs = new Set((() => { try { return JSON.parse(localStorage.getItem(FKEY)) || []; } catch (e) { return []; } })());
  const favKey = b => b.dataset.fav || (pdp && pdp._st ? pdp.dataset.product + '|' + pdp._st.gender : '');
  function paintFav(b) { const on = favs.has(favKey(b)); b.classList.toggle('on', on); b.setAttribute('aria-pressed', on); b.setAttribute('aria-label', on ? 'إزالة من المفضلة' : 'أضف للمفضلة'); }
  const favGrid = $('#fav-grid');
  function syncFav() {
    $$('.fav-c, #fav').forEach(paintFav);
    $$('.fav-count').forEach(c => { c.textContent = favs.size; c.classList.toggle('on', favs.size > 0); });
    if (favGrid) {
      let n = 0;
      $$('.pcard', favGrid).forEach(c => { const on = favs.has(c.dataset.pid + '|' + c.dataset.gender); c.hidden = !on; if (on) n++; });
      $('#fav-empty').hidden = n > 0; favGrid.hidden = n === 0;
      $('#fav-n').textContent = n ? (n === 1 ? 'منتج واحد' : n === 2 ? 'منتجين' : n + ' منتجات') : '';
    }
  }
  $$('.fav-c, #fav').forEach(b => { b.onclick = e => {
    e.preventDefault(); const k = favKey(b); if (!k) return; if (favs.has(k)) favs.delete(k); else favs.add(k);
    try { localStorage.setItem(FKEY, JSON.stringify([...favs])); } catch (er) {}
    syncFav(); b.classList.remove('pop'); void b.offsetWidth; b.classList.add('pop');
    $$('.fav-count').forEach(c => { c.classList.remove('bump'); void c.offsetWidth; c.classList.add('bump'); });
  }; });
  document.addEventListener('favpaint', syncFav);
  syncFav();

  /* ---------- hero slider ---------- */
  const hs = $('#hero-slides');
  if (hs) {
    const imgs = $$('.hero-img', hs), dots = $$('.hero-dots button', hs);
    let hi = 0, timer;
    const go = i => { hi = (i + imgs.length) % imgs.length; imgs.forEach((im, k) => im.classList.toggle('on', k === hi)); dots.forEach((d, k) => { d.classList.toggle('on', k === hi); d.setAttribute('aria-selected', k === hi); }); };
    const play = () => { clearInterval(timer); if (!matchMedia('(prefers-reduced-motion: reduce)').matches && !document.body.classList.contains('shot')) timer = setInterval(() => go(hi + 1), 5000); };
    dots.forEach((d, k) => d.onclick = () => { go(k); play(); });
    let x0 = null;
    hs.addEventListener('touchstart', e => { x0 = e.touches[0].clientX; }, { passive: true });
    hs.addEventListener('touchend', e => { if (x0 === null) return; const dx = e.changedTouches[0].clientX - x0; if (Math.abs(dx) > 40) { go(hi + (dx > 0 ? 1 : -1)); play(); } x0 = null; });
    play();
  }

  /* ---------- card photo slider: each card cycles through its photos while on screen ---------- */
  const slideCards = $$('.pimg[data-slides]');
  if (slideCards.length && !matchMedia('(prefers-reduced-motion: reduce)').matches && !document.body.classList.contains('shot')) {
    const vis = new Set();
    const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) vis.add(e.target); else vis.delete(e.target); }), { threshold: .5 });
    slideCards.forEach(c => { c._i = 0; io.observe(c); });
    setInterval(() => vis.forEach(c => {
      if (c.matches(':hover')) return;
      const sl = $$('.sl', c), dots = $$('.pdots i', c);
      c._i = (c._i + 1) % (sl.length + 1);
      sl.forEach((im, k) => im.classList.toggle('on', k === c._i - 1));
      dots.forEach((d, k) => d.classList.toggle('on', k === c._i));
    }), 1300);
  }

  /* ---------- checkout ---------- */
  const co = $('#checkout');
  if (co) {
    let cart = load();
    if (!cart.length) cart = [boxLine('diabetic', 'رجالي', 'black', 'طويل', 1), boxLine('diabetic', 'رجالي', 'white', 'طويل', 1)]; // demo so the preview is never empty
    let pay = 'card', bump = false;
    function render() {
      const lines = cart;
      const t = totals(lines);
      const fee = pay === 'cod' ? D.codFee : 0;
      $('#co-lines').innerHTML = lines.map(l => `<div class="line">${l.img ? `<img src="${l.img}" alt="">` : '<span class="ph"></span>'}<div><b>${l.name}</b><small>${l.qty > 1 ? boxWord(l.qty) + '، ' : ''}${l.detail}</small></div><b class="lp">${fmt(l.unit * l.qty)}</b></div>`).join('');
      $('#co-sub').textContent = fmt(t.sub);
      $('#co-ship').textContent = t.ship ? fmt(t.ship) : 'مجاني';
      $('#co-disc-row').style.display = fee ? 'flex' : 'none';
      $('#co-disc').textContent = '+ ' + fmt(fee);
      const total = t.total + fee;
      $('#co-total').textContent = fmt(total);
      $('#co-btn').textContent = `تأكيد الطلب، ${fmt(total)}`;
      $('#co-more').hidden = t.boxes !== 1; { const fb = cart.find(x => x.kind === 'box'); if (fb) $('#co-more-img').src = fb.img; }
      $$('.pm').forEach(p => { p.classList.toggle('on', p.dataset.pay === pay); p.setAttribute('aria-pressed', p.dataset.pay === pay); });
    }
    $$('.pm').forEach(p => p.onclick = () => { pay = p.dataset.pay; render(); });
    $('#co-more').onclick = () => { const l = cart.find(x => x.kind === 'box'); if (l) { cart.push(offerFrom(l)); store(cart); render(); } };

    $('#co-form').onsubmit = e => { e.preventDefault(); const f = e.target; if (!f.checkValidity()) { f.reportValidity(); return; } location.href = 'thank-you.html'; };
    render();
  }

  /* ---------- thank you ---------- */
  const ty = $('#ty-add');
  if (ty) ty.onclick = () => { ty.textContent = 'تمت الإضافة لطلبك'; ty.disabled = true; };

  renderCart();
})();
