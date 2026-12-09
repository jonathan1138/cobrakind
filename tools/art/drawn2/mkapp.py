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
   (data/art/v2/<group>.json, loaded lazily: colours only, never the artwork). Items without a real picture get a made-up layout
   from their own colours. Prototype and tools: tools/art/drawn2. */
const D2=(function(){"""
tail="""})();
/* lazy colour layouts: data/art/v2/<group>.json, groups g/<platform>, pinball, pk/<0-15>, mtg/<0-31> (sum of char codes).
   A drawing made before its group arrives uses a made-up layout; when the group lands, tagged drawings redraw in place. */
const D2L={},D2P={},D2R=new Map();
const d2b=(s,n)=>{let t=0;for(const ch of String(s))t+=ch.codePointAt(0);return t%n};
function d2redraw(g){document.querySelectorAll('svg[data-d2^="'+g+'|"]').forEach(el=>{const fn=D2R.get(el.getAttribute('data-d2'));if(!fn)return;let h;try{h=fn()}catch(e){return}if(el.classList.contains('drw'))h=h.replace('class="gbox"','class="drw"');el.outerHTML=h})}
function d2get(g,id){const d=D2L[g];if(d)return d[id];if(!D2P[g])D2P[g]=load('data/art/v2/'+g+'.json').then(x=>{D2L[g]=x||{}},()=>{D2L[g]={}}).then(()=>d2redraw(g));return undefined}
function d2lay(g,id){const s=d2get(g,id);try{return s?D2.dec(s):null}catch(e){return null}}
function d2tag(svg,key,fn){if(D2R.size>5000)D2R.delete(D2R.keys().next().value);D2R.set(key,fn);return svg.replace('<svg ','<svg data-d2="'+esc(key)+'" ')}
"""
open('app_d2.js','w').write(head+body+extra+tail)
