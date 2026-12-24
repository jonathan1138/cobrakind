/* ---------- LEGO sets and minifigures (JD, Dec 23): every set and every minifigure, one market each ----------
   Data: data/lego.json (themes, sets) and data/lego_figs.json (minifigures and the sets they come in), built by tools/lego/build.py
   from Rebrickable's LEGO catalog database. No keyrings, clothing, books, spare-part packs or bulk bricks.
   Routes: #lego (home), #lego-all, #lego-themes, #legoth-<theme#>, #lego-figs, #lgs-<set number>, #lgf-<fig number>.
   Refs: lgs:<set number>, lgf:<fig number>. Item ids 'lgs'+set number, 'lgf'+fig number. Sets: LGCL (new sealed to incomplete);
   minifigures: LFCL. Prices are sample values worked out from parts, age and theme (no price source is used).
   Pictures: generic box (lgObjD), drawn box (lgDraw), real photo <CK_IMG.base>/lego/<set number>.webp and lego/fig/<fig number>.webp. */
LIVE['lego-sets-and-minifigures']='lego';
const LGCL=['New, sealed','Used, complete with box','Used, complete, no box','Used, incomplete'],LGCM=[1,.78,.62,.38];
const LFCL=['New','Used, complete','Used, missing parts'],LFCM=[1,.75,.4];
/* well-known sets: sample fair value for a new, sealed one (set by hand so the famous ones read true) */
const LGFAME={'75192-1':800,'10179-1':2600,'10188-1':600,'10221-1':900,'75159-1':600,'10030-1':1400,'75252-1':750,'10143-1':1200,'6399-1':900,'10182-1':1500,
 '10185-1':1000,'10190-1':600,'10189-1':1500,'10196-1':1600,'10194-1':500,'10178-1':450,'10212-1':700,'21309-1':150,'92176-1':120,'10294-1':650,'75313-1':800,
 '75290-1':400,'71043-1':450,'10256-1':400,'42083-1':450,'42056-1':450,'8880-1':500,'6285-1':650,'10210-1':900,'10228-1':450,'10232-1':450,'10243-1':350,
 '10246-1':260,'10197-1':400,'10211-1':350,'10218-1':350,'10224-1':450,'375-2':700,'6086-1':300,'10305-1':450,'10276-1':550,'76178-1':400,'10497-1':120};
const LGHOT=/Ultimate Collector|Modular|Creator Expert|Icons|Star Wars|Harry Potter|Technic|Ideas|Castle|Pirates|Space|Super Heroes|Ninjago|Monster Fighters|Architecture|Train/;
const LGTC=['#C8443A','#2F6FB5','#D9B13A','#3E9A57','#D08A2A','#3A86CF','#7F8C98','#B83A3A','#2E9A6A','#9A7A4A'];
async function lgData(){if(lgData.c)return lgData.c;const D=await load('data/lego.json');
 const TH=D.th.map(([n,p],i)=>({i,n,p,sets:[],kids:[]}));TH.forEach(t=>{if(t.p>=0)TH[t.p].kids.push(t)});
 TH.forEach(t=>{let r=t;while(r.p>=0)r=TH[r.p];t.root=r;t.col=LGTC[hash(r.n)%LGTC.length]});
 const S=D.s.map((r,i)=>({i,k:r[0],t:r[1],y:r[2],th:TH[r[3]],parts:r[4],pic:r[5],nf:r[6],kd:'s'}));S.forEach(s=>{s.th.sets.push(s);if(s.th.root!==s.th)s.th.root.sets.push(s)});
 const roots=TH.filter(t=>t.p<0&&t.sets.length).sort((a,b)=>b.sets.length-a.sets.length);
 return lgData.c={TH,S,roots,byK:new Map(S.map(s=>[s.k,s])),src:D.src,ver:D.v}}
async function lgFigs(){if(lgFigs.c)return lgFigs.c;const [D,J]=await Promise.all([lgData(),load('data/lego_figs.json')]);
 const F=J.f.map(r=>({k:r[0],t:r[1],parts:r[2],pic:r[3],sets:r[4].map(i=>D.S[i]),ns:r[5],kd:'f'}));
 const bySet=new Map();F.forEach(f=>f.sets.forEach(s=>{if(!bySet.has(s.k))bySet.set(s.k,[]);bySet.get(s.k).push(f)}));
 return lgFigs.c={F,byK:new Map(F.map(f=>[f.k,f])),bySet}}
const lgNum=s=>s.k.replace(/-1$/,'');
const lgSub=x=>x.kd==='f'?(x.sets[0]?`Minifigure, ${x.sets[0].th.root.n}${x.sets[0].y?', '+x.sets[0].y:''}`:'Minifigure'):`${lgNum(x)}, ${x.th.n}, ${x.y}`;
const lgHref=x=>(x.kd==='f'?'#lgf-':'#lgs-')+x.k;
const lgIid=x=>(x.kd==='f'?'lgf':'lgs')+x.k;
const lgCol=x=>x.kd==='f'?LGTC[hash(x.k)%LGTC.length]:x.th.col;
function lgFair(x){if(x._f!=null)return x._f;const R=rng('lgf'+x.k);let v;
 if(x.kd==='f'){v=(3+R()*4)*(x.parts>6?1.4:1);if(/Boba Fett|Darth Vader|Yoda|Mandalorian|Batman|Spider-Man|Iron Man|Harry Potter|Gandalf|Joker/i.test(x.t))v*=2.4;
  const y=x.sets.length?Math.min(...x.sets.map(s=>s.y)):2026;const age=2026-y;v*=1+Math.min(age,30)*.06;if(x.ns===1&&age>4)v*=1.6;return x._f=Math.max(2,v)}
 v=LGFAME[x.k];if(!v){const age=2026-x.y,hot=LGHOT.test(x.th.n+' '+x.th.root.n);v=Math.max(4,x.parts*(.09+R()*.04));
  if(age<=1)v*=.95;else v*=1+Math.min(age,25)*(hot?.11:.05)*(.7+R()*.6);if(x.y<1980)v*=1.3}
 return x._f=Math.max(4,v)}
