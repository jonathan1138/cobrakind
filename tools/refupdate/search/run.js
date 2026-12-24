// Prices by web search: search each item, keep price, condition, store, title and date, average them, build the master list.
//   node tools/refupdate/search/run.js setup                          type in the service's login (stays on this computer)
//   node tools/refupdate/search/run.js test [--fresh] [--with brave]  200 items, $0.50 at most; --fresh takes 200 others
//   node tools/refupdate/search/run.js plan                           items, time and cost per market
//   node tools/refupdate/search/run.js run <best|nocards|all|markets> --budget 45 [--top 10000] [--rate 5]
//   node tools/refupdate/search/run.js report <run>                   rebuild the report and the master list
//   node tools/refupdate/search/run.js publish <run>                  master list → data/ref/live.json (big moves and odd first prices wait for approval), then `clean`
//   node tools/refupdate/search/run.js clean <run>                    delete the raw listings; the averages stay
//   node tools/refupdate/search/run.js drop <store> | halt | resume   leave a store out for good; stop everything (a complaint came in)
// Stop it any time (Ctrl-C) and give the same command again: it carries on and never pays for the same search twice.
// Everything raw is in ../state/search/<run>/, which is not in the public repo.
const fs=require('fs'),path=require('path'),I=require('./ident'),SV=require('./services'),R=require('../run'),C=require('../../price/catalog');
const ST=path.join(process.env.REF_STATE||path.join(__dirname,'..','state'),'search'),OUT=process.env.REF_OUT||path.join(C.ROOT,'data','ref'),HALT=path.join(ST,'HALT'),OFFF=path.join(ST,'left-out.json');
const today=()=>process.env.REF_DATE||new Date().toISOString().slice(0,10);
const rd=(f,d)=>{try{return JSON.parse(fs.readFileSync(f,'utf8'))}catch(e){return d}},wr=(f,d)=>{fs.mkdirSync(path.dirname(f),{recursive:true});fs.writeFileSync(f+'.tmp',typeof d==='string'?d:JSON.stringify(d));fs.renameSync(f+'.tmp',f)};
const CARDS=['pokemon','magic','tcg'],MK=Object.keys(R.sitesOf?require('../sites').M:{}).filter(m=>m!=='coins');
const cache={},ranked=m=>cache[m]||(cache[m]=(()=>{const all=R.ranked(m),by=new Map(all.map(x=>[x.id,x]));return {all,by,ready:I.ready(m,all)}})());
const item=k=>{const i=k.indexOf('|'),m=k.slice(0,i),o=ranked(m),x=o.by.get(k.slice(i+1));return x&&o.ready(x)};

/* ---- the 200 test items: 13 we already looked at by hand, then for each market its best known, its dearer half and a blind draw ---- */
const SHARE={games:50,hw:10,pinball:20,arcade:12,handheld:8,phones:15,cars:5,funko:20,funko_more:8,lego:20,lego_figs:6,sealed:8,pokemon:8,magic:5,tcg:5};
const MUST={games:[['atari2600','Combat'],['colecovision','Donkey Kong Junior'],['nds','Advance Wars - Dual Strike']],hw:['intellivision-0','n64-0'],pinball:['6841~Pro','6841~Premium',/^6028~Premium/,'5134','3072','728'],phones:['apple-iphone-13'],lego:['10179-1']};
/* the second test: other items, half of them a blind draw, only markets the search can price. It checks the rules on titles they were not written from */
const SHARE2={games:70,hw:15,pinball:25,arcade:8,handheld:10,phones:20,funko:25,lego:22,sealed:5};
function sample(share=SHARE,seed='t1',skip=new Set()){const L=[];Object.entries(share).forEach(([m,n])=>{const A=ranked(m).all,got=new Set(),add=(x,why)=>{if(x&&!got.has(x.id)&&!skip.has(m+'|'+x.id)&&got.size<n&&!ranked(m).ready(x).id_.vague){got.add(x.id);L.push({k:m+'|'+x.id,why})}};
  (seed==='t1'?MUST[m]||[]:[]).forEach(w=>add(A.find(x=>Array.isArray(w)?x.where===w[0]&&x.t===w[1]:w instanceof RegExp?w.test(x.id):x.id===w),'known'));
  const rest=n-got.size,a=Math.round(rest*(seed==='t1'?.4:.3)),b=Math.round(rest*(seed==='t1'?.3:.2)),V=[...A].sort((p,q)=>q.val-p.val),draw=(P,c,why)=>{const Q=P.map(p=>[R.E.hash(seed+m+p.id),p]).sort((p,q)=>p[0]-q[0]);for(let j=0,end=Math.min(got.size+c,n);j<Q.length&&got.size<end;j++)add(Q[j][1],why)};
  draw(A.slice(0,Math.min(150,Math.ceil(A.length/4))),a,'well known');draw(V.slice(0,V.length>>1).slice(0,20000),b,'dearer half');draw(A.filter((_,i)=>A.length<30000||i%Math.ceil(A.length/30000)===0),n-got.size,'blind draw')});return L}

