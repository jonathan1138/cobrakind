/* ---------- Coins (US) and Bullion (JD, Dec 23): every US coin by year, mint and variety; every major bullion coin by year ----------
   Data: data/coins.json (45 series, 2,798 coins with mintages, from Wikipedia's mintage tables) and data/bullion.json (18 programs,
   sizes and years), built by tools/coins/build.py. Routes: #coins, #coins-all, #coinser-<series#>, #cn-<key>;
   #bullion, #bullion-all, #bulp-<program#>, #bu-<key>. Refs: cn:<key>, bu:<key>. Item ids 'cn'+key, 'bu'+key.
   Coins: grades CNCL (MS-65 to Good), fair value = the larger of a sample collector value (series, age, mintage) and melt value.
   Bullion: sizes are the variants (eds); fair value = sample spot x metal weight x premium. CNSPOT is a SAMPLE spot table
   (USD per troy oz, Dec 2026), to be replaced by a live feed. Pictures: a Commons photo per series and US Mint bullion coin (data/art/coins.json), else a drawing. */
LIVE['coins']='coins';LIVE['bullion']='bullion';
const CNSPOT={Gold:4150,Silver:60.6,Platinum:1650,Palladium:1330},CNSPOTD='Dec 23, 2026';
const CNCL=['MS-65 or better','MS-63','About Uncirculated','Extremely Fine','Very Fine','Fine','Good'],CNCM=[6,3,1.8,1.3,1,.72,.45],CNNM=4;
const CNPCL=['PR-69 or better','PR-65','Proof, impaired'],CNPCM=[2.2,1,.55];
const BUCL=['Mint state, in capsule','Handled or circulated'],BUCM=[1,.96];
const CNMINT={P:'Philadelphia',D:'Denver',S:'San Francisco',O:'New Orleans',CC:'Carson City',W:'West Point',C:'Charlotte'};
const CNMET={Gold:'#D4AF37',Silver:'#C9CDD2','40% silver':'#BFC3C8',Copper:'#B87333',Bronze:'#A97142','Copper-plated zinc':'#B8794A','Copper-nickel':'#B9B6AE','Copper-nickel clad':'#BDBAB2','Manganese brass':'#C9A44C',Platinum:'#D8D8D4',Palladium:'#C7C4BC'};
/* silver or gold content in troy oz, by series face and metal (90% silver unless noted) */
const cnMeltOz=c=>{const s=c.s;if(s.metal==='Silver'){return {10:.0723,25:.1808,50:.3617,100:.7734}[s.face]||0}if(s.metal==='40% silver')return s.face===100?.3161:.1479;if(s.metal==='Gold')return {25:.25,100:.04837,1000:.48375}[s.face]||0;
 if(s.n==='Jefferson nickel'&&/Wartime/.test(c.v))return .0563;return 0};
const cnMelt=c=>{const oz=cnMeltOz(c);return oz?oz*CNSPOT[/Gold/.test(c.s.metal)?'Gold':'Silver']:0};
/* sample collector value in Very Fine for the series' common dates, before rarity */
const CNBASE={'Flowing Hair large cent':6000,'Liberty Cap large cent':1500,'Draped Bust large cent':250,'Classic Head large cent':200,'Coronet (Matron Head) large cent':45,'Braided Hair large cent':35,
 'Flying Eagle cent':45,'Indian Head cent':3,'Lincoln Wheat cent':.4,'Shield nickel':30,'Liberty Head (V) nickel':6,'Buffalo nickel':2.5,'Draped Bust quarter':2500,'Capped Bust quarter':180,'Seated Liberty quarter':35,
 'Barber quarter':14,'Standing Liberty quarter':12,'Flowing Hair half dollar':5000,'Draped Bust half dollar':1500,'Capped Bust half dollar':120,'Seated Liberty half dollar':60,'Barber half dollar':30,
 'Walking Liberty half dollar':14,'Morgan dollar':55,'Peace dollar':50,'Gold dollar':300,'Indian Head eagle ($10)':1300};
/* well-known key dates: sample value in Very Fine (set by hand so the famous ones read true) */
const CNFAME={'wheat-cent-1909s-vdb-on-reverse':950,'wheat-cent-1914d':280,'wheat-cent-1931s':110,'wheat-cent-1909s':120,'indian-cent-1877':1200,'morgan-dollar-1893s':4500,'morgan-dollar-1889cc':1600,
 'morgan-dollar-1895':35000,'morgan-dollar-1884s':300,'walking-liberty-half-dollar-1921d-mint-mark-on-reverse':450,'washington-quarter-1932d':160,'washington-quarter-1932s':130,'jefferson-nickel-1950d':25,
 'standing-liberty-quarter-1916-type-1-exposed-breast-no-sta':9000,'flowing-hair-large-cent-1793-chain-reverse':15000,'draped-bust-quarter-1796-small-eagle-reverse':25000,'peace-dollar-1928':350,
 'buffalo-nickel-1937d-includes-the-rare-3-legs-var':40,'buffalo-nickel-1913s':160,'peace-dollar-1921':220,'indian-eagle-1933':250000,'kennedy-half-dollar-1970d':30};
async function cnData(){if(cnData.c)return cnData.c;const D=await load('data/coins.json');
 const S=D.s.map(([n,den,face,metal,y0,y1,fam],i)=>({i,n,den,face,metal,y0,y1,fam,c:[]}));
 const C=D.c.map(r=>({s:S[r[0]],y:r[1],m:r[2],q:r[3],v:r[4],pf:r[5],k:r[6],kd:'c'}));C.forEach(c=>c.s.c.push(c));
 const fams=[...new Set(S.map(s=>s.fam))];
 return cnData.c={S,C,fams,byK:new Map(C.map(c=>[c.k,c])),src:D.src}}
