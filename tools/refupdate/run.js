// The monthly ref price update.
//   node tools/refupdate/run.js plan                      what a month looks like: items, requests, days per site
//   node tools/refupdate/run.js score <market|all>        rate each market's sites on its busiest items
//   node tools/refupdate/run.js run <market|all> [--max N] look items up and stamp them; stop it any time, run it again and it carries on
//   node tools/refupdate/run.js approve <market> <id>     accept a price that is waiting because it moved more than 40%
//   node tools/refupdate/run.js status                    write data/ref/status.json for the admin page
// Cron (server):  15 3 * * *  cd /srv/cobrakind && node tools/refupdate/run.js run all      each night until the month is done
// state/ holds the raw working files and is NOT in the public repo. Only averages leave it: data/ref/live.json.
const fs=require('fs'),path=require('path'),X=require('./sites'),E=require('./engine'),K=require('./connectors'),C=require('../price/catalog');
const OUT=process.env.REF_OUT||path.join(C.ROOT,'data','ref'),ST=process.env.REF_STATE||path.join(__dirname,'state');
const rd=(f,d)=>{try{return JSON.parse(fs.readFileSync(f,'utf8'))}catch(e){return d}},wr=(f,d)=>{fs.mkdirSync(path.dirname(f),{recursive:true});fs.writeFileSync(f+'.tmp',JSON.stringify(d));fs.renameSync(f+'.tmp',f)};
const today=()=>process.env.REF_DATE||new Date().toISOString().slice(0,10),month=()=>today().slice(0,7);
const SF=m=>path.join(ST,m+'.json'),load=m=>rd(SF(m),{scores:{},done:{},month:'',review:{},used:{}});
/* the words a site is searched with, and the words a listing must carry */
const tail={games:x=>x.f.key,pinball:x=>x.where+' pinball machine',arcade:()=>'arcade machine',a1up:()=>'arcade1up',handheld:()=>'handheld game',phones:()=>'',cars:()=>'',funko:()=>'funko pop',lego:()=>'lego',pokemon:x=>x.where+' '+x.id.split('-').pop()+' pokemon',magic:x=>x.where+' mtg'};
/* eBay's own condition groups nearest each market's base condition */
const COND={games:'USED',hw:'USED',pinball:'USED',arcade:'USED',a1up:'USED',handheld:'USED',phones:'USED',sealed:'NEW',lego:'NEW',lego_figs:'NEW'};
const PN=C.J('data/platforms.json').reduce((a,p)=>(a[p.key]=p.short||p.name,a),{});
const query=(m,x)=>m==='games'?`${x.t} ${PN[x.where]}`:m==='hw'?`${PN[x.where]} ${x.t}`:m==='lego'?`lego ${String(x.id).replace(/-1$/,'')} ${x.t}`:`${x.t} ${(tail[m]||(()=>''))(x)}`.trim();
const nameOf=(m,x)=>m==='lego'?String(x.id).replace(/-1$/,''):m==='pinball'?`${x.t} ${x.ed||''}`:x.t;
/* items in order of activity: until the site has traffic of its own (data/ref/activity.json: {market:[ids]}), well-known items first, then dearest */
function ranked(m){const {price}=require('../price/build'),A=rd(path.join(OUT,'activity.json'),{})[m]||[],pos=new Map(A.map((id,i)=>[String(id),i])),H=C.hand()[m]||{};let I=C.items(m).map(x=>({...x,m,id:String(x.id),val:price(m,x)}));
 if(m==='pinball'){const ED=new Map(C.J('data/pinball.json').map(p=>[String(p.i),(p.ed||[]).map(e=>e.n)]));I=I.flatMap(x=>{const E=ED.get(x.id)||[];return E.length>1?E.map(ed=>({...x,ed,id:x.id+'~'+ed,not:E.filter(o=>o!==ed)})):[x]})}
 const base=id=>id.split('~')[0];return I.sort((a,b)=>(pos.has(b.id)-pos.has(a.id))||(pos.get(a.id)??0)-(pos.get(b.id)??0)||((base(b.id) in H?2:0)+(b.fame?1:0))-((base(a.id) in H?2:0)+(a.fame?1:0))||b.val-a.val).map((x,rank)=>({...x,rank,ebayCond:COND[m],q:query(m,x)+(x.ed?' '+x.ed:''),name:nameOf(m,x)}))}
const can=k=>X.usable(X.S[k])&&!!K.by[k];
async function ask(k,item,s,man,ctx){const h=man&&man[k+'|'+item.id];if(h)return {L:h};if(!can(k))return null;const d=today(),u=s.used[k]||(s.used[k]={d,n:0});if(u.d!==d){u.d=d;u.n=0;delete u.stop}if(u.stop||u.n>=X.S[k].day)return null;u.n++;
 try{const L=await K.by[k](item,ctx);await K.wait(ctx.fast?0:X.S[k].gap*1000);return {L}}catch(e){if(e.stop){u.stop=e.message;return null}return {L:[]}}}
const digest=(L,item)=>{const P=E.clean(L,item),r=E.siteItem(P);if(!r)return null;const S=P.filter(x=>x.seen);r.fresh=S.length?S.filter(x=>(Date.parse(today())-Date.parse(x.seen))/864e5<=45).length/S.length:null;return r};
const sitesOf=(m,man)=>X.M[m].filter(k=>X.S[k].price!=='guide'&&X.S[k].access!=='no'&&(can(k)||man&&Object.keys(man).some(q=>q.startsWith(k+'|'))));
async function doScore(m,ctx={}){const s=load(m),man=K.file(path.join(ST,'import'),m),sites=sitesOf(m,man),I=ranked(m).slice(0,40),res={};
 for(const k of sites){res[k]={};for(const x of I){const r=await ask(k,x,s,man,ctx),d=r&&digest(r.L,x);if(d)res[k][x.id]=d}}
 s.scores=E.settle(E.score(res,X.S,I.map(x=>x.id)),s.scores);s.scored=today();wr(SF(m),s);return s.scores}
