// node tools/price/tests/formula.js : the formula module on its own
const C=require('../catalog'),B=require('../build'),R=B.R,F=[];const ok=(c,m)=>{if(!c)F.push(m)};
// blend: no sales = estimate; the weight grows; 20 sales = 80% sales; one odd sale cannot run away with it
ok(R.blend(100,[]).v===100,'0 sales');ok(R.blend(100,[]).n===0,'0 count');
let w=-1;for(let n=1;n<=40;n++){const b=R.blend(100,Array(n).fill(200));ok(b.w>w,'weight rises '+n);w=b.w}
ok(Math.abs(R.blend(100,Array(20).fill(200)).v-180)<1e-9,'20 sales');ok(R.blend(100,[90,100,110,100000]).v<105,'median holds against one odd sale');ok(R.blend(100,[0,-5,NaN]).n===0,'bad prices ignored');
ok(R.label(0)==='Estimate','label 0');ok(R.label(1)==='Based on 1 Cobra Kind sale','label 1');ok(R.label(7)==='Based on 7 Cobra Kind sales','label 7');
// every item priced, the same every time, and the stored files match the catalog
let n=0;C.markets.forEach(m=>{const I=C.items(m),J=C.J('data/ref/'+m+'.json');ok(J.n===I.length,m+': stored file has '+J.n+' prices for '+I.length+' items, run build.js');ok(J.source==='estimate',m+' source');
 I.forEach((x,i)=>{const v=B.price(m,x);if(!(v>0&&isFinite(v)))F.push(m+' no price '+x.id);if(v!==J.p[i])F.push(m+' stored price differs '+x.id);if(R.formula(m,x.f)!==R.formula(m,x.f))F.push('not repeatable '+x.id);n++})});
// facts that must move a price the right way
const L=(o)=>R.formula('lego',{t:'x',parts:1000,y:2015,th:'Castle',root:'Castle',nf:5,...o});ok(L({parts:2000})>L({}),'more pieces');ok(L({y:2005})>L({}),'older');ok(L({})>L({root:'City',th:'City'}),'theme');
const K=o=>R.formula('pokemon',{t:'Charizard',r:'Rare Holo',y:1999,hol:1,sup:'Pokémon',set:'base1',...o});ok(K({})>K({y:2020}),'card age');ok(K({})>K({t:'Magneton'}),'card name');ok(R.pkEd(100,'1st Edition',{set:'base1',hol:1})>100,'1st edition');
const Q=o=>R.formula('coins',{metal:'silver',oz:.7734,face:1,made:1e7,y:1885,...o});ok(Q({made:1e5})>10*Q({}),'low mintage');ok(Q({y:1922,made:5e7})>.7734*41.4,'never under melt');
// category factors reach the price
R.ADJ.lego={'theme:Castle':1.3};ok(Math.abs(L({})/1.3-(delete R.ADJ.lego,L({})))<1e-9,'category factor');
const {A,miss}=C.anchors();ok(!miss.length,'anchors without an item: '+miss.join('; '));ok(A.length>=300,'anchors '+A.length);A.forEach(a=>ok(a.lo<a.hi,'range '+a.key));
console.log(n,'items checked');F.slice(0,20).forEach(x=>console.log('FAIL',x));console.log('FAILS',F.length);process.exit(F.length?1:0);
