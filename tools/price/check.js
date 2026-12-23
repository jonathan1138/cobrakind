// Private check: our prices against someone else's list, BY CATEGORY.
//   node tools/price/check.js <market> <file.csv> [--cond "Loose"] [--price loose-price] [--min 15]
//   node tools/price/check.js <market> --raw      compare with the prices still in the card data files instead of a CSV
// It prints one line per category (how many items matched, their price against ours, a suggested factor) and never an item or its price,
// and it writes nothing. Categories with fewer than --min matches are left out: too few to say anything, and too close to copying a price.
// To use a result, put a ROUND factor for the CATEGORY in ADJ in ref.js (e.g. lego:{'theme and state:retired Star Wars':1.3}), then build.js.
// Keep the CSV outside the repo, which is public (tools/price/private/ is also ignored by git). PriceCharting: internal use only.
// CSV columns: an id column (id, our own item id) or product-name + console-name (PriceCharting's names); price from --price, else loose-price/price.
const fs=require('fs'),C=require('./catalog'),{price,R}=require('./build');
const a=process.argv.slice(2),opt=(k,d)=>{const i=a.indexOf('--'+k);return i<0?d:a[i+1]},m=a[0],raw=a.includes('--raw'),MIN=Math.max(10,+opt('min',15));
if(!C.markets.includes(m)||(!raw&&!a[1])){console.error('usage: node tools/price/check.js <'+C.markets.join('|')+'> <file.csv> [--price column] [--min 15]');process.exit(2)}
const csv=t=>{const L=[];let r=[],c='',q=0;for(let i=0;i<t.length;i++){const x=t[i];if(q){if(x==='"'){if(t[i+1]==='"'){c+='"';i++}else q=0}else c+=x}else if(x==='"')q=1;else if(x===','){r.push(c);c=''}else if(x==='\n'||x==='\r'){if(c||r.length){r.push(c);L.push(r)}r=[];c=''}else c+=x}if(c||r.length){r.push(c);L.push(r)}return L};
const N=s=>String(s||'').normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase().replace(/[^a-z0-9]+/g,' ').replace(/\b(the|a|and)\b/g,'').replace(/\s+/g,' ').trim();
// PriceCharting's system names → ours
const SYS={nes:'nes','super nintendo':'snes','nintendo 64':'n64',gamecube:'gc',wii:'wii','wii u':'wiiu','nintendo switch':'switch','nintendo switch 2':'switch2',gameboy:'gameboy','gameboy color':'gbc','gameboy advance':'gba','nintendo ds':'nds','nintendo 3ds':'3ds','virtual boy':'virtualboy','sega master system':'sms','sega genesis':'genesis','sega cd':'segacd','sega 32x':'32x','sega saturn':'saturn','sega dreamcast':'dreamcast','sega game gear':'gamegear',playstation:'psx','playstation 2':'ps2','playstation 3':'ps3','playstation 4':'ps4','playstation 5':'ps5',psp:'psp','playstation vita':'vita',xbox:'xbox','xbox 360':'x360','xbox one':'xone','xbox series x':'xsx','atari 2600':'atari2600','atari 5200':'atari5200','atari 7800':'atari7800','atari lynx':'lynx',jaguar:'jaguar','3do':'3do','turbografx 16':'tg16','neo geo':'neogeo',colecovision:'colecovision',intellivision:'intellivision',vectrex:'vectrex'};
let P=[],rows=0;const I=C.items(m);
if(raw)P=I.filter(x=>x.raw>0).map(x=>[x,x.raw]),rows=P.length;
else{const L=csv(fs.readFileSync(a[1],'utf8').replace(/^\uFEFF/,'')),h=L.shift().map(x=>x.trim().toLowerCase()),col=n=>h.indexOf(n),pc=[opt('price',''),'loose-price','price'].map(col).find(i=>i>=0),ic=col('id'),nc=col('product-name'),cc=col('console-name');
 if(pc==null||(nc<0&&ic<0)){console.error('CSV needs product-name (or id) and a price column. Found: '+h.join(', '));process.exit(2)}
 const own=new Map(I.map(x=>[String(x.id),x])),names=new Map(),key=(t,w)=>N(t)+'|'+w;I.forEach(x=>{for(const k of [key(x.t,x.where),key(x.t,'')]){names.set(k,names.has(k)?null:x)}});/* a name two items share matches neither */
 const lego=new Map(m==='lego'?I.map(x=>[String(x.id).replace(/-1$/,''),x]):[]);
 L.forEach(r=>{const v=+String(r[pc]||'').replace(/[^0-9.]/g,'');if(!(v>0))return;rows++;let x=nc<0?own.get(r[ic]):null;
  if(!x&&nc>=0){const sys=SYS[N(r[cc])];if(m==='games')x=sys&&names.get(key(r[nc],sys));else{const num=m==='lego'&&/#?(\d{3,7})\b(?!.*\d{3,7})/.exec(r[nc]);x=(num&&lego.get(num[1]))||names.get(key(r[nc],''))}}
  if(x)P.push([x,v])})}
const G=new Map(),add=(k,l)=>{if(!G.has(k))G.set(k,[]);G.get(k).push(l)};P.forEach(([x,v])=>{const l=Math.log(v/R.formula(m,x.f));add('ALL',l);R.cats(m,x.f).forEach(c=>add(c,l))});
console.log(`${m}: ${rows} prices, ${P.length} matched to our items. Ratio = theirs / our formula.\n`);
console.log('category'.padEnd(44),'items','  ratio','  within 2x','  suggested factor');
const f=l=>Math.round(Math.exp(l)*20)/20;let left=0;[...G].sort((x,y)=>(y[0]==='ALL')-(x[0]==='ALL')||y[1].length-x[1].length).forEach(([k,L])=>{if(L.length<MIN){left++;return}const r=R.median(L),w=L.filter(l=>Math.abs(l)<=Math.LN2).length/L.length;console.log(k.slice(0,44).padEnd(44),String(L.length).padStart(5),Math.exp(r).toFixed(2).padStart(7),(Math.round(w*100)+'%').padStart(10),(Math.abs(r)<.1?'fine':'x'+f(r)).padStart(12))});
console.log(`\n${left} categories with fewer than ${MIN} matches left out.`);