/* ---- the log of a run: one line per event, so a stop at any point loses nothing ---- */
function open(name){const D=path.join(ST,name),LF=path.join(D,'log.jsonl'),r={name,D,items:rd(path.join(D,'items.json'),null),meta:rd(path.join(D,'meta.json'),{}),jobs:new Map(),open:new Map(),rows:new Map(),spent:0};
 /* "not verified" was never an answer: those are asked or collected again */
 const apply=e=>{if(e.e==='bad'&&/^40104/.test(e.m))return;const j=e.i+':'+e.kind;if(e.e==='sent'||e.e==='lost'){const v=e.e==='sent'?{id:e.id,at:e.at}:{at:e.at,lost:1};r.jobs.set(j,v);r.open.set(j,v);r.spent+=e.cost||0;return}r.open.delete(j);if(e.e==='got'){r.jobs.set(j,{done:1});if(e.cost)r.spent+=e.cost;const a=r.rows.get(e.i)||[];e.rows.forEach(x=>a.push(x));r.rows.set(e.i,a)}else if(e.e==='bad'){r.jobs.set(j,{done:1,bad:e.m})}};
 const one=l=>{if(!l)return;let e;try{e=JSON.parse(l)}catch(x){return}apply(e)};
 /* in pieces: a full run's log is too long for one string */
 if(fs.existsSync(LF)){const f=fs.openSync(LF,'r'),b=Buffer.alloc(1<<24),dec=new (require('string_decoder').StringDecoder)('utf8');let left='',c;while((c=fs.readSync(f,b,0,b.length,null))){const P=(left+dec.write(b.subarray(0,c))).split('\n');left=P.pop();P.forEach(one)}one(left);fs.closeSync(f)}
 r.log=E=>{E=[].concat(E);if(!E.length)return;fs.mkdirSync(D,{recursive:true});fs.appendFileSync(LF,E.map(e=>JSON.stringify(e)+'\n').join(''));E.forEach(apply)};return r}
function create(name,items,meta){const r=open(name);if(!r.items){wr(path.join(r.D,'items.json'),items);wr(path.join(r.D,'meta.json'),{...meta,made:today()});return open(name)}return r}