function lgMarket(x,ci){const CL=x.kd==='f'?LFCL:LGCL,CM=x.kd==='f'?LFCM:LGCM;ci=Math.min(Math.max(0,ci),CL.length-1);const R=rng('lgm'+x.k+'-'+ci),fair=lgFair(x)*CM[ci];
 const tags=x.kd==='f'?['minifig collector','army builder','builder','new member']:['set collector','sealed investor','builder','AFOL','parent','new member'];
 const nw=2+Math.floor(R()*4),nk=1+Math.floor(R()*4);
 const wants=[...Array(nw)].map(()=>({p:fair*(.7+R()*.22),d:2+Math.floor(R()*80),dl:R()<.5?1:0,...person(R,tags,'buy list')})).sort((a,b)=>b.p-a.p);
 const wmax=wants[0].p;const offers=[...Array(nk)].map(()=>{let p=fair*(.96+R()*.36);if(p<=wmax)p=wmax*(1.04+R()*.07);return {p,d:2+Math.floor(R()*80),dl:R()<.6?1:0,...person(R,tags,'brick store')}}).sort((a,b)=>a.p-b.p);
 const days=['Dec 20','Dec 13','Dec 5','Nov 26','Nov 17'];const prints=[0,1,2].map(k=>({p:fair*(.88+R()*.22),w:days[k+Math.floor(R()*2)],d:3+Math.floor(R()*70)}));
 const r=v=>v>100?Math.round(v/5)*5:Math.max(1,Math.round(v));[...wants,...offers,...prints].forEach(o=>o.p=r(o.p));
 const bw=wants[0].p;offers.forEach(o=>{if(o.p<=bw)o.p=bw+(bw>100?5:1)});
 return {fair:r(fair),wants,offers,prints,sales:2+Math.floor(R()*70)}}
const LGLIKES=['A joy to build','The finished model looks fantastic on the shelf','Great minifigures in this one','Clever building techniques','Holds its value well sealed','Lots of play value for the kids','The instructions are clear and easy'];
const LGDISLIKES=['Too many stickers','Pricey for the part count','Hard to find with the box','Some colour variation in the bricks','Retired and climbing in price','Repetitive build in places'];
const LFLIKES=['Great printing on the torso','Only came in one set','Perfect for my display','The accessories are a nice touch','Holds its value'];
const LFDISLIKES=['Easy to find fakes','Printing scratches easily','Hard to find with the accessory','Overpriced on its own'];
function lgRatings(x){const f=x.kd==='f',R=rng('lgr'+x.k),fm=!!LGFAME[x.k]||lgFair(x)>(f?20:300),like=fm?82+Math.floor(R()*15):58+Math.floor(R()*34),n=(fm?80:8)+Math.floor(R()*(fm?320:120));
 const tags=f?['owns it','collector','army builder']:['built it','owns it sealed','AFOL','parent','collector'],TG=RATE_TAGS['lego-sets-and-minifigures']||RATE_TAGS._,[P,Q]=revSplit(like,n);
 return {like,n,likes:pickMore(f?LFLIKES:LGLIKES,P,R,TG.like).map((t,k)=>({p:Math.round(n*.2/(k+1)),t,...person(R,tags)})).sort((a,b)=>b.p-a.p),dis:pickMore(f?LFDISLIKES:LGDISLIKES,Q,R,TG.dis).map((t,k)=>({p:Math.round(n*.08/(k+1))+1,t,...person(R,tags)})).sort((a,b)=>b.p-a.p),good:45+Math.floor(R()*40)}}
/* ---- pictures: no logos, box art or toy shapes; a box with the theme's colour band and a stack of bricks, or a plain silhouette ---- */
const lgUrl=x=>{const b=imgBase();return x.pic&&b?`${b}/lego/${x.kd==='f'?'fig/':''}${encodeURIComponent(x.k)}.webp`:null};
function lgObjD(x,big){const c=lgCol(x),f=x.kd==='f';
 const art=f?`<circle cx="50" cy="32" r="13" fill="rgba(255,255,255,.3)"/><path d="M28 104 Q28 56 50 54 Q72 56 72 104Z" fill="rgba(255,255,255,.2)"/>`
  :`<rect x="18" y="72" width="64" height="20" rx="2" fill="rgba(255,255,255,.22)"/><rect x="28" y="50" width="44" height="20" rx="2" fill="rgba(255,255,255,.18)"/><rect x="38" y="28" width="24" height="20" rx="2" fill="rgba(255,255,255,.14)"/>`;
 return `<div class="fkob${big?' big':''}" style="--mc:${c}" role="img" aria-label="${esc(x.t)}, ${esc(lgSub(x))}"><div class="fkbox"><div class="fktop"><span>${esc(f?'Minifigure':x.th.root.n)}</span><b>${esc(f?x.k.replace(/^fig-0*/,'#'):lgNum(x))}</b></div><div class="fkwin"><svg viewBox="0 0 100 120" aria-hidden="true">${art}</svg></div><div class="fkname">${esc(x.t)}</div></div></div>`}
