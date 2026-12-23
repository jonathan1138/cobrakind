// node tools/refupdate/tests/test.js : the whole update on made-up sites and listings, in a temporary folder. No network.
const fs=require('fs'),os=require('os'),path=require('path'),T=fs.mkdtempSync(path.join(os.tmpdir(),'refu-'));process.env.REF_OUT=T+'/out';process.env.REF_STATE=T+'/state';process.env.REF_DATE='2026-12-23';
const E=require('../engine'),K=require('../connectors'),X=require('../sites'),R=require('../run'),{price}=require('../../price/build'),F=[];const ok=(c,m)=>{if(!c)F.push(m)};
(async()=>{
// listings: junk out, right edition only, same copy once
const pro={m:'pinball',name:'Godzilla Pro',not:['Premium','Limited Edition']};
[['Stern Godzilla Pro Pinball Machine',1],['Godzilla (Premium) Stern',0],['Stern Godzilla Pro and Premium topper',0],['Godzilla Pro backglass only',0],['Godzilla Pro parts lot',0],['Jurassic Park Pro pinball',0]].forEach(([t,w])=>ok(E.matches(t,pro)===!!w,'title: '+t));
ok(!E.matches('LEGO 75192 instructions',{m:'lego',name:'75192'})&&E.matches('LEGO Star Wars 75192 Millennium Falcon NEW',{m:'lego',name:'75192'}),'lego titles');
const c=E.clean([['a',39],['b',41],['c',37],['d',400],['e',2],['a',39]].map(([i,p])=>({title:'Contra NES',price:p,id:i})),{m:'games',name:'Contra'});ok(c.length===3&&Math.round(E.siteItem(c).v)===39,'outliers and doubles '+JSON.stringify(c));ok(!E.clean([{title:'Contra',price:30,cur:'EUR'}],{m:'games',name:'Contra'}).length,'other currency');
// scoring: 4 honest sites, a stale one far off, a thin one, and a copycat that shares an origin
const I=Array.from({length:40},(_,i)=>'i'+i),truth=Object.fromEntries(I.map((x,i)=>[x,20+i*7])),S={},res={};const add=(k,f,o={})=>{S[k]={k,price:'ask',origin:k,...o};res[k]={};I.forEach((x,i)=>{const v=f(truth[x],i);if(v)res[k][x]={v,n:o.n||5,fresh:o.fresh??.8}})};
add('a',v=>v*1.03);add('b',(v,i)=>v*(i%2?.96:1.05));add('c',v=>v*.98,{price:'sold'});add('d',v=>v*1.08);add('stale',(v,i)=>v*(i%2?1.7:2.1),{fresh:.05,n:1});add('thin',(v,i)=>i<5?v:0);add('copy',v=>v*2,{origin:'stale'});
const sc=E.score(res,S,I);['a','b','c','d'].forEach(k=>ok(sc[k].state==='valid'&&sc[k].score>=75,k+' '+JSON.stringify(sc[k])));ok(sc.stale.state==='low'&&sc.stale.score<sc.d.score-30,'stale '+JSON.stringify(sc.stale));ok(sc.copy.state==='low','a pair sharing an origin cannot vouch for itself '+JSON.stringify(sc.copy));ok(sc.thin.state!=='valid','thin');
ok(Object.values(E.score({a:res.a,b:res.b},S,I)).every(x=>x.state==='unproven'),'two sites cannot judge each other');
// picking: 3 to 5, better sites more often, everybody gets a turn, changes by month, a used-up site is skipped
const P=['a','b','c','d','e','f','g'].map((k,i)=>({k,score:95-i*10,left:1})),cnt={};for(let i=0;i<4000;i++){const p=E.pick('x'+i,'2026-12',P,4);ok(p.length===4&&new Set(p).size===4,'pick size');p.forEach(k=>cnt[k]=(cnt[k]||0)+1)}
ok(cnt.a>cnt.d&&cnt.d>cnt.g&&cnt.g>300,'spread '+JSON.stringify(cnt));ok(JSON.stringify(Array.from({length:12},(_,i)=>E.pick('x','2026-'+(i+1),P,4).sort().join()).filter((x,i,a)=>a.indexOf(x)===i).length)>2,'rotates');ok(!E.pick('x','m',P.map(x=>x.k==='a'?{...x,left:0}:x),5).includes('a'),'used up');
// averaging
const w={a:{score:90},b:{score:90},c:{score:90},z:{score:90}};ok(E.stamp({a:{v:40,n:2},b:{v:38,n:50}},w,null,'d').p===39,'a big site does not drown a small one');ok(E.stamp({a:{v:40,n:2}},w).state==='thin','one site, two listings');ok(E.stamp({a:{v:40,n:3},b:{v:42,n:1},z:{v:400,n:9}},w).p===41,'one site way off is left out');ok(E.stamp({a:{v:80,n:3},b:{v:80,n:3}},w,{p:40}).state==='review','a big move waits');
let q=0;for(let i=0;i<300;i++){const n=['2026-10','2026-11','2026-12'].filter(m=>E.due('k'+i,1000,m)).length;if(n!==1)q++}ok(!q,'quarterly items come up once in three months');
// robots.txt
const RT='User-agent: *\nCrawl-delay: 10\nDisallow: /api/\nDisallow: */page/*/page/\nAllow: /\n\nUser-agent: GPTBot\nDisallow: /';ok(K.robots(RT,'https://x.com/market/1')&&!K.robots(RT,'https://x.com/api/1')&&!K.robots(RT,'https://x.com/a/page/2/page/3'),'robots');ok(!K.robots('User-agent: *\nAllow: /\nUser-agent: CobraKindRefBot\nDisallow: /','https://x.com/a'),'robots names us');
let stop=0;try{await K.polite('https://y.com/a',{n:'Y'},async u=>u.endsWith('robots.txt')?{ok:1,text:async()=>''}:{ok:0,status:403})}catch(e){stop=e.stop}ok(stop,'stops at a refusal');
// eBay connector against a stand-in, then a whole run: sign in, search, stamp, stop, carry on, a new month, a big move
let calls=0,mult=1,refuse=0;const ctx={fast:1,env:{EBAY_ID:'x',EBAY_SECRET:'y'},fetch:async(u,o)=>{if(/oauth2/.test(u))return {ok:1,json:async()=>({access_token:'t',expires_in:7200})};calls++;if(refuse)return {ok:0,status:429};ok(o.headers['x-ebay-c-marketplace-id']==='EBAY_US','marketplace header');const t=new URL(u).searchParams.get('q');return {ok:1,json:async()=>({itemSummaries:[90,100,110,120].map((p,i)=>({itemId:t+i,title:t,price:{value:String(p*mult),currency:'USD'},itemCreationDate:'2026-12-1'+i+'T00:00:00Z'}))})}}};
ok(X.usable(X.S.ebay)&&!X.usable(X.S.tcgplayer)&&!X.usable(X.S.dkoldies)&&!X.usable(X.S.pricecharting),'which sites may be used');
let r=await R.doRun('handheld',10,ctx);ok(r.looked===10&&r.stamped>=8,'first run '+JSON.stringify(r));const c1=calls;r=await R.doRun('handheld',5,ctx);ok(r.looked===5&&calls===c1+5,'carries on, never asks twice in a month');
refuse=1;r=await R.doRun('handheld',50,ctx);ok(r.looked===0&&calls===c1+6,'one refusal ends the day '+JSON.stringify([r,calls-c1]));refuse=0;r=await R.doRun('handheld',50,ctx);ok(r.looked===0,'still off that day');
process.env.REF_DATE='2027-01-05';mult=2;r=await R.doRun('handheld',12,ctx);ok(r.looked===12&&r.review>=8,'next month, doubled prices wait '+JSON.stringify(r));const s=R.load('handheld'),id=Object.keys(s.review)[0],L=()=>JSON.parse(fs.readFileSync(T+'/out/live.json')).m.handheld;ok(L()[id].p<130,'old price stays');ok(R.approve('handheld',id)&&L()[id].p>180,'approve');
const out=R.status();ok(out.m.handheld.stamped>0&&JSON.stringify(out).length<200000&&!/itemId|title/.test(fs.readFileSync(T+'/out/live.json','utf8')),'status, and no raw listings leave');
ok(Object.entries(X.M).every(([m,L])=>L.every(k=>X.S[k])&&new Set(L).size===L.length&&X.NAMES[m]),'site lists');
fs.rmSync(T,{recursive:true});F.slice(0,15).forEach(x=>console.log('FAIL',x));console.log('FAILS',F.length);process.exit(F.length?1:0)})();