/* items added to a list after its run began (say `best` grew) go on the end, so nothing already paid for moves */
function extend(r,items){const have=new Set(r.items.map(x=>x.k)),add=items.filter(x=>!have.has(x.k));if(!add.length)return r;wr(path.join(r.D,'items.json'),[...r.items,...add]);const {finished,...m}=r.meta;wr(path.join(r.D,'meta.json'),m);return open(r.name)}
/* enough = 3 usable prices in the condition our own price stands for. Else ordinary results are asked too */
const priceOf=(r,i,opt)=>{const x=item(r.items[i].k);return x?I.price(r.rows.get(i)||[],x,{off:rd(OFFF,[]),...opt}):null};
const enough=(r,i)=>{const P=priceOf(r,i),x=item(r.items[i].k),b=P&&P[I.base(x.m)];return !!b&&b.n>=3};
const FIRST=(sv,m)=>sv.kinds.includes('shop')&&m!=='cars'?'shop':'web';/* whole cars are not on Shopping */
async function work(r,sv,{budget,rate=5,say=console.log,pause=SV.wait,inflight=4000,poll=10000,now=Date.now}={}){const n=r.items.length;let at=0,back=[],t0=now(),posted=0;const market=i=>r.items[i].k.split('|')[0];
 const wants=i=>{if(item(r.items[i].k).id_.vague)return '';const a=FIRST(sv,market(i)),s=r.jobs.get(i+':'+a);if(!s)return a;if(!s.done)return '';if(a==='shop'&&!r.jobs.get(i+':web')&&!enough(r,i))return 'web';return ''};
 const open_=()=>[...r.open];const over=(k,c=1)=>r.spent+sv.cost(k)*c>budget+1e-9;const halt=()=>{if(fs.existsSync(HALT))throw Object.assign(Error('Halted. `resume` to go on'),{stop:1})};
 /* a test keeps every result so the rules can be checked; a real run keeps only the ones that are the item */
 const keep=(i,L)=>{if(r.meta.all)return L;const x=item(r.items[i].k);return L.filter(l=>!I.matches(l.t,x,l.p))};
 const pull=async(kind,id,i)=>{const L=await sv.get(kind,id);if(!L)return false;if(L.bad)r.log({e:'bad',i,kind,m:L.bad});else r.log({e:'got',i,kind,d:today(),rows:keep(i,L)});if(wants(i)==='web')back.push(i);return true};
 for(let i=0;i<n;i++)if(wants(i)==='web'&&FIRST(sv,market(i))!=='web')back.push(i);
 let told=0,full=0;const tell=f=>{if(f||now()-told>30000){told=now();say(`  ${r.jobs.size-r.open.size} searches back, ${r.open.size} waiting, $${r.spent.toFixed(3)} spent`)}};
 if(!sv.queue){for(let i=0;i<n;i++){halt();const k=wants(i);if(!k)continue;if(over(k)){full=1;break}const L=await sv.ask(k,item(r.items[i].k).id_.q);r.log({e:'got',i,kind:k,d:today(),cost:sv.cost(k),rows:keep(i,L)});await pause(1000/rate);tell()}tell(1);if(!full)wr(path.join(r.D,'meta.json'),{...r.meta,finished:today()});return {full}}
 for(;;){halt();
  /* post up to 100 of one kind */
  let kind='',B=[];const bw=back.filter(i=>wants(i)==='web');back=[];const take=(i,k)=>{if(!kind)kind=k;if(k===kind&&B.length<100&&!over(k,B.length+1)){B.push(i);return 1}return 0};
  if(r.open.size<inflight){for(const i of bw)if(!take(i,'web'))back.push(i);while(at<n&&B.length<100){const k=wants(at);if(!k||k==='web'&&FIRST(sv,market(at))!=='web'){at++;continue}if(!take(at,k))break;at++}}else back=bw;
  if(B.length){const L=B.map(i=>({tag:`${r.name}:${i}:${kind}`,q:item(r.items[i].k).id_.q}));try{const A=await sv.post(kind,L);r.log(A.map(a=>{const i=+a.tag.split(':')[1];return a.id?{e:'sent',i,kind,id:a.id,cost:a.cost,at:now()}:{e:'bad',i,kind,m:a.bad}}));posted+=B.length}catch(e){if(!e.lost)throw e;r.log(B.map(i=>({e:'lost',i,kind,at:now()})));say('  no answer to a batch: waiting to see whether it arrived')}
   await pause(1000*B.length/rate)}
  const O=r.open.size&&(B.length<100||r.open.size>=inflight||posted%1000===0)?open_():[];if(!r.open.size&&!B.length){full=at<n||back.length>0;break}
  /* collect: the ready list finds everything, also batches whose answer was lost. Old ones are asked for by number */
  if(O.length){let got=0;const mine=new Map(O);for(const k of sv.kinds){if(!O.some(([j])=>j.endsWith(':'+k)))continue;const Q=sv.sandbox?[]:(await sv.ready(k)).filter(t=>t.tag&&t.tag.startsWith(r.name+':')).map(t=>{const p=t.tag.split(':');return {i:+p[1],id:t.id}}).filter(t=>mine.has(t.i+':'+k));
     const know=new Set(Q.map(t=>t.i));O.forEach(([j,v])=>{const [i,kk]=j.split(':');if(kk===k&&v.id&&!know.has(+i)&&(sv.sandbox||now()-v.at>20*60e3))Q.push({i:+i,id:v.id})});
     for(let a=0;a<Q.length;a+=8){halt();const S=await Promise.all(Q.slice(a,a+8).map(t=>pull(k,t.id,t.i)));got+=S.filter(Boolean).length;tell()}}
   /* a lost batch that never turned up in 20 minutes is asked again */
   open_().forEach(([j,v])=>{if(v.lost&&now()-v.at>20*60e3){r.jobs.delete(j);r.open.delete(j);at=Math.min(at,+j.split(':')[0]);if(j.endsWith(':web')&&FIRST(sv,market(+j.split(':')[0]))!=='web')back.push(+j.split(':')[0])}});
   tell();if(!got)await pause(poll)}}
 tell(1);if(!full)wr(path.join(r.D,'meta.json'),{...r.meta,finished:today()});return {full,secs:(now()-t0)/1000}}