function lgDraw(x){const c=lgCol(x),f=x.kd==='f',P=dpal(x.t+x.k);
 /* a plain figure silhouette (not the toy's own shape) */
 if(f)return `<svg viewBox="0 0 100 120" role="img" aria-label="${esc(x.t)} (drawn)"><rect width="100" height="120" fill="${gbMix(P[0],'#14161C',.55)}"/><ellipse cx="50" cy="112" rx="26" ry="4" fill="#000" opacity=".35"/>
  <circle cx="50" cy="30" r="14" fill="${gbMix(P[1],'#F6F3EA',.35)}"/><path d="M26 104 Q26 52 50 50 Q74 52 74 104Z" fill="${P[0]}"/><path d="M38 60 H62 L60 76 H40Z" fill="${gbMix(P[0],'#ffffff',.25)}"/>
  <text x="50" y="98" text-anchor="middle" font-family="Inter,sans-serif" font-size="5" font-weight="700" fill="#fff" opacity=".8">${esc(x.k.replace(/^fig-0*/,'#'))}</text></svg>`;
 const W=[76,60,46,32,18],bricks=W.map((w,j)=>{const x0=50-w/2,y0=90-j*13,col=P[j%3];return `<rect x="${x0}" y="${y0}" width="${w}" height="11" rx="1.2" fill="${col}"/>${[...Array(Math.max(1,Math.round(w/9)))].map((_,q)=>`<rect x="${x0+2.5+q*9}" y="${y0-3}" width="5" height="3" rx=".8" fill="${col}"/>`).join('')}`}).join('');
 return `<svg viewBox="0 0 100 120" role="img" aria-label="${esc(x.t)} set (drawn)"><rect width="100" height="120" fill="${gbMix(c,'#14161C',.35)}"/><rect x="0" y="0" width="100" height="16" fill="${c}"/>
  <text x="6" y="11" font-family="Inter,sans-serif" font-weight="800" font-size="7" fill="#fff">${esc(lgNum(x))}</text><text x="94" y="11" text-anchor="end" font-family="Inter,sans-serif" font-size="5" fill="#fff" opacity=".85">${esc(x.th.root.n.slice(0,18))}</text>
  ${bricks}<rect x="0" y="104" width="100" height="16" fill="rgba(0,0,0,.28)"/><text x="6" y="114.5" font-family="Inter,sans-serif" font-weight="700" font-size="5.4" fill="#fff"${x.t.length>24?' textLength="70" lengthAdjust="spacingAndGlyphs"':''}>${esc(x.t.slice(0,40))}</text><text x="94" y="114.5" text-anchor="end" font-family="Inter,sans-serif" font-size="4.4" fill="#fff" opacity=".8">${fmt(x.parts)} pcs</text></svg>`}
function lgObj(x,big){return imgShow(lgObjD(x,big),'lego',()=>lgDraw(x),lgUrl(x),'rebrickable')}
const lgCard=x=>`<a class="fkcard" href="${lgHref(x)}" aria-label="${esc(x.t)}, ${esc(lgSub(x))}">${lgObj(x)}<small>${esc(x.kd==='f'?x.t:lgNum(x)+', '+x.y)}, ${money(lgMarket(x,0).fair)}</small></a>`;
function lgCtx(x){const f=x.kd==='f';return {finder:'lego',item:lgIid(x),href:lgHref(x),title:x.t,sub:lgSub(x),cat:'lego-sets-and-minifigures',conds:f?LFCL:LGCL,cond:0,eds:null,edName:'',thumb:thumb(lgCol(x),'fk'),mk:ci=>lgMarket(x,ci)}}
function lgRows(x){const k=lgMarket(x,0),R=rng('bandl'+x.k),w=k.wants[0],o=k.offers[0],gapAbs=o.p-w.p,base={t:x.t,plat:lgSub(x),href:lgHref(x)+'-market',gap:gapAbs/k.fair,gapAbs,tags:[x.kd==='f'?'Minifigure':x.th.root.n],th:()=>lgObj(x)};
 return {a:{...base,price:w.p,d:w.d,age:1+Math.floor(R()*240),n:k.wants.length,stars:w.st,vs:0,dl:w.dl?1:0},b:{...base,price:o.p,d:o.d,age:1+Math.floor(R()*240),n:k.offers.length,stars:o.st,vs:(o.p-k.fair)/k.fair,dl:o.dl?1:0}}}
