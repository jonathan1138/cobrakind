d=open('draw2.js').read()
first=d[:d.index('/* ---------------- Funko')]
body=first[first.index('(function () {')+len('(function () {'):first.rindex('})();')]
body=body.replace("  window.DRAWN2 = { box, pin };\n","")
body=body.replace('''return `<svg viewBox="0 0 ${f.w} ${f.h}" width="${f.w * 2.4}" height="${f.h * 2.4}" role="img"''','''return `<svg class="gbox" viewBox="0 0 ${f.w} ${f.h}" role="img"''')
body=body.replace('''return `<svg viewBox="0 0 100 100" width="240" height="240" role="img"''','''return `<svg viewBox="0 0 100 100" role="img"''')
body=body.replace("const tc = titleCol(lay.title, lay.band), st = lum(tc) > .45 ? '#0B0B0D' : '#F6F3EA'",
 "const avg = L => '#' + [0, 1, 2].map(i => Math.round(L.reduce((a, g) => a + rgb(g)[i], 0) / L.length).toString(16).padStart(2, '0')).join(''), band = avg(lay.grid.slice(0, lay.cols * 2)), tc = titleCol(lay.title, band), st = lum(tc) > .45 ? '#0B0B0D' : '#F6F3EA'")
assert 'lay.band' not in body.split('function pin')[1]
extra=open('app_extra.js').read()
head="""/* DRAWN v2 (Dec 9): the item's own box or backglass form, drawn from its facts plus the colour layout of the real picture
   (data/art/retro_v2.json, pinball_v2.json: colours only, never the artwork). Items without a real picture get a made-up layout
   from their own colours. Prototype and tools: tools/art/drawn2. */
const D2=(function(){"""
tail="""})();
const IMGART2={};const IMGARTF2={retro:'data/art/retro_v2.json',pinball:'data/art/pinball_v2.json'};
"""
open('app_d2.js','w').write(head+body+extra+tail)
