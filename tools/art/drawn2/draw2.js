/* Drawn v2: the item's own box or backglass, drawn from facts plus a colour layout of the real picture.
   Nothing from the artwork is copied: the art panel is the real picture's colours, in the places they sit,
   softened into fields, with a print texture. Title, publisher, year and platform form are drawn as type and shapes. */
(function () {
  let N = 0;
  const esc = s => String(s ?? '').replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' })[c]);
  const rgb = h => [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16));
  const lum = h => { const [r, g, b] = rgb(h).map(v => { v /= 255; return v <= .03928 ? v / 12.92 : ((v + .055) / 1.055) ** 2.4 }); return .2126 * r + .7152 * g + .0722 * b };
  const mix = (a, b, t) => '#' + rgb(a).map((v, i) => Math.round(v + (rgb(b)[i] - v) * t).toString(16).padStart(2, '0')).join('');
  const ink = h => lum(h) > .42 ? '#14161C' : '#F6F3EA';
  const contrast = (a, b) => { const x = lum(a), y = lum(b); return (Math.max(x, y) + .05) / (Math.min(x, y) + .05) };
  // title colour that reads on the band: the real stand-out colour, or nudged until it does
  const titleCol = (t, band, need = 4.5) => { let c = t; for (let k = 0; k < 8 && contrast(c, band) < need; k++) c = mix(c, lum(band) > .4 ? '#0B0C10' : '#FFFFFF', .3); return c };
  function split(t) { // "Pitfall! - Pitfall Harry's Jungle Adventure" -> main + sub; "Legend of Zelda, The" style already flipped in data
    const m = String(t).split(/ - | – |: /); return m.length > 1 ? [m[0], m.slice(1).join(' · ')] : [t, ''] }
  function wrap(t, n) { const w = t.split(/\s+/), L = []; let c = ''; for (const x of w) { if (c && (c + ' ' + x).length > n) { L.push(c); c = x } else c = c ? c + ' ' + x : x } if (c) L.push(c); return L }
  function titleSvg(t, x, y, w, maxFs, col, stroke, anchor = 'middle', upper = false, lines = 2, font = 'Space Grotesk') {
    let L = wrap(upper ? t.toUpperCase() : t, Math.max(6, Math.round(w / (maxFs * .55))));
    if (L.length > lines) { L = wrap(t, Math.round(t.length / lines) + 3).slice(0, lines) }
    const longest = Math.max(...L.map(s => s.length));
    let fs = Math.min(maxFs, w / (longest * .56)); if (L.length > 1) fs = Math.min(fs, maxFs * .86);
    const ax = anchor === 'middle' ? x + w / 2 : x;
    return L.map((s, k) => { const est = s.length * fs * .56; const fit = est > w ? ` textLength="${w.toFixed(1)}" lengthAdjust="spacingAndGlyphs"` : '';
      return `<text x="${ax.toFixed(1)}" y="${(y + fs * .82 + k * fs * 1.02).toFixed(1)}" text-anchor="${anchor}" font-family="${font},sans-serif" font-weight="700" font-size="${fs.toFixed(1)}" letter-spacing="-.3" fill="${col}"${stroke ? ` stroke="${stroke}" stroke-width="${(fs * .14).toFixed(2)}" paint-order="stroke" stroke-linejoin="round"` : ''}${fit}>${esc(s)}</text>` }).join('')
      + `<!--h:${(L.length * fs * 1.02).toFixed(1)}-->`
  }
  const th = s => +((s.match(/<!--h:([\d.]+)-->/) || [0, 0])[1]);

  // the colour field: the real picture's grid of main colours as crisp faceted shapes (low-poly), in the places they sit
  function hsh(s) { let h = 2166136261; for (const c of s) { h ^= c.charCodeAt(0); h = Math.imul(h, 16777619) } return h >>> 0 }
  function field(lay, x, y, w, h, id, opt = {}) {
    field.last = [x, y, w, h];
    const c = lay.cols, r = lay.rows, cw = w / c, rh = h / r, H = hsh(id + lay.grid.join(''));
    const P = []; // jittered vertex lattice (edges stay on the panel's border)
    for (let j = 0; j <= r; j++) for (let i = 0; i <= c; i++) {
      const k = j * (c + 1) + i, jx = (i > 0 && i < c) ? (((H >>> (k % 24)) % 100) / 100 - .5) * cw * .55 : 0, jy = (j > 0 && j < r) ? (((H >>> ((k * 7) % 24)) % 100) / 100 - .5) * rh * .55 : 0;
      P.push([x + i * cw + jx, y + j * rh + jy]) }
    const V = (i, j) => P[j * (c + 1) + i], col = (i, j) => lay.grid[Math.min(r - 1, j) * c + Math.min(c - 1, i)];
    const tri = (a, b, d, f) => `<path d="M${a[0].toFixed(2)} ${a[1].toFixed(2)}L${b[0].toFixed(2)} ${b[1].toFixed(2)}L${d[0].toFixed(2)} ${d[1].toFixed(2)}Z" fill="${f}" stroke="${f}" stroke-width=".35" stroke-linejoin="round"/>`;
    let t = '';
    for (let j = 0; j < r; j++) for (let i = 0; i < c; i++) {
      const me = col(i, j), rt = col(i + 1, j), dn = col(i, j + 1), flip = (H >>> ((i + j * c) % 20)) & 1;
      const A = V(i, j), B = V(i + 1, j), C = V(i + 1, j + 1), Dd = V(i, j + 1);
      const f1 = mix(me, '#FFFFFF', .07), f2 = mix(mix(me, flip ? rt : dn, .28), '#000000', .08);
      t += flip ? tri(A, B, C, f1) + tri(A, C, Dd, f2) : tri(A, B, Dd, f1) + tri(B, C, Dd, f2) }
    return `<defs><clipPath id="${id}c"><rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${opt.rx || 0}"/></clipPath>
      <linearGradient id="${id}s" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".10"/><stop offset=".5" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".18"/></linearGradient></defs>
      <g clip-path="url(#${id}c)">${t}<rect x="${x}" y="${y}" width="${w}" height="${h}" fill="url(#${id}s)"/></g>`
  }


  /* our own symbol set: genre (games) or theme (pinball), drawn in a 24-unit box */
  const ICON = {
    bolt: ['f', 'M13 2L4 14h7l-1 8 10-13h-7z'],
    steps: ['s', 'M2 20h6v-5h5v-5h5V5h4'],
    sword: ['s', 'M5 19L18 6M18 6l1-3-3 1M8 13l3 3M4 20l2-2'],
    aim: ['s', 'M12 5a7 7 0 1 0 .01 0M12 1v6M12 17v6M1 12h6M17 12h6'],
    versus: ['s', 'M4 6l6 6-6 6M20 6l-6 6 6 6'],
    blocks: ['f', 'M3 13h8v8H3zM13 13h8v8h-8zM8 3h8v8H8z'],
    compass: ['s', 'M12 3a9 9 0 1 0 .01 0M15.5 8.5l-2 5-5 2 2-5z'],
    ball: ['s', 'M12 3a9 9 0 1 0 .01 0M3.5 9c5 2 12 2 17 0M3.5 15c5-2 12-2 17 0'],
    flag: ['s', 'M5 21V3M5 4h13l-3 4 3 4H5'],
    pad: ['s', 'M6 8h12a4 4 0 0 1 4 4v1a4 4 0 0 1-7 3H9a4 4 0 0 1-7-3v-1a4 4 0 0 1 4-4zM7 11v4M5 13h4M16 12h.01M18 14h.01'],
    moon: ['f', 'M15 3a9 9 0 1 0 6 12 7 7 0 1 1-6-12z'],
    tower: ['f', 'M5 21V9h2V6h2v3h2V6h2v3h2V6h2v3h2v12h-5v-4a2 2 0 0 0-4 0v4z'],
    planet: ['s', 'M12 6a6 6 0 1 0 .01 0M2 15c3 3 17-2 20-8'],
    eight: ['f', 'M12 3a9 9 0 1 0 .01 0zM12 7.5a3.6 3.6 0 1 0 .01 0z'],
    tent: ['s', 'M12 4L3 20h18zM12 4v16M12 4V1l3 1-3 1'],
    cactus: ['s', 'M12 21V4a2 2 0 0 1 4 0v17M12 13H8a2 2 0 0 1-2-2V8M16 11h2a2 2 0 0 0 2-2V7M4 21h16'],
    star: ['f', 'M12 2l3 7 7 .6-5.4 4.6 1.7 7.3L12 17.6 5.7 21.5l1.7-7.3L2 9.6 9 9z'],
    flip: ['s', 'M4 17l11-6a2.5 2.5 0 1 1 2 4L5 19zM19 5a2 2 0 1 0 .01 0']
  };
  const GENRE = g => /platform/i.test(g) ? 'steps' : /role|rpg/i.test(g) ? 'sword' : /shoot/i.test(g) ? 'aim' : /fight|beat/i.test(g) ? 'versus' : /puzzle/i.test(g) ? 'blocks'
    : /adventure/i.test(g) ? 'compass' : /sport/i.test(g) ? 'ball' : /racing|driving/i.test(g) ? 'flag' : /action/i.test(g) ? 'bolt' : 'pad';
  const THEME = t => /billiard/i.test(t) ? 'eight' : /horror|supernatural|monster/i.test(t) ? 'moon' : /space|alien|martian|science/i.test(t) ? 'planet'
    : /medieval|knight|castle|fantasy/i.test(t) ? 'tower' : /circus|carnival/i.test(t) ? 'tent' : /west/i.test(t) ? 'cactus' : /show business|magic|music/i.test(t) ? 'star' : 'flip';
  function chip(name, cx, cy, r, bg) {
    const [k, p] = ICON[name] || ICON.pad, fg = ink(bg), sc = (r * 1.25) / 24;
    return `<g><circle cx="${cx}" cy="${cy}" r="${r}" fill="${bg}" stroke="${fg}" stroke-opacity=".35" stroke-width=".5"/><g transform="translate(${(cx - 12 * sc).toFixed(2)} ${(cy - 12 * sc).toFixed(2)}) scale(${sc.toFixed(3)})"><path d="${p}" ${k === 'f' ? `fill="${fg}" fill-rule="evenodd"` : `fill="none" stroke="${fg}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"`}/></g></g>` }

  /* ---------------- game boxes ---------------- */
  const FORMS = {
    nes: { w: 100, h: 136 }, snes: { w: 136, h: 100 }, genesis: { w: 100, h: 136 }, n64: { w: 136, h: 100 },
    gameboy: { w: 100, h: 100 }, gbc: { w: 100, h: 100 }, gba: { w: 100, h: 100 }, psx: { w: 100, h: 100 }, atari2600: { w: 100, h: 136 }
  };
  // keep cases: [banner, banner text, label, height, case colour]
  const CASEB = { ps2: ['#111214', '#F6F3EA', 'PlayStation 2', 140, '#111214'], xbox: ['#1B1B1B', '#6CC24A', 'XBOX', 140, '#111214'], x360: ['#7AC142', '#FFFFFF', 'XBOX 360', 140, '#E6E7E9'],
    ps3: ['#111214', '#F6F3EA', 'PS3', 140, '#111214'], wii: ['#F2F2F2', '#2A2C31', 'Wii', 140, '#F2F2F2'], gc: ['#1A1A1D', '#F6F3EA', 'GAMECUBE', 136, '#1A1A1D'],
    nds: ['#F2F2F2', '#2A2C31', 'NINTENDO DS', 110, '#F2F2F2'], '3ds': ['#F2F2F2', '#C8102E', 'NINTENDO 3DS', 110, '#F2F2F2'], psp: ['#D8DCE0', '#2A2C31', 'PSP', 160, '#D8DCE0'],
    vita: ['#1F4FA8', '#FFFFFF', 'PS VITA', 160, '#1F4FA8'], wiiu: ['#1E9BD7', '#FFFFFF', 'Wii U', 140, '#1E9BD7'], ps4: ['#1F4FA8', '#FFFFFF', 'PS4', 140, '#1F4FA8'],
    xone: ['#107C10', '#FFFFFF', 'XBOX ONE', 140, '#107C10'], switch: ['#E60012', '#FFFFFF', 'NINTENDO SWITCH', 160, '#E60012'], ps5: ['#F2F2F2', '#111214', 'PS5', 140, '#F2F2F2'],
    xsx: ['#107C10', '#FFFFFF', 'XBOX SERIES X|S', 140, '#111214'], switch2: ['#E60012', '#FFFFFF', 'NINTENDO SWITCH 2', 160, '#E60012'] };
  const JEWEL = { psx: 'PLAYSTATION', dreamcast: 'DREAMCAST', saturn: 'SEGA SATURN', segacd: 'SEGA CD', '3do': '3DO', tgcd: 'TURBOGRAFX-CD', neogeocd: 'NEO GEO CD', cdi: 'CD-i', pcfx: 'PC-FX', jaguarcd: 'JAGUAR CD' };
  function box(it, lay) {
    const f = FORMS[it.plat] || (CASEB[it.plat] ? { w: 100, h: CASEB[it.plat][3] } : JEWEL[it.plat] ? { w: 100, h: 100 } : { w: 100, h: 136 }), id = 'b' + (++N), [main, sub] = split(it.t);
    const avg = L => '#' + [0, 1, 2].map(i => Math.round(L.reduce((a, g) => a + rgb(g)[i], 0) / L.length).toString(16).padStart(2, '0')).join('');
    const band = avg(lay.grid.slice(0, lay.cols * 2)), tc = titleCol(lay.title, band), st = lum(tc) > .45 ? '#101114' : (lum(band) < .45 ? '#F6F3EA' : null);
    const meta = esc([it.p, it.y].filter(Boolean).join(' · '));
    let s = '';
    const T = (x, y, w, fs, o = {}) => { const a = titleSvg(main, x, y, w, fs, o.col || tc, o.stroke === undefined ? st : o.stroke, o.anchor, o.upper, o.lines || 2);
      return a + (sub ? `<text x="${(o.anchor === 'start' ? x : x + w / 2).toFixed(1)}" y="${(y + th(a) + fs * .42).toFixed(1)}" text-anchor="${o.anchor || 'middle'}" font-family="Inter,sans-serif" font-weight="700" font-size="${(fs * .4).toFixed(1)}" fill="${o.col || tc}"${st ? ` stroke="${st}" stroke-width="${(fs * .09).toFixed(2)}" paint-order="stroke" stroke-linejoin="round"` : ''}>${esc(sub.slice(0, 40))}</text>` : '') };
    switch (it.plat) {
      case 'nes': { // black box, art window up top, the black lower field with fine grid lines
        s += `<rect width="100" height="136" fill="#0E0E10"/>` + field(lay, 6, 6, 88, 98, id);
        s += [0, 1, 2, 3, 4, 5].map(k => `<line x1="6" x2="${46 - k * 5}" y1="${109 + k * 3.6}" y2="${109 + k * 3.6}" stroke="#5B5E66" stroke-width=".55"/>`).join('')
          + [0, 1, 2, 3, 4].map(k => `<line x1="${8 + k * 7}" x2="${8 + k * 7}" y1="108" y2="${130 - k * 3}" stroke="#5B5E66" stroke-width=".55"/>`).join('');
        s += T(9, 9, 82, 16, {}) + `<text x="94" y="131" text-anchor="end" font-family="Inter,sans-serif" font-size="4" font-weight="700" fill="#C9CBD1">${meta}</text>`;
        s += `<rect x="72" y="108" width="20" height="13" rx="6.5" fill="none" stroke="#C9CBD1" stroke-width=".7"/><text x="82" y="116" text-anchor="middle" font-family="Inter,sans-serif" font-size="3.2" font-weight="800" fill="#C9CBD1">${esc(it.plat.toUpperCase())}</text>`;
        break }
      case 'snes': { // landscape box, art across, silver lower band with a coloured stripe
        s += `<rect width="136" height="100" fill="#D9DADD"/>` + field(lay, 0, 0, 136, 80, id);
        s += `<path d="M0 80 H136 V100 H0 Z" fill="#C7C9CD"/><path d="M0 84 H70 L64 96 H0 Z" fill="#9EA1A8"/><rect x="0" y="80" width="136" height="1.3" fill="${mix(lay.frame, '#E23B3B', .6)}"/>`;
        s += T(8, 6, 120, 19, {}) + `<text x="130" y="93" text-anchor="end" font-family="Inter,sans-serif" font-size="4.4" font-weight="700" fill="#2A2C31">${meta}</text><text x="6" y="92.5" font-family="Inter,sans-serif" font-size="4.4" font-weight="800" fill="#F6F3EA" letter-spacing=".6">SUPER NES</text>`;
        break }
      case 'genesis': { // black box, the lattice band across the top, art below
        s += `<rect width="100" height="136" fill="#0C0C0E"/>`;
        let g = ''; for (let k = 0; k < 14; k++) g += `<line x1="${k * 7.6}" x2="${k * 7.6}" y1="0" y2="20" stroke="#B3262B" stroke-width=".6"/>`; for (let k = 0; k < 4; k++) g += `<line x1="0" x2="100" y1="${2 + k * 5.6}" y2="${2 + k * 5.6}" stroke="#B3262B" stroke-width=".6"/>`;
        s += g + `<rect x="0" y="9" width="100" height="5" fill="#0C0C0E"/><text x="50" y="13" text-anchor="middle" font-family="Inter,sans-serif" font-size="4.4" font-weight="800" fill="#F6F3EA" letter-spacing="1.2">GENESIS</text>`;
        s += field(lay, 4, 22, 92, 104, id) + T(7, 25, 86, 15, {}) + `<text x="96" y="132.5" text-anchor="end" font-family="Inter,sans-serif" font-size="4" font-weight="700" fill="#C9CBD1">${meta}</text>`;
        break }
      case 'n64': { // landscape, art with the black bottom bar and a left stripe
        s += `<rect width="136" height="100" fill="#0D0D0F"/>` + field(lay, 6, 0, 130, 84, id) + `<rect x="0" y="0" width="6" height="100" fill="${mix(lay.frame, '#0D0D0F', .2)}"/>`;
        s += T(12, 5, 118, 19, {}) + `<text x="12" y="94" font-family="Inter,sans-serif" font-size="4.6" font-weight="800" fill="#F6F3EA" letter-spacing=".8">NINTENDO 64</text><text x="130" y="94" text-anchor="end" font-family="Inter,sans-serif" font-size="4.4" font-weight="700" fill="#C9CBD1">${meta}</text>`;
        break }
      case 'gameboy': case 'gbc': { // square box, the platform band down the left in the box's own colour, art right
        const sp = lay.left || lay.frame, si = ink(sp);
        s += `<rect width="100" height="100" fill="#F2F2F0"/><rect x="0" y="0" width="17" height="100" fill="${sp}"/><text transform="translate(12 95) rotate(-90)" font-family="Inter,sans-serif" font-size="8" font-weight="800" fill="${si}" letter-spacing=".2">GAME BOY${it.plat === 'gbc' ? ' COLOR' : ''}</text>`;
        s += field(lay, 17, 0, 83, 92, id) + T(20, 4, 77, 14, {}) + `<text x="97" y="97.6" text-anchor="end" font-family="Inter,sans-serif" font-size="3.8" font-weight="700" fill="#2A2C31">${meta}</text>`;
        break }
      case 'gba': { // square box, coloured spine band down the left, art right
        const sp = lay.left || '#1F3A8A';
        s += `<rect width="100" height="100" fill="#F2F2F0"/><rect x="0" y="0" width="16" height="100" fill="${sp}"/><text transform="translate(10.8 95) rotate(-90)" font-family="Inter,sans-serif" font-size="5.6" font-weight="800" fill="${ink(sp)}" letter-spacing=".6">GAME BOY ADVANCE</text>`;
        s += field(lay, 19, 3, 78, 86, id) + T(22, 6, 72, 14, {}) + `<text x="97" y="96" text-anchor="end" font-family="Inter,sans-serif" font-size="3.8" font-weight="700" fill="#2A2C31">${meta}</text>`;
        break }
      case 'atari2600': { // box in the publisher's colour, title band on top, art below
        const fr = lay.frame, fi = ink(fr);
        s += `<rect width="100" height="136" fill="${fr}"/>` + field(lay, 6, 30, 88, 92, id);
        s += T(6, 6, 88, 15, { col: titleCol(lay.title, fr), stroke: null }) + `<text x="94" y="131.5" text-anchor="end" font-family="Inter,sans-serif" font-size="4" font-weight="700" fill="${fi}">${meta}</text><text x="6" y="131.5" font-family="Inter,sans-serif" font-size="4" font-weight="800" fill="${fi}" letter-spacing=".6">ATARI 2600</text>`;
        break }
      default: {
        if (CASEB[it.plat]) { // keep case: platform banner across the top, art below
          const [bn, bt, lab, H, cc] = CASEB[it.plat], bh = H > 120 ? 12 : 10, mi = ink(cc);
          s += `<rect width="100" height="${H}" rx="3" fill="${cc}"/><rect x="0" y="0" width="3" height="${H}" fill="#000" opacity=".18"/><rect x="3" y="3" width="94" height="${bh}" fill="${bn}"/>`
            + `<text x="6" y="${3 + bh * .72}" font-family="Inter,sans-serif" font-size="${bh * .56}" font-weight="800" fill="${bt}" letter-spacing=".4">${esc(lab)}</text>`
            + field(lay, 3, 3 + bh, 94, H - bh - 13, id) + T(6, 6 + bh, 88, H > 150 ? 15 : 13, {})
            + `<text x="96" y="${H - 3.6}" text-anchor="end" font-family="Inter,sans-serif" font-size="3.8" font-weight="700" fill="${mi}">${meta}</text>`;
        } else if (JEWEL[it.plat]) { // jewel case: dark spine with the platform name, square art
          s += `<rect width="100" height="100" fill="#0C0C0E"/>` + field(lay, 12, 0, 88, 100, id) + `<rect x="0" y="0" width="12" height="100" fill="#0C0C0E"/><rect x="10.4" y="0" width=".8" height="100" fill="#5B5E66"/>`
            + `<text transform="translate(8.6 96) rotate(-90)" font-family="Inter,sans-serif" font-size="${JEWEL[it.plat].length > 11 ? 3.6 : 4.2}" font-weight="800" fill="#F6F3EA" letter-spacing=".6">${esc(JEWEL[it.plat])}</text>` + T(16, 5, 80, 15, {})
            + `<text x="96" y="96" text-anchor="end" font-family="Inter,sans-serif" font-size="3.8" font-weight="700" fill="${ink(lay.grid[lay.grid.length - 1])}">${meta}</text>`;
        } else s += `<rect width="100" height="136" fill="${lay.frame}"/>` + field(lay, 6, 6, 88, 114, id) + T(9, 9, 82, 15, {}) }
    }
    { const [px, py, pw, ph] = field.last, dk = mix(lay.grid[lay.grid.length - 1], '#0B0C10', .55); s += chip(GENRE(it.g), px + pw - 10, py + ph - 10, 7.6, dk) }
    return `<svg viewBox="0 0 ${f.w} ${f.h}" width="${f.w * 2.4}" height="${f.h * 2.4}" role="img" aria-label="${esc(it.t)} box (drawn)">${s}</svg>`
  }

  /* ---------------- pinball backglass ---------------- */
  function seg(n, x, y, w, col) { // a 7-segment style score
    return `<rect x="${x}" y="${y}" width="${w}" height="7.4" rx="1" fill="#070707"/><text x="${x + w / 2}" y="${y + 5.9}" text-anchor="middle" font-family="DSEG7,monospace" font-size="6" font-weight="700" fill="${col}" letter-spacing="1.2">${n}</text>` }
  function pin(it, lay) {
    const id = 'p' + (++N), era = it.era || '', [main, sub] = split(it.t);
    const tc = titleCol(lay.title, lay.band), st = lum(tc) > .45 ? '#0B0B0D' : '#F6F3EA', meta = esc([it.mf.toUpperCase(), it.y].join(' · '));
    let s = `<rect width="100" height="100" rx="3" fill="#121214"/><rect x="2.5" y="2.5" width="95" height="95" rx="2" fill="none" stroke="${mix(lay.frame, '#3A3A40', .55)}" stroke-width="1"/>`;
    if (/Dot matrix/.test(era)) {
      { const a = titleSvg(main, 9, 8, 82, 17, tc, st, 'middle', true, 2, 'Space Grotesk');
        s += field(lay, 6, 6, 88, 58, id, { rx: 1.5 }) + a + (sub ? `<text x="50" y="${(8 + th(a) + 5).toFixed(1)}" text-anchor="middle" font-family="Inter,sans-serif" font-weight="800" font-size="5" fill="${tc}" stroke="${st}" stroke-width=".7" paint-order="stroke" stroke-linejoin="round" letter-spacing=".3">${esc(sub.toUpperCase().slice(0, 30))}</text>` : '') }
      // speaker panel with the dot-matrix display
      s += `<rect x="6" y="68" width="88" height="26" rx="1.5" fill="#0A0A0B"/>` + [16, 84].map(cx => `<circle cx="${cx}" cy="81" r="7.5" fill="#18181B" stroke="#2A2A2F" stroke-width=".8"/><circle cx="${cx}" cy="81" r="2.2" fill="#2A2A2F"/>`).join('');
      let d = ''; for (let yy = 0; yy < 8; yy++) for (let xx = 0; xx < 32; xx++) d += `<circle cx="${(30.4 + xx * 1.25).toFixed(2)}" cy="${(74.6 + yy * 1.25).toFixed(2)}" r=".42" fill="#3A1A04"/>`;
      s += `<rect x="29" y="73" width="42" height="11.6" fill="#120700"/>${d}<text x="50" y="81.6" text-anchor="middle" font-family="'Press Start 2P',monospace" font-size="4.2" fill="#FF8A1E" textLength="${Math.min(38, main.length * 3.3).toFixed(1)}" lengthAdjust="spacingAndGlyphs">${esc(main.toUpperCase().slice(0, 16))}</text>`;
      s += `<text x="50" y="91" text-anchor="middle" font-family="Inter,sans-serif" font-size="3.4" font-weight="800" fill="#9A9AA2" letter-spacing=".8">${meta}</text>`;
    } else if (/Early solid|Solid/.test(era)) {
      s += field(lay, 6, 6, 88, 86, id, { rx: 1.5 }) + titleSvg(main, 9, 8, 82, 17, tc, st, 'middle', true, 2);
      s += seg('000000', 10, 56, 36, '#FF5A3C') + seg('000000', 54, 56, 36, '#FF5A3C') + seg('000000', 10, 66, 36, '#FF5A3C') + seg('000000', 54, 66, 36, '#FF5A3C');
      s += `<rect x="38" y="77" width="24" height="6" rx="1" fill="#070707"/><text x="50" y="81.6" text-anchor="middle" font-family="monospace" font-size="4" fill="#FF5A3C">BALL 1</text><text x="50" y="90" text-anchor="middle" font-family="Inter,sans-serif" font-size="3.4" font-weight="800" fill="${ink(lay.grid[lay.grid.length - 3])}" letter-spacing=".8">${meta}</text>`;
    } else { // electro-mechanical: score reels and the title arc
      s += field(lay, 6, 6, 88, 86, id, { rx: 1.5 }) + titleSvg(main, 9, 8, 82, 16, tc, st, 'middle', true, 2);
      s += [0, 1, 2, 3].map(i => `<rect x="${12 + i * 20}" y="66" width="16" height="7" rx="1" fill="#F3EEDD" stroke="#0B0B0D" stroke-width=".6"/><text x="${20 + i * 20}" y="71.4" text-anchor="middle" font-family="Space Grotesk,sans-serif" font-size="5" fill="#1A1A1A">0000</text>`).join('')
        + `<text x="50" y="88" text-anchor="middle" font-family="Inter,sans-serif" font-size="3.4" font-weight="800" fill="${ink(lay.grid[lay.grid.length - 3])}">${meta}</text>`;
    }
    { const [px, py, pw, ph] = field.last; s += /Dot matrix/.test(era) ? chip(THEME(it.th || ''), px + pw - 9, py + ph - 9, 6.6, mix(lay.grid[0], '#0B0C10', .6)) : chip(THEME(it.th || ''), px + pw - 8.5, py + ph - 8.5, 6, mix(lay.grid[0], '#0B0C10', .6)) }
    return `<svg viewBox="0 0 100 100" width="240" height="240" role="img" aria-label="${esc(it.t)} backglass (drawn)">${s}</svg>`
  }
  window.DRAWN2 = { box, pin };
})();

/* ---------------- Funko: the Pop-style window box, drawn from the catalogue facts (no photo source yet) ---------------- */
(function () {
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
    return `<svg viewBox="0 0 100 128" width="200" height="256" role="img" aria-label="${esc(t)} box (drawn)">${s}</svg>`
  }
  window.DRAWN2 = Object.assign(window.DRAWN2 || {}, { pop });
})();