async function lgTop(){const D=await lgData();return [...D.S.filter(s=>LGFAME[s.k]),...D.S.filter((s,k)=>k%97===0&&s.parts>=100)]}
async function lgBand(){const L=await lgTop();const A=[],B=[];L.forEach(x=>{const r=lgRows(x),e=emptySide(lgHref(x).slice(1));if(!e.includes('a'))A.push(r.a);if(!e.includes('b'))B.push(r.b)});return {a:A,b:B}}
async function lgRated(){const L=await lgTop();const C=L.map(x=>ratedRow(lgIid(x),lgHref(x)+'-reviews',x.t,lgSub(x),lgRatings(x),[x.th.root.n],()=>lgObj(x))).filter(r=>r.n>=30).sort((a,b)=>b.n-a.n).slice(0,200);return {a:C,b:C}}
const LGSRCH=(x,DA)=>x._s||(x._s=DA(x.t+' '+x.k+' '+(x.kd==='f'?'minifigure minifig':lgNum(x)+' '+x.th.n+' '+x.th.root.n+' '+x.y)));
const LGQUICK=(D,cur)=>`<div class="brbar brtop"><a class="brbrowse${cur==='home'?' on" aria-current="page':''}" href="#lego"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 12h4l3-7 4 14 3-7h4"/></svg><b>Market</b></a><div class="brgrp"><p class="brlab"><svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M15.5 8.5l-2 5-5 2 2-5z"/></svg>Explore</p><div class="brquick b3">${[['lego-all','All sets','Search '+fmt(D.S.length),'#C8443A'],['lego-themes','By theme',fmt(D.roots.length)+' themes','#D9B13A'],['lego-figs','Minifigures','Every figure','#3A78C8']].map(([k,t,s,c])=>`<a href="#${k}" style="--mc:${c}"${cur===k?' class="on" aria-current="page"':''}><b>${t}</b><small>${s}</small></a>`).join('')}</div></div></div>`;
function lgScene(){
 const B=(x,y,w,c)=>`<rect x="${x}" y="${y}" width="${w}" height="34" rx="4" fill="${c}"/>${[...Array(Math.round(w/30))].map((_,q)=>`<rect x="${x+8+q*30}" y="${y-9}" width="18" height="10" rx="3" fill="${c}"/>`).join('')}`;
 const rows=[0,1,2,3].map(j=>`<rect x="${206-j*9}" y="${318+j*14}" width="${40+j*9}" height="8" rx="2" fill="#C9A64C" opacity="${(.95-j*.16).toFixed(2)}"/><rect x="266" y="${318+j*14}" width="${38+j*11}" height="8" rx="2" fill="#5FB49C" opacity="${(.95-j*.16).toFixed(2)}"/>`).join('');
 return `<svg viewBox="0 0 520 430" role="img" aria-label="A stack of building bricks over a gold and jade order book">${DEFS}${SCGLOW(260,190,230,160,390,170)}
 ${B(130,250,260,'#C8443A')}${B(160,206,120,'#2F6FB5')}${B(290,206,90,'#D9B13A')}${B(190,162,150,'#3E9A57')}${B(220,118,90,'#D08A2A')}
 <rect x="150" y="304" width="220" height="70" rx="8" fill="#0B0C10" opacity=".9"/>${rows}</svg>`}