/* ---- the master list ---- one line per item: used, boxed and new price with the number of listings and stores behind each */
function list(r,opt){const O=[];r.items.forEach((it,i)=>{const x=item(it.k);if(!x)return;const seen=[FIRST({kinds:['shop','web']},x.m),'web'].some(k=>(r.jobs.get(i+':'+k)||{}).done);if(!seen&&!x.id_.vague)return;const P=priceOf(r,i,opt),b=P[I.base(x.m)];O.push({m:x.m,id:x.id,t:x.t+(x.ed?` (${x.ed})`:''),where:x.where,q:x.id_.q,why:it.why,ours:x.val,raw:(r.rows.get(i)||[]).length,used:P.used,cib:P.cib,new:P.new,base:I.base(x.m),state:!b?'none':b.n>=3?'ok':'weak',drop:P.why})});return O}
const csv=v=>/[",\n]/.test(v=String(v??''))?'"'+v.replace(/"/g,'""')+'"':v;
function master(r){const L=list(r),H=['market','item','title','maker_or_set','state','used','used_listings','used_stores','boxed','boxed_listings','new','new_listings','new_stores','our_estimate','estimate_is_for','date'],d=r.meta.made;
 wr(path.join(r.D,'master.csv'),[H,...L.map(o=>[o.m,o.id,o.t,o.where,o.state,o.used?.p,o.used?.n,o.used?.s,o.cib?.p,o.cib?.n,o.new?.p,o.new?.n,o.new?.s,+(+o.ours).toPrecision(3),o.base,d])].map(a=>a.map(csv).join(',')).join('\n')+'\n');return L}

/* ---- the report ---- */
const NM=require('../sites').NAMES,esc=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c])),usd=v=>v==null?'':v>=100?'$'+Math.round(v).toLocaleString('en-US'):'$'+(+v).toFixed(2);
const odd=o=>{const q=o[o.base].p/o.ours;return q>3||q<1/3};
function report(r){const A=master(r),noE=new Map(list(r,{skip:s=>I.store(s)==='eBay'}).map(o=>[o.m+'|'+o.id,o])),noA=new Map(list(r,{skip:s=>I.same(s,I.ASK)||I.store(s)==='eBay'}).map(o=>[o.m+'|'+o.id,o]));
 const pct=(a,b)=>b?Math.round(100*a/b)+'%':'-',ok=o=>o&&o.state==='ok',G={};A.forEach(o=>(G[o.m]=G[o.m]||[]).push(o));const key=o=>o.m+'|'+o.id;
 const off=L=>{const D=L.filter(ok).map(o=>Math.abs(Math.log(o[o.base].p/o.ours)));return D.length?Math.round((Math.exp(I.med(D))-1)*100)+'%':'-'};
 const sum=(n,L)=>({market:n,items:L.length,'3+ prices':pct(L.filter(ok).length,L.length),'1 or 2':pct(L.filter(o=>o.state==='weak').length,L.length),none:pct(L.filter(o=>o.state==='none').length,L.length),'3+ but over 3x from ours':pct(L.filter(o=>ok(o)&&odd(o)).length,L.length),'without eBay':pct(L.filter(o=>ok(noE.get(key(o)))).length,L.length),'without all stores that want a yes':pct(L.filter(o=>ok(noA.get(key(o)))).length,L.length),'has a used price':pct(L.filter(o=>o.used).length,L.length),'has a new price':pct(L.filter(o=>o.new).length,L.length),'our estimate is off by':off(L)});
 const T=[...Object.entries(G).map(([m,L])=>sum(NM[m]||m,L)),sum('All',A)],W=['known','well known','dearer half','blind draw'].map(w=>[w,A.filter(o=>o.why===w)]).filter(x=>x[1].length).map(([w,L])=>sum(w,L));
 const perItem=A.length?r.spent/A.length:0,tab=L=>`<table><tr>${Object.keys(L[0]||{}).map(h=>`<th>${esc(h)}</th>`).join('')}</tr>${L.map(o=>`<tr>${Object.values(o).map(v=>`<td>${esc(v)}</td>`).join('')}</tr>`).join('')}</table>`,cell=c=>c?`${usd(c.p)} <i>${c.n} from ${c.s} store${c.s===1?'':'s'}, ${usd(c.lo)}-${usd(c.hi)}${c.g?`, ${c.g} not marked used or new`:''}</i>`:'';
 const h=`<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Search prices: ${esc(r.name)}</title><style>body{font:13px/1.45 Inter,system-ui,sans-serif;margin:20px;color:#1b1b1b}h1{font-size:18px;margin:0 0 4px}h2{font-size:14px;margin:26px 0 6px}div{overflow-x:auto}table{border-collapse:collapse;width:100%}td,th{text-align:left;padding:5px 10px 5px 0;border-bottom:1px solid #e6e6e6;vertical-align:top}th{font-weight:500;color:#666}i{font-style:normal;color:#777;font-size:12px;display:block}</style>
<h1>Search prices: ${esc(r.name)}</h1><p>${A.length} items, $${r.spent.toFixed(3)} spent, $${(perItem*1000).toFixed(2)} per 1,000 items. Asking prices, shipping left out. "3+ prices" counts the condition our own price stands for.</p>
<h2>By market</h2><div>${tab(T)}</div><h2>By how the item was chosen</h2><p>"Blind draw" is the best guide to a full run.</p><div>${tab(W)}</div>
<h2>Every item</h2><div><table><tr><th>Item</th><th>Our price</th><th>Used</th><th>With box</th><th>New</th><th>Without eBay</th><th>Check</th><th>Left out</th></tr>${A.map(o=>{const e=noE.get(key(o));return `<tr><td>${esc(o.t)}<i>${esc(NM[o.m]||o.m)}, ${esc(o.where||'')}</i><i>searched: ${esc(o.q)}</i></td><td>${usd(o.ours)}<i>${o.base}</i></td><td>${cell(o.used)}</td><td>${cell(o.cib)}</td><td>${cell(o.new)}</td><td>${e&&e[o.base]?usd(e[o.base].p)+`<i>${e[o.base].n} listings</i>`:''}</td><td>${o.state==='ok'&&odd(o)?'over 3x apart':''}</td><td><i>${esc(Object.entries(o.drop).map(([k,v])=>v+' '+k).join(', '))}</i></td></tr>`}).join('')}</table></div>`;
 wr(path.join(r.D,'report.html'),h);wr(path.join(r.D,'summary.json'),{run:r.name,spent:+r.spent.toFixed(4),markets:T,chosen:W});return {T,W,file:path.join(r.D,'report.html'),csv:path.join(r.D,'master.csv')}}