async function buData(){if(buData.c)return buData.c;const D=await load('data/bullion.json');
 const P=D.p.map(([n,metal,country,mint,sizes,y0,y1,fam],i)=>({i,n,metal,country,mint,sizes,y0,y1,fam,b:[]}));
 const B=D.b.map(r=>{const p=P[r[0]],k=slug(p.n)+'-'+r[1];return {p,y:r[1],q:r[2],k,kd:'b',sz:p.sizes.filter(([oz,y])=>r[1]>=y).map(([oz])=>oz)}});B.forEach(b=>b.p.b.push(b));
 return buData.c={P,B,byK:new Map(B.map(b=>[b.k,b])),src:D.src}}
const cnMintTxt=c=>c.m==='P'&&c.y<1980&&!c.pf?'no mint mark (Philadelphia)':c.m+' ('+CNMINT[c.m]+')';
const cnTitle=c=>`${c.y}${c.m!=='P'?'-'+c.m:''} ${c.s.n}${c.v?` (${c.v})`:''}${c.pf?', proof':''}`;
const cnSub=c=>`${c.s.den}, ${c.s.metal.toLowerCase()}${c.q?', '+fmt(c.q)+' minted':''}`;
const buOz=oz=>oz===1?'1 oz':oz===5?'5 oz':oz===.5?'1/2 oz':oz===.25?'1/4 oz':oz===.1?'1/10 oz':oz+' oz';
const buTitle=b=>`${b.y} ${b.p.n}`;
const buSub=b=>`${b.p.metal}, ${b.p.mint}${b.sz.length>1?', '+b.sz.length+' sizes':', '+buOz(b.sz[0])}`;
const cnHref=x=>x.kd==='b'?'#bu-'+x.k:'#cn-'+x.k;
const cnIid=x=>(x.kd==='b'?'bu':'cn')+x.k;
const cnCol=x=>CNMET[x.kd==='b'?x.p.metal:x.s.metal]||'#B9B6AE';
function cnFair(c){if(c._f!=null)return c._f;const R=rng('cnf'+c.k);let v=CNFAME[c.k];
 if(!v){const sib=c.s.c.filter(x=>!x.pf&&x.q),med=sib.length?[...sib].sort((a,b)=>a.q-b.q)[Math.floor(sib.length/2)].q:0,age=2026-c.y;
  const base=CNBASE[c.s.n]!=null?CNBASE[c.s.n]:(c.y<1965?1:.0)+c.s.face/100;
  v=base*(.85+R()*.3);if(c.pf)v=Math.max(v*2.5,age>60?80:age>20?6:4)+age*.2;
  else if(c.q&&med){const r=med/c.q;if(r>1)v*=Math.min(Math.pow(r,c.y<1960?1.05:.5),c.y<1960?400:20)}
  if(c.v&&!/^(Type|Mint mark|No motto|Motto|Arrows|Lettered|Large|Small|Shield|Westward|Return)/.test(c.v)&&c.y<1990)v*=1.5}
 return c._f=Math.max(v,cnMelt(c),c.s.face/100*(c.y<1965?1:1))}
function buFair(b,ei){const oz=b.sz[ei||0]||b.sz[0],R=rng('buf'+b.k+(ei||0)),spot=CNSPOT[b.p.metal]||0,frac=oz<1;
 let prem=(b.p.metal==='Silver'?1.14:b.p.metal==='Gold'?1.04:1.07)+(frac?.08:0)+R()*.03;
 if(b.q&&b.q<1e6&&b.p.metal==='Silver')prem+=Math.min(1.5,Math.sqrt(1e6/b.q)*.08);if(2026-b.y>25)prem+=.04;
 return oz*spot*prem}
function cnMarket(x,ci,ei){const bu=x.kd==='b',CL=bu?BUCL:x.pf?CNPCL:CNCL,CM=bu?BUCM:x.pf?CNPCM:CNCM;ci=Math.min(Math.max(0,ci),CL.length-1);
 const R=rng('cnm'+x.k+'-'+ci+'-'+(ei||0)),melt=bu?0:cnMelt(x),fair=bu?buFair(x,ei)*CM[ci]:Math.max(cnFair(x)*CM[ci],melt*1.02,x.s.face/100);
 const tags=bu?['stacker','investor','coin shop','new member']:['type collector','date-and-mint collector','dealer','new member','set builder'];
 const nw=2+Math.floor(R()*4),nk=1+Math.floor(R()*4),tight=bu?.02:.12;
 const wants=[...Array(nw)].map(()=>({p:fair*(1-tight-R()*(bu?.03:.18)),d:2+Math.floor(R()*80),dl:R()<.5?1:0,...person(R,tags,'buy list')})).sort((a,b)=>b.p-a.p);
 const wmax=wants[0].p;const offers=[...Array(nk)].map(()=>{let p=fair*(1+R()*(bu?.05:.3));if(p<=wmax)p=wmax*(1.02+R()*.05);return {p,d:2+Math.floor(R()*80),dl:R()<.6?1:0,...person(R,tags,'coin shop')}}).sort((a,b)=>a.p-b.p);
 const days=['Dec 20','Dec 13','Dec 5','Nov 26','Nov 17'];const prints=[0,1,2].map(k=>({p:fair*(.94+R()*.1),w:days[k+Math.floor(R()*2)],d:3+Math.floor(R()*70)}));
 const r=v=>v>1000?Math.round(v/10)*10:v>100?Math.round(v):Math.max(1,Math.round(v));[...wants,...offers,...prints].forEach(o=>o.p=r(o.p));
 const bw=wants[0].p;offers.forEach(o=>{if(o.p<=bw)o.p=bw+(bw>1000?10:1)});
 return {fair:r(fair),wants,offers,prints,sales:2+Math.floor(R()*80)}}
