// Card prices from JustTCG (licensed; paid plans may show and store them, terms 7.1 and 7.2).
//   node tools/refupdate/cards/run.js setup           type in the API key (stays on this computer)
//   node tools/refupdate/cards/run.js test            about 35 requests: is each game covered, do names, numbers and printings line up. Works on the free plan
//   node tools/refupdate/cards/run.js plan            requests needed per game
//   node tools/refupdate/cards/run.js run [games]     every card; stops at the day's allowance, same command next day goes on
//   node tools/refupdate/cards/run.js report          what was found, per game, and the set names that did not match
//   node tools/refupdate/cards/run.js publish         into data/ref/cards.json (git-ignored: this repo is public). Refused on the free plan, which is for private use only
//   node tools/refupdate/cards/run.js remove          take every JustTCG price out again (needed if the subscription ends)
// Two ways in: by TCGplayer number, 100 cards a request (every game but Pokémon; Magic's numbers are in mtg_ids.json, made from Scryfall's free file by
// mtg_ids.py), and set by set for Pokémon, whose numbers we do not hold: there a card is matched on set, card number and name.
const fs=require('fs'),path=require('path'),C=require('../../price/catalog'),SV=require('../search/services'),{N}=require('../search/ident');
const ST=()=>path.join(process.env.REF_STATE||path.join(__dirname,'..','state'),'cards'),OUT=()=>process.env.REF_OUT||path.join(C.ROOT,'data','ref');
const today=()=>process.env.REF_DATE||new Date().toISOString().slice(0,10),rd=(f,d)=>{try{return JSON.parse(fs.readFileSync(f,'utf8'))}catch(e){return d}},wr=(f,d)=>{fs.mkdirSync(path.dirname(f),{recursive:true});fs.writeFileSync(f+'.tmp',typeof d==='string'?d:JSON.stringify(d));fs.renameSync(f+'.tmp',f)};
const stop=m=>Object.assign(Error(m),{stop:1}),wait=SV.wait;
/* our name of a game → words its JustTCG name must hold. null = not on their list (Dec 24 2026): those keep our estimate */
const GAME={yugioh:/^yu ?gi ?oh/,lorcana:/lorcana/,onepiece:/^one piece/,riftbound:/^riftbound/,swu:/^star wars unlimited/,digimon:/^digimon/,fab:/^flesh and blood/,gundam:/^gundam/,dbsfw:/^dragon ball super fusion/,unionarena:/^union arena/,sorcery:/^sorcery/,grandarchive:/^grand archive/,dbsm:/^dragon ball super (?:masters|ccg)/,weiss:null,vanguard:null,fftcg:null,swdestiny:null,metazoo:null,magic:/^magic the gathering$/,pokemon:/^pokemon$/};
const IDS=Object.keys(GAME).filter(g=>GAME[g]&&g!=='pokemon');
const MTG=require('./mtg_ids.json');
/* a card's number at TCGplayer; an etched Magic card has its own */
const idFor=(m,x)=>{const s=x.id.slice(x.id.indexOf(':')+1);if(m==='sealed')return s;if(m==='tcg')return x.id.slice(x.where.length+1).split(':')[0];const [c,n]=x.id.split(':'),a=(MTG[c]||{})[n];return a?String((x.f.fin==='e'&&a[1])||a[0]||''):''};