/* ---- into the app's file, only when told to ---- */
function publish(r){const L=list(r).filter(o=>o.state==='ok'),live=rd(path.join(OUT,'live.json'),{v:'',m:{}});let n=0,w=0;const S={},d=r.meta.made;L.forEach(o=>{const M=live.m[o.m]=live.m[o.m]||{},was=M[o.id],b=o[o.base],e={p:b.p,n:b.n,s:b.s,d,...(o.used?{u:o.used.p}:{}),...(o.new?{nw:o.new.p}:{})};
  /* a first price is held against our estimate, wider: over 3 times apart means a wrong match or a wrong estimate, and a person should say which.
     Five listings in two stores settle it: in the tests those were our estimates being wrong */
  if(was?(e.p/was.p>1.4||was.p/e.p>1.4):(e.p/o.ours>3||o.ours/e.p>3)&&!(b.n>=5&&b.s>=2)){const s=S[o.m]=S[o.m]||R.load(o.m);s.review[o.id]={t:o.t,p:e.p,was:was?was.p:+(+o.ours).toPrecision(3),n:e.n,s:e.s,d};w++}else{M[o.id]=e;n++}});live.v=today();wr(path.join(OUT,'live.json'),live);const base=process.env.REF_STATE||path.join(__dirname,'..','state');Object.entries(S).forEach(([m,s])=>wr(path.join(base,m+'.json'),s));return {written:n,waiting:w}}