const CNLIKES=['Beautiful original toning','A key date for the series','Sharp strike','Great eye appeal','Hard to find this nice','Perfect for my type set'],CNDISLIKES=['Lots of cleaned coins out there','Counterfeits are common','Weak strikes are common','Graded coins are pricey'];
const BULIKES=['Easy to sell anywhere','Low premium over spot','Beautiful design','Recognised by every dealer','Great for stacking'],BUDISLIKES=['Milk spots on some coins','Premium has crept up','Fakes around in the secondary market','Scratches easily'];
function cnRatings(x){const bu=x.kd==='b',R=rng('cnr'+x.k),fm=bu||!!CNFAME[x.k],like=fm?80+Math.floor(R()*16):60+Math.floor(R()*30),n=(fm?60:6)+Math.floor(R()*(fm?260:90));
 const mk=bu?'bullion':'coins',tags=bu?['stacker','investor','collector']:['type collector','date collector','dealer'],TG=RATE_TAGS[mk]||RATE_TAGS._,[P,Q]=revSplit(like,n);
 return {like,n,likes:pickMore(bu?BULIKES:CNLIKES,P,R,TG.like).map((t,k)=>({p:Math.round(n*.2/(k+1)),t,...person(R,tags)})).sort((a,b)=>b.p-a.p),dis:pickMore(bu?BUDISLIKES:CNDISLIKES,Q,R,TG.dis).map((t,k)=>({p:Math.round(n*.08/(k+1))+1,t,...person(R,tags)})).sort((a,b)=>b.p-a.p),good:45+Math.floor(R()*40)}}
/* ---- pictures: a drawn coin, metal coloured, with value, year and mint mark (no copied designs) ---- */
function cnDraw(x){const bu=x.kd==='b',col=cnCol(x),dk=gbMix(col,'#14161C',.45),lt=gbMix(col,'#ffffff',.45),t1=bu?(x.p.metal.toUpperCase()):x.s.den.toUpperCase(),t2=String(x.y),t3=bu?buOz(x.sz[0]):(x.m==='P'?'':x.m);
 return `<svg viewBox="0 0 100 100" role="img" aria-label="${esc(bu?buTitle(x):cnTitle(x))} (drawn)"><defs><radialGradient id="cg${hash(x.k)}" cx="38%" cy="32%" r="75%"><stop offset="0" stop-color="${lt}"/><stop offset=".6" stop-color="${col}"/><stop offset="1" stop-color="${dk}"/></radialGradient></defs>
 <rect width="100" height="100" fill="#121317"/><circle cx="50" cy="50" r="42" fill="url(#cg${hash(x.k)})"/><circle cx="50" cy="50" r="38" fill="none" stroke="${dk}" stroke-width="1.2" stroke-dasharray="1.2 1.6" opacity=".6"/>
 <circle cx="50" cy="50" r="33" fill="none" stroke="${dk}" stroke-width=".6" opacity=".5"/>
 <text x="50" y="44" text-anchor="middle" font-family="Inter,sans-serif" font-weight="800" font-size="${t1.length>9?6:8}" fill="${dk}">${esc(t1)}</text>
 <text x="50" y="58" text-anchor="middle" font-family="Inter,sans-serif" font-weight="700" font-size="10" fill="${dk}">${esc(t2)}</text>
 ${t3?`<text x="50" y="70" text-anchor="middle" font-family="Inter,sans-serif" font-weight="700" font-size="6" fill="${dk}">${esc(t3)}</text>`:''}${!bu&&x.pf?`<text x="50" y="80" text-anchor="middle" font-family="Inter,sans-serif" font-size="4.6" fill="${dk}">PROOF</text>`:''}</svg>`}
/* photos (Dec 23): one public-domain or CC photo per series and per US Mint bullion coin, from Wikimedia Commons, at <base>/coins/<key>.webp;
   data/art/coins.json {key: [author, licence, file page]}. Coins with no free photo keep the drawing. */
const cnPk=x=>x.kd==='b'?'bullion--'+slug(x.p.n):slug(x.s.n)+'--'+slug(x.s.metal);
const cnGen=(x,big)=>`<div class="arob cnob${big?' big':''}" style="aspect-ratio:1;--mc:${cnCol(x)}" role="img" aria-label="${esc(x.kd==='b'?buTitle(x):cnTitle(x))}"><svg viewBox="0 0 100 100" aria-hidden="true"><rect width="100" height="100" fill="#121317"/><circle cx="50" cy="50" r="42" fill="${cnCol(x)}" opacity=".35"/></svg></div>`;
function cnObj(x,big){const f=artReady('coins'),A=IMGART.coins,k=cnPk(x),a=A&&A[k];return artTag(imgShow(cnGen(x,big),'coins',()=>cnDraw(x),a&&imgBase()?`${imgBase()}/coins/${k}.webp`:null,a?'wikimedia':null),f,()=>cnObj(x,big))}
/* the photo's credit, for the item page (only where the photo shows) */
function cnCredit(x){const a=IMGART.coins&&IMGART.coins[cnPk(x)];if(!a||imgMode('coins')!=='real'||imgOff('coins','wikimedia'))return '';return (a[0]?a[0]+', ':'')+a[1]+(x.kd==='b'?'':' (series photo)')}
const cnCard=x=>`<a class="fkcard" href="${cnHref(x)}" aria-label="${esc(x.kd==='b'?buTitle(x):cnTitle(x))}">${cnObj(x)}<small>${esc(x.kd==='b'?buTitle(x):cnTitle(x))}, ${money(cnMarket(x,x.kd==='b'?0:x.pf?1:CNNM,0).fair)}</small></a>`;
function cnCtx(x){const bu=x.kd==='b';return {finder:bu?'bullion':'coins',item:cnIid(x),href:cnHref(x),title:bu?buTitle(x):cnTitle(x),sub:bu?buSub(x):cnSub(x),cat:bu?'bullion':'coins',conds:bu?BUCL:x.pf?CNPCL:CNCL,cond:bu?0:x.pf?1:CNNM,eds:bu&&x.sz.length>1?x.sz.map(buOz):null,edName:'Size',thumb:thumb(cnCol(x),'hh'),mk:(ci,e)=>cnMarket(x,ci,e||0)}}
function cnRows(x){const bu=x.kd==='b',k=cnMarket(x,bu?0:x.pf?1:CNNM,0),R=rng('bandc'+x.k),w=k.wants[0],o=k.offers[0],gapAbs=o.p-w.p,base={t:bu?buTitle(x):cnTitle(x),plat:bu?buSub(x):cnSub(x),href:cnHref(x)+'-market',gap:gapAbs/k.fair,gapAbs,tags:[bu?x.p.metal:x.s.fam],th:()=>cnObj(x)};
 return {a:{...base,price:w.p,d:w.d,age:1+Math.floor(R()*240),n:k.wants.length,stars:w.st,vs:0,dl:w.dl?1:0},b:{...base,price:o.p,d:o.d,age:1+Math.floor(R()*240),n:k.offers.length,stars:o.st,vs:(o.p-k.fair)/k.fair,dl:o.dl?1:0}}}
