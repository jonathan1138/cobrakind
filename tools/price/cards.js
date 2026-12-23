// The card switch (build.js --cards): puts our own estimate where the data files carry TCGplayer's price (Magic's come through Scryfall,
// which uses TCGplayer's market price), and flips CARDREF in index.html so labels, notes and the "Market price" row follow.
// Same file shapes, so nothing else in the app changes. Undo: git checkout index.html data/mtg data/mtg_sealed.json data/pokemon_sealed.json data/otcg
const fs=require('fs'),path=require('path');
exports.write=(C,price)=>{const F=f=>path.join(C.ROOT,f),J=C.J,put=(f,d)=>fs.writeFileSync(F(f),JSON.stringify(d)),html=fs.readFileSync(F('index.html'),'utf8');
 if(html.split("const CARDREF='market';").length!==2){console.error('index.html is not wired (python3 tools/price/wire.py) or the card switch is already on');process.exit(1)}
 const by=m=>new Map(C.items(m).map(x=>[x.id,price(m,x)])),S=by('sealed'),T=by('tcg'),G=by('magic'),cents=v=>Math.max(1,Math.round(v*100));
 for(const [m,f] of [['pokemon','data/pokemon_sealed.json'],['mtg','data/mtg_sealed.json']]){const D=J(f);D.P.forEach(r=>{r[5]=S.get(m+':'+r[0])});D.v='TCGplayer catalog via tcgcsv.com; prices: Cobra Kind estimates';D.src='TCGplayer product catalog (names, kinds, contents), mirrored by tcgcsv.com; prices are Cobra Kind estimates';put(f,D)}
 fs.readdirSync(F('data/mtg/c')).forEach(n=>{const f='data/mtg/c/'+n,D=J(f);Object.entries(D).forEach(([code,L])=>L.forEach(r=>{const at={n:9,f:10,e:11};r[9]=r[10]=r[11]=0;(r[8]||'n').split('').forEach((fin,j)=>{const v=G.get(code+':'+r[0]+(j?':'+fin:''));if(v!=null)r[at[fin]]=cents(v)})}));put(f,D)});
 {const D=J('data/mtg/names.json'),sets=J('data/mtg/sets.json').sets;D.n.forEach(n=>{n[3]=n[3].split(';').map(x=>{const q=x.split(':'),v=G.get(sets[+q[0]][0]+':'+q[1]);q[3]=v!=null?cents(v):0;return q.join(':')}).join(';')});put('data/mtg/names.json',D)}
 const I=J('data/otcg/games.json');I.g.forEach(g=>{const D=J('data/otcg/'+g.s+'.json');
  D.c.forEach(r=>{for(let j=0;j<r[6].length;j+=2)r[6][j+1]=T.get(g.s+'-'+r[0]+(j?':'+j/2:''))});D.p.forEach(r=>{r[4]=T.get(g.s+'-'+r[0])});put('data/otcg/'+g.s+'.json',D);
  const top=r=>Math.max(0,...r[6].filter((v,j)=>j%2));
  g.top=[...D.c].sort((a,b)=>top(b)-top(a)).slice(0,g.top.length).map(r=>{const pr=[];for(let j=0;j<r[6].length;j+=2)pr.push([D.e[r[6][j]],r[6][j+1]]);return [r[0],r[1],r[2],r[3],D.r[r[4]]||'',r[5].map(v=>v>=0?D.v[v]:''),pr,r[7]]});
  g.tops=[...D.p].sort((a,b)=>b[4]-a[4]).slice(0,g.tops.length).map(r=>[r[0],r[1],r[2],D.k[r[3]],r[4],r[5]])});
 I.src="TCGplayer's catalog (names, numbers, rarities), mirrored by tcgcsv.com; prices are Cobra Kind estimates";put('data/otcg/games.json',I);
 fs.writeFileSync(F('index.html'),html.replace("const CARDREF='market';","const CARDREF='estimate';"));console.log('cards and sealed products now carry our estimates')};