/* ---- the service ---- */
function api({fetch:F=fetch,key=SV.keys().justtcg,pause=wait}={}){if(!key)throw stop('No JustTCG key yet. Run: node tools/refupdate/cards/run.js setup');const u={plan:'',left:null,day:null,rate:10,n:0};
 async function call(p,body){for(let i=0;;i++){let r,j;try{r=await F('https://api.justtcg.com/v1'+p,{method:body?'POST':'GET',headers:{'x-api-key':key,'content-type':'application/json'},...(body?{body:JSON.stringify(body)}:{})});j=await r.json()}catch(e){if(i>=6)throw stop('JustTCG does not answer. Run it again later: it carries on');await pause(1000*2**i);continue}
   if([401,403].includes(r.status))throw stop('JustTCG did not accept the key ('+(j.error||r.status)+')');if(r.status===429){const day=/day|daily|month|quota/i.test(j.error||j.code||'');if(day||i>=5)throw Object.assign(stop('Today\'s JustTCG allowance is used up. Same command tomorrow goes on'),{day:1});await pause(65000);continue}if(r.status>=500){if(i>=6)throw stop('JustTCG server error '+r.status);await pause(1000*2**i);continue}if(!r.ok)throw stop('JustTCG: '+r.status+' '+(j.error||''));
   const m=j._metadata||{};u.n++;u.plan=m.apiPlan||u.plan;u.left=m.apiRequestsRemaining??u.left;u.day=m.apiDailyRequestsRemaining??u.day;u.rate=m.apiRateLimit||u.rate;await pause(60500/u.rate);return j}}
 return {u,games:async()=>(await call('/games')).data,
  async sets(game){const L=[];for(let o=0;;){const j=await call('/sets?'+new URLSearchParams({game,...(o?{offset:o}:{})}));L.push(...j.data);o+=j.data.length;if(!(j.meta||{}).hasMore||!j.data.length)return L}},
  boxPage:game=>call('/cards?'+new URLSearchParams({game,limit:20,condition:'S'})),
  page:(game,set,offset,limit)=>call('/cards?'+new URLSearchParams({game,set,limit,offset,condition:'NM',include_null_prices:'true',include_price_history:'false'})),
  /* condition must be a list here: sent as 'NM,S' no sealed product came back (first test) */
  batch:async(L,all)=>(await call('/cards',L.map(tcgplayerId=>({tcgplayerId:String(tcgplayerId),...(all?{}:{condition:['NM','S']}),include_price_history:false})))).data}}
const free=u=>/free/i.test(u.plan||'free'),size=u=>free(u)?20:100;

/* one card from them → what we keep: {i:number at TCGplayer, n:name, c:card number, v:{printing:price}, x:1 when the price is the last known one} */
const slim=c=>{const v={};let x=0;(c.variants||[]).forEach(a=>{if(a.language&&a.language!=='English')return;if(!/^(?:near mint|sealed|nm|s)$/i.test(a.condition||''))return;const p=a.price??(a.priceStatus==='expired'?a.lastKnownPrice:null);if(!(p>0))return;if(a.price==null)x=1;if(!(a.printing in v))v[a.printing||'Normal']=p});return {i:c.tcgplayerId,n:c.name,c:c.number,v,...(x?{x}:{})}};

/* ---- sets by name ---- */
const DROP=new Set(['the','of','and','a','set','edition','series','universes','beyond','cards','magic','gathering','expansion','core']),bag=s=>new Set(N(String(s).replace(/^[A-Z0-9]{2,6}(?:[ -][A-Z0-9]+)?: /,'')).split(' ').filter(w=>w&&!DROP.has(w)));
/* sets that go by another name there (found with the first test, Dec 24 2026). Several of ours may share one of theirs */
const NAMES={base1:'Base Set',base4:'Base Set 2',bw1:'Black and White',xy1:'XY Base Set',sm1:'SM Base Set',swsh1:'SWSH01: Sword & Shield Base Set',sv1:'SV01: Scarlet & Violet Base Set',hgss1:'HeartGold SoulSilver',basep:'WoTC Promo',swshp:'SWSH: Sword & Shield Promo Cards',smp:'SM Promos',xyp:'XY Promos',bwp:'Black and White Promos',svp:'SV: Scarlet & Violet Promo Cards',dpp:'Diamond and Pearl Promos',np:'Nintendo Promos',sv3pt5:'SV: Scarlet & Violet 151',ex14:'EX Crystal Guardians',mcd21:"McDonald's 25th Anniversary Promos",bp:'Best of Promos',tk1a:'EX Trainer Kit 1: Latias & Latios',tk1b:'EX Trainer Kit 1: Latias & Latios'};
const ours=()=>C.J('data/pokemon.json').sets.map(s=>({k:s[1],id:s[0],n:s[1],d:s[3],c:s[5]}));
const jac=(a,b)=>{let i=0;a.forEach(w=>b.has(w)&&i++);return i/(a.size+b.size-i||1)};
/* → M {ours:theirs}, plus what is left over on both sides. A name in NAMES or the same name first, then the closest */
function mapSets(T){const L=ours(),P=[],M={},used=new Set(),find=n=>T.find(t=>N(t.name)===N(n)),give=(k,t)=>{if(t){M[k]=t.id;used.add(t.id)}};L.forEach(s=>give(s.k,find(NAMES[s.id]||s.n)));
 L.forEach(s=>{if(M[s.k])return;const A=bag(s.n),pr=/promo|mcdonald/i;T.forEach(t=>{if(used.has(t.id)||pr.test(s.n)!==pr.test(t.name))return;const q=jac(A,bag(t.name)),dd=t.release_date?Math.abs(Date.parse(t.release_date.slice(0,10))-Date.parse(s.d))/864e5:999,sc=q===1&&A.size?2.5-Math.min(1,dd/400):q>=.5&&dd<=21?1.2+q:q>=.75?.9:0;if(sc)P.push([sc-Math.min(.3,Math.abs(Math.log(((t.count||1)+1)/((s.c||1)+1)))*.05),s.k,t])})});
 P.sort((a,b)=>b[0]-a[0]).forEach(([,k,t])=>{if(!M[k]&&!used.has(t.id))give(k,t)});
 return {M,ours:L.filter(s=>!M[s.k]).map(s=>[s.k,s.n,s.d,s.c]),theirs:T.filter(t=>!used.has(t.id)).map(t=>[t.id,t.name,(t.release_date||'').slice(0,10),t.count])}}