async function cnTop(){const D=await cnData();return [...Object.keys(CNFAME).map(k=>D.byK.get(k)).filter(Boolean),...D.C.filter((c,k)=>k%61===0)]}
async function buTop(){const D=await buData();return D.P.map(p=>p.b[p.b.length-1]).concat(D.B.filter((b,k)=>k%23===0))}
async function cnBand(){const L=await cnTop();const A=[],B=[];L.forEach(x=>{const r=cnRows(x),e=emptySide(cnHref(x).slice(1));if(!e.includes('a'))A.push(r.a);if(!e.includes('b'))B.push(r.b)});return {a:A,b:B}}
async function buBand(){const L=await buTop();const A=[],B=[];L.forEach(x=>{const r=cnRows(x),e=emptySide(cnHref(x).slice(1));if(!e.includes('a'))A.push(r.a);if(!e.includes('b'))B.push(r.b)});return {a:A,b:B}}
async function cnRated(){const L=[...await cnTop(),...await buTop()];const C=L.map(x=>ratedRow(cnIid(x),cnHref(x)+'-reviews',x.kd==='b'?buTitle(x):cnTitle(x),x.kd==='b'?buSub(x):cnSub(x),cnRatings(x),[x.kd==='b'?x.p.metal:x.s.fam],()=>cnObj(x))).filter(r=>r.n>=30).sort((a,b)=>b.n-a.n).slice(0,200);return {a:C,b:C}}
const CNSRCH=(x,DA)=>x._s||(x._s=DA(x.kd==='b'?`${x.p.n} ${x.y} ${x.p.metal} ${x.p.country} ${x.p.mint} bullion`:`${x.y} ${x.y}${x.m} ${x.y}-${x.m} ${x.s.n} ${x.v} ${x.s.den} ${x.s.metal} ${x.pf?'proof':''}`));
const CNQUICK=(cur,bu)=>`<div class="brbar brtop"><a class="brbrowse${cur==='home'?' on" aria-current="page':''}" href="#${bu?'bullion':'coins'}"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 12h4l3-7 4 14 3-7h4"/></svg><b>Market</b></a><div class="brgrp"><p class="brlab"><svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M15.5 8.5l-2 5-5 2 2-5z"/></svg>Explore</p><div class="brquick b2">${(bu?[['bullion-all','All bullion','Every coin by year','#D4AF37'],['coins','US coins','By year and mint','#B87333']]:[['coins-all','All coins','Year, mint, variety','#B87333'],['bullion','Bullion','Gold, silver, platinum','#D4AF37']]).map(([k,t,s,c])=>`<a href="#${k}" style="--mc:${c}"${cur===k?' class="on" aria-current="page"':''}><b>${t}</b><small>${s}</small></a>`).join('')}</div></div></div>`;
function cnScene(bu){const cs=bu?[['#D4AF37',150,170,58],['#C9CDD2',250,140,64],['#D8D8D4',350,175,52]]:[['#B87333',150,175,46],['#C9CDD2',250,150,60],['#BDBAB2',345,180,50]];
 const rows=[0,1,2,3].map(j=>`<rect x="${206-j*9}" y="${300+j*14}" width="${40+j*9}" height="8" rx="2" fill="#C9A64C" opacity="${(.95-j*.16).toFixed(2)}"/><rect x="266" y="${300+j*14}" width="${38+j*11}" height="8" rx="2" fill="#5FB49C" opacity="${(.95-j*.16).toFixed(2)}"/>`).join('');
 return `<svg viewBox="0 0 520 430" role="img" aria-label="Coins over a gold and jade order book">${DEFS}${SCGLOW(260,180,230,160,380,170)}${cs.map(([c,x,y,r])=>`<circle cx="${x}" cy="${y}" r="${r}" fill="${c}"/><circle cx="${x}" cy="${y}" r="${r-6}" fill="none" stroke="${gbMix(c,'#14161C',.4)}" stroke-width="2" stroke-dasharray="3 4" opacity=".6"/><circle cx="${x-r*.3}" cy="${y-r*.35}" r="${r*.25}" fill="#fff" opacity=".18"/>`).join('')}
 <rect x="150" y="286" width="220" height="70" rx="8" fill="#0B0C10" opacity=".9"/>${rows}</svg>`}