/* the raw listings go once the averages exist. The log keeps only what was searched */
function clean(r){report(r);const f=path.join(r.D,'log.jsonl');fs.rmSync(f,{force:true});wr(path.join(r.D,'cleaned.json'),{d:today()});return true}

function plan(rate=5){const B=chosen(Object.keys(BEST),0,1).length,T=MK.map(m=>({market:NM[m]||m,items:R.count?R.count(m):ranked(m).all.length,m})),row=(n,c)=>({group:n,items:c.toLocaleString('en-US'),'least $':Math.round(c*.001),'most $ (every item needs both searches)':Math.round(c*.0022),'hours at 1 a second':+(c/3600).toFixed(1),['hours at '+rate+' a second']:+(c/3600/rate).toFixed(1)});const s=f=>T.filter(f).reduce((a,x)=>a+x.items,0);return [...T.map(x=>row(x.market,x.items)),row('Best (what the tests found prices for)',B),row('Everything but cards',s(x=>!CARDS.includes(x.m))),row('Everything',s(()=>1))]}
/* a run that is not finished goes on under its own name, also into the next month */
const runName=t=>{const L=fs.existsSync(ST)?fs.readdirSync(ST).filter(d=>/^\d{4}-\d\d-/.test(d)&&d.slice(8)===t).sort():[],last=L[L.length-1],m=last&&rd(path.join(ST,last,'meta.json'),{});return last&&!m.finished&&Date.parse(today())-Date.parse(m.made)<60*864e5?last:today().slice(0,7)+'-'+t};
/* `best`: the kinds of item the two tests (400 items, Dec 24) found prices for. Left out: what mostly came back empty
   games sold in the US on older systems 39 of 60 (Japan-only 5 of 30, current systems 7 of 30) · LEGO from 2010 20 of 29 (before 2 of 13) · Funko Pop 30 of 45
   · the other Funko lines 2 of 8, in because JD wants every Funko looked up
   phones from 2018 7 of 10 (before 6 of 25) · pinball from 1977 7 of 24 (before 0 of 21) */
const CABS=require('./cabs');
const BEST={arcade:x=>CABS.has(x.id),a1up:()=>1,games:x=>x.f.mk==='retro'&&(x.f.rc||[]).includes('NA')&&!x.f.unl,hw:()=>1,handheld:()=>1,pinball:x=>x.f.y>=1977&&/Stern|Williams|Bally|Gottlieb|Data East|Sega|Jersey|Chicago Gaming|Spooky|American|Midway|Barrels|Multimorphic|Capcom|Premier/.test(x.where),phones:x=>x.f.y>=2018&&/Apple|Samsung|Google|OnePlus|Motorola|Sony|LG|Nothing|Xiaomi|Asus|Huawei/i.test(x.where),lego:x=>x.f.y>=2010,funko:()=>1,funko_more:()=>1};
const names=a=>a==='best'?Object.keys(BEST):a==='all'?MK:a==='nocards'?MK.filter(m=>!CARDS.includes(m)):a.split(',').filter(m=>MK.includes(m));
function chosen(ms,top,best){let L=ms.flatMap(m=>ranked(m).all.filter(x=>!best||BEST[m](x)&&!ranked(m).ready(x).id_.vague).map(x=>({k:m+'|'+x.id,rank:x.rank,share:x.rank/ranked(m).all.length})));if(top)L=L.sort((a,b)=>a.rank-b.rank).slice(0,top);else L.sort((a,b)=>a.rank-b.rank);return L.map(x=>({k:x.k}))}
module.exports={extend,BEST,SHARE2,runName,sample,open,create,work,list,master,report,publish,clean,plan,chosen,item,ranked,ST,HALT,OFFF,names,SHARE};

