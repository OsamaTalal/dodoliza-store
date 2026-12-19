/* Dodoliza store v2 — front-end prototype: cart, packs, upsell, checkout. No order is sent anywhere. */
(function(){
  if(location.hash.indexOf('shot')>-1) document.body.classList.add('shot');
  const D = window.DODO;
  const $ = (s, r=document) => r.querySelector(s);
  const $$ = (s, r=document) => Array.from(r.querySelectorAll(s));
  const fmt = n => n.toLocaleString('ar-SA-u-nu-latn') + ' ر.س';
  const KEY = 'dodo_v2_cart';
  const load = () => { try { return JSON.parse(localStorage.getItem(KEY)) || []; } catch(e){ return []; } };
  const save = c => { try { localStorage.setItem(KEY, JSON.stringify(c)); } catch(e){} renderCart(); };
  const productById = id => D.products.find(p => p.id === id);
  const packByBoxes = b => D.packs.find(p => p.boxes === b);
  const addonById = id => D.addons.find(a => a.id === id);

  function cartTotals(cart){
    let sub = 0;
    cart.forEach(l => { sub += l.price * (l.qty || 1); });
    const ship = sub === 0 || sub >= D.freeShipping ? 0 : D.shipping;
    return { sub, ship, total: sub + ship };
  }

  /* ---------- cart drawer ---------- */
  function renderCart(){
    const cart = load();
    const count = cart.reduce((n,l)=>n+(l.qty||1),0);
    $$('.cart-count').forEach(el => { el.textContent = count; el.style.display = count ? 'grid' : 'none'; });
    const body = $('#drawer-body'); if(!body) return;
    const t = cartTotals(cart);
    const left = Math.max(0, D.freeShipping - t.sub);
    const pct = Math.min(100, Math.round(t.sub / D.freeShipping * 100));
    let h = `<div class="progress">${left > 0 ? `باقي ${fmt(left)} وتحصل على شحن مجاني` : 'طلبك يشمل الشحن المجاني'}<div class="bar"><i style="width:${pct}%"></i></div></div>`;
    if(!cart.length){ h += `<p class="empty">السلة فاضية. اختر الباقة اللي تناسبك.</p>`; }
    cart.forEach((l,i) => {
      h += `<div class="line"><img src="${l.img}" alt=""><div><b>${l.name}</b><div class="sub" style="color:var(--muted);font-size:13px">${l.detail||''}</div><button class="x" data-rm="${i}">حذف</button></div><b>${fmt(l.price*(l.qty||1))}</b></div>`;
    });
    if(cart.length && !cart.some(l => l.kind === 'addbox')){
      const cross = D.cross;
      h += `<div class="upsell"><img src="${cross.img}" alt=""><div><b>${cross.title}</b><div>${cross.text}</div></div><button class="btn btn-primary" data-cross>أضف · ${fmt(cross.price)}</button></div>`;
    }
    body.innerHTML = h;
    $('#drawer-total').textContent = fmt(t.total);
    $$('[data-rm]', body).forEach(b => b.onclick = () => { const c = load(); c.splice(+b.dataset.rm,1); save(c); });
    const cb = $('[data-cross]', body);
    if(cb) cb.onclick = () => { const c = load(); c.push({kind:'addbox', name:D.cross.title, detail:'مع هذا الطلب فقط', price:D.cross.price, img:D.cross.img, qty:1}); save(c); };
  }
  function openCart(){ $('#overlay').classList.add('on'); $('#drawer').classList.add('on'); }
  function closeCart(){ $('#overlay').classList.remove('on'); $('#drawer').classList.remove('on'); }
  $$('[data-open-cart]').forEach(b => b.onclick = openCart);
  const ov = $('#overlay'); if(ov) ov.onclick = closeCart;
  const cl = $('#drawer-close'); if(cl) cl.onclick = closeCart;

  /* ---------- product page ---------- */
  const pdp = $('#pdp');
  if(pdp){
    const prod = productById(pdp.dataset.product);
    let boxes = 2;
    let picks = [];
    const qs = new URLSearchParams(location.search);
    const qg = prod.genders.includes(qs.get('g')) ? qs.get('g') : prod.genders[0];
    const qc = prod.colors.some(c=>c.id===qs.get('c')) ? qs.get('c') : prod.colors[0].id;
    const defaultPick = () => ({ gender: qg, color: qc, length: prod.lengths[0] });

    // gallery
    const main = $('#g-main'); const thumbs = $$('#g-thumbs button'); const callout = $('#g-callout');
    let gi = 0, timer;
    function show(i){ gi = (i + thumbs.length) % thumbs.length; main.src = thumbs[gi].dataset.src; callout.textContent = thumbs[gi].dataset.note || ''; callout.style.display = thumbs[gi].dataset.note ? 'block' : 'none'; thumbs.forEach((t,k)=>t.classList.toggle('on',k===gi)); }
    thumbs.forEach((t,i) => t.onclick = () => { clearInterval(timer); show(i); });
    show(0); timer = setInterval(()=>show(gi+1), 4500);

    let st = { color: qc, gender: qg, length: prod.lengths[0] };
    const picked = new Set();
    const cname = id => prod.colors.find(c=>c.id===id).name;
    const pairsWord = n => n + (n > 10 ? ' زوجًا' : ' أزواج');
    function renderPdp(){
      const pk = packByBoxes(boxes);
      $$('.pack').forEach(p => p.classList.toggle('on', +p.dataset.boxes === boxes));
      $('#color-photos').innerHTML = prod.colors.map(c => `<button class="cp ${c.id===st.color?'on':''}" data-color="${c.id}" aria-label="${c.name}"><img src="img/${D.vimg[prod.id][c.id]}" alt="${c.name}"><span style="background:${c.hex}"></span></button>`).join('');
      $('#sel-color').textContent = cname(st.color);
      $('#seg-gender').innerHTML = prod.genders.map(g => `<button class="opt ${g===st.gender?'on':''}" data-g="${g}">${g}</button>`).join('');
      $('#seg-length').innerHTML = prod.lengths.map(l => `<button class="opt ${l===st.length?'on':''}" data-l="${l}">${l}</button>`).join('');
      $$('#color-photos [data-color]').forEach(b => b.onclick = () => { st.color = b.dataset.color; clearInterval(timer); main.src = 'img/' + D.vimg[prod.id][st.color]; callout.style.display = 'none'; renderPdp(); });
      $$('#seg-gender [data-g]').forEach(b => b.onclick = () => { st.gender = b.dataset.g; renderPdp(); });
      $$('#seg-length [data-l]').forEach(b => b.onclick = () => { st.length = b.dataset.l; renderPdp(); });
      let total = pk.price;
      picked.forEach(id => { total += addonById(id).price; });
      $('#pdp-total').textContent = fmt(pk.price);
      $('#pdp-pp').textContent = `${pairsWord(pk.pairs)} · ${(pk.price/pk.pairs).toFixed(1)} ر.س للزوج`;
      $$('.js-btn-total').forEach(el => el.textContent = fmt(total));
      $('#pdp-inst').textContent = fmt(Math.round(total / 4 * 100) / 100);
      $$('.js-sticky-price').forEach(el => el.innerHTML = `${fmt(total)}<small>${pk.label} · ${cname(st.color)}</small>`);
    }
    $$('.pack').forEach(p => p.onclick = () => { boxes = +p.dataset.boxes; renderPdp(); });
    $$('[data-addon-pick]').forEach(cb => cb.onchange = () => {
      if (cb.checked) picked.add(cb.dataset.addonPick); else picked.delete(cb.dataset.addonPick);
      cb.closest('.addon').classList.toggle('on', cb.checked);
      renderPdp();
    });
    renderPdp();

    function addToCart(){
      const pk = packByBoxes(boxes);
      const img = 'img/' + D.vimg[prod.id][st.color];
      const detail = `${st.gender} · ${cname(st.color)} · ${st.length} · ${pairsWord(pk.pairs)}`;
      const c = load();
      c.push({kind:'pack', product:prod.id, name:`${prod.short} · ${pk.label}`, detail, price:pk.price, img, qty:1});
      picked.forEach(id => { const ad = addonById(id); c.push({kind:'addon', name:ad.name, detail:ad.note, price:ad.price, img, qty:1}); });
      save(c);
    }
    $$('[data-add]').forEach(b => b.onclick = () => { addToCart(); openCart(); });
    $$('[data-buy]').forEach(b => b.onclick = () => { addToCart(); location.href = 'checkout.html'; });
  }

  /* ---------- checkout ---------- */
  const co = $('#checkout');
  if(co){
    let cart = load();
    if(!cart.length){ // demo order so the page is never empty in the preview
      const p = D.products[0], pk = packByBoxes(2);
      cart = [{kind:'pack', product:p.id, name:`${p.short} · ${pk.label}`, detail:'علبة 1: رجالي · أسود · طويل<br>علبة 2: رجالي · أبيض · طويل', price:pk.price, img:p.images[0].src, qty:1}];
    }
    let pay = 'card', bump = false;
    function render(){
      const lines = cart.concat(bump ? [{kind:'bump', name:D.bump.title, detail:'مع هذا الطلب فقط', price:D.bump.price, img:D.bump.img, qty:1}] : []);
      const t = cartTotals(lines);
      const disc = pay === 'cod' ? 0 : D.onlineDiscount;
      let h = '';
      lines.forEach(l => { h += `<div class="line"><img src="${l.img}" alt=""><div><b>${l.name}</b><div style="color:var(--muted);font-size:13px">${l.detail||''}</div></div><b>${fmt(l.price)}</b></div>`; });
      $('#co-lines').innerHTML = h;
      $('#co-sub').textContent = fmt(t.sub);
      $('#co-ship').textContent = t.ship ? fmt(t.ship) : 'مجاني';
      $('#co-disc-row').style.display = disc ? 'flex' : 'none';
      $('#co-disc').textContent = '− ' + fmt(disc);
      const total = t.total - disc;
      $('#co-total').textContent = fmt(total);
      $('#co-btn').textContent = `تأكيد الطلب · ${fmt(total)}`;
      $$('.pm').forEach(p => p.classList.toggle('on', p.dataset.pay === pay));
    }
    $$('.pm').forEach(p => p.onclick = () => { pay = p.dataset.pay; render(); });
    const bi = $('#bump'); bi.onchange = () => { bump = bi.checked; render(); };
    $('#co-form').onsubmit = e => { e.preventDefault(); const f = e.target; if(!f.checkValidity()){ f.reportValidity(); return; } location.href = 'thank-you.html'; };
    render();
  }

  /* ---------- thank you ---------- */
  const ty = $('#ty-add');
  if(ty) ty.onclick = () => { ty.textContent = 'تمت الإضافة لطلبك ✓'; ty.disabled = true; };

  renderCart();

  // collection filters
  const fgrid = $('#f-grid');
  if(fgrid){
    const st = { gender: '', color: '' };
    const apply = () => {
      let n = 0;
      $$('.card', fgrid).forEach(c => { const ok = (!st.gender || c.dataset.gender === st.gender) && (!st.color || c.dataset.color === st.color); c.classList.toggle('hide', !ok); if(ok) n++; });
      const cnt = $('#f-count'); if(cnt) cnt.textContent = n === 1 ? 'منتج واحد' : n === 2 ? 'منتجان' : n + (n <= 10 ? ' منتجات' : ' منتجًا');
    };
    $$('[data-f]').forEach(b => b.onclick = () => {
      st[b.dataset.f] = b.dataset.v;
      $$(`[data-f="${b.dataset.f}"]`).forEach(x => x.classList.toggle('on', x === b));
      apply();
    });
    apply();
  }
})();
