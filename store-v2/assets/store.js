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
    return { key: 'addon|' + id, kind: 'addon', name: a.name, detail: a.note, unit: a.price, qty: 1, img: '' };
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
    if (t.boxes === 1 && bi > -1) body.insertAdjacentHTML('beforeend', `<button type="button" class="more-box" data-i="${bi}" data-d="1"><span><b>أضف علبة ثانية بنفس الموديل</b><small>+${fmt(D.boxPrice)}، والشحن يصير مجاني فتوفّر ${fmt(D.shipping)}</small></span></button>`);
    $$('[data-d]', body).forEach(b => b.onclick = () => { const cc = load(); const l = cc[+b.dataset.i]; l.qty += +b.dataset.d; if (l.qty <= 0) cc.splice(+b.dataset.i, 1); store(cc); });
    $('#drawer-ship').textContent = t.ship ? fmt(t.ship) : 'مجاني';
    $('#drawer-total').textContent = fmt(t.total);
  }
  $$('[data-open-cart]').forEach(b => b.onclick = openCart);
  if (overlay) overlay.onclick = closeCart;
  const cl = $('#drawer-close'); if (cl) cl.onclick = closeCart;
  document.addEventListener('keydown', e => { if (e.key === 'Escape') closeCart(); });

  /* ---------- quick order from a product card ---------- */
  $$('[data-quick]').forEach(b => b.onclick = () => {
    const [pid, g, c] = b.dataset.quick.split('|');
    addLines([boxLine(pid, g, c, productById(pid).lengths[0], 1)]);
    location.href = 'checkout.html';
  });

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

  /* ---------- product page ---------- */
  const pdp = $('#pdp');
  if (pdp) {
    const prod = productById(pdp.dataset.product);
    const qs = new URLSearchParams(location.search);
    const st = {
      gender: prod.genders.includes(qs.get('g')) ? qs.get('g') : prod.genders[0],
      color: prod.colors.some(c => c.id === qs.get('c')) ? qs.get('c') : prod.colors[0].id,
      length: prod.lengths[0], qty: 1
    };
    const picked = new Set();
    const main = $('#g-main');
    const thumbs = $$('#g-thumbs button');
    const showImg = (src, btn) => { main.src = src; thumbs.forEach(t => t.classList.toggle('on', t === btn)); };
    thumbs.forEach(t => t.onclick = () => showImg(t.dataset.src, t));
    if (qs.get('c')) showImg('img/' + D.vimg[prod.id][st.color]); else if (thumbs[0]) thumbs[0].classList.add('on');

    function render() {
      $('#color-photos').innerHTML = prod.colors.map(c => `<button type="button" class="cp ${c.id === st.color ? 'on' : ''}" data-color="${c.id}" aria-label="${c.name}" aria-pressed="${c.id === st.color}"><img src="img/${D.vimg[prod.id][c.id]}" alt=""><span style="background:${c.hex}"></span></button>`).join('');
      $('#sel-color').textContent = colorName(st.color);
      $('#seg-gender').innerHTML = prod.genders.map(g => `<button type="button" class="${g === st.gender ? 'on' : ''}" data-g="${g}" aria-pressed="${g === st.gender}">${g}</button>`).join('');
      $('#seg-length').innerHTML = prod.lengths.map(l => `<button type="button" class="${l === st.length ? 'on' : ''}" data-l="${l}" aria-pressed="${l === st.length}">${l}</button>`).join('');
      $$('#color-photos [data-color]').forEach(b => b.onclick = () => { st.color = b.dataset.color; showImg('img/' + D.vimg[prod.id][st.color]); render(); });
      $$('#seg-gender [data-g]').forEach(b => b.onclick = () => { st.gender = b.dataset.g; render(); });
      $$('#seg-length [data-l]').forEach(b => b.onclick = () => { st.length = b.dataset.l; render(); });
      $('#q-val').textContent = st.qty;
      const n = st.qty * D.pairs; $("#pairs-note").textContent = `${n} ${n <= 10 ? "أزواج" : "زوجًا"}`;
      const left = D.freeShipBoxes - st.qty;
      $('#ship-hint').innerHTML = left > 0 ? `أضف ${boxWord(left)} والشحن يصير مجاني` : '<b>الشحن مجاني لطلبك</b>';
      let total = st.qty * D.boxPrice; picked.forEach(id => { total += addonById(id).price; });
      $$('.js-btn-total').forEach(el => el.textContent = fmt(total));
      $('#pdp-inst').textContent = fmt(total / 4);
      $$('.js-sticky-price').forEach(el => el.textContent = fmt(total));
      $$('.js-sticky-sub').forEach(el => el.textContent = `${boxWord(st.qty)}، ${colorName(st.color)}`);
    }
    $('#q-plus').onclick = () => { st.qty = Math.min(20, st.qty + 1); render(); };
    $('#q-minus').onclick = () => { st.qty = Math.max(1, st.qty - 1); render(); };
    $$('[data-addon-pick]').forEach(cb => cb.onchange = () => {
      if (cb.checked) picked.add(cb.dataset.addonPick); else picked.delete(cb.dataset.addonPick);
      cb.closest('.addon').classList.toggle('on', cb.checked); render();
    });
    render();
    const add = () => addLines([boxLine(prod.id, st.gender, st.color, st.length, st.qty)].concat([...picked].map(addonLine)));
    $$('[data-add]').forEach(b => b.onclick = () => { add(); openCart(); });
    $$('[data-buy]').forEach(b => b.onclick = () => { add(); location.href = 'checkout.html'; });
  }

  /* ---------- checkout ---------- */
  const co = $('#checkout');
  if (co) {
    let cart = load();
    if (!cart.length) cart = [boxLine('diabetic', 'رجالي', 'black', 'طويل', 1), boxLine('diabetic', 'رجالي', 'white', 'طويل', 1)]; // demo so the preview is never empty
    let pay = 'card', bump = false;
    function render() {
      const lines = cart.concat(bump ? [addonLine('bag')] : []);
      const t = totals(lines);
      const disc = pay === 'cod' ? 0 : D.onlineDiscount;
      $('#co-lines').innerHTML = lines.map(l => `<div class="line">${l.img ? `<img src="${l.img}" alt="">` : '<span class="ph"></span>'}<div><b>${l.name}</b><small>${l.qty > 1 ? boxWord(l.qty) + '، ' : ''}${l.detail}</small></div><b class="lp">${fmt(l.unit * l.qty)}</b></div>`).join('');
      $('#co-sub').textContent = fmt(t.sub);
      $('#co-ship').textContent = t.ship ? fmt(t.ship) : 'مجاني';
      $('#co-disc-row').style.display = disc ? 'flex' : 'none';
      $('#co-disc').textContent = '− ' + fmt(disc);
      const total = t.total - disc;
      $('#co-total').textContent = fmt(total);
      $('#co-btn').textContent = `تأكيد الطلب، ${fmt(total)}`;
      $('#co-more').hidden = t.boxes !== 1;
      $$('.pm').forEach(p => { p.classList.toggle('on', p.dataset.pay === pay); p.setAttribute('aria-pressed', p.dataset.pay === pay); });
    }
    $$('.pm').forEach(p => p.onclick = () => { pay = p.dataset.pay; render(); });
    $('#co-more').onclick = () => { const l = cart.find(x => x.kind === 'box'); if (l) { l.qty += 1; store(cart); render(); } };
    const bi = $('#bump'); bi.onchange = () => { bump = bi.checked; bi.closest('.bump').classList.toggle('on', bump); render(); };
    $('#co-form').onsubmit = e => { e.preventDefault(); const f = e.target; if (!f.checkValidity()) { f.reportValidity(); return; } location.href = 'thank-you.html'; };
    render();
  }

  /* ---------- thank you ---------- */
  const ty = $('#ty-add');
  if (ty) ty.onclick = () => { ty.textContent = 'تمت الإضافة لطلبك'; ty.disabled = true; };

  renderCart();
})();