async function viewCoins(){
 const D=await cnData();const keys=Object.keys(CNFAME).slice(0,12).map(k=>D.byK.get(k)).filter(Boolean);
 app.innerHTML=`<div class="w"><p class="crumb"><a href="#home">Markets</a> / <a href="#m-items">Collectibles</a> / Coins</p></div>
 <div class="w hero" style="padding-top:14px"><div>${CNQUICK('home')}<h1>US coins, every date and mint.</h1><p class="lede">${fmt(D.C.length)} coins in ${D.S.length} series<span class="ldx">, from 1793's first cents to this year's quarters. Each date, mint mark and variety has its own market, by grade</span>.</p></div><div class="heroart">${cnScene()}</div></div>
 <div id="band"></div>
 <div class="w">${dealBar()}
 <section class="sec"><div class="sechd"><h2>Key dates</h2><p class="small">The coins every collector hunts</p></div><div class="fkshelf">${keys.map(cnCard).join('')}</div></section>
 ${D.fams.map(f=>`<section class="sec"><div class="sechd"><h2>${esc(f)}</h2></div><div class="tiles">${D.S.filter(s=>s.fam===f).map(s=>`<a href="#coinser-${s.i}" style="--mc:${CNMET[s.metal]||'#B9B6AE'}"><b>${esc(s.n)}</b><span>${s.y0}${s.y1>s.y0?' to '+s.y1:''}, ${esc(s.metal.toLowerCase())}, ${fmt(s.c.length)} coins</span></a>`).join('')}</div></section>`).join('')}
 <p class="note">Series, dates, mint marks, varieties and mintages are from Wikipedia's mintage tables (CC BY-SA), which come from US Mint records. Photos show each series' design (Wikimedia Commons; credits on each coin's page). Not yet listed: dimes before 1946, Seated Liberty, Trade and Susan B. Anthony dollars, and most gold before 1907. Prices are sample values: a collector value from series, age and mintage, never below melt value at a sample spot price (${CNSPOTD}). People and distances are sample data.</p></div>`;
 bindDeal('coins');vwMarket('coins');await mpMount('coins');
}
async function viewCoinsAll(preset){
 const D=await cnData();const f=st.cna=Object.assign({q:'',fam:'all',ser:'all',mint:'all',pf:'all',sort:'old',shown:100},st.cna||{});if(preset)Object.assign(f,{fam:'all',ser:'all',mint:'all',pf:'all',sort:'old'},preset,{shown:100});
 app.innerHTML=`<div class="w"><p class="crumb"><a href="#coins">Coins</a> / All coins</p>${CNQUICK('coins-all')}${BHEAD('coins','All US coins',`Search ${fmt(D.C.length)} coins by year, mint mark, series or variety, like "1909-S" or "morgan 1893". Pick one to open its market.`,BSRCH('cnaq','Year, mint or series, like 1909-S',f.q,'Search US coins'))}
 <div class="agbar nos ag3"><select id="cnafam" aria-label="Denomination"><option value="all">All denominations</option>${D.fams.map(x=>`<option${f.fam===x?' selected':''}>${esc(x)}</option>`).join('')}</select>
 <select id="cnaser" aria-label="Series"><option value="all">All series</option>${D.S.map(s=>`<option value="${s.i}"${String(f.ser)===String(s.i)?' selected':''}>${esc(s.n)}${D.S.filter(x=>x.n===s.n).length>1?' ('+esc(s.metal.toLowerCase())+')':''}</option>`).join('')}</select>
 <select id="cnamint" aria-label="Mint"><option value="all">Any mint</option>${Object.entries(CNMINT).map(([k,v])=>`<option value="${k}"${f.mint===k?' selected':''}>${k}, ${esc(v)}</option>`).join('')}</select>
 <select id="cnapf" aria-label="Strike"><option value="all">Business and proof</option><option value="b"${f.pf==='b'?' selected':''}>Business strikes</option><option value="p"${f.pf==='p'?' selected':''}>Proofs</option></select>
 <select id="cnasort" aria-label="Sort"><option value="old"${f.sort==='old'?' selected':''}>Oldest first</option><option value="new"${f.sort==='new'?' selected':''}>Newest first</option><option value="low"${f.sort==='low'?' selected':''}>Lowest mintage</option><option value="val"${f.sort==='val'?' selected':''}>Highest value</option></select></div>
 <div id="cnares"></div></div>`;
 const DA=x=>String(x||'').normalize('NFD').replace(/[̀-ͯ]/g,'').toLowerCase();
 const draw=()=>{const W=DA(f.q).split(/\s+/).filter(Boolean);
  let L=D.C.filter(c=>(f.fam==='all'||c.s.fam===f.fam)&&(f.ser==='all'||String(c.s.i)===String(f.ser))&&(f.mint==='all'||c.m===f.mint)&&(f.pf==='all'||(f.pf==='p'?c.pf:!c.pf))&&(!W.length||W.every(w=>CNSRCH(c,DA).includes(w))));
  const by={old:(a,b)=>a.y-b.y||a.s.face-b.s.face,new:(a,b)=>b.y-a.y||a.s.face-b.s.face,low:(a,b)=>(a.q||9e12)-(b.q||9e12),val:(a,b)=>cnFair(b)-cnFair(a)};L=[...L].sort(by[f.sort]||by.old);
  $('#cnares').innerHTML=`<p class="small agn">${fmt(L.length)} coin${L.length===1?'':'s'}${L.length>f.shown?`, showing ${fmt(f.shown)}`:''}</p>${L.length?`<div class="aglist">${L.slice(0,f.shown).map(c=>`<a href="${cnHref(c)}" style="--mc:${cnCol(c)}"><b>${esc(cnTitle(c))}</b><span class="agc">${c.q?fmt(c.q)+' minted':'Mintage not listed'}</span><span class="agy">${money(cnMarket(c,c.pf?1:CNNM).fair)}</span><span class="aggo">Market${CHEV}</span></a>`).join('')}</div>${L.length>f.shown?`<button type="button" class="btn ghost more" id="cnamore">Show ${fmt(Math.min(100,L.length-f.shown))} more</button>`:''}`:'<p class="empty">No coins match. Try fewer words or clear a filter.</p>'}`;
  const mo=$('#cnamore');if(mo)mo.onclick=()=>{f.shown+=100;draw()}};
 const q=$('#cnaq');q.oninput=()=>{f.q=q.value;f.shown=100;draw()};
 [['cnafam','fam'],['cnaser','ser'],['cnamint','mint'],['cnapf','pf'],['cnasort','sort']].forEach(([id,k])=>{$('#'+id).onchange=e=>{f[k]=e.target.value;f.shown=100;draw()}});
 draw()}