const num=s=>String(s??'').split('/')[0].trim().toUpperCase().replace(/^0+(?=\d)/,'').replace(/[★†]/g,'*');
/* which of their printings is ours */
const PR={magic:{n:/^normal$/i,f:/^(?:foil|holofoil|cold foil|rainbow foil)$/i,e:/etched/i},pokemon:[/^normal$/i,/^unlimited$/i,/^holofoil$/i,/^unlimited holofoil$/i,/^unlimited/i,/^1st edition/i,/^reverse/i]};
const printing=(m,x,v)=>{const K=Object.keys(v);if(!K.length)return null;if(m==='pokemon'){for(const r of PR.pokemon){const k=K.find(y=>r.test(y));if(k)return v[k]}return null}if(m==='magic'){const k=K.find(y=>PR.magic[x.f.fin].test(y));return k?v[k]:null}
 if(x.f.kd==='p'||m==='sealed')return v[K[0]];if(x.f.e&&v[x.f.e]!=null)return v[x.f.e];const k=x.f.e&&K.find(y=>N(y)===N(x.f.e));return k?v[k]:!x.f.e&&K.length===1?v[K[0]]:null};

/* ---- the log ---- */
function open(name){const D=path.join(ST(),name),LF=path.join(D,'log.jsonl'),r={name,D,meta:{},games:null,sets:{},ids:new Map(),asked:new Set(),pages:{},n:0};
 const put=e=>{if(e.e==='meta')Object.assign(r.meta,e.m);else if(e.e==='games')r.games=e.L;else if(e.e==='sets')r.sets[e.g]=e.L;else if(e.e==='ids'){e.ask.forEach(i=>r.asked.add(String(i)));e.L.forEach(c=>r.ids.set(String(c.i),c));r.n++}else if(e.e==='page'){const p=r.pages[e.g]=r.pages[e.g]||{},q=p[e.s]=p[e.s]||{L:[],at:0,end:0};q.L.push(...e.L);q.at=e.at;q.end=e.end;r.n++}};
 if(fs.existsSync(LF)){const f=fs.openSync(LF,'r'),b=Buffer.alloc(1<<24),dec=new (require('string_decoder').StringDecoder)('utf8');let left='',c;const one=l=>{if(l)try{put(JSON.parse(l))}catch(e){}};while((c=fs.readSync(f,b,0,b.length,null))){const P=(left+dec.write(b.subarray(0,c))).split('\n');left=P.pop();P.forEach(one)}one(left);fs.closeSync(f)}
 r.log=e=>{fs.mkdirSync(D,{recursive:true});fs.appendFileSync(LF,JSON.stringify(e)+'\n');put(e)};return r}