async function doRun(m,max=1e9,ctx={}){const s=load(m),mo=month(),man=K.file(path.join(ST,'import'),m);if(s.month!==mo){s.month=mo;s.done={}}
 const live=rd(path.join(OUT,'live.json'),{v:'',m:{}}),L=live.m[m]=live.m[m]||{},all=ranked(m),todo=all.filter(x=>E.due(x.id,x.rank,mo)&&!s.done[x.id]&&!(man&&!sitesOf(m,null).length&&!Object.keys(man).some(q=>q.endsWith('|'+x.id))));let n=0,ok=0;
 const save=()=>{live.v=today();wr(path.join(OUT,'live.json'),live);wr(SF(m),s)};
 for(const x of todo){if(n>=max)break;const S=sitesOf(m,man).filter(k=>(s.scores[k]||{}).state!=='low').map(k=>({k,score:(s.scores[k]||{}).score||40,left:man&&man[k+'|'+x.id]||can(k)&&!(s.used[k]&&s.used[k].d===today()&&(s.used[k].stop||s.used[k].n>=X.S[k].day))?1:0}));
  const P=E.pick(x.id,mo,S,5);if(!P.length)continue;const R={};let heard=0;for(const k of P){const r=await ask(k,x,s,man,ctx),d=r&&digest(r.L,x);if(r)heard++;if(d)R[k]=d}
  if(!heard)continue;/* every site it could ask is done for today: it waits for the next night */
  const t=E.stamp(R,s.scores,L[x.id],today());s.done[x.id]=t.state;n++;delete s.review[x.id];if(t.state==='ok'){const {state,...o}=t;L[x.id]=o;ok++}else if(t.state==='review')s.review[x.id]={t:x.t+(x.ed?' '+x.ed:''),p:t.p,was:t.was,n:t.n,s:t.s,d:t.d};if(n%25===0)save()}
 save();return {looked:n,stamped:ok,left:todo.length-n,review:Object.keys(s.review).length}}
function approve(m,id){const s=load(m),r=s.review[id];if(!r)return false;const live=rd(path.join(OUT,'live.json'),{v:'',m:{}});(live.m[m]=live.m[m]||{})[id]={p:r.p,n:r.n,s:r.s,d:r.d};delete s.review[id];live.v=today();wr(path.join(OUT,'live.json'),live);wr(SF(m),s);return true}
function plan(){const T=[];X.M&&Object.keys(X.M).forEach(m=>{const N=m==='coins'?0:C.items(m).length,a=Math.min(500,N),q=Math.round(Math.max(0,Math.min(3000,N)-500)/3);T.push({m,items:N,monthly:a,quarterly:q,lookups:a+q,sites:X.M[m].length,usable:X.M[m].filter(k=>X.usable(X.S[k])).length,ready:X.M[m].filter(can).length})});return T}
function status(){const live=rd(path.join(OUT,'live.json'),{v:'',m:{}}),P=plan(),o={v:today(),month:month(),m:{}};P.forEach(p=>{const s=load(p.m),D=s.month===month()?s.done:{};o.m[p.m]={items:p.items,due:p.lookups,done:Object.keys(D).length,stamped:Object.keys(live.m[p.m]||{}).length,review:Object.entries(s.review).map(([id,r])=>[id,r.t,r.was,r.p,r.n]),scored:s.scored||'',sites:X.M[p.m].map(k=>{const c=s.scores[k]||{};return [k,c.score??null,c.state||'',c.off??null,c.cover??null,c.fresh??null]}).sort((a,b)=>(b[1]??-1)-(a[1]??-1))}});
 o.s=Object.fromEntries(Object.values(X.S).map(s=>[s.k,{n:s.n,u:s.u,price:s.price,access:s.access,ready:can(s.k)?1:0,note:s.note}]));o.names=X.NAMES;wr(path.join(OUT,'status.json'),o);return o}
module.exports={E,ranked,doScore,doRun,approve,plan,status,load,sitesOf,query};
if(require.main===module)(async()=>{const [c,m,...r]=process.argv.slice(2),ms=!m||m==='all'?Object.keys(X.M).filter(x=>x!=='coins'):[m];if(m&&m!=='all'&&!X.M[m])return console.error('markets: '+Object.keys(X.M).join(' '));
 if(c==='plan'){console.table(plan());const L=plan().reduce((a,p)=>a+p.lookups,0);console.log(`${L} items a month. eBay alone at 4,500 a day: ${Math.ceil(L/4500)} nights. A site with a 10 second gap: ${Math.round(500*10/360)/10} hours for 500 items.`)}
 else if(c==='score')for(const x of ms){const s=await doScore(x);console.log(x,Object.keys(s).length?'':'no site ready');if(Object.keys(s).length)console.table(s)}
 else if(c==='run')for(const x of ms){console.log(x,await doRun(x,r.includes('--max')?+r[r.indexOf('--max')+1]:1e9))}
 else if(c==='approve')console.log(approve(m,r[0])?'accepted':'nothing waiting under that id');
 else if(c!=='status')return console.log('plan | score | run | approve | status');status()})();