async function viewLego(){
 const D=await lgData();const grails=Object.keys(LGFAME).slice(0,12).map(k=>D.byK.get(k)).filter(Boolean);const newest=[...D.S].reverse().filter(s=>s.parts>=200&&s.pic).slice(0,12);
 app.innerHTML=`<div class="w"><p class="crumb"><a href="#home">Markets</a> / <a href="#m-items">Collectibles</a> / LEGO sets and minifigures</p></div>
 <div class="w hero" style="padding-top:14px"><div>${LGQUICK(D,'home')}<h1>LEGO, every set.</h1><p class="lede">${fmt(D.S.length)} sets from ${fmt(D.roots.length)} themes and every minifigure<span class="ldx">, from 1949's first bricks to this year's Icons. Each set and each figure has its own market, sealed, built or loose</span>.</p></div><div class="heroart">${lgScene()}</div></div>
 <div id="band"></div>
 <div class="w">${dealBar()}
 <section class="sec"><div class="sechd"><h2>Grails</h2><p class="small">The sets people hunt for</p></div><div class="fkshelf">${grails.map(lgCard).join('')}</div></section>
 <section class="sec"><div class="sechd"><h2>Newest sets</h2><p class="small">Just out</p></div><div class="fkshelf">${newest.map(lgCard).join('')}</div></section>
 <section class="sec"><div class="sechd"><h2>Themes</h2><p class="small">The biggest first</p></div><div class="tiles">${D.roots.slice(0,24).map(t=>`<a href="#legoth-${t.i}" style="--mc:${t.col}"><b>${esc(t.n)}</b><span>${fmt(t.sets.length)} sets</span></a>`).join('')}</div></section>
 <p class="note">Set names, numbers, years, themes, part counts and which minifigures come in which set are from Rebrickable's LEGO catalog. LEGO is a trademark of the LEGO Group, which does not sponsor or endorse this site. Prices, people and distances are sample data.</p></div>`;
 bindDeal('lego');vwMarket('lego-sets-and-minifigures');await mpMount('lego');
}
async function viewLegoAll(preset){
 const D=await lgData();const f=st.lga=Object.assign({q:'',th:'all',dec:'all',sort:'new',shown:100},st.lga||{});if(preset)Object.assign(f,{th:'all',dec:'all',sort:'new'},preset,{shown:100});
 const DECS=[...new Set(D.S.map(s=>Math.floor(s.y/10)*10))].sort((a,b)=>b-a);
 app.innerHTML=`<div class="w"><p class="crumb"><a href="#lego">LEGO</a> / All sets</p>${LGQUICK(D,'lego-all')}${BHEAD('lego','All sets',`Search ${fmt(D.S.length)} sets by name, number, theme or year. Pick one to open its market.`,BSRCH('lgaq','Name, number or theme, like 75192 or castle',f.q,'Search LEGO sets'))}
 <div class="agbar nos ag3"><select id="lgath" aria-label="Theme"><option value="all">All themes</option>${D.roots.map(t=>`<option value="${t.i}"${String(f.th)===String(t.i)?' selected':''}>${esc(t.n)}</option>`).join('')}</select>
 <select id="lgadec" aria-label="Decade"><option value="all">All decades</option>${DECS.map(d=>`<option value="${d}"${String(f.dec)===String(d)?' selected':''}>${d}s</option>`).join('')}</select>
 <select id="lgasort" aria-label="Sort"><option value="new"${f.sort==='new'?' selected':''}>Newest first</option><option value="old"${f.sort==='old'?' selected':''}>Oldest first</option><option value="az"${f.sort==='az'?' selected':''}>A to Z</option><option value="big"${f.sort==='big'?' selected':''}>Most pieces</option><option value="val"${f.sort==='val'?' selected':''}>Highest value</option></select></div>
 <div id="lgares"></div></div>`;
 const DA=x=>String(x||'').normalize('NFD').replace(/[̀-ͯ]/g,'').toLowerCase();
 const draw=()=>{const W=DA(f.q).split(/\s+/).filter(Boolean);
  let L=D.S.filter(s=>(f.th==='all'||String(s.th.root.i)===String(f.th))&&(f.dec==='all'||Math.floor(s.y/10)*10===+f.dec)&&(!W.length||W.every(w=>LGSRCH(s,DA).includes(w))));
  const by={new:(a,b)=>b.y-a.y||a.t.localeCompare(b.t),old:(a,b)=>a.y-b.y||a.t.localeCompare(b.t),az:(a,b)=>a.t.localeCompare(b.t),big:(a,b)=>b.parts-a.parts,val:(a,b)=>lgFair(b)-lgFair(a)};L=[...L].sort(by[f.sort]||by.new);
  const CC=[{k:'t',l:'Set',v:s=>s.t},{k:'s',l:'Number, theme, year',v:s=>s.th.n+' '+s.y},{k:'v',l:'Market',v:s=>lgMarket(s,0).fair,d:'d'}];L=colSort(L,f,CC);
  $('#lgares').innerHTML=`<p class="small agn">${fmt(L.length)} set${L.length===1?'':'s'}${L.length>f.shown?`, showing ${fmt(f.shown)}`:''}</p>${L.length?`<div class="aglist">${colHead(CC,f)}${L.slice(0,f.shown).map(s=>`<a href="${lgHref(s)}" style="--mc:${s.th.col}"><b>${esc(s.t)}</b><span class="agc">${esc(lgNum(s))}, ${esc(s.th.n)}, ${s.y}</span><span class="agy">${money(lgMarket(s,0).fair)}</span><span class="aggo">Market${CHEV}</span></a>`).join('')}</div>${L.length>f.shown?`<button type="button" class="btn ghost more" id="lgamore">Show ${fmt(Math.min(100,L.length-f.shown))} more</button>`:''}`:'<p class="empty">No sets match. Try fewer words or clear a filter.</p>'}`;
  bindCols($('#lgares'),f,CC,draw);const mo=$('#lgamore');if(mo)mo.onclick=()=>{f.shown+=100;draw()}};
 const q=$('#lgaq');q.oninput=()=>{f.q=q.value;f.shown=100;draw()};
 [['lgath','th'],['lgadec','dec'],['lgasort','sort']].forEach(([id,k])=>{$('#'+id).onchange=e=>{f[k]=e.target.value;f.shown=100;draw()}});
 draw()}
async function viewLegoThemes(){const D=await lgData();const v=st.lgtQ||'';
 app.innerHTML=`<div class="w"><p class="crumb"><a href="#lego">LEGO</a> / By theme</p>${LGQUICK(D,'lego-themes')}${BHEAD('lego','Themes',`${fmt(D.roots.length)} themes, A to Z, with their sub-themes.`,'')}
 ${SLBAR('lgtq','Find a theme, like castle',v)}<div id="lgtg"></div></div>`;
 const draw=()=>{const q=(st.lgtQ||'').toLowerCase().trim();const G=new Map();
  [...D.roots].sort((a,b)=>azKey(a.n).localeCompare(azKey(b.n))).filter(t=>!q||t.n.toLowerCase().includes(q)||t.kids.some(k=>k.n.toLowerCase().includes(q))).forEach(t=>{const k=/^[A-Za-z]/.test(t.n)?t.n[0].toUpperCase():'#';if(!G.has(k))G.set(k,[]);G.get(k).push(t)});
  setLists($('#lgtg'),$('#lgtqall'),'lgtOpen',[...G.keys()].sort().map(k=>({key:k,title:k==='#'?'0 to 9':k,sub:`${G.get(k).length} theme${G.get(k).length===1?'':'s'}`,items:G.get(k).flatMap(t=>[{href:'#legoth-'+t.i,n:t.n,meta:`${fmt(t.sets.length)} sets`},...t.kids.filter(c=>c.sets.length).map(c=>({href:'#legoth-'+c.i,n:'· '+c.n,meta:`${fmt(c.sets.length)} sets`}))])})),!!q)};
 $('#lgtq').oninput=e=>{st.lgtQ=e.target.value;draw()};draw()}
