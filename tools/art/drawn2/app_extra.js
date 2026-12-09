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
    C = C.map(novi); const h = hsh(String(seed)), cols = tall ? 5 : 8, rows = tall ? 7 : 5, grid = [], ang = (h % 4);
    for (let j = 0; j < rows; j++) for (let i = 0; i < cols; i++) {
      const t = ang === 0 ? j / rows : ang === 1 ? (i + j) / (cols + rows) : ang === 2 ? Math.hypot(i - cols / 2, j - rows / 2) / Math.hypot(cols / 2, rows / 2) : (cols - i + j) / (cols + rows);
      const b = Math.min(2, Math.floor(t * 3 + ((h >>> ((i * 3 + j) % 24)) % 100) / 260)); grid.push(C[1 + b] || C[1]) }
    return { cols, rows, grid, title: C[3] || '#F6F3EA', left: C[0], frame: C[0] } }
  return { box, pin, dec, synth };
