// How close the bare formulas come to the anchor items (hand-set prices off):  node tools/price/anchors.js [market]
const C=require('./catalog'),R=C.mod(),{A,miss}=C.anchors(),only=process.argv[2];
const by={};A.forEach(a=>{if(only&&a.m!==only)return;const v=R.formula(a.m,a.f);(by[a.m]=by[a.m]||[]).push({...a,v,r:v/a.mid})});
console.log('market      n  typical ratio  typical miss  within 2x  in range');
Object.entries(by).forEach(([m,L])=>{const g=R.median(L.map(x=>x.r)),e=R.median(L.map(x=>Math.abs(Math.log(x.r))));console.log(m.padEnd(11),String(L.length).padStart(2),g.toFixed(2).padStart(9),('±'+Math.round((Math.exp(e)-1)*100)+'%').padStart(14),`${L.filter(x=>x.r>=.5&&x.r<=2).length}/${L.length}`.padStart(12),`${L.filter(x=>x.v>=x.lo&&x.v<=x.hi).length}/${L.length}`.padStart(9))});
if(only)by[only].forEach(x=>console.log(x.r.toFixed(2).padStart(6),String(x.v.toFixed(2)).padStart(10),(x.lo+'-'+x.hi).padStart(14),x.key,x.n>1?'(x'+x.n+')':''));
if(miss.length)console.log('NO MATCH\n '+miss.join('\n '));