async function viewLegoTheme(i){const D=await lgData();const t=D.TH[+i];if(!t)return notFound();
 const L=[...t.sets].sort((a,b)=>a.y-b.y||a.k.localeCompare(b.k,undefined,{numeric:true}));const top=[...t.sets].sort((a,b)=>lgFair(b)-lgFair(a)).slice(0,10);
 const ys=L.map(s=>s.y),par=t.p>=0?D.TH[t.p]:null;
 app.innerHTML=`<div class="w"><p class="crumb"><a href="#lego">LEGO</a> / <a href="#lego-themes">Themes</a>${par?` / <a href="#legoth-${par.i}">${esc(par.n)}</a>`:''} / ${esc(t.n)}</p>${LGQUICK(D,'lego-themes')}${BHEAD('lego-themes',esc(t.n),`${fmt(L.length)} sets${ys.length?`, ${Math.min(...ys)} to ${Math.max(...ys)}`:''}.`,'')}
 ${t.kids.filter(c=>c.sets.length).length?`<div class="fxmore">${t.kids.filter(c=>c.sets.length).map(c=>`<a href="#legoth-${c.i}">${esc(c.n)} <small>${fmt(c.sets.length)}</small></a>`).join('')}</div>`:''}
 <section class="sec"><div class="sechd"><h2>Most valuable</h2></div><div class="fkshelf">${top.map(lgCard).join('')}</div></section>
 <section class="sec"><div class="sechd"><h2>All ${fmt(L.length)}, oldest first</h2></div><div class="aglist">${L.map(s=>`<a href="${lgHref(s)}" style="--mc:${s.th.col}"><b>${esc(s.t)}</b><span class="agc">${esc(lgNum(s))}, ${s.y}${s.th!==t?', '+esc(s.th.n):''}</span><span class="agy">${money(lgMarket(s,0).fair)}</span><span class="aggo">Market${CHEV}</span></a>`).join('')}</div></section></div>`}
async function viewLegoFigs(){const [D,X]=await Promise.all([lgData(),lgFigs()]);const f=st.lgf=Object.assign({q:'',shown:100},st.lgf||{});
 app.innerHTML=`<div class="w"><p class="crumb"><a href="#lego">LEGO</a> / Minifigures</p>${LGQUICK(D,'lego-figs')}${BHEAD('lego','Minifigures',`Search ${fmt(X.F.length)} minifigures by name or the set they come in. Pick one to open its market.`,BSRCH('lgfq','Name, like boba fett or knight',f.q,'Search minifigures'))}<div id="lgfres"></div></div>`;
 const DA=x=>String(x||'').normalize('NFD').replace(/[̀-ͯ]/g,'').toLowerCase();
 const draw=()=>{const W=DA(f.q).split(/\s+/).filter(Boolean);let L=X.F.filter(x=>!W.length||W.every(w=>LGSRCH(x,DA).includes(w)));
  if(!W.length)L=[...L].sort((a,b)=>lgFair(b)-lgFair(a));
  $('#lgfres').innerHTML=`<p class="small agn">${fmt(L.length)} minifigure${L.length===1?'':'s'}${L.length>f.shown?`, showing ${fmt(f.shown)}`:''}</p>${L.length?`<div class="aglist">${L.slice(0,f.shown).map(x=>`<a href="${lgHref(x)}" style="--mc:${lgCol(x)}"><b>${esc(x.t)}</b><span class="agc">${x.sets[0]?esc(x.sets[0].t)+(x.ns>1?` and ${x.ns-1} more`:''):'Not in a listed set'}</span><span class="agy">${money(lgMarket(x,0).fair)}</span><span class="aggo">Market${CHEV}</span></a>`).join('')}</div>${L.length>f.shown?`<button type="button" class="btn ghost more" id="lgfmore">Show ${fmt(Math.min(100,L.length-f.shown))} more</button>`:''}`:'<p class="empty">No minifigures match.</p>'}`;
  const mo=$('#lgfmore');if(mo)mo.onclick=()=>{f.shown+=100;draw()}};
 const q=$('#lgfq');let tm;q.oninput=()=>{f.q=q.value;f.shown=100;clearTimeout(tm);tm=setTimeout(draw,150)};draw()}
async function viewLgs(k){
 const [D,X]=await Promise.all([lgData(),lgFigs()]);const s=D.byK.get(k);if(!s)return notFound();if(st.cond>=LGCL.length)st.cond=0;
 const M=lgMarket(s,st.cond),iid=lgIid(s),uph=userPhoto(iid),figs=X.bySet.get(s.k)||[];
 itemPage({cat:'lego-sets-and-minifigures',sub:lgSub(s),id:iid,crumb:`<a href="#lego">LEGO</a> / <a href="#legoth-${s.th.root.i}">${esc(s.th.root.n)}</a>${s.th!==s.th.root?` / <a href="#legoth-${s.th.i}">${esc(s.th.n)}</a>`:''}`,
  art:uph?photoFig(uph,s.t,'Member photo'):lgObj(s,true),th:()=>lgObj(s),title:s.t,
  lede:`Set ${esc(lgNum(s))}, ${esc(s.th.n)}${s.th!==s.th.root?' ('+esc(s.th.root.n)+')':''}, ${s.y}. ${fmt(s.parts)} pieces${s.nf?`, ${s.nf} minifigure${s.nf===1?'':'s'}`:''}.`,
  facts:[['Set number',s.k],['Theme',s.th.root.n],['Sub-theme',s.th!==s.th.root?s.th.n:''],['Year',String(s.y)],['Pieces',fmt(s.parts)],['Minifigures',s.nf?String(s.nf):'']].filter(f=>f[1]),
  rels:`<div class="rels"><span><b>Theme</b> <a href="#legoth-${s.th.i}">${esc(s.th.n)}</a></span>${figs.slice(0,8).map(f=>`<a class="pksib" href="${lgHref(f)}">${esc(f.t)}</a>`).join('')}${uph?'':photoChip({id:iid,title:s.t,sub:lgSub(s),kind:'lego',href:lgHref(s)})}</div>`,
  CL:LGCL,condLabel:LGCL[st.cond],eds:null,edName:'',M,Rr:lgRatings(s),tc:s.th.col,thumbKind:'fk',kindLabel:'LEGO sets',aboutLabel:'set',
  note:'Set number, name, theme, year, pieces and minifigures are from Rebrickable\'s LEGO catalog. LEGO is a trademark of the LEGO Group, which does not sponsor or endorse this site. Prices, people, distances and comments are sample data.',rerender:()=>viewLgs(k)});bindPhotoChip()}