async function ask(q,hide){const rl=require('readline').createInterface({input:process.stdin,output:process.stdout,terminal:true});return new Promise(r=>{rl.question(q,a=>{rl.close();if(hide)console.log();r(a.trim())});if(hide)rl._writeToOutput=()=>{}})}
if(require.main===module)(async()=>{const [cmd,a,...z]=process.argv.slice(2),all=[a,...z],opt=(n,d)=>{const i=all.indexOf('--'+n);return i<0?d:all[i+1]},has=n=>all.includes('--'+n);
 if(cmd==='setup'){const s=await ask('Which service, dfs or brave? [dfs] ');if(s==='brave')SV.saveKeys({brave:await ask('Brave key (not shown): ',1)});else{const login=await ask('DataForSEO API login: ');SV.saveKeys({login,password:await ask('DataForSEO API password (not shown): ',1)})}console.log('Saved on this computer: '+SV.KF);if(s!=='brave'){const b=await SV.by.dfs().balance();console.log('Login works.'+(b!=null?` Balance $${b}`:''))}return}
 if(cmd==='plan')return console.table(plan(+opt('rate',5)));
 if(cmd==='halt'){wr(HALT,today());return console.log('Halted. Nothing more is searched until `resume`.')}
 if(cmd==='resume'){fs.rmSync(HALT,{force:true});return console.log('On again.')}
 if(cmd==='drop'){if(!a)return console.error('which store?');const L=rd(OFFF,[]);if(!L.includes(a.toLowerCase()))L.push(a.toLowerCase());wr(OFFF,L);return console.log('Left out from now on: '+L.join(', ')+'. Run `report` again to take it out of earlier averages.')}
 if(['report','publish','clean'].includes(cmd)){const r=open(a||'');if(!a||!r.items)return console.error('runs: '+(fs.existsSync(ST)?fs.readdirSync(ST).filter(x=>fs.existsSync(path.join(ST,x,'items.json'))).join(' '):'none'));if(fs.existsSync(path.join(r.D,'cleaned.json')))return console.error('Its raw listings are deleted; report.html and master.csv are final.');if(cmd==='report'){const o=report(r);console.table(o.T);return console.log(o.file+'\n'+o.csv)}if(cmd==='publish')console.log(publish(r));clean(r);return console.log('Raw listings deleted, averages kept.')}
 if(cmd!=='test'&&cmd!=='run')return console.log(fs.readFileSync(__filename,'utf8').split('\n').slice(1,11).map(l=>l.slice(3)).join('\n'));
 const which=opt('with','dfs');if(!SV.by[which])return console.error('--with dfs or brave');const sv=SV.by[which]({sandbox:has('sandbox')});let r,budget=+opt('budget',cmd==='test'?(which==='brave'?1.05:.5):0);
 if(cmd==='test')r=has('fresh')?create(`test2-${which}`,sample(SHARE2,'t2',new Set(sample().map(x=>x.k))),{with:which,all:1}):create(`test-${which}${has('sandbox')?'-sandbox':''}`,sample(),{with:which,all:1});
 else{const ms=names(a||'');if(!ms.length)return console.error('markets: '+MK.join(' ')+' | nocards | all');if(!(budget>0))return console.error('Say the most it may spend, for example --budget 50');const L=chosen(ms,+opt('top',0),a==='best');r=create(runName(`${which}-${a.replace(/,/g,'_')}${opt('top')?'-top'+opt('top'):''}`),L,{with:which});if(!fs.existsSync(path.join(r.D,'cleaned.json')))r=extend(r,L)}
 if(fs.existsSync(path.join(r.D,'cleaned.json')))return console.error(`${r.name} is finished.`);
 console.log(`${r.name}: ${r.items.length} items, at most $${budget}`);const o=await work(r,sv,{budget,rate:+opt('rate',5)});const p=report(r);console.table(p.T);console.log(`Report: ${p.file}\nMaster list: ${p.csv}${o.full?'\nStopped at the budget. Same command with a higher --budget goes on.':''}`)})().catch(e=>{console.error(e.stop?e.message:e);process.exit(1)});
