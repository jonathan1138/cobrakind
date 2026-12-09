  // compact layout string -> layout: C R n PAL(n*3) GRID(C*R) TITLE(3) LEFT(3) FRAME(3); 12-bit colours
  const x3 = s => '#' + s.split('').map(c => c + c).join('');
  function dec(s) {
    const cols = +s[0], rows = +s[1], n = parseInt(s[2], 16), pal = [];
    let k = 3; for (let j = 0; j < n; j++, k += 3) pal.push(x3(s.slice(k, k + 3)));
    const grid = []; for (let j = 0; j < cols * rows; j++) grid.push(pal[parseInt(s[k++], 16)] || pal[0]);
    return { cols, rows, grid, title: x3(s.slice(k, k + 3)), left: x3(s.slice(k + 3, k + 6)), frame: x3(s.slice(k + 6, k + 9)) } }
  // no real picture: a made-up layout from the item's own colours (never violet), so every item still gets the new form
  const novi = h => { const [r, g, b] = rgb(h).map(v => v / 255), mx = Math.max(r, g, b), mn = Math.min(r, g, b), d = mx - mn; if (d < .12) return h;
    let H = mx === r ? ((g - b) / d) % 6 : mx === g ? (b - r) / d + 2 : (r - g) / d + 4; H *= 60; if (H < 0) H += 360;
    return H >= 252 && H <= 324 ? mix(h, '#3F6FB8', .7) : h };
  function synth(seed, C, tall = true) {
    C = C.map(novi); const h = hsh(String(seed)), [cols, rows] = Array.isArray(tall) ? tall : tall ? [5, 7] : [8, 5], grid = [], ang = (h % 4);
    for (let j = 0; j < rows; j++) for (let i = 0; i < cols; i++) {
      const t = ang === 0 ? j / rows : ang === 1 ? (i + j) / (cols + rows) : ang === 2 ? Math.hypot(i - cols / 2, j - rows / 2) / Math.hypot(cols / 2, rows / 2) : (cols - i + j) / (cols + rows);
      const b = Math.min(2, Math.floor(t * 3 + ((h >>> ((i * 3 + j) % 24)) % 100) / 260)); grid.push(C[1 + b] || C[1]) }
    return { cols, rows, grid, title: C[3] || '#F6F3EA', left: C[0], frame: C[0] } }
  const pop = (function () {
  let N = 0;
  const esc = s => String(s ?? '').replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' })[c]);
  const dec = s => String(s ?? '').replace(/&amp;/g, '&').replace(/&#39;|&apos;/g, "'").replace(/&quot;/g, '"');
  const rgb = h => [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16));
  const lum = h => { const [r, g, b] = rgb(h).map(v => { v /= 255; return v <= .03928 ? v / 12.92 : ((v + .055) / 1.055) ** 2.4 }); return .2126 * r + .7152 * g + .0722 * b };
  const mix = (a, b, t) => '#' + rgb(a).map((v, i) => Math.round(v + (rgb(b)[i] - v) * t).toString(16).padStart(2, '0')).join('');
  const ink = h => lum(h) > .42 ? '#14161C' : '#F6F3EA';
  const hsh = s => { let h = 2166136261; for (const c of s) { h ^= c.charCodeAt(0); h = Math.imul(h, 16777619) } return h >>> 0 };
  // line colours: [box, header text / accent]; none violet
  const LINE = { 'Star Wars': ['#17181B', '#F2C94C'], 'Marvel': ['#C8102E', '#F6F3EA'], 'Disney': ['#2563A8', '#F6F3EA'], 'Television': ['#1F6F8B', '#F6F3EA'],
    'Movies': ['#B3122E', '#F6F3EA'], 'Animation': ['#F08A24', '#17181B'], 'Games': ['#2E8B57', '#F6F3EA'], 'DC Heroes': ['#1E4FA8', '#F6F3EA'], 'Music': ['#24252A', '#F0A0B8'],
    'Harry Potter': ['#6B1E2B', '#D8B45A'], 'Ad Icons': ['#D9372B', '#F7D046'], 'Rides': ['#0E7C86', '#F6F3EA'], 'WWE': ['#151515', '#D62828'], 'Freddy Funko': ['#F28C28', '#17181B'],
    'Football': ['#0B5394', '#F6F3EA'], 'Game of Thrones': ['#2B2B2B', '#C9B37E'], 'Pop! Asia': ['#D84A3A', '#F6F3EA'], 'Icons': ['#2B2B2B', '#E6C35C'], 'Retro Toys': ['#E9503A', '#F7D046'], '8-Bit': ['#2C6E49', '#F6F3EA'] };
  const SPARE = ['#2563A8', '#B3122E', '#2E8B57', '#F08A24', '#1F6F8B', '#C8102E', '#0E7C86', '#24252A'];
  const SHOP = [[/sdcc|nycc|eccc|wondercon|convention|fall con|summer con/i, '#E8B83A', '#17181B'], [/hot topic/i, '#111111', '#E23B3B'], [/walmart/i, '#1E5BB8', '#F7D046'],
    [/amazon/i, '#232F3E', '#F29A2E'], [/target/i, '#CC0000', '#F6F3EA'], [/gamestop/i, '#111111', '#E23B3B'], [/funko shop|funko/i, '#F28C28', '#17181B'], [/boxlunch/i, '#2C8C8C', '#F6F3EA'],
    [/collector corps/i, '#C8102E', '#F6F3EA'], [/barnes/i, '#2F5D3A', '#F6F3EA'], [/walgreens/i, '#E31837', '#F6F3EA'], [/best buy/i, '#0046BE', '#FFE000'], [/.*/, '#F6F3EA', '#17181B']];
  const SKIN = ['#F5D2B8', '#E8B894', '#C98E6B', '#9C6644', '#6B4430', '#F1C27D'], HAIR = ['#2B1B12', '#5A3A22', '#C9A26B', '#E8D27A', '#9A9A9A', '#B8392F', '#1B1B1B'];
  const OUT = ['#2E6FB8', '#C8102E', '#2E8B57', '#E8B83A', '#1F6F8B', '#E9503A', '#3A3F4A', '#F6F3EA', '#0E7C86', '#8B5A2B'];

  function figure(cx, base, s, h, o) { // a generic vinyl figure: big head, small body; colours only
    const skin = o.glow ? '#BDF5B0' : SKIN[h % SKIN.length], hair = o.glow ? '#8BE07A' : HAIR[(h >>> 3) % HAIR.length], suit = o.glow ? '#9EEB8E' : OUT[(h >>> 6) % OUT.length], suit2 = OUT[(h >>> 9) % OUT.length];
    const st = 'stroke="#17181B" stroke-width=".8" stroke-linejoin="round"', y = base;
    const hw = 17 * s, hh = 15 * s, hy = y - 36 * s;
    return `<ellipse cx="${cx}" cy="${y + 1}" rx="${13 * s}" ry="${2.4 * s}" fill="#000" opacity=".18"/>
      <rect x="${cx - 7.5 * s}" y="${y - 7 * s}" width="${6.6 * s}" height="${7 * s}" rx="${1.5 * s}" fill="${mix(suit2, '#17181B', .45)}" ${st}/><rect x="${cx + .9 * s}" y="${y - 7 * s}" width="${6.6 * s}" height="${7 * s}" rx="${1.5 * s}" fill="${mix(suit2, '#17181B', .45)}" ${st}/>
      <rect x="${cx - 12 * s}" y="${y - 22 * s}" width="${5 * s}" height="${13 * s}" rx="${2.5 * s}" fill="${suit}" ${st}/><rect x="${cx + 7 * s}" y="${y - 22 * s}" width="${5 * s}" height="${13 * s}" rx="${2.5 * s}" fill="${suit}" ${st}/>
      <rect x="${cx - 8.5 * s}" y="${y - 23 * s}" width="${17 * s}" height="${17 * s}" rx="${3 * s}" fill="${suit}" ${st}/><rect x="${cx - 8.5 * s}" y="${y - 12 * s}" width="${17 * s}" height="${2.4 * s}" fill="${suit2}"/>
      <ellipse cx="${cx}" cy="${hy}" rx="${hw}" ry="${hh}" fill="${skin}" ${st}/>
      <path d="M${cx - hw} ${hy - 1 * s} Q${cx - hw} ${hy - hh - 3 * s} ${cx} ${hy - hh - 1 * s} Q${cx + hw} ${hy - hh - 3 * s} ${cx + hw} ${hy - 1 * s} Q${cx + hw * .55} ${hy - hh * .55} ${cx} ${hy - hh * .62} Q${cx - hw * .55} ${hy - hh * .55} ${cx - hw} ${hy - 1 * s}Z" fill="${hair}" ${st}/>
      <ellipse cx="${cx - 6.2 * s}" cy="${hy + 2.5 * s}" rx="${2.6 * s}" ry="${3 * s}" fill="#17181B"/><ellipse cx="${cx + 6.2 * s}" cy="${hy + 2.5 * s}" rx="${2.6 * s}" ry="${3 * s}" fill="#17181B"/>
      <ellipse cx="${cx - 8 * s}" cy="${hy - 6 * s}" rx="${5 * s}" ry="${2.4 * s}" fill="#fff" opacity=".28"/>`
  }

  function pop(m) {
    const id = 'f' + (++N), t = dec(m.t), h = hsh(t + m.i), line = m.l || 'Pop!', L = LINE[line] || [SPARE[hsh(line) % SPARE.length], '#F6F3EA'];
    const box = L[0], acc = L[1], win = mix(box, '#FFFFFF', .86);
    const main = t.replace(/\s*[\(\[].*$/, '') || t, extra = (t.match(/[\(\[]([^\)\]]+)[\)\]]/g) || []).map(x => x.slice(1, -1)).filter(x => !/^(2-pack|sdcc|nycc|eccc)$/i.test(x)).slice(0, 2).join(' · ');
    const v = (m.v || (t.match(/glow|flocked|metallic|chrome|diamond|glitter|chase/i) || [''])[0]).toString();
    const two = m.pk || /2-pack|&/.test(t), ride = /ride/i.test(line);
    // white box: the line's colour on the side panel, the header band, the window frame and the name
    const paper = '#F4F2EC', lc = lum(box) > .7 ? mix(box, '#000000', .35) : box, hdText = lum(acc) > .4 && Math.abs(lum(acc) - lum(lc)) > .25 ? acc : '#F6F3EA';
    let s = `<rect x="0" y="0" width="100" height="128" rx="3" fill="${lc}"/><rect x="6" y="0" width="94" height="128" rx="3" fill="${paper}"/><rect x="6" y="0" width="94" height="128" rx="3" fill="none" stroke="#000000" stroke-opacity=".12" stroke-width=".6"/>`;
    s += `<rect x="10" y="4" width="86" height="15" rx="2.5" fill="${lc}"/><text x="14" y="14.6" font-family="Space Grotesk,sans-serif" font-weight="700" font-size="${Math.min(8.4, 60 / Math.max(6, line.length) * 1.5).toFixed(1)}" fill="${hdText}" letter-spacing=".2">${esc(line.toUpperCase().slice(0, 18))}</text>`;
    if (m.n) s += `<circle cx="88" cy="11.5" r="8.4" fill="${paper}" stroke="${lc}" stroke-width="1.4"/><text x="88" y="${14.4}" text-anchor="middle" font-family="Space Grotesk,sans-serif" font-weight="700" font-size="${m.n.length > 3 ? 6 : 8}" fill="${lc}">${esc(m.n)}</text>`;
    // window with the figure(s)
    s += `<defs><clipPath id="${id}w"><rect x="12" y="23" width="82" height="76" rx="4"/></clipPath><linearGradient id="${id}g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${mix(win, '#FFFFFF', .35)}"/><stop offset="1" stop-color="${mix(win, box, .25)}"/></linearGradient></defs>`;
    s += `<rect x="12" y="23" width="82" height="76" rx="4" fill="url(#${id}g)" stroke="${lc}" stroke-width="1.6"/><g clip-path="url(#${id}w)">`;
    if (ride) s += `<path d="M20 91 Q22 78 34 76 L46 68 H66 L76 76 Q88 78 88 91 Z" fill="${OUT[h % OUT.length]}" stroke="#17181B" stroke-width=".8"/><circle cx="34" cy="92" r="5.5" fill="#24252A"/><circle cx="74" cy="92" r="5.5" fill="#24252A"/>` + figure(56, 74, .62, h, { glow: /glow/i.test(v) });
    else if (two) s += figure(36, 93, .8, h, { glow: /glow/i.test(v) }) + figure(70, 93, .8, hsh(t + 'b'), { glow: /glow/i.test(v) });
    else s += figure(53, 94, 1.08, h, { glow: /glow/i.test(v) });
    s += `<path d="M12 23 L48 23 L12 64 Z" fill="#fff" opacity=".10"/></g>`;
    if (v) s += `<g clip-path="url(#${id}w)"><path d="M70 23 L94 23 L94 47 Z" fill="${/glow/i.test(v) ? '#6EE05A' : /metal|chrome|gold/i.test(v) ? '#D9B44A' : /diamond|glitter/i.test(v) ? '#9FD6F0' : /chase/i.test(v) ? '#17181B' : '#E9503A'}"/><text transform="translate(86.5 31.5) rotate(45)" text-anchor="middle" font-family="Inter,sans-serif" font-weight="800" font-size="${Math.min(4.4, 26 / Math.max(1, v.split(/\s/)[0].slice(0, 9).length)).toFixed(2)}" fill="${/chase/i.test(v) ? '#F2C94C' : '#17181B'}">${esc(v.split(/\s/)[0].toUpperCase().slice(0, 9))}</text></g>`;
    if (m.x) { const [, bg, fg] = SHOP.find(r => r[0].test(m.x)), w = String(m.x).toUpperCase().replace(/MARVEL COLLECTOR CORPS/, 'COLLECTOR CORPS').split(/\s+/), l1 = [], l2 = [];
      w.forEach(x => (!l2.length && (l1.join(' ') + ' ' + x).trim().length <= 8 ? l1 : l2).push(x));
      const fit = (s, mx) => { const n = s.length; return Math.min(mx, 15.5 / Math.max(1, n) * 1.75) };
      const a1 = l1.join(' ') || l2.shift() || '', a2 = l2.join(' ').slice(0, 10);
      s += `<circle cx="23" cy="88" r="10.5" fill="${bg}" stroke="${mix(bg, '#000000', .3)}" stroke-width=".8"/><text x="23" y="${a2 ? 87 : 89.4}" text-anchor="middle" font-family="Inter,sans-serif" font-weight="800" font-size="${fit(a1, 4.4).toFixed(2)}" fill="${fg}">${esc(a1)}</text>${a2 ? `<text x="23" y="92" text-anchor="middle" font-family="Inter,sans-serif" font-weight="800" font-size="${fit(a2, 4).toFixed(2)}" fill="${fg}">${esc(a2)}</text>` : ''}` }
    // name panel
    const ti = lum(box) > .7 ? mix(box, '#000000', .45) : box, fs = Math.min(9, 80 / Math.max(8, main.length) * 1.7);
    s += `<text x="53" y="${extra ? 110 : 113}" text-anchor="middle" font-family="Space Grotesk,sans-serif" font-weight="700" font-size="${fs.toFixed(1)}" fill="${ti}"${main.length * fs * .55 > 82 ? ' textLength="82" lengthAdjust="spacingAndGlyphs"' : ''}>${esc(main)}</text>`;
    if (extra) s += `<text x="53" y="118" text-anchor="middle" font-family="Inter,sans-serif" font-weight="700" font-size="4.2" fill="${ti}" opacity=".85">${esc(extra.slice(0, 34))}</text>`;
    s += `<text x="53" y="124.5" text-anchor="middle" font-family="Inter,sans-serif" font-weight="700" font-size="3.4" fill="${ti}" opacity=".6" letter-spacing=".5">${esc([m.s && m.s !== line ? m.s : '', m.y || ''].filter(Boolean).join(' · ').toUpperCase().slice(0, 40))}</text>`;
    return `<svg viewBox="0 0 100 128" role="img" aria-label="${esc(t)} box (drawn)">${s}</svg>`
  }
  return pop })();
  return { box, pin, dec, synth, field, pop };