const idsOf=m=>[...new Set((m==='sealed'?C.items('sealed'):m==='magic'?C.items('magic'):C.items('tcg').filter(x=>x.where===m)).map(x=>idFor(m==='sealed'||m==='magic'?m:'tcg',x)).filter(Boolean))];
const hash=s=>{let h=2166136261;for(const c of s){h^=c.charCodeAt(0);h=Math.imul(h,16777619)}return h>>>0},some=(L,n)=>[...L].sort((a,b)=>hash('c'+a)-hash('c'+b)).slice(0,n);
/* always one request: its answer also says which plan this is */
async function start(r,A){const L=await A.games();if(!r.games)r.log({e:'games',L:L.map(g=>({id:g.id,name:g.name,cards:g.cards_count,sealed:g.sealed_count}))});r.log({e:'meta',m:{plan:A.u.plan||r.meta.plan,made:r.meta.made||today()}})}
const idOf=(r,g)=>{const x=r.games.find(y=>GAME[g]&&GAME[g].test(N(y.name)));return x&&x.id};
const needSets=async(r,A,g)=>{if(!r.sets[g])r.log({e:'sets',g,L:(await A.sets(idOf(r,g))).map(s=>({id:s.id,name:s.name,release_date:s.release_date,count:s.count}))})};
async function pull(r,A,g,sid,max=1e9){const q=(r.pages[g]||{})[sid]||{at:0,end:0};let {at,end}=q,n=0;while(!end&&n++<max){const j=await A.page(idOf(r,g),sid,at,size(A.u)),L=j.data||[];at+=L.length;end=!L.length||!(j.meta||{}).hasMore?1:0;r.log({e:'page',g,s:sid,at,end,L:L.map(slim)})}}
async function batches(r,A,L,say=()=>{}){L=L.filter(i=>!r.asked.has(String(i)));const s=size(A.u);for(let i=0;i<L.length;i+=s){const ask=L.slice(i,i+s);r.log({e:'ids',ask,L:(await A.batch(ask,r.meta.all)).map(slim)});if(i/s%25===0)say(`    ${Math.min(L.length,i+s)} of ${L.length}`)}}
/* 20 cards of each game, 60 Magic cards, 40 sealed products, Pokémon's set list and one page of ten of its sets. If sealed products still do not come, two other ways of asking are tried and noted */
async function test(r,A,say=console.log){await start(r,A);for(const g of IDS){if(!idOf(r,g)){say('  not offered: '+g);continue}await batches(r,A,some(idsOf(g),g==='magic'?60:20))}const S=some(idsOf('sealed'),40),got=()=>S.filter(i=>r.ids.has(i)).length;await batches(r,A,S);
 if(!r.meta.probe){const p={list:got()};if(p.list<10){const L=await A.batch(S.slice(0,20),1);p.bare=L.length;p.raw=L.slice(0,2);if(L.length>=5){r.log({e:'meta',m:{all:1}});r.log({e:'ids',ask:S.slice(0,20),L:L.map(slim)})}const j=await A.boxPage(idOf(r,'pokemon'));p.page=(j.data||[]).length;p.first=(j.data||[]).slice(0,3)}r.log({e:'meta',m:{probe:p}})}
 await needSets(r,A,'pokemon');const M=mapSets(r.sets.pokemon).M;for(const s of ['151','SWSH Black Star Promos',...some(ours().filter(s=>M[s.k]&&s.c>=60).map(s=>s.k),8)])if(M[s])await pull(r,A,'pokemon',M[s],1);r.log({e:'meta',m:{plan:A.u.plan}})}
async function run(r,A,G,say=console.log){await start(r,A);if(free(A.u))throw stop('This is the free plan: 1,000 requests a month, private use only. A full run needs Starter ($19 a month) or up');
 for(const g of G){say('  '+g);if(g==='pokemon'){await needSets(r,A,g);const L=[...new Set(Object.values(mapSets(r.sets[g]).M))];let i=0;for(const s of L){await pull(r,A,g,s);if(++i%50===0)say(`    ${i} of ${L.length} sets`)}}else if(g==='sealed'||idOf(r,g))await batches(r,A,idsOf(g),say);else say('    not offered')}r.log({e:'meta',m:{plan:A.u.plan,finished:today()}})}