async function viewCoinSeries(i){const D=await cnData();const s=D.S[+i];if(!s)return notFound();
 const MO='P D S O CC W C'.split(' '),L=[...s.c].sort((a,b)=>a.y-b.y||a.pf-b.pf||MO.indexOf(a.m)-MO.indexOf(b.m)),keys=[...s.c].filter(c=>!c.pf).sort((a,b)=>cnFair(b)-cnFair(a)).slice(0,8);
 const Y=new Map();L.forEach(c=>{const d=Math.floor(c.y/10)*10;if(!Y.has(d))Y.set(d,[]);Y.get(d).push(c)});
 app.innerHTML=`<div class="w"><p class="crumb"><a href="#coins">Coins</a> / ${esc(s.fam)} / ${esc(s.n)}</p>${CNQUICK('')}${BHEAD('coins',esc(s.n),`${esc(s.den)}, ${esc(s.metal.toLowerCase())}, ${s.y0}${s.y1>s.y0?' to '+s.y1:''}. ${fmt(L.length)} dates, mints and varieties.`,'')}
 <section class="sec"><div class="sechd"><h2>Key dates</h2><p class="small">The scarcest in the series</p></div><div class="fkshelf">${keys.map(cnCard).join('')}</div></section>
 ${[...Y.entries()].map(([d,C])=>`<section class="sec"><div class="sechd"><h2>${d}s</h2><p class="small">${C.length}</p></div><div class="aglist">${C.map(c=>`<a href="${cnHref(c)}" style="--mc:${cnCol(c)}"><b>${esc(cnTitle(c).replace(' '+s.n,''))}</b><span class="agc">${c.q?fmt(c.q)+' minted':'Mintage not listed'}</span><span class="agy">${money(cnMarket(c,c.pf?1:CNNM).fair)}</span><span class="aggo">Market${CHEV}</span></a>`).join('')}</div></section>`).join('')}</div>`}
async function viewCn(k){const D=await cnData();if(imgLive('coins')||imgMode('coins')==='real'){artReady('coins');await (ARTP.coins||Promise.resolve())}const c=D.byK.get(k);if(!c)return notFound();const CL=c.pf?CNPCL:CNCL;if(st.cond>=CL.length)st.cond=c.pf?1:CNNM;
 const M=cnMarket(c,st.cond),iid=cnIid(c),uph=userPhoto(iid),melt=cnMelt(c);
 itemPage({cat:'coins',sub:cnSub(c),id:iid,crumb:`<a href="#coins">Coins</a> / <a href="#coinser-${c.s.i}">${esc(c.s.n)}</a>`,
  art:uph?photoFig(uph,cnTitle(c),'Member photo'):cnObj(c,true),th:()=>cnObj(c),title:cnTitle(c),
  lede:`${esc(c.s.den)}, ${esc(c.s.metal.toLowerCase())}, struck at ${esc(CNMINT[c.m])} in ${c.y}${c.pf?' as a proof':''}.${c.q?' '+fmt(c.q)+' minted.':''}`,
  facts:[['Series',c.s.n],['Year',String(c.y)],['Mint',cnMintTxt(c)],['Variety',c.v],['Strike',c.pf?'Proof':'Business strike'],['Mintage',c.q?fmt(c.q):''],['Metal',c.s.metal],['Melt value',melt?money(melt)+' at sample spot':''],['Photo',cnCredit(c)]].filter(f=>f[1]),
  rels:`<div class="rels"><span><b>Series</b> <a href="#coinser-${c.s.i}">${esc(c.s.n)}</a></span>${uph?'':photoChip({id:iid,title:cnTitle(c),sub:cnSub(c),kind:'coins',href:cnHref(c)})}</div>`,
  CL,condLabel:CL[st.cond],eds:null,edName:'',M,Rr:cnRatings(c),tc:cnCol(c),thumbKind:'hh',kindLabel:'Coins',aboutLabel:'coin',
  note:'Series, date, mint, variety and mintage are from Wikipedia\'s mintage tables (CC BY-SA), from US Mint records. Prices are sample values (a collector value from series, age and mintage, never below melt). People, distances and comments are sample data.',rerender:()=>viewCn(k)});bindPhotoChip()}
