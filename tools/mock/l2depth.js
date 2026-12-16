/* MOCK (JD, Dec 15): the item board (Level 2) restyled like the home page's sample market card.
   Injected into the real item page by tools/mock/l2depth.py; it reads the board's own rows, so every price, person,
   distance and condition is the page's real sample data. Nothing here ships until JD picks it. */
window.ckMockL2 = function () {
  const bk = document.querySelector('.book.gbk') || document.querySelector('.book');
  if (!bk || bk.__mock) return false;
  bk.__mock = 1;
  const wide = innerWidth > 760;
  const parse = r => {
    const q = s => { const e = r.querySelector(s); return e ? e.textContent.trim() : ''; };
    const av = r.querySelector('.l2by .av'), p4 = r.querySelector('.l2r4');
    return {
      px: q('.px'), note: q('.l2t'), cond: q('.l2c').replace(/·\s*$/, '').trim(), dist: q('.txd'),
      ini: av ? av.textContent.trim() : '', ac: av ? av.style.getPropertyValue('--ac') : '#888', shop: !!r.querySelector('.av.shop'),
      name: q('.l2by b'), st: q('.l2st').replace('★', ''), posted: p4 && p4.firstChild ? p4.firstChild.textContent.replace('Posted ', '').trim() : '',
      dl: q('.l2dl').replace(/^·\s*/, ''), art: (r.querySelector('.l2ph') || {}).innerHTML || ''
    };
  };
  const L = [...bk.querySelectorAll('.lvl>.l')].map(parse), R = [...bk.querySelectorAll('.lvl>.r')].map(parse);
  const num = s => +String(s).replace(/[^\d.]/g, '') || 0;
  const N = Math.max(L.length, R.length);
  const all = [...L, ...R].map(x => num(x.px)), lo = Math.min(...all), hi = Math.max(...all);
  const mid = L[0] && R[0] ? (num(L[0].px) + num(R[0].px)) / 2 : (lo + hi) / 2;
  const depth = (x, k) => Math.round(34 + 66 * Math.max(.08, 1 - k / Math.max(6, N)) * (.5 + .5 * (1 - Math.abs(num(x.px) - mid) / ((hi - lo) || 1))));
  const short = s => s.replace(/(\d+)([mhd]) ago/, '$1$2');
  const who = (x, side) => `<span class="dpwho">${wide ? `<span class="dpart" aria-hidden="true">${x.art}</span>` : ''}<i class="hmav${x.shop ? ' shop' : ''}" style="--ac:${x.ac}">${x.ini}</i><span class="dpn"><span class="dpnm"><b>${x.name}</b>${wide && x.st ? `<em>★${x.st}</em>` : ''}</span><small>${[!wide && x.st ? `<em>★${x.st}</em>` : '', x.dist, short(x.posted), wide ? x.dl : ''].filter(Boolean).join(' · ')}</small>${wide && x.note ? `<small class="dpnote">${x.note}</small>` : ''}</span></span>`;
  const cell = (x, k, side) => !x ? `<div class="hmc ${side} e"></div>` : side === 'a'
    ? `<div class="hmc a dpc" style="--w:${depth(x, k)}%">${who(x, side)}<b class="dppx${/\d/.test(x.px) ? '' : ' open'}">${/\d/.test(x.px) ? x.px : 'Open'}</b></div>`
    : `<div class="hmc b dpc" style="--w:${depth(x, k)}%"><b class="dppx${/\d/.test(x.px) ? '' : ' open'}">${/\d/.test(x.px) ? x.px : 'Open'}</b>${who(x, side)}</div>`;
  const rows = [...Array(N)].map((_, k) => `<div class="hmr dpr${k === 0 ? ' top' : ''}" style="--d:${Math.min(k, 8)}">${cell(L[k], k, 'a')}${cell(R[k], k, 'b')}</div>`).join('');
  /* the page's own figures: last price and fair value from the strip above the board */
  const fig = t => { const e = [...document.querySelectorAll('*')].find(e => e.children.length === 0 && e.textContent.trim() === t); const p = e && e.parentElement; return p ? (p.querySelector('b,strong,big') || p.lastElementChild || {}).textContent || '' : ''; };
  const figV = t => { const e = [...document.querySelectorAll('*')].find(e => e.children.length === 0 && e.textContent.trim() === t); if (!e) return 0; let n = e.nextElementSibling || e.parentElement.nextElementSibling; const m = (n ? n.textContent : '').match(/\$[\d,]+/); return m ? num(m[0]) : 0; };
  const last = figV('Last price') || num(L[0] && L[0].px), fair = figV('Fair value') || Math.round(mid);
  const pts = [fair * .93, fair * .97, fair * .95, fair * 1.02, fair * 1.06, last];
  const mn = Math.min(...pts, fair) * .98, mx = Math.max(...pts, fair) * 1.02, X = k => 4 + k * (152 / (pts.length - 1)), Y = v => 30 - ((v - mn) / (mx - mn || 1)) * 26;
  const path = pts.map((v, k) => `${k ? 'L' : 'M'}${X(k).toFixed(1)} ${Y(v).toFixed(1)}`).join(' ');
  const spark = `<svg class="hmspark" width="160" height="34" viewBox="0 0 160 34" aria-hidden="true"><defs><linearGradient id="dpsg" x1="0" y1="0" x2="160" y2="0" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#F5B82E"/><stop offset="1" stop-color="#67E8F9"/></linearGradient><linearGradient id="dpsa" x1="0" y1="0" x2="0" y2="34" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#67E8F9" stop-opacity=".22"/><stop offset="1" stop-color="#67E8F9" stop-opacity="0"/></linearGradient></defs><line x1="0" x2="160" y1="${Y(fair).toFixed(1)}" y2="${Y(fair).toFixed(1)}" class="hmfair"/><path d="${path} L${X(pts.length - 1)} 34 L${X(0)} 34 Z" fill="url(#dpsa)"/><path d="${path}" stroke="url(#dpsg)" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><circle cx="${X(pts.length - 1)}" cy="${Y(last).toFixed(1)}" r="3.2" fill="#67E8F9"/></svg>`;
  const more = (bk.querySelector('.lvmore') || {}).textContent || '';
  const spread = L[0] && R[0] ? num(R[0].px) - num(L[0].px) : 0;
  const card = document.createElement('div');
  card.className = 'hmbook dpb';
  card.innerHTML = `<div class="hmobh dph"><span class="a"><span>Wants <small>${L.length}</small></span><i>Highest first</i></span><span class="hmsp">Spread <b>$${spread.toLocaleString()}</b></span><span class="b"><span><small>${R.length}</small> Sellers</span><i>Lowest first</i></span></div>
   <div class="dpact"></div>
   <div class="hmob dpob">${rows}</div>
   <div class="hmft dpft"><div><small>Last deal</small><b>$${last.toLocaleString()}</b></div><div class="hmspw">${spark}<small>Recent deals</small></div><div class="r"><small>Fair value</small><b>$${fair.toLocaleString()}</b></div></div>
   <p class="dpmore">${more.replace(/offers/, 'sellers')}</p>`;
  /* the board's own buttons move into the card, so they keep working */
  const act = card.querySelector('.dpact');
  ['.bkd.a', '.spine', '.bkd.b'].forEach(s => { const e = bk.querySelector(s); if (e) act.appendChild(e); });
  bk.classList.add('dpmock');
  bk.appendChild(card);
  return true;
};
