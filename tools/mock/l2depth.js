/* MOCK v2 (JD, Dec 15): the item board (Level 2) in the home sample card's style, kept as simple as that card.
   Fixes from the review: bars show real depth (how many at this price or better), one detail per row, seller photos kept,
   12px minimum and darker small text, one colour family (marigold wants, cyan sellers), the grow-in plays once.
   Injected into the real item page by tools/mock/l2depth.py; it reads the board's own rows. Nothing here ships yet. */
window.ckMockL2 = function () {
  const bk = document.querySelector('.book.gbk') || document.querySelector('.book');
  if (!bk || bk.__mock) return false;
  bk.__mock = 1;
  const wide = innerWidth > 760;
  const parse = r => {
    const q = s => { const e = r.querySelector(s); return e ? e.textContent.trim() : ''; };
    const av = r.querySelector('.l2by .av');
    return { px: q('.px'), cond: q('.l2c').replace(/·\s*$/, '').trim(), dist: q('.txd'), ini: av ? av.textContent.trim() : '',
      ac: av ? av.style.getPropertyValue('--ac') : '#888', shop: !!r.querySelector('.av.shop'), name: q('.l2by b'),
      st: q('.l2st').replace('★', ''), art: (r.querySelector('.l2ph') || {}).innerHTML || '' };
  };
  const L = [...bk.querySelectorAll('.lvl>.l')].map(parse), R = [...bk.querySelectorAll('.lvl>.r')].map(parse);
  const num = s => +String(s).replace(/[^\d.]/g, '') || 0, has = s => /\d/.test(s);
  /* depth: how many people want it at this price or more (wants) / sell at this price or less (sellers), as a share of the
     deeper side, so both sides share one scale and a thin market looks thin */
  const deep = Math.max(L.length, R.length, 1);
  const cum = (X, k, want) => { const p = num(X[k].px); if (!has(X[k].px)) return k + 1; return X.filter(x => has(x.px) && (want ? num(x.px) >= p : num(x.px) <= p)).length; };
  const W = (X, k, want) => Math.round(14 + 86 * cum(X, k, want) / deep);
  const who = (x, side) => `<span class="dpwho">${side === 'b' ? `<span class="dpart" aria-hidden="true">${x.art}</span>` : `<i class="hmav${x.shop ? ' shop' : ''}" style="--ac:${x.ac}">${x.ini}</i>`}<span class="dpn"><b>${x.name}</b><small>${wide ? [x.dist, x.cond, x.st ? '★' + x.st : ''].filter(Boolean).join(' · ') : x.dist}</small></span></span>`;
  const px = x => `<b class="dppx${has(x.px) ? '' : ' open'}">${has(x.px) ? x.px : 'Open'}</b>`;
  /* phones: the price on top and "name · distance" under it, so nothing is cut off in a half-width row */
  const pic = (x, side) => side === 'b' ? `<span class="dpart" aria-hidden="true">${x.art}</span>` : `<i class="hmav${x.shop ? ' shop' : ''}" style="--ac:${x.ac}">${x.ini}</i>`;
  const stack = (x, side) => `<span class="dpst">${px(x)}<small><b>${x.name}</b> · ${x.dist}</small></span>`;
  const cell = (X, k, side) => { const x = X[k]; if (!x) return `<div class="hmc ${side} e"></div>`;
    if (!wide) return side === 'a' ? `<div class="hmc a dpc dpm" style="--w:${W(X, k, true)}%">${pic(x, 'a')}${stack(x, 'a')}</div>` : `<div class="hmc b dpc dpm" style="--w:${W(X, k, false)}%">${stack(x, 'b')}${pic(x, 'b')}</div>`;
    return side === 'a' ? `<div class="hmc a dpc" style="--w:${W(X, k, true)}%">${who(x, 'a')}${px(x)}</div>` : `<div class="hmc b dpc" style="--w:${W(X, k, false)}%">${px(x)}${who(x, 'b')}</div>`; };
  const N = Math.max(L.length, R.length);
  const rows = [...Array(N)].map((_, k) => `<div class="hmr dpr${k === 0 ? ' top' : ''}" style="--d:${Math.min(k, 8)}">${cell(L, k, 'a')}${cell(R, k, 'b')}</div>`).join('');
  const figV = t => { const e = [...document.querySelectorAll('*')].find(e => e.children.length === 0 && e.textContent.trim() === t); if (!e) return 0; const n = e.nextElementSibling || e.parentElement.nextElementSibling; const m = (n ? n.textContent : '').match(/\$[\d,]+/); return m ? num(m[0]) : 0; };
  const last = figV('Last price') || num(L[0] && L[0].px), fair = figV('Fair value') || last;
  const pts = [fair * .93, fair * .97, fair * .95, fair * 1.02, fair * 1.06, last];
  const mn = Math.min(...pts, fair) * .98, mx = Math.max(...pts, fair) * 1.02, X = k => 4 + k * (112 / (pts.length - 1)), Y = v => 30 - ((v - mn) / (mx - mn || 1)) * 26;
  const path = pts.map((v, k) => `${k ? 'L' : 'M'}${X(k).toFixed(1)} ${Y(v).toFixed(1)}`).join(' ');
  const spark = `<svg class="hmspark" width="120" height="34" viewBox="0 0 120 34" aria-hidden="true"><defs><linearGradient id="dpsg" x1="0" y1="0" x2="120" y2="0" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#F5B82E"/><stop offset="1" stop-color="#67E8F9"/></linearGradient><linearGradient id="dpsa" x1="0" y1="0" x2="0" y2="34" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#67E8F9" stop-opacity=".22"/><stop offset="1" stop-color="#67E8F9" stop-opacity="0"/></linearGradient></defs><line x1="0" x2="120" y1="${Y(fair).toFixed(1)}" y2="${Y(fair).toFixed(1)}" class="hmfair"/><path d="${path} L${X(pts.length - 1)} 34 L${X(0)} 34 Z" fill="url(#dpsa)"/><path d="${path}" stroke="url(#dpsg)" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><circle cx="${X(pts.length - 1)}" cy="${Y(last).toFixed(1)}" r="3.2" fill="#67E8F9"/></svg>`;
  const lot = ((bk.querySelector('.lvmore') || {}).textContent || '').match(/Also in.*$/);
  const spread = L[0] && R[0] && has(L[0].px) && has(R[0].px) ? num(R[0].px) - num(L[0].px) : 0;
  /* the grow-in plays on the first visit only, and never for reduced motion */
  let seen = false; try { seen = !!localStorage.getItem('ck-l2anim'); localStorage.setItem('ck-l2anim', '1'); } catch (e) {}
  const card = document.createElement('div');
  card.className = 'hmbook dpb' + (seen ? ' still' : '');
  card.innerHTML = `<div class="hmobh dph"><span class="a">Wants <small>${L.length}</small></span><span class="hmsp">Spread <b>$${spread.toLocaleString()}</b></span><span class="b"><small>${R.length}</small> Sellers</span></div>
   <div class="dpact"></div>
   <div class="hmob dpob">${rows}</div>
   <p class="dpkey">Bars show how many want it at that price or more, and how many sell at that price or less.</p>
   <div class="hmft dpft"><div><small>Last deal</small><b>$${last.toLocaleString()}</b></div><div class="hmspw">${spark}<small>Recent deals</small></div><div class="r"><small>Fair value</small><b>$${fair.toLocaleString()}</b></div></div>
   ${lot ? `<p class="dpmore">${lot[0]}</p>` : ''}`;
  const act = card.querySelector('.dpact');
  ['.bkd.a', '.spine', '.bkd.b'].forEach(s => { const e = bk.querySelector(s); if (e) act.appendChild(e); });
  bk.classList.add('dpmock');
  bk.appendChild(card);
  return true;
};