async function viewBullion(){const D=await buData();const now=D.P.map(p=>p.b[p.b.length-1]);
 app.innerHTML=`<div class="w"><p class="crumb"><a href="#home">Markets</a> / <a href="#m-items">Collectibles</a> / Bullion</p></div>
 <div class="w hero" style="padding-top:14px"><div>${CNQUICK('home',1)}<h1>Bullion, every year.</h1><p class="lede">${D.P.length} gold, silver, platinum and palladium coins<span class="ldx"> from the US Mint and the big world mints, every year and size, each with its own market</span>.</p></div><div class="heroart">${cnScene(1)}</div></div>
 <div id="band"></div>
 <div class="w">${dealBar()}
 <section class="sec"><div class="sechd"><h2>Spot</h2><p class="small">Sample prices, ${CNSPOTD}</p></div><div class="tiles">${Object.entries(CNSPOT).map(([m,v])=>`<a style="--mc:${CNMET[m]}"><b>${esc(m)}</b><span>${money(v)} an ounce</span></a>`).join('')}</div></section>
 <section class="sec"><div class="sechd"><h2>This year's coins</h2></div><div class="fkshelf">${now.map(cnCard).join('')}</div></section>
 ${['US Mint','World mints'].map(f=>`<section class="sec"><div class="sechd"><h2>${f}</h2></div><div class="tiles">${D.P.filter(p=>p.fam===f).map(p=>`<a href="#bulp-${p.i}" style="--mc:${CNMET[p.metal]}"><b>${esc(p.n)}</b><span>${esc(p.metal)}, ${p.y0}${p.y1?' to '+p.y1:' to today'}</span></a>`).join('')}</div></section>`).join('')}
 <p class="note">Programs, sizes and years follow the mints' published specifications; mintages are from Wikipedia where listed. Prices are sample values: a sample spot price (${CNSPOTD}) times the metal weight and a typical premium. People and distances are sample data.</p></div>`;
 bindDeal('bullion');vwMarket('bullion');await mpMount('bullion');
}
async function viewBullionAll(){const D=await buData();const f=st.bua=Object.assign({q:'',metal:'all',sort:'new',shown:100},st.bua||{});
 app.innerHTML=`<div class="w"><p class="crumb"><a href="#bullion">Bullion</a> / All bullion</p>${CNQUICK('bullion-all',1)}${BHEAD('bullion','All bullion coins',`Search ${fmt(D.B.length)} coins by program, year or metal, like "silver eagle 1996". Sample spot, ${CNSPOTD}: ${Object.entries(CNSPOT).map(([m,v])=>m.toLowerCase()+' '+money(v)).join(', ')} an ounce.`,BSRCH('buaq','Program, year or metal',f.q,'Search bullion'))}
 <div class="agbar nos"><select id="buamet" aria-label="Metal"><option value="all">All metals</option>${Object.keys(CNSPOT).map(m=>`<option${f.metal===m?' selected':''}>${m}</option>`).join('')}</select><select id="buasort" aria-label="Sort"><option value="new"${f.sort==='new'?' selected':''}>Newest first</option><option value="old"${f.sort==='old'?' selected':''}>Oldest first</option><option value="val"${f.sort==='val'?' selected':''}>Highest value</option></select></div><div id="buares"></div></div>`;
 const DA=x=>String(x||'').normalize('NFD').replace(/[̀-ͯ]/g,'').toLowerCase();
 const draw=()=>{const W=DA(f.q).split(/\s+/).filter(Boolean);let L=D.B.filter(b=>(f.metal==='all'||b.p.metal===f.metal)&&(!W.length||W.every(w=>CNSRCH(b,DA).includes(w))));
  L=[...L].sort(f.sort==='old'?(a,b)=>a.y-b.y:f.sort==='val'?(a,b)=>buFair(b)-buFair(a):(a,b)=>b.y-a.y||a.p.i-b.p.i);
  $('#buares').innerHTML=`<p class="small agn">${fmt(L.length)} coin${L.length===1?'':'s'}</p>${L.length?`<div class="aglist">${L.slice(0,f.shown).map(b=>`<a href="${cnHref(b)}" style="--mc:${cnCol(b)}"><b>${esc(buTitle(b))}</b><span class="agc">${esc(b.sz.map(buOz).join(', '))}${b.q?', '+fmt(b.q)+' minted':''}</span><span class="agy">${money(cnMarket(b,0,0).fair)}</span><span class="aggo">Market${CHEV}</span></a>`).join('')}</div>${L.length>f.shown?`<button type="button" class="btn ghost more" id="buamore">Show more</button>`:''}`:'<p class="empty">No coins match.</p>'}`;
  const mo=$('#buamore');if(mo)mo.onclick=()=>{f.shown+=100;draw()}};
 $('#buaq').oninput=e=>{f.q=e.target.value;f.shown=100;draw()};$('#buamet').onchange=e=>{f.metal=e.target.value;draw()};$('#buasort').onchange=e=>{f.sort=e.target.value;draw()};draw()}
async function viewBullionProgram(i){const D=await buData();const p=D.P[+i];if(!p)return notFound();
 app.innerHTML=`<div class="w"><p class="crumb"><a href="#bullion">Bullion</a> / ${esc(p.fam)} / ${esc(p.n)}</p>${CNQUICK('',1)}${BHEAD('bullion',esc(p.n),`${esc(p.metal)}, ${esc(p.mint)} (${esc(p.country)}), ${p.y0} to ${p.y1||'today'}. Sizes: ${p.sizes.map(([oz,y])=>buOz(oz)+(y>p.y0?' (from '+y+')':'')).join(', ')}.`,'')}
 <div class="aglist">${[...p.b].reverse().map(b=>`<a href="${cnHref(b)}" style="--mc:${cnCol(b)}"><b>${esc(buTitle(b))}</b><span class="agc">${esc(b.sz.map(buOz).join(', '))}${b.q?', '+fmt(b.q)+' minted':''}</span><span class="agy">${money(cnMarket(b,0,0).fair)}</span><span class="aggo">Market${CHEV}</span></a>`).join('')}</div></div>`}
async function viewBu(k){const D=await buData();if(imgLive('coins')||imgMode('coins')==='real'){artReady('coins');await (ARTP.coins||Promise.resolve())}const b=D.byK.get(k);if(!b)return notFound();if(st.cond>=BUCL.length)st.cond=0;if(st.ed>=b.sz.length)st.ed=0;
 const M=cnMarket(b,st.cond,st.ed),iid=cnIid(b),uph=userPhoto(iid),oz=b.sz[st.ed],eds=b.sz.length>1?b.sz.map(buOz):[];
 itemPage({cat:'bullion',sub:buSub(b),id:iid,crumb:`<a href="#bullion">Bullion</a> / <a href="#bulp-${b.p.i}">${esc(b.p.n)}</a>`,
  art:uph?photoFig(uph,buTitle(b),'Member photo'):cnObj(b,true),th:()=>cnObj(b),title:buTitle(b),
  lede:`${esc(b.p.metal)} bullion coin from the ${esc(b.p.mint)} (${esc(b.p.country)}), ${b.y}.${b.q?' '+fmt(b.q)+' minted.':''}`,
  facts:[['Program',b.p.n],['Year',String(b.y)],['Metal',b.p.metal],['Sizes',b.sz.map(buOz).join(', ')],['Mint',b.p.mint],['Mintage',b.q?fmt(b.q):''],['Metal value',money(oz*CNSPOT[b.p.metal])+' for '+buOz(oz)+' at sample spot'],['Photo',cnCredit(b)]].filter(f=>f[1]),
  rels:`<div class="rels"><span><b>Program</b> <a href="#bulp-${b.p.i}">${esc(b.p.n)}</a></span>${uph?'':photoChip({id:iid,title:buTitle(b),sub:buSub(b),kind:'bullion',href:cnHref(b)})}</div>`,
  CL:BUCL,condLabel:(eds.length?eds[st.ed]+', ':'')+BUCL[st.cond],eds,edName:'Size',M,Rr:cnRatings(b),tc:cnCol(b),thumbKind:'hh',kindLabel:'Bullion',aboutLabel:'coin',
  note:'Program, sizes and years follow the mint\'s specifications; mintage from Wikipedia where listed. Prices are sample values from a sample spot price, not live. People, distances and comments are sample data.',rerender:()=>viewBu(k)});bindPhotoChip()}