/* ---- their prices on our cards: [{m,id,t,where,p,ours,x}], and a tally of what did not line up ---- */
function match(r){const O=[],why={};const no=(g,w,x)=>{const y=why[g]=why[g]||{};y[w]=y[w]||{n:0,eg:[]};y[w].n++;if(y[w].eg.length<12)y[w].eg.push(x)};
 const byId=(m,g,x)=>{const i=idFor(m,x);if(x.f.kd==='p')g+=' sealed';if(!i||!r.asked.has(i))return;const c=r.ids.get(i);if(!c)return no(g,'not in their list',x.id+' '+x.t);const p=printing(m,x,c.v);if(p==null)return no(g,Object.keys(c.v).length?'printing differs':'no price',`${x.id} ${x.t} [${x.f.e||x.f.fin||''}] theirs: ${Object.keys(c.v).join(', ')}`);O.push({m,g,id:x.id,t:x.t,p,raw:x.raw,x:c.x})};
 C.items('tcg').forEach(x=>{if(GAME[x.where])byId('tcg',x.where,x)});C.items('magic').forEach(x=>byId('magic','magic',x));C.items('sealed').forEach(x=>byId('sealed','sealed',x));
 const g='pokemon';if(r.pages[g]&&r.sets[g]){const M=mapSets(r.sets[g]).M,IX={};for(const [s,t] of Object.entries(M)){const q=r.pages[g][t];if(!q)continue;const ix=IX[s]={end:q.end,m:new Map()};q.L.forEach(c=>{const n=num(c.c);ix.m.has(n)||ix.m.set(n,[]);ix.m.get(n).push(c)})}
  C.items(g).forEach(x=>{const ix=IX[x.where];if(!ix)return;const n=num(x.id.split('-').pop()),A=ix.m.get(n)||ix.m.get(n.replace(/^[A-Z]+0*(?=\d)/,''))||[];if(!A.length)return ix.end?no(g,'number not in their set',x.id+' '+x.t):0;const W=N(x.t).split(' ').filter(w=>w.length>1),L=A.filter(c=>{const T=new Set(N(c.n).split(' '));return W.filter(w=>T.has(w)).length>=Math.ceil(W.length*.6)});
   if(!L.length)return no(g,'same number, other name',`${x.id} ${x.t} / theirs: ${A.slice(0,3).map(c=>c.n).join(', ')}`);let p=null,ex=0;for(const c of L){const v=printing(g,x,c.v);if(v!=null&&(p==null||v<p)){p=v;ex=c.x}}if(p==null)return no(g,'printing differs',`${x.id} ${x.t} theirs: ${L.map(c=>Object.keys(c.v).join(',')).join(' | ')}`);O.push({m:g,g,id:x.id,t:x.t,p,raw:x.raw,x:ex})})}
 return {O,why}}
function report(r,say=console.log){const {O,why}=match(r),G={};O.forEach(o=>(G[o.g]=G[o.g]||[]).push(o));const med=L=>{const s=[...L].sort((a,b)=>a-b);return s[s.length>>1]};
 const T=[...new Set([...Object.keys(G),...Object.keys(why)])].map(g=>{const L=G[g]||[],miss=Object.entries(why[g]||{}),n=L.length+miss.reduce((a,[,v])=>a+v.n,0);return {game:g,checked:n,priced:L.length,share:Math.round(100*L.length/n)+'%',missed:miss.map(([k,v])=>v.n+' '+k).join(', ')}});
 const S={};if(r.sets.pokemon){const m=mapSets(r.sets.pokemon),nm=new Map(r.sets.pokemon.map(y=>[y.id,y.name]));S.pokemon={matched:Object.keys(m.M).length,ours_left:m.ours,theirs_left:m.theirs,map:Object.fromEntries(Object.entries(m.M).map(([k,t])=>[k,nm.get(t)]))}}
 wr(path.join(r.D,'report.json'),{plan:r.meta.plan,probe:r.meta.probe,requests:r.n,games:r.games,table:T,why,sets:S,sample:Object.fromEntries(Object.entries(G).map(([g,L])=>[g,L.slice(0,15).map(o=>[o.id,o.t,o.p])]))});
 say(`plan ${r.meta.plan||'?'}`);return {T,S,O,file:path.join(r.D,'report.json')}}