async function viewLgf(k){
 const X=await lgFigs();const x=X.byK.get(k);if(!x)return notFound();if(st.cond>=LFCL.length)st.cond=0;
 const M=lgMarket(x,st.cond),iid=lgIid(x),uph=userPhoto(iid);
 itemPage({cat:'lego-sets-and-minifigures',sub:lgSub(x),id:iid,crumb:`<a href="#lego">LEGO</a> / <a href="#lego-figs">Minifigures</a>`,
  art:uph?photoFig(uph,x.t,'Member photo'):lgObj(x,true),th:()=>lgObj(x),title:x.t,
  lede:`Minifigure ${esc(x.k)}, ${x.parts} parts. ${x.ns?`Comes in ${x.ns} set${x.ns===1?'':'s'}${x.sets[0]?', first in '+esc(x.sets[0].t)+' ('+x.sets[0].y+')':''}.`:'Not part of a listed set.'}`,
  facts:[['Figure number',x.k],['Parts',String(x.parts)],['In sets',x.ns?String(x.ns):'']].filter(f=>f[1]),
  rels:`<div class="rels">${x.sets.map(s=>`<a class="pksib" href="${lgHref(s)}">${esc(lgNum(s))} ${esc(s.t)}</a>`).join('')}${uph?'':photoChip({id:iid,title:x.t,sub:lgSub(x),kind:'lego',href:lgHref(x)})}</div>`,
  CL:LFCL,condLabel:LFCL[st.cond],eds:null,edName:'',M,Rr:lgRatings(x),tc:lgCol(x),thumbKind:'fk',kindLabel:'LEGO minifigures',aboutLabel:'minifigure',
  note:'Figure name, parts and the sets it comes in are from Rebrickable\'s LEGO catalog. LEGO is a trademark of the LEGO Group, which does not sponsor or endorse this site. Prices, people, distances and comments are sample data.',rerender:()=>viewLgf(k)});bindPhotoChip()}