async function openCnFinder(side,then,opts,bu){
 const box=$('#intm');const D=bu?await buData():await cnData();const verb={want:'you want',sell:'you have',like:'you want to review',dislike:'you want to review',own:'you own'}[side];
 const DA=x=>String(x||'').normalize('NFD').replace(/[̀-ͯ]/g,'').toLowerCase(),L0=bu?D.B:D.C;
 box.innerHTML=`<div class="sheet post find" role="dialog" aria-modal="true" aria-labelledby="fd-h"><div class="sheethd"><h2 id="fd-h">Find the ${bu?'bullion coin':'coin'} ${verb}</h2><button type="button" class="x" data-close="1" aria-label="Close">×</button></div>
 <p class="small">${bu?'Search by program and year, like "silver eagle 2021".':'Search by year, mint and series, like "1909-S cent" or "morgan 1893".'}</p>${BSRCH('fdq',bu?'Program and year':'Year, mint, series','',bu?'Search bullion':'Search coins')}<div class="fdres" id="fdres" role="list"></div>
 <div class="fdadd"><button type="button" class="fclear" data-gen="1"${opts&&opts.noGen?' hidden':''}>Or post it in ${bu?'Bullion':'Coins'} without picking one</button></div></div>`;
 const res=box.querySelector('#fdres'),q=box.querySelector('#fdq');
 const show=()=>{const W=DA(q.value.trim()).split(/\s+/).filter(Boolean);let L;
  if(!W.length)L=bu?D.P.map(p=>p.b[p.b.length-1]):Object.keys(CNFAME).slice(0,12).map(k=>D.byK.get(k)).filter(Boolean);
  else L=L0.filter(x=>W.every(w=>CNSRCH(x,DA).includes(w))).slice(0,40);
  res.innerHTML=(W.length?'':'<p class="plab">Popular</p>')+(L.length?L.map(x=>`<button type="button" role="listitem" data-cnk="${esc(x.k)}"><b>${esc(bu?buTitle(x):cnTitle(x))}</b><span>${esc(bu?buSub(x):cnSub(x))}</span>${CHEV}</button>`).join(''):'<p class="small">Nothing matches. Try fewer words.</p>');
  res.querySelectorAll('[data-cnk]').forEach(b=>b.onclick=()=>{const x=D.byK.get(b.dataset.cnk);if(x)then(cnCtx(x))})};
 let tm;q.oninput=()=>{clearTimeout(tm);tm=setTimeout(show,150)};show();box.hidden=false;if(!matchMedia('(max-width:760px)').matches)q.focus({preventScroll:true});
 box.querySelectorAll('[data-close]').forEach(b=>b.onclick=()=>{box.hidden=true});box.onclick=ev=>{if(ev.target===box)box.hidden=true};
 box.querySelector('[data-gen]').onclick=()=>{const cat=bu?'bullion':'coins';if(side==='like'||side==='dislike')openRate({side,cat});else openPost({side:side==='want'?'bid':'sell',cat})};
}
async function viewAdminCoins(){const [D,B,A]=await Promise.all([cnData(),buData(),load('data/art/coins.json').catch(()=>({}))]);const base=imgBase();
 app.innerHTML=`<div class="w adm"><p class="crumb"><a href="#me">Profile</a> / <a href="#admin" data-goadm="catalog">Admin console</a> / <a href="#admin-images">Market images</a> / Coins and bullion</p>${admNav('images')}
 <h1>Images: Coins and bullion</h1><p class="lede">One photo per coin series and per US Mint bullion coin, from Wikimedia Commons (public domain or Creative Commons, credited on each coin's page). Every coin in a series shows its series photo. The other mints' bullion designs are copyrighted, so those coins, and series with no free photo, keep a drawing in their metal's colour.</p>
 <div class="admstats"><div><b>${fmt(D.C.length)}</b><span>US coins in ${D.S.length} series</span></div><div><b>${fmt(B.B.length)}</b><span>bullion coins in ${B.P.length} programs</span></div><div><b>${fmt(D.C.filter(c=>A[cnPk(c)]).length+B.B.filter(x=>A[cnPk(x)]).length)}</b><span>coins with a series photo</span></div></div>
 <div class="admlist">${[...D.S.map(s=>s.c[0]),...B.P.map(p=>p.b[0])].map(x=>`<div class="admrow"><div class="admpics"><figure><div class="admdrw">${cnDraw(x)}</div><figcaption>Drawn</figcaption></figure>${A[cnPk(x)]&&base?`<figure><img class="admimg" src="${base}/coins/${cnPk(x)}.webp" alt="" loading="lazy"><figcaption>Real</figcaption></figure>`:'<figure><div class="admnone"><span>No real image</span></div><figcaption>Real</figcaption></figure>'}</div><div class="admtx"><b>${esc(x.kd==='b'?x.p.n:x.s.n+(D.S.filter(y=>y.n===x.s.n).length>1?' ('+x.s.metal.toLowerCase()+')':''))}</b><span>${esc(A[cnPk(x)]?(A[cnPk(x)][0]?A[cnPk(x)][0]+', ':'')+A[cnPk(x)][1]:'No free photo')}</span></div></div>`).join('')}</div></div>`}
/* refs: an item already loaded */
const cnSync=r=>{const k=r.slice(3);if(r.startsWith('cn:'))return cnData.c&&cnData.c.byK.get(k)||null;if(r.startsWith('bu:'))return buData.c&&buData.c.byK.get(k)||null;return null};
async function cnLoadRefs(refs){if(refs.some(r=>String(r).startsWith('cn:')))await cnData();if(refs.some(r=>String(r).startsWith('bu:')))await buData()}