/* ---- a file of their own, same shape as live.json, marked j:1. Their terms bar publishing the data as a set, so it is never committed: the server hands out
   one card's price at a time ---- */
const live=()=>rd(path.join(OUT(),'cards.json'),{v:'',m:{}}),put=L=>{L.v=today();wr(path.join(OUT(),'cards.json'),L)};
function publish(r){if(free(r.meta))throw stop('These came from the free plan, which does not allow showing them in the app. Subscribe, run again, then publish');const L=live(),{O}=match(r);let n=0;O.forEach(o=>{(L.m[o.m]=L.m[o.m]||{})[o.id]={p:o.p,n:0,s:1,d:r.meta.finished||r.meta.made,j:1};n++});put(L);return n}
function remove(){const L=live();let n=0;Object.keys(L.m).forEach(m=>{Object.keys(L.m[m]).forEach(id=>{if(L.m[m][id].j){delete L.m[m][id];n++}});if(!Object.keys(L.m[m]).length)delete L.m[m]});put(L);return n}
function plan(){const T=['sealed',...IDS].map(g=>{const n=idsOf(g).length;return {game:g,cards:n,requests:Math.ceil(n/100)}}),L=ours();T.push({game:'pokemon',cards:L.reduce((a,s)=>a+s.c,0),requests:L.reduce((a,s)=>a+Math.ceil((s.c+1)/100),0)});const s=k=>T.reduce((a,x)=>a+x[k],0);T.push({game:'all',cards:s('cards'),requests:s('requests')});return T}
module.exports={api,open,test,run,report,match,publish,remove,plan,mapSets,slim,printing,num,GAME,IDS,idsOf,ours,ST};

if(require.main===module)(async()=>{const [cmd,...a]=process.argv.slice(2),ALL=['sealed',...IDS,'pokemon'];
 if(cmd==='setup'){const rl=require('readline').createInterface({input:process.stdin,output:process.stdout,terminal:true});const k=await new Promise(r=>{rl.question('JustTCG API key (not shown): ',v=>{rl.close();console.log();r(v.trim())});rl._writeToOutput=()=>{}});SV.saveKeys({justtcg:k});const A=api();const g=await A.games();return console.log(`Saved on this computer: ${SV.KF}\nKey works. Plan: ${A.u.plan||'?'}, ${g.length} games, ${A.u.day??'?'} requests left today`)}
 if(cmd==='plan')return console.table(plan());if(cmd==='remove')return console.log(remove()+' prices taken out');
 const name=cmd==='test'?'test2':today().slice(0,7);const last=()=>{const L=fs.existsSync(ST())?fs.readdirSync(ST()).filter(x=>/^\d{4}-\d\d$/.test(x)).sort():[],l=L[L.length-1];return l&&!open(l).meta.finished?l:name};
 if(cmd==='test'||cmd==='run'){const r=open(cmd==='test'?'test2':last()),A=api();const G=a.length?a.flatMap(x=>x.split(',')).filter(x=>ALL.includes(x)):ALL;let e=null;console.log(cmd==='test'?'About 35 requests. The free plan allows 10 a minute, so give it 5 minutes':'Working');try{cmd==='test'?await test(r,A):await run(r,A,G)}catch(x){if(!x.stop)throw x;e=x}const o=report(r);console.table(o.T);console.log(`${A.u.n} requests, ${A.u.day??'?'} left today\n${o.file}`);if(e)throw e;return}
 if(cmd==='report'||cmd==='publish'){const L=fs.existsSync(ST())?fs.readdirSync(ST()).sort():[];const r=open(a[0]||L.filter(x=>!/^test/.test(x)).pop()||'test2');if(cmd==='publish')return console.log(publish(r)+' prices written');const o=report(r);console.table(o.T);return console.log(o.file)}
 console.log(fs.readFileSync(__filename,'utf8').split('\n').slice(1,8).map(l=>l.slice(3)).join('\n'))})().catch(e=>{console.error(e.stop?e.message:e);process.exit(1)});