async function openLgFinder(side,then,opts){
 const box=$('#intm');const D=await lgData();const verb={want:'you want',sell:'you have',like:'you want to review',dislike:'you want to review',own:'you own'}[side];
 const DA=x=>String(x||'').normalize('NFD').replace(/[̀-ͯ]/g,'').toLowerCase();
 box.innerHTML=`<div class="sheet post find" role="dialog" aria-modal="true" aria-labelledby="fd-h"><div class="sheethd"><h2 id="fd-h">Find the LEGO set or minifigure ${verb}</h2><button type="button" class="x" data-close="1" aria-label="Close">×</button></div>
 <p class="small">Search ${fmt(D.S.length)} sets and every minifigure by name or number, like "75192" or "boba fett".</p>${BSRCH('fdq','Set or figure name, or set number','','Search LEGO')}<div class="fdres" id="fdres" role="list"></div>
 <div class="fdadd"><button type="button" class="fclear" data-gen="1"${opts&&opts.noGen?' hidden':''}>Or post it in LEGO without picking one</button></div></div>`;
 const res=box.querySelector('#fdres'),q=box.querySelector('#fdq');
 const show=async()=>{const W=DA(q.value.trim()).split(/\s+/).filter(Boolean);let L;
  if(!W.length)L=Object.keys(LGFAME).slice(0,12).map(k=>D.byK.get(k)).filter(Boolean);
  else{const X=await lgFigs();const sc=x=>W.reduce((t,w)=>t+(DA(x.t)===w||x.k===w+'-1'?6:DA(x.t).startsWith(w)||x.k.startsWith(w)?3:0),0)+Math.min(3,Math.log10(1+lgFair(x)));
   L=[...D.S,...X.F].filter(x=>W.every(w=>LGSRCH(x,DA).includes(w)));L.forEach(x=>x._sc=sc(x));L=L.sort((a,b)=>b._sc-a._sc).slice(0,30)}
  res.innerHTML=(W.length?'':'<p class="plab">Popular</p>')+(L.length?L.map(x=>`<button type="button" role="listitem" data-lgk="${esc(x.k)}" data-lgf="${x.kd==='f'?1:''}"><b>${esc(x.t)}</b><span>${esc(lgSub(x))}</span>${CHEV}</button>`).join(''):'<p class="small">Nothing matches. Try fewer words.</p>');
  res.querySelectorAll('[data-lgk]').forEach(b=>b.onclick=async()=>{const x=b.dataset.lgf?(await lgFigs()).byK.get(b.dataset.lgk):D.byK.get(b.dataset.lgk);if(x)then(lgCtx(x))})};
 let tm;q.oninput=()=>{clearTimeout(tm);tm=setTimeout(show,160)};show();box.hidden=false;if(!matchMedia('(max-width:760px)').matches)q.focus({preventScroll:true});
 box.querySelectorAll('[data-close]').forEach(b=>b.onclick=()=>{box.hidden=true});box.onclick=ev=>{if(ev.target===box)box.hidden=true};
 box.querySelector('[data-gen]').onclick=()=>{if(side==='like'||side==='dislike')openRate({side,cat:'lego-sets-and-minifigures'});else openPost({side:side==='want'?'bid':'sell',cat:'lego-sets-and-minifigures'})};
}
/* Admin → Market images → LEGO: sets and minifigures with the drawn picture and the real photo */
async function viewAdminLego(){
 const SA=st.adm||(st.adm={}),A=SA.lg||(SA.lg={k:'s',q:'',f:'all',n:60});const [D,X]=await Promise.all([lgData(),lgFigs()]);
 const L0=A.k==='f'?X.F:D.S,has=L0.filter(x=>x.pic).length,pct=a=>Math.round(a*100/(L0.length||1));
 app.innerHTML=`<div class="w adm"><p class="crumb"><a href="#me">Profile</a> / <a href="#admin" data-goadm="catalog">Admin console</a> / <a href="#admin-images">Market images</a> / LEGO</p>${admNav('images')}
 <h1>Images: LEGO</h1><p class="lede">Every set and minifigure with its drawn picture and the real photo from Rebrickable's catalog.</p>
 <div class="admstats"><div><b>${fmt(L0.length)}</b><span>${A.k==='f'?'minifigures':'sets'}</span></div><div><b>${fmt(has)}</b><span>with a real picture (${pct(has)}%)</span></div><div><b>${fmt(L0.length-has)}</b><span>missing (${pct(L0.length-has)}%)</span></div></div>
 <div class="admbar"><select id="admlk" aria-label="Kind"><option value="s"${A.k==='s'?' selected':''}>Sets</option><option value="f"${A.k==='f'?' selected':''}>Minifigures</option></select>${BSRCH('admq','Find one',A.q,'Find one')}
  <div class="admf" role="group" aria-label="Show">${[['all','All'],['real','Has real picture'],['n','Missing real picture']].map(([k,l])=>`<button type="button" data-af="${k}" aria-pressed="${A.f===k}" class="${A.f===k?'on':''}">${l}</button>`).join('')}</div></div>
 <p class="small" id="admcount"></p><div class="admlist" id="admlist"></div><div class="admmore" id="admmore"></div>
 <p class="small admnote">${window.CK_IMG&&CK_IMG.base?`Real images load from ${esc(CK_IMG.base)}/lego/.`:'Real pictures are not hosted yet.'}</p></div>`;
 const pick=()=>{const q=A.q.trim().toLowerCase();return L0.filter(x=>(!q||x.t.toLowerCase().includes(q)||x.k.toLowerCase().startsWith(q))&&(A.f==='all'||(A.f==='real'?x.pic:!x.pic)))};
 const draw=()=>{const L=pick();$('#admcount').textContent=`${fmt(L.length)} item${L.length===1?'':'s'}`;
  $('#admlist').innerHTML=L.length?L.slice(0,A.n).map(x=>{const u=lgUrl(x);return `<div class="admrow"><div class="admpics"><figure><div class="admdrw">${lgDraw(x)}</div><figcaption>Drawn</figcaption></figure><figure>${x.pic?(u?`<img src="${esc(u)}" alt="" loading="lazy">`:'<div class="admnone stored"><span>Not hosted yet</span></div>'):'<div class="admnone"><span>No real image</span></div>'}<figcaption>Real</figcaption></figure></div>
   <div class="admtx"><a href="${lgHref(x)}"><b>${esc(x.t)}</b></a><span>${esc(lgSub(x))} · ${esc(x.k)}</span><i class="admtag ${x.pic?'ok':'none'}">${x.pic?'Photo':'No real picture'}</i></div></div>`}).join(''):'<p class="empty">Nothing matches.</p>';
  $('#admmore').innerHTML=L.length>A.n?`<button type="button" class="pbtn" id="admmorebtn">Show more (${fmt(L.length-A.n)} left)</button>`:'';const mb=$('#admmorebtn');if(mb)mb.onclick=()=>{A.n+=120;draw()}};
 const re=()=>{A.n=60;draw()};let t;$('#admq').oninput=e=>{A.q=e.target.value;clearTimeout(t);t=setTimeout(re,200)};
 $('#admlk').onchange=e=>{A.k=e.target.value;A.n=60;viewAdminLego()};
 document.querySelectorAll('[data-af]').forEach(b=>b.onclick=()=>{A.f=b.dataset.af;document.querySelectorAll('[data-af]').forEach(x=>{const on=x===b;x.classList.toggle('on',on);x.setAttribute('aria-pressed',on)});re()});
 draw()}
/* refs: an item already loaded (sets always load with the market; figures once lgFigs has run) */
const lgSync=r=>{const [p,k]=[r.slice(0,3),r.slice(4)];if(p==='lgs')return lgData.c&&lgData.c.byK.get(k)||null;if(p==='lgf')return lgFigs.c&&lgFigs.c.byK.get(k)||null;return null};
async function lgLoadRefs(refs){if(refs.some(r=>/^lg[sf]:/.test(r))){await lgData();if(refs.some(r=>r.startsWith('lgf:')))await lgFigs()}}
