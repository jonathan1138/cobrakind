/* MOCKS (JD, Dec 15): the home card's design language in four more places. Injected into the real pages by
   tools/mock/more.py; each reads the page's own data where it exists. Nothing here ships yet. */
var ckEsc = s => String(s == null ? '' : s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
var ckNum = s => +String(s).replace(/[^\d.]/g, '') || 0;

/* 1. Reviews board: a two-sided ladder. Each review is a row, its bar is its agree count (real), the middle pill the split */
window.ckMockReviews = function () {
  const bk = document.querySelector('.book.gbk') || document.querySelector('.book'); if (!bk || bk.__mock) return false; bk.__mock = 1;
  const wide = innerWidth > 760;
  const P = r => ({ ini: (r.querySelector('.av') || {}).textContent || '', ac: (r.querySelector('.av') || { style: { getPropertyValue: () => '#888' } }).style.getPropertyValue('--ac'),
    txt: (r.querySelector('.txt') || {}).textContent || '', who: ((r.querySelector('.tx small') || {}).textContent || '').replace(/ owns it| played it| owned it/, ''),
    n: ckNum((r.querySelector('.agree b') || {}).textContent || '0') });
  const L = [...bk.querySelectorAll('.lvl>.l')].map(P), R = [...bk.querySelectorAll('.lvl>.r')].map(P);
  const mx = Math.max(1, ...L.map(x => x.n), ...R.map(x => x.n)), N = Math.max(L.length, R.length);
  const cell = (x, side, k) => !x ? `<div class="hmc ${side} e"></div>` : `<div class="hmc ${side} dpc rvc" style="--w:${Math.round(12 + 88 * x.n / mx)}%"><span class="rvw"><span class="rvtop">${side === 'a' ? `<small><i class="hmav" style="--ac:${x.ac}">${ckEsc(x.ini)}</i>${ckEsc(x.who.split(' ').slice(0, 2).join(' '))}</small><b class="rvn">▲ ${x.n}</b>` : `<b class="rvn">▲ ${x.n}</b><small>${ckEsc(x.who.split(' ').slice(0, 2).join(' '))}<i class="hmav" style="--ac:${x.ac}">${ckEsc(x.ini)}</i></small>`}</span><span class="rvq">${ckEsc(x.txt)}</span></span></div>`;
  const rows = [...Array(Math.min(N, 12))].map((_, k) => `<div class="hmr dpr${k === 0 ? ' top' : ''}" style="--d:${Math.min(k, 8)}">${cell(L[k], 'a', k)}${cell(R[k], 'b', k)}</div>`).join('');
  const card = document.createElement('div'); card.className = 'hmbook dpb rvb';
  card.innerHTML = `<div class="hmobh dph"><span class="a">Good Stuff <small>${L.length}</small></span><span class="hmsp">Recommend <b>${Math.round(100 * L.length / Math.max(1, L.length + R.length))}%</b></span><span class="b"><small>${R.length}</small> Ugh</span></div>
   <div class="dpact"></div><div class="hmob dpob">${rows}</div>
   <p class="dpkey">Bars show how many people agree with each review. Most agreed first.</p>`;
  const act = card.querySelector('.dpact'); ['.bkd.a', '.bkd.b'].forEach(s => { const e = bk.querySelector(s); if (e) act.appendChild(e); });
  bk.classList.add('dpmock'); bk.appendChild(card); return true;
};

/* 2. Watchlist rows: the two grey boxes become one mini market: top want, the spread pill, lowest ask */
window.ckMockWatch = function () {
  const R = [...document.querySelectorAll('.wlr .wlrow')]; if (!R.length || R[0].__mock) return false;
  R.forEach((r, k) => { r.__mock = 1; const a = r.querySelector('.wq.a b'), b = r.querySelector('.wq.b b'); const av = a ? a.textContent : '', bv = b ? b.textContent : '';
    const hasA = /\d/.test(av), hasB = /\d/.test(bv), sp = hasA && hasB ? ckNum(bv) - ckNum(av) : null;
    const s = document.createElement('span'); s.className = 'wsx' + (sp === 0 ? ' met' : '');
    s.innerHTML = `<span class="wsa${hasA ? '' : ' none'}"><b>${hasA ? av : '–'}</b><small>want</small></span><span class="wsp2">${sp == null ? 'No spread' : sp <= 0 ? 'Ready to deal' : '$' + sp.toLocaleString()}</span><span class="wsb${hasB ? '' : ' none'}"><b>${hasB ? bv : '–'}</b><small>ask</small></span>`;
    const q = r.querySelector('.wq.a'); if (q) q.parentNode.insertBefore(s, q); r.querySelectorAll('.wq').forEach(e => e.remove()); });
  document.documentElement.classList.add('wlmock'); return true;
};

/* 3. A deal in Messages: watch the spread close. Each counter is a row; the bars come in from both sides and the pill
   between them shrinks until it reads Deal */
window.ckMockDeal = function () {
  const em = [...document.querySelectorAll('#app p,#app div')].find(e => e.children.length === 0 && /No messages yet/.test(e.textContent));
  const host = em ? em.parentElement : (document.querySelector('.thpane') || document.querySelector('#app .w')); if (!host || host.__mock) return false; host.__mock = 1;
  const steps = [['ask', 219, 'Pixel Pawn listed it', '1d'], ['bid', 190, 'You offered', '5h'], ['ask', 212, 'Pixel Pawn countered', '4h'], ['bid', 205, 'You countered', '2h'], ['ask', 208, 'Pixel Pawn countered', '1h'], ['deal', 208, 'You accepted', 'now']];
  let bid = null, ask = null; const lo = 180, hi = 225, pos = v => Math.round(100 * (v - lo) / (hi - lo));
  const rows = steps.map((s, k) => { if (s[0] === 'ask') ask = s[1]; else if (s[0] === 'bid') bid = s[1]; else { bid = ask = s[1]; }
    const sp = bid != null && ask != null ? ask - bid : null, deal = s[0] === 'deal';
    return `<div class="ngr${deal ? ' ngdone' : ''}" style="--d:${k}"><div class="ngtrack"><i class="nga" style="--p:${bid == null ? 0 : pos(bid)}%"></i><i class="ngb" style="--p:${ask == null ? 100 : pos(ask)}%"></i>
      ${bid != null ? `<b class="ngpa" style="--p:${pos(bid)}%">$${bid}</b>` : ''}${ask != null && !deal ? `<b class="ngpb" style="--p:${pos(ask)}%">$${ask}</b>` : ''}</div>
      <div class="ngmeta"><span>${ckEsc(s[2])} <small>${s[3]}</small></span><span class="hmsp${deal ? ' ok' : ''}">${deal ? 'Deal <b>$' + s[1] + '</b>' : sp == null ? 'Asking' : 'Spread <b>$' + sp + '</b>'}</span></div></div>`; }).join('');
  const card = document.createElement('div'); card.className = 'hmbook dpb ngb2';
  card.innerHTML = `<div class="hmbh"><span class="hmart" aria-hidden="true">${window.__ngart || ''}</span><div><b>The Legend of Zelda - A Link to the Past</b><small>SNES, Complete in box · with Pixel Pawn</small></div><span class="hmtag">Deal</span></div>
   <div class="hmobh dph"><span class="a">You <small>buying</small></span><span class="hmsp">Spread <b>$19 → $0</b></span><span class="b"><small>selling</small> Pixel Pawn</span></div>
   <div class="ngl">${rows}</div>
   <div class="hmft dpft"><div><small>Fair value</small><b>$243</b></div><div class="hmspw"><small>You paid $11 under fair value</small></div><div class="r"><small>Deal</small><b>$208</b></div></div>`;
  host.innerHTML = ''; host.appendChild(card); return true;
};

/* 4. Listing page: one strip under the price that says where it sits: best want, this price, the spread */
window.ckMockListing = function (bestWant, nSell, rank) {
  const pp = document.querySelector('.ppprice'); if (!pp || pp.__mock) return false; pp.__mock = 1;
  const me = ckNum((pp.querySelector('b') || {}).textContent), sp = me - bestWant;
  const s = document.createElement('div'); s.className = 'lpx';
  s.innerHTML = `<span class="lpa"><small>Best want</small><b>$${bestWant}</b></span><span class="hmsp">Spread <b>$${sp}</b></span><span class="lpb"><small>${rank === 1 ? 'Lowest of ' + nSell : 'Seller ' + rank + ' of ' + nSell}</small><b>$${me}</b></span><i class="lpbar"><i style="--w:${Math.max(8, Math.min(100, Math.round(100 * bestWant / me)))}%"></i></i>`;
  pp.parentNode.insertBefore(s, pp.nextSibling); return true;
};

/* 3b. The same closing picture inside a real conversation (JD, Dec 15): a strip in the deal box under the chat shows where the
   two prices stand now, and History opens the whole negotiation as the closing card. Reads the thread itself. */
window.ckMockDealIn = function () {
  const id = +(location.hash.match(/messages-(\d+)/) || [])[1]; let T = []; try { T = JSON.parse(localStorage.getItem('ck-threads') || '[]'); } catch (e) {}
  const th = T.find(t => t.id === id); const fl = document.querySelector('section.flow'); if (!th || !fl || fl.__mock) return false; fl.__mock = 1;
  const f = th.with.n.split(' ')[0], ago = ts => { const m = Math.max(1, Math.round((Date.now() - ts) / 6e4)); return m < 60 ? m + 'm' : m < 1440 ? Math.round(m / 60) + 'h' : Math.round(m / 1440) + 'd'; };
  const steps = [['ask', th.about.price, `${f} listed it`, th.about.price ? ago(th.id - 864e5) : '']];
  th.msgs.forEach(m => { if (m.from === 'me' && m.offer) steps.push(['bid', m.offer, steps.some(s => s[0] === 'bid') ? 'You countered' : 'You offered', ago(m.ts)]); else if (m.from === 'them' && m.counter) steps.push(['ask', m.counter, `${f} countered`, ago(m.ts)]); });
  const V = steps.map(s => s[1]), lo = Math.min(...V) * .96, hi = Math.max(...V) * 1.02, pos = v => Math.round(100 * (v - lo) / (hi - lo));
  let bid = null, ask = null, first = null;
  const rows = steps.map((s, k) => { if (s[0] === 'ask') ask = s[1]; else bid = s[1]; const sp = bid != null && ask != null ? ask - bid : null; if (first == null && sp != null) first = sp;
    return `<div class="ngr" style="--d:${k}"><div class="ngtrack"><i class="nga" style="--p:${bid == null ? 0 : pos(bid)}%"></i><i class="ngb" style="--p:${ask == null ? 100 : pos(ask)}%"></i>${bid != null ? `<b class="ngpa" style="--p:${pos(bid)}%">$${bid}</b>` : ''}${ask != null ? `<b class="ngpb" style="--p:${pos(ask)}%">$${ask}</b>` : ''}</div>
      <div class="ngmeta"><span>${s[2]} <small>${s[3]}</small></span><span class="hmsp">${sp == null ? 'Asking' : 'Spread <b>$' + sp + '</b>'}</span></div></div>`; }).join('');
  const sp = bid != null && ask != null ? ask - bid : null;
  /* the strip in the deal box: you on the left, them on the right, the gap between */
  const strip = document.createElement('div'); strip.className = 'ngstrip';
  strip.innerHTML = `<span class="a"><small>You</small><b>$${bid}</b></span><span class="ngmid"><i class="ngl1"></i><span class="hmsp">Spread <b>$${sp}</b></span><i class="ngl2"></i></span><span class="b"><small>${f}</small><b>$${ask}</b></span>`;
  const r1 = fl.querySelector('.flr1'); fl.insertBefore(strip, r1 ? r1.nextSibling : null);
  const card = `<div class="hmbook dpb ngb2"><div class="hmobh dph"><span class="a">You <small>buying</small></span><span class="hmsp">Spread <b>$${first} → $${sp}</b></span><span class="b"><small>selling</small> ${f}</span></div><div class="ngl">${rows}</div>
    <div class="hmft dpft"><div><small>You offered</small><b>$${bid}</b></div><div class="hmspw"><small>${sp} to go</small></div><div class="r"><small>${f} asks</small><b>$${ask}</b></div></div><section class="flow f-now ngactw"><div class="flb ngact"></div></section></div>`;
  const hb = fl.querySelector('[data-flhist]');
  if (hb) { hb.disabled = false; hb.onclick = e => { e.preventDefault(); e.stopImmediatePropagation();
    let bg = document.getElementById('dsheet'); if (bg) bg.remove();
    document.body.insertAdjacentHTML('beforeend', `<div class="dsbg" id="dsheet"><div class="dsheet ngsh thpane" role="dialog" aria-modal="true" aria-label="How the price moved"><button type="button" class="dsx" aria-label="Close">×</button><h2>How the price moved</h2>${card}</div></div>`);
    bg = document.getElementById('dsheet'); const act = bg.querySelector('.ngact');
    fl.querySelectorAll('.flb .fb').forEach(b => { const c = b.cloneNode(true); c.onclick = () => { bg.remove(); b.click(); }; act.appendChild(c); });
    const close = () => bg.remove(); bg.onclick = e => { if (e.target === bg) close(); }; bg.querySelector('.dsx').onclick = close; }; }
  return true;
};
