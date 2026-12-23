/* ---------- Other TCGs (JD, Dec 23): every card and sealed product of 18 more card games, one market each ----------
   Yu-Gi-Oh!, Disney Lorcana, One Piece, Riftbound, Star Wars: Unlimited, Digimon, Flesh and Blood, Gundam, Dragon Ball Super
   (Fusion World and Masters), Union Arena, Weiss Schwarz, Vanguard, Final Fantasy, Sorcery, Grand Archive, Star Wars: Destiny, MetaZoo.
   Data: data/otcg/games.json (games, sets, top cards; small) and data/otcg/<game>.json (cards and sealed; loaded when the game opens),
   built by tools/otcg/build.py from TCGplayer's catalog and market prices as mirrored by tcgcsv.com.
   Routes: #otcg (home), #tcg-<game>, #tcg-<game>-all, #tcg-<game>-sets, #tcg-<game>-sealed, #tcgset-<game>-<set id>, #ot-<game>-<product id>.
   Refs (baskets, watchlist): ot:<game>-<product id>. Item id: 'ot'+<game>+'-'+<product id>. Cards: conditions TCL, printings
   (1st Edition, Foil...) are the variants; sealed: PKSCL. Fair value = TCGplayer market price of that printing where there is one.
   Pictures: generic card tile (otObjD), drawn card (otDraw) and the real scan, <CK_IMG.base>/tcg/<product id>.webp (small copy in thumbs/tcg/). */
LIVE['other-tcgs']='otcg';
const OTSK={'Booster box':'box','Booster pack':'pack','Starter deck':'deck','Bundle':'etb','Collection':'col','Tin':'tin','Case':'case','Other':'col'};
const OTSPL={'Booster box':'Booster boxes','Booster pack':'Booster packs','Starter deck':'Starter decks','Bundle':'Bundles','Collection':'Collections','Tin':'Tins','Case':'Factory cases','Other':'Misc.'};
const OTSORD=['Booster box','Bundle','Collection','Starter deck','Booster pack','Tin','Other','Case'];
const OTSEST={'Booster box':95,'Booster pack':4.5,'Starter deck':14,'Bundle':40,'Collection':30,'Tin':22,'Case':480,'Other':20};
/* card colours and elements to a tint (no violet: purple and amethyst cards draw in slate) */
const OTCOL={red:'#C8443A',blue:'#3A78C8',green:'#3E9A57',yellow:'#D9B13A',black:'#3B4352',white:'#C9C4B6',purple:'#5B6270',amethyst:'#5B6270',amber:'#D08A2A',emerald:'#2E9A6A',ruby:'#B83A3A',sapphire:'#2F6FB5',steel:'#7F8C98',
 fire:'#D9553A',water:'#3A86CF',earth:'#9A7A4A',wind:'#4E9A4A',light:'#D9C26A',dark:'#3B4352',divine:'#C9A64C',ice:'#7FB6D9',lightning:'#E2B526',air:'#8FB8C9',arcane:'#5E7A8C',norm:'#9A9488',
 aggression:'#C8443A',vigilance:'#3A78C8',command:'#3E9A57',cunning:'#D9B13A',villainy:'#3B4352',heroism:'#C9C4B6',fury:'#C8443A',calm:'#3E9A57',mind:'#3A78C8',body:'#D08A2A',chaos:'#5B6270',order:'#D9B13A',
 orange:'#D9822B',gray:'#7F8C98',grey:'#7F8C98',brown:'#9A7A4A'};
const otTint=c=>{const v=String(c.fx[0]||'').toLowerCase().split(/[\s,;/]+/).find(w=>OTCOL[w]);return v?OTCOL[v]:c.g.col};
/* rarity weight when TCGplayer has no price for a printing */
const OTRB=r=>/quarter century|starlight|ghost|enchanted|manga|serial|signature|gold|10000|prismatic/i.test(r)?40:/secret|ultimate|special|alternate|parallel|showcase|hyperspace|legend|fabled|iconic|treasure|god|overnumbered|marvel|epic/i.test(r)?8:/ultra|super|ur\b|sr\b|double|holo/i.test(r)?2.4:/rare|\br\b/i.test(r)?.7:.18;
const OTCHASE=c=>otFair(c)>=25;
async function otIdx(){if(otIdx.c)return otIdx.c;const D=await load('data/otcg/games.json');
 const G=D.g.map((g,k)=>{const x={k,s:g.s,n:g.n,col:g.col,f:g.f,cards:g.cards,sealed:g.sealed,pics:g.pics};
  x.sets=g.sets.map(([id,n,code,d,nc,ns],i)=>({i,id,n,code,d,y:+String(d||'0').slice(0,4)||0,nc,ns,g:x}));x.SI=new Map(x.sets.map(s=>[s.id,s]));
  x.top=g.top.map(r=>otCard(x,r[0],x.sets[r[1]],r[2],r[3],r[4],r[5],r[6].map(([e,p])=>({e,p})),r[7]));
  x.tops=g.tops.map(r=>otSeal(x,r[0],x.sets[r[1]],r[2],r[3],r[4],r[5]));
  x.y0=Math.min(...x.sets.map(s=>s.y||9999));x.y1=Math.max(...x.sets.map(s=>s.y||0));return x});
 return otIdx.c={G,byS:new Map(G.map(g=>[g.s,g])),src:D.src,ver:D.v}}
const otCard=(g,id,s,n,t,r,fx,pr,pic)=>({g,id,s,n,t,r,fx,pr,pic,kd:'c'});
const otSeal=(g,id,s,t,k,p,pic)=>({g,id,s,t,k,p,pic,kd:'p'});
async function otGame(slug){const I=await otIdx(),g=I.byS.get(slug);if(!g)return null;if(g.D)return g.D;const J=await load('data/otcg/'+slug+'.json');
 const C=J.c.map(r=>{const pr=[];for(let j=0;j<r[6].length;j+=2)pr.push({e:J.e[r[6][j]],p:r[6][j+1]});return otCard(g,r[0],g.sets[r[1]],r[2],r[3],J.r[r[4]]||'',r[5].map(v=>v>=0?J.v[v]:''),pr,r[7])});
 const P=J.p.map(r=>otSeal(g,r[0],g.sets[r[1]],r[2],J.k[r[3]],r[4],r[5]));
 const bySet=new Map();g.sets.forEach(s=>bySet.set(s.id,{C:[],P:[]}));C.forEach(c=>bySet.get(c.s.id).C.push(c));P.forEach(x=>bySet.get(x.s.id).P.push(x));
 const R=[...new Set(C.map(c=>c.r).filter(Boolean))];
 return g.D={g,C,P,bySet,byId:new Map([...C,...P].map(x=>[x.id,x])),R}}
async function otItem(slug,id){const D=await otGame(slug);return D?D.byId.get(+id)||null:null}
const otNum=c=>c.n||'';
const otSub=x=>x.kd==='p'?`${x.g.n}, ${x.s.n}, ${x.k.toLowerCase()}`:`${x.g.n}, ${x.s.n}${x.n?' '+x.n:''}`;
const otHref=x=>'#ot-'+x.g.s+'-'+x.id;
const otIid=x=>'ot'+x.g.s+'-'+x.id;
const otEds=c=>c.kd==='c'&&c.pr.length>1?c.pr.map(x=>x.e):null;
function otFair(x,ei){const k=ei||0;x._f=x._f||[];if(x._f[k]!=null)return x._f[k];let v;
 if(x.kd==='p'){v=x.p;if(!v){const R=rng('ots'+x.id);v=(OTSEST[x.k]||20)*(.8+R()*.5);const age=2026-(x.s.y||2026);if(age>3)v*=1+Math.min(age,25)*(/Booster/.test(x.k)?.5:.15)}return x._f[k]=Math.max(3,v)}
 v=x.pr[k]&&x.pr[k].p;if(!v){const o=Math.max(0,...x.pr.map(p=>p.p||0)),e=x.pr[k]?x.pr[k].e:'';
  /* no sales for this printing: from another printing of the same card (a 1st Edition goes for about three times an Unlimited), else from its rarity */
  if(o)v=o*(/1st/i.test(e)?3:/limited|unlimited/i.test(e)?.6:1);else{const R=rng('otf'+x.id+'-'+k);v=OTRB(x.r)*(.7+R()*.7)*(x.s.y&&x.s.y<2008?2.2:1)}}
 return x._f[k]=Math.max(.1,v)}
const OTCM=[3.4,1.9,1.4,1,.8,.6,.35];
function otMarket(x,ci,ei){if(x.kd==='p')return otsMarket(x,ci);ci=Math.min(Math.max(0,ci),TCL.length-1);const R=rng('otm'+x.id+'-'+ci+'-'+(ei||0));const b=otFair(x,ei),fair=ci<3?Math.max(TCGF[ci],b*OTCM[ci]):Math.max(1,b*OTCM[ci]);
 const tags=['collector','player','binder collector','set builder','grader','new member'];
 const nw=2+Math.floor(R()*4),nk=1+Math.floor(R()*4);
 const wants=[...Array(nw)].map(()=>({p:fair*(.6+R()*.3),d:2+Math.floor(R()*60),dl:R()<.6?1:0,...person(R,tags,'buy list')})).sort((a,b)=>b.p-a.p);
 const wmax=wants[0].p;const offers=[...Array(nk)].map(()=>{let p=fair*(.95+R()*.45);if(p<=wmax)p=wmax*(1.04+R()*.08);return {p,d:2+Math.floor(R()*60),dl:R()<.7?1:0,...person(R,tags,'card shop')}}).sort((a,b)=>a.p-b.p);
 const days=['Dec 20','Dec 14','Dec 6','Nov 28','Nov 19'];const prints=[0,1,2].map(k=>({p:fair*(.88+R()*.22),w:days[k+Math.floor(R()*2)],d:2+Math.floor(R()*50)}));
 const r=v=>v>100?Math.round(v/5)*5:Math.max(1,Math.round(v));[...wants,...offers,...prints].forEach(o=>o.p=r(o.p));
 const bw=wants[0].p;offers.forEach(o=>{if(o.p<=bw)o.p=bw+(bw>100?5:1)});
 return {fair:r(fair),wants,offers,prints,sales:3+Math.floor(R()*90)}}
function otsMarket(x,ci){ci=Math.min(Math.max(0,ci),PKSCL.length-1);const R=rng('otsm'+x.id+'-'+ci),fair=otFair(x)*PKSCM[ci];
 const tags=['sealed collector','investor','opener','card shop','new member'];
 const nw=2+Math.floor(R()*4),nk=1+Math.floor(R()*4);
 const wants=[...Array(nw)].map(()=>({p:fair*(.78+R()*.17),d:2+Math.floor(R()*60),dl:R()<.6?1:0,...person(R,tags,'buy list')})).sort((a,b)=>b.p-a.p);
 const wmax=wants[0].p;const offers=[...Array(nk)].map(()=>{let p=fair*(.98+R()*.3);if(p<=wmax)p=wmax*(1.03+R()*.06);return {p,d:2+Math.floor(R()*60),dl:R()<.7?1:0,...person(R,tags,'card shop')}}).sort((a,b)=>a.p-b.p);
 const days=['Dec 20','Dec 14','Dec 6','Nov 28','Nov 19'];const prints=[0,1,2].map(k=>({p:fair*(.9+R()*.18),w:days[k+Math.floor(R()*2)],d:2+Math.floor(R()*50)}));
 const r=v=>v>100?Math.round(v/5)*5:Math.max(1,Math.round(v));[...wants,...offers,...prints].forEach(o=>o.p=r(o.p));
 const bw=wants[0].p;offers.forEach(o=>{if(o.p<=bw)o.p=bw+(bw>100?5:1)});
 return {fair:r(fair),wants,offers,prints,sales:2+Math.floor(R()*60)}}
const OTLIKES=['The artwork is the best in the set','Pulled it from a pack myself','A staple in my deck','Holds its value well','Looks amazing in a top loader','The foil on this one is gorgeous','A must for the binder','Plays great and looks great'];
const OTDISLIKES=['Centering is all over the place','Edges whiten easily','Too many fakes around','Reprinted so often it lost its shine','Pack fresh copies are hard to find','Graded copies are overpriced'];
function otRatings(x){if(x.kd==='p')return otsRatings(x);const R=rng('otr'+x.id),fm=otFair(x)>=20,like=fm?80+Math.floor(R()*17):55+Math.floor(R()*35),n=(fm?60:6)+Math.floor(R()*(fm?300:110));
 const tags=['collector','player','set builder','grader','binder collector'],TG=RATE_TAGS['other-tcgs']||RATE_TAGS._,[P,Q]=revSplit(like,n);
 return {like,n,likes:pickMore(OTLIKES,P,R,TG.like).map((t,k)=>({p:Math.round(n*.2/(k+1)),t,...person(R,tags)})).sort((a,b)=>b.p-a.p),dis:pickMore(OTDISLIKES,Q,R,TG.dis).map((t,k)=>({p:Math.round(n*.08/(k+1))+1,t,...person(R,tags)})).sort((a,b)=>b.p-a.p),good:40+Math.floor(R()*45)}}
function otsRatings(x){const R=rng('otsr'+x.id),hot=/Booster box|Bundle|Collection/.test(x.k),like=hot?72+Math.floor(R()*24):55+Math.floor(R()*35),n=(hot?40:6)+Math.floor(R()*(hot?240:90));
 const tags=['sealed collector','opener','investor','player','card shop'],TG=RATE_TAGS['other-tcgs']||RATE_TAGS._,[P,Q]=revSplit(like,n);
 return {like,n,likes:pickMore(PKSLIKES,P,R,TG.like).map((t,k)=>({p:Math.round(n*.2/(k+1)),t,...person(R,tags)})).sort((a,b)=>b.p-a.p),dis:pickMore(PKSDISLIKES,Q,R,TG.dis).map((t,k)=>({p:Math.round(n*.08/(k+1))+1,t,...person(R,tags)})).sort((a,b)=>b.p-a.p),good:45+Math.floor(R()*40)}}
/* ---- pictures ---- */
const otUrl=x=>{const b=imgBase();return x.pic&&b?`${b}/tcg/${x.id}.webp`:null};
const otRSym=r=>!r?'':/^common$/i.test(r)?'●':/uncommon/i.test(r)?'◆':/promo/i.test(r)?'PROMO':OTRB(r)>=40?'★★★':OTRB(r)>=8?'★★':OTRB(r)>=.7?'★':'●';
const otShort=t=>String(t).replace(/\s*\((?:[^()]*)\)\s*$/,'').replace(/\s*\((?:[^()]*)\)\s*$/,'');
function otObjD(c,big,ei){const col=otTint(c),eds=otEds(c),e=eds?eds[ei||0]:'',foil=/foil|holo|rainbow/i.test(e)||OTRB(c.r)>=2.4,h=hash(String(c.id));
 const art=`<circle cx="${28+h%44}" cy="${20+h%10}" r="${14+h%8}" fill="rgba(255,255,255,.32)"/><path d="M0 50 Q25 ${36+h%12} 50 47 T100 ${40+h%8} V64 H0Z" fill="rgba(0,0,0,.2)"/><ellipse cx="${62-h%26}" cy="${34+h%8}" rx="${10+h%6}" ry="${8+h%5}" fill="rgba(255,255,255,.5)"/>`;
 return `<div class="tcob${big?' big':''}${foil?' holo':''}" style="--tc:${col}" role="img" aria-label="${esc(otShort(c.t))}, ${esc(otSub(c))}${e?', '+esc(e):''}"><div class="tccard"><div class="tctop"><b>${esc(otShort(c.t))}</b><span>${esc(String(c.fx[2]||c.fx[1]||'').slice(0,10))}</span></div><div class="tcwin"><svg viewBox="0 0 100 64" preserveAspectRatio="xMidYMid slice" aria-hidden="true">${art}</svg></div><div class="tctx"><i></i><i></i><i></i></div><div class="tcft"><span>${esc((c.s.code||'').slice(0,6))} ${esc(otNum(c).replace(/^[A-Z0-9]+-/,''))}</span><em>${otRSym(c.r)}</em></div></div>${/1st/i.test(e)?'<span class="tc1st">1st</span>':''}</div>`}
function otDraw(c){const fr=otTint(c),lt=gbMix(fr,'#ffffff',.35),h=hash(String(c.id)+'d'),nm=otShort(c.t),fs=nm.length>18?3.4:4.2;
 return `<svg viewBox="0 0 63 88" role="img" aria-label="${esc(nm)} card (drawn)"><rect width="63" height="88" rx="3.2" fill="#15161A"/><rect x="2.6" y="2.6" width="57.8" height="82.8" rx="2" fill="${fr}"/>
 <rect x="5" y="5" width="53" height="7" rx="1.4" fill="${lt}"/><text x="7" y="10.2" font-family="Inter,sans-serif" font-weight="800" font-size="${fs}" fill="#14161C"${nm.length*fs*.56>40?' textLength="40" lengthAdjust="spacingAndGlyphs"':''}>${esc(nm)}</text>
 <rect x="6" y="14" width="51" height="34" rx="1" fill="${gbMix(fr,'#14161C',.25)}"/><circle cx="${16+h%30}" cy="${24+h%8}" r="${7+h%5}" fill="${gbMix(fr,'#ffffff',.5)}" opacity=".7"/><path d="M6 40 Q20 ${30+h%8} 32 38 T57 ${34+h%6} V48 H6Z" fill="${gbMix(fr,'#14161C',.45)}"/>
 <rect x="6" y="50" width="51" height="30" rx="1" fill="${gbMix(fr,'#ffffff',.6)}"/>${[0,1,2,3].map(i=>`<rect x="9" y="${55+i*5}" width="${42-i*8}" height="1.6" rx=".8" fill="#14161C" opacity=".3"/>`).join('')}
 <text x="7" y="84.4" font-family="Inter,sans-serif" font-size="2.6" font-weight="700" fill="${gbInk(fr)}">${esc((c.s.code||'').slice(0,6))} ${esc(otNum(c))}</text><text x="56" y="84.4" text-anchor="end" font-family="Inter,sans-serif" font-size="2.8" fill="${gbInk(fr)}">${esc(otRSym(c.r))}</text></svg>`}
function otObj(c,big,ei){return imgShow(otObjD(c,big,ei),'otcg',()=>otDraw(c),otUrl(c),'tcgplayer')}
const otsCol=x=>{const h=hash(x.g.s+x.s.id)%360;return [h,(h+38)%360]};
function otBox(x,big){const [h1,h2]=otsCol(x),sh=OTSK[x.k]||'col',lbl=sh==='case'?'CASE':esc((x.s.code||x.g.n).slice(0,5).toUpperCase());
 let u=imgMode('otcg')==='real'?otUrl(x):null,cl='';if(u&&window.__ckbad&&window.__ckbad.has(u))u='';const ok=!!(u&&window.__ckok&&window.__ckok.has(u));if(u)cl=' hasdrw pkphoto '+(ok?'rok':'rld');
 const im=!u?'':`<img class="rimg" ${ok?'src':'data-src'}="${esc(u)}" alt="" decoding="${ok?'sync':'async'}" onload="__ckOK(this)" onerror="var C=window.CK_IMG||{},s=this.getAttribute('src')||'';if(C.alt&&C.b0&&s.indexOf(C.b0)===0&&!this.dataset.alt){this.dataset.alt=1;C.base=C.alt;this.src=C.alt+s.slice(C.b0.length);return}(window.__ckbad||(window.__ckbad=new Set())).add(s);var p=this.parentNode;if(p)p.classList.remove('rld');this.remove()">`;
 return `<div class="pkbxw${big?' big':''}${cl}" role="img" aria-label="${esc(x.t)}, ${esc(x.k.toLowerCase())}"><i class="pkbx s-${sh}" style="--g1:hsl(${h1} 52% 60%);--g2:hsl(${h2} 48% 40%)"><b>${lbl}</b></i>${big?'<em>SEALED</em>':''}${im}</div>`}
const otPic=(x,big,ei)=>x.kd==='p'?otBox(x,big):otObj(x,big,ei);
const otCardL=c=>`<a class="fkcard tccardl" href="${otHref(c)}" aria-label="${esc(c.t)}, ${esc(otSub(c))}">${otObj(c)}<small>${esc(c.s.n)}, ${money(otMarket(c,TCNM,0).fair)}</small></a>`;
const otSealL=x=>`<a class="fkcard pksecard" href="${otHref(x)}" aria-label="${esc(x.t)}">${otBox(x)}<small><b>${esc(x.t)}</b>${money(otsMarket(x,0).fair)}</small></a>`;
function otCtx(x){if(x.kd==='p')return {finder:'otcg',item:otIid(x),href:otHref(x),title:x.t,sub:otSub(x),cat:'other-tcgs',conds:PKSCL,cond:0,eds:null,edName:'',thumb:otBox(x),mk:ci=>otsMarket(x,ci)};
 const eds=otEds(x);return {finder:'otcg',item:otIid(x),href:otHref(x),title:x.t,sub:otSub(x),cat:'other-tcgs',conds:TCL,cond:TCNM,eds,edName:'Printing',thumb:thumb(otTint(x),'tc'),mk:(ci,e)=>otMarket(x,ci,e||0)}}
function otRows(x){const k=x.kd==='p'?otsMarket(x,0):otMarket(x,TCNM,0),R=rng('bando'+x.id),w=k.wants[0],o=k.offers[0],gapAbs=o.p-w.p,base={t:x.t,plat:otSub(x),href:otHref(x)+'-market',gap:gapAbs/k.fair,gapAbs,tags:[x.g.n,x.s.n],th:()=>otPic(x)};
 return {a:{...base,price:w.p,d:w.d,age:1+Math.floor(R()*240),n:k.wants.length,stars:w.st,vs:0,dl:w.dl?1:0},b:{...base,price:o.p,d:o.d,age:1+Math.floor(R()*240),n:k.offers.length,stars:o.st,vs:(o.p-k.fair)/k.fair,dl:o.dl?1:0}}}
async function otTopAll(){const I=await otIdx();return I.G.flatMap(g=>[...g.top.slice(0,12),...g.tops.slice(0,3)])}
async function otBand(){const L=await otTopAll();const A=[],B=[];L.forEach(x=>{const r=otRows(x),e=emptySide(otHref(x).slice(1));if(!e.includes('a'))A.push(r.a);if(!e.includes('b'))B.push(r.b)});return {a:A,b:B}}
async function otRated(){const L=await otTopAll();const C=L.map(x=>ratedRow(otIid(x),otHref(x)+'-reviews',x.t,otSub(x),otRatings(x),[x.g.n,x.s.n],()=>otPic(x))).filter(r=>r.n>=30).sort((a,b)=>b.n-a.n).slice(0,200);return {a:C,b:C}}
const OTSRCH=(c,DA)=>c._s||(c._s=DA(c.t+' '+c.s.n+' '+(c.s.code||'')+' '+(c.n||'')+' '+(c.r||'')+' '+(c.fx?c.fx.join(' '):c.k)));
/* the Explore bar: one per game, plus the Other TCGs home */
const OTQUICK=(g,cur)=>`<div class="brbar brtop"><a class="brbrowse${cur==='home'?' on" aria-current="page':''}" href="#tcg-${g.s}"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 12h4l3-7 4 14 3-7h4"/></svg><b>Market</b></a><div class="brgrp"><p class="brlab"><svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M15.5 8.5l-2 5-5 2 2-5z"/></svg>Explore</p><div class="brquick b3">${[['all','All cards','Search '+fmt(g.cards),'#7CC3BE'],['sets','By set',fmt(g.sets.length)+' sets','#C9A64C'],['sealed','Sealed',g.sealed?fmt(g.sealed)+' products':'Boxes and packs','#E07F5A']].map(([k,t,s,c])=>`<a href="#tcg-${g.s}-${k}" style="--mc:${c}"${cur===k?' class="on" aria-current="page"':''}><b>${t}</b><small>${s}</small></a>`).join('')}</div></div></div>`;
function otScene(g){const A=g?[gbMix(g.col,'#ffffff',.25),g.col,gbMix(g.col,'#14161C',.35)]:['#C08A2C','#2F6FB5','#C8382E'];
 const card=(x,y,r,c1,c2)=>`<g transform="rotate(${r} ${x+60} ${y+84})"><rect x="${x}" y="${y}" width="120" height="168" rx="10" fill="#15161A"/><rect x="${x+6}" y="${y+6}" width="108" height="156" rx="6" fill="${c1}"/><rect x="${x+14}" y="${y+16}" width="92" height="64" rx="4" fill="${c2}"/><rect x="${x+14}" y="${y+90}" width="92" height="56" rx="4" fill="rgba(255,255,255,.55)"/></g>`;
 const rows=[0,1,2,3].map(j=>`<rect x="${214-j*9}" y="${300+j*14}" width="${40+j*9}" height="8" rx="2" fill="#C9A64C" opacity="${(.95-j*.16).toFixed(2)}"/><rect x="266" y="${300+j*14}" width="${38+j*11}" height="8" rx="2" fill="#5FB49C" opacity="${(.95-j*.16).toFixed(2)}"/>`).join('');
 return `<svg viewBox="0 0 520 430" role="img" aria-label="A fan of trading cards over a gold and jade order book">${DEFS}${SCGLOW(260,200,230,165,380,170)}
 ${card(110,70,-14,A[0],gbMix(A[0],'#14161C',.4))}${card(200,52,0,A[1],gbMix(A[1],'#14161C',.4))}${card(290,70,14,A[2],gbMix(A[2],'#14161C',.4))}
 <rect x="150" y="286" width="220" height="70" rx="8" fill="#0B0C10" opacity=".9"/>${rows}</svg>`}
async function viewTcgs(){
 const I=await otIdx();const tot=I.G.reduce((t,g)=>t+g.cards,0),ts=I.G.reduce((t,g)=>t+g.sealed,0);
 const grails=I.G.slice(0,8).map(g=>g.top[0]).filter(Boolean);
 app.innerHTML=`<div class="w"><p class="crumb"><a href="#home">Markets</a> / <a href="#m-items">Collectibles</a> / Other TCGs</p></div>
 <div class="w hero" style="padding-top:14px"><div><h1>Every other card game.</h1><p class="lede">${fmt(tot)} cards and ${fmt(ts)} sealed products from ${I.G.length} games<span class="ldx">, from Yu-Gi-Oh! and Lorcana to One Piece, Riftbound and Star Wars: Unlimited. Each card and each box has its own market, by printing and condition</span>.</p></div><div class="heroart">${otScene()}</div></div>
 <div id="band"></div>
 <div class="w">${dealBar()}
 <section class="sec"><div class="sechd"><h2>Games</h2><p class="small">Pick one to see its sets and cards</p></div><div class="tiles">${I.G.map(g=>`<a href="#tcg-${g.s}" style="--mc:${g.col}"><b>${esc(g.n)}</b><span>${fmt(g.cards)} cards, ${fmt(g.sets.length)} sets${g.y0<9999?`, since ${g.y0}`:''}</span></a>`).join('')}</div></section>
 <section class="sec"><div class="sechd"><h2>Grails</h2><p class="small">The dearest card in each of the big games</p></div><div class="fkshelf tcshelf">${grails.map(otCardL).join('')}</div></section>
 <p class="note">Card names, numbers, rarities, sets and market prices come from TCGplayer's catalog (via tcgcsv.com). Other prices, people and distances are sample data.</p></div>`;
 bindDeal('otcg');vwMarket('other-tcgs');await mpMount('otcg');
}
async function viewTcg(slug){
 const I=await otIdx(),g=I.byS.get(slug);if(!g)return notFound();
 const newest=[...g.sets].reverse().filter(s=>s.nc>=20).slice(0,8);
 /* each game's market panel shows its own dearest cards and boxes */
 const key='ot-'+slug;if(!MPLOT[key])MPLOT[key]=r=>r.startsWith('ot:'+slug+'-');if(!MPLOTG[key])MPLOTG[key]='Every set';if(!MPCFG[key])MPCFG[key]={...MPCFG.otcg,band:async()=>{const A=[],B=[];[...g.top,...g.tops].forEach(x=>{const r=otRows(x),e=emptySide(otHref(x).slice(1));if(!e.includes('a'))A.push(r.a);if(!e.includes('b'))B.push(r.b)});return {a:A,b:B}},
  items:async()=>[...g.top,...g.tops].map(x=>mpI(otHref(x).slice(1),x.t,otSub(x),{gm:x.g.n,dec:mpDec(x.s.y)},otRatings(x),()=>x.kd==='p'?otsMarket(x,0):otMarket(x,TCNM,0),()=>otPic(x),[x.r||x.k])),fil:[['dec','All decades',null]]};
 app.innerHTML=`<div class="w"><p class="crumb"><a href="#home">Markets</a> / <a href="#otcg">Other TCGs</a> / ${esc(g.n)}</p></div>
 <div class="w hero" style="padding-top:14px"><div>${OTQUICK(g,'home')}<h1>${esc(g.n)}, every card.</h1><p class="lede">${fmt(g.cards)} cards and ${fmt(g.sealed)} sealed products from ${fmt(g.sets.length)} sets<span class="ldx">${g.y0<9999?`, ${g.y0} to ${g.y1}`:''}. Each card and each box has its own market, by printing and condition</span>.</p></div><div class="heroart">${otScene(g)}</div></div>
 <div id="band"></div>
 <div class="w">${dealBar()}
 <section class="sec"><div class="sechd"><h2>Chase cards</h2><p class="small">The dearest cards right now</p></div><div class="fkshelf tcshelf">${g.top.slice(0,12).map(otCardL).join('')}</div></section>
 ${g.tops.length?`<section class="sec"><div class="sechd"><h2>Sealed grails</h2><p class="small">The dearest boxes</p></div><div class="fkshelf pkshelf">${g.tops.map(otSealL).join('')}</div></section>`:''}
 <section class="sec"><div class="sechd"><h2>Newest sets</h2><p class="small">${esc(newest[0]?newest[0].n:'')}${newest[0]&&newest[0].d?' came out '+esc(newest[0].d):''}</p></div><div class="tiles">${newest.map(s=>`<a href="#tcgset-${g.s}-${s.id}"><b>${esc(s.n)}</b><span>${fmt(s.nc)} cards${s.ns?', '+fmt(s.ns)+' sealed':''}, ${s.y||''}</span></a>`).join('')}</div></section>
 <p class="note">Card names, numbers, rarities, sets and market prices come from TCGplayer's catalog (via tcgcsv.com). Other prices, people and distances are sample data.</p></div>`;
 bindDeal('otcg');vwMarket('other-tcgs');await mpMount(key);
}
async function viewTcgSets(slug){const I=await otIdx(),g=I.byS.get(slug);if(!g)return notFound();const v=st.otsQ||'';
 app.innerHTML=`<div class="w"><p class="crumb"><a href="#otcg">Other TCGs</a> / <a href="#tcg-${g.s}">${esc(g.n)}</a> / Sets</p>${OTQUICK(g,'sets')}${BHEAD('tcg-'+g.s,'Sets',`${fmt(g.sets.length)} sets, newest first. Pick one to see its cards and sealed products.`,'')}
 ${SLBAR('otsq','Find a set',v)}<div id="otsg"></div></div>`;
 const draw=()=>{const q=(st.otsQ||'').toLowerCase().trim();const Y=new Map();[...g.sets].reverse().filter(s=>!q||(s.n+' '+s.code).toLowerCase().includes(q)).forEach(s=>{const k=s.y||'Undated';if(!Y.has(k))Y.set(k,[]);Y.get(k).push(s)});
  setLists($('#otsg'),$('#otsqall'),'otsOpen'+slug,[...Y.entries()].map(([y,L])=>({key:String(y),title:String(y),sub:`${L.length} set${L.length===1?'':'s'}`,items:L.map(s=>({href:`#tcgset-${g.s}-${s.id}`,n:s.n,meta:`${fmt(s.nc)} cards${s.ns?', '+fmt(s.ns)+' sealed':''}${s.code?', '+s.code:''}`}))})),!!q)};
 $('#otsq').oninput=e=>{st.otsQ=e.target.value;draw()};draw()}
async function viewTcgSet(slug,id){const D=await otGame(slug);if(!D)return notFound();const g=D.g,s=g.SI.get(+id);if(!s)return notFound();const B=D.bySet.get(s.id);
 const f=st.otset&&st.otset.k===slug+id?st.otset:(st.otset={k:slug+id,q:'',sort:'num',tab:'cards'});
 const chase=[...B.C].sort((a,b)=>otFair(b)-otFair(a)).slice(0,8);
 const tabs=`<div class="pktabs" role="tablist" aria-label="${esc(s.n)}">${[['cards','Cards',B.C.length],['sealed','Sealed',B.P.length]].map(([k,l,n])=>`<button type="button" role="tab" data-ott="${k}" class="${f.tab===k?'on':''}" aria-selected="${f.tab===k}">${l} <small>${fmt(n)}</small></button>`).join('')}</div>`;
 app.innerHTML=`<div class="w"><p class="crumb"><a href="#otcg">Other TCGs</a> / <a href="#tcg-${g.s}">${esc(g.n)}</a> / <a href="#tcg-${g.s}-sets">Sets</a> / ${esc(s.n)}</p>${OTQUICK(g,'sets')}${BHEAD('tcg-'+g.s+'-sets',esc(s.n)+(s.code?` <span class="pkcode">${esc(s.code)}</span>`:''),`${esc(g.n)}${s.d?', released '+esc(s.d):''}. ${fmt(B.C.length)} cards and ${fmt(B.P.length)} sealed products, each with its own market.`,'')}
 ${tabs}<div id="ottab"></div></div>`;
 const T=$('#ottab'),DA=x=>String(x||'').normalize('NFD').replace(/[̀-ͯ]/g,'').toLowerCase();
 const cards=()=>{T.innerHTML=`${BSRCH('otq','Name or number',f.q,'Search this set')}
  ${chase.length?`<section class="sec"><div class="sechd"><h2>Chase cards</h2><p class="small">The most valuable in this set</p></div><div class="fkshelf tcshelf">${chase.map(otCardL).join('')}</div></section>`:''}
  <div class="agbar nos"><select id="otsort" aria-label="Sort"><option value="num"${f.sort==='num'?' selected':''}>By number</option><option value="az"${f.sort==='az'?' selected':''}>A to Z</option><option value="val"${f.sort==='val'?' selected':''}>Highest value</option></select></div><div id="otres"></div>`;
  const draw=()=>{const W=DA(f.q).split(/\s+/).filter(Boolean);let L=B.C.filter(c=>!W.length||W.every(w=>OTSRCH(c,DA).includes(w)));
   L=[...L].sort(f.sort==='az'?(a,b)=>a.t.localeCompare(b.t):f.sort==='val'?(a,b)=>otFair(b)-otFair(a):(a,b)=>String(a.n).localeCompare(String(b.n),undefined,{numeric:true})||a.t.localeCompare(b.t));
   $('#otres').innerHTML=`<p class="small agn">${fmt(L.length)} card${L.length===1?'':'s'}</p>${L.length?`<div class="aglist tcl">${L.map(c=>`<a href="${otHref(c)}" style="--mc:${otTint(c)}"><b>${esc(c.t)}</b><span class="agc">${esc(c.n||'')}${c.r?(c.n?', ':'')+esc(c.r):''}</span><span class="agy">${money(otMarket(c,TCNM,0).fair)}</span><span class="aggo">Market${CHEV}</span></a>`).join('')}</div>`:'<p class="empty">No cards match.</p>'}`};
  $('#otq').oninput=e=>{f.q=e.target.value;draw()};$('#otsort').onchange=e=>{f.sort=e.target.value;draw()};draw()};
 const sealed=()=>{if(!B.P.length){T.innerHTML='<p class="empty">No sealed products are listed for this set.</p>';return}
  T.innerHTML=`<p class="small pklede">Every boxed product for this set, each with its own market. Prices are for a factory-sealed copy.</p>`+OTSORD.filter(k=>B.P.some(x=>x.k===k)).map(k=>{const L=B.P.filter(x=>x.k===k).sort((a,b)=>otFair(b)-otFair(a));return `<section class="sec"><div class="sechd"><h2>${esc(OTSPL[k]||k)}</h2><p class="small">${fmt(L.length)}</p></div><div class="fkshelf pkshelf">${L.map(otSealL).join('')}</div></section>`}).join('')};
 const show=()=>{f.tab==='sealed'?sealed():cards()};
 app.querySelectorAll('[data-ott]').forEach(b=>b.onclick=()=>{f.tab=b.dataset.ott;app.querySelectorAll('[data-ott]').forEach(x=>{const on=x===b;x.classList.toggle('on',on);x.setAttribute('aria-selected',on)});show()});
 show()}
async function viewTcgAll(slug,preset){
 const D=await otGame(slug);if(!D)return notFound();const g=D.g;const f=st.ota&&st.ota.g===slug?st.ota:(st.ota={g:slug,q:'',set:'all',r:'all',f0:'all',sort:'az',shown:100});if(preset)Object.assign(f,{set:'all',r:'all',f0:'all',sort:'az'},preset,{shown:100});
 const RS=[...D.R].sort((a,b)=>OTRB(a)-OTRB(b)||a.localeCompare(b));const F0=[...new Set(D.C.map(c=>c.fx[0]).filter(Boolean))].sort().slice(0,60);
 app.innerHTML=`<div class="w"><p class="crumb"><a href="#otcg">Other TCGs</a> / <a href="#tcg-${g.s}">${esc(g.n)}</a> / All cards</p>${OTQUICK(g,'all')}${BHEAD('tcg-'+g.s,'All cards',`Search ${fmt(D.C.length)} ${esc(g.n)} cards by name, set, number or rarity. Pick one to open its market.`,BSRCH('otaq','Name, set or number',f.q,'Search '+g.n))}
 <div class="agbar nos ag3"><select id="otaset" aria-label="Set"><option value="all">All sets</option>${[...g.sets].reverse().filter(s=>s.nc).map(s=>`<option value="${s.id}"${String(f.set)===String(s.id)?' selected':''}>${esc(s.n)}</option>`).join('')}</select>
 <select id="otar" aria-label="Rarity"><option value="all">Any rarity</option><option value="chase"${f.r==='chase'?' selected':''}>Chase ($25 and up)</option>${RS.map(r=>`<option${f.r===r?' selected':''}>${esc(r)}</option>`).join('')}</select>
 ${F0.length?`<select id="otaf0" aria-label="${esc(g.f[0])}"><option value="all">Any ${esc(g.f[0].toLowerCase())}</option>${F0.map(v=>`<option${f.f0===v?' selected':''}>${esc(v)}</option>`).join('')}</select>`:''}
 <select id="otasort" aria-label="Sort"><option value="az"${f.sort==='az'?' selected':''}>A to Z</option><option value="new"${f.sort==='new'?' selected':''}>Newest set first</option><option value="old"${f.sort==='old'?' selected':''}>Oldest set first</option><option value="val"${f.sort==='val'?' selected':''}>Highest value</option></select></div>
 <div id="otares"></div></div>`;
 const DA=x=>String(x||'').normalize('NFD').replace(/[̀-ͯ]/g,'').toLowerCase();
 const draw=()=>{const W=DA(f.q).split(/\s+/).filter(Boolean);
  let L=D.C.filter(c=>(f.set==='all'||String(c.s.id)===String(f.set))&&(f.r==='all'||(f.r==='chase'?OTCHASE(c):c.r===f.r))&&(f.f0==='all'||c.fx[0]===f.f0)&&(!W.length||W.every(w=>OTSRCH(c,DA).includes(w))));
  const by={new:(a,b)=>b.s.i-a.s.i||a.t.localeCompare(b.t),old:(a,b)=>a.s.i-b.s.i||a.t.localeCompare(b.t),az:(a,b)=>a.t.localeCompare(b.t)||b.s.i-a.s.i,val:(a,b)=>otFair(b)-otFair(a)};L=[...L].sort(by[f.sort]||by.az);
  const CC=[{k:'t',l:'Card',v:c=>c.t},{k:'s',l:'Set, rarity',v:c=>c.s.n+' '+(c.r||'')},{k:'v',l:'Market',v:c=>otMarket(c,TCNM,0).fair,d:'d'}];L=colSort(L,f,CC);
  $('#otares').innerHTML=`<p class="small agn">${fmt(L.length)} card${L.length===1?'':'s'}${L.length>f.shown?`, showing ${fmt(f.shown)}`:''}</p>${L.length?`<div class="aglist tcl">${colHead(CC,f)}${L.slice(0,f.shown).map(c=>`<a href="${otHref(c)}" style="--mc:${otTint(c)}"><b>${esc(c.t)}</b><span class="agc">${esc(c.s.n)}${c.r?', '+esc(c.r):''}</span><span class="agy">${money(otMarket(c,TCNM,0).fair)}</span><span class="aggo">Market${CHEV}</span></a>`).join('')}</div>${L.length>f.shown?`<button type="button" class="btn ghost more" id="otamore">Show ${fmt(Math.min(100,L.length-f.shown))} more</button>`:''}`:'<p class="empty">No cards match. Try fewer words or clear a filter.</p>'}`;
  bindCols($('#otares'),f,CC,draw);const mo=$('#otamore');if(mo)mo.onclick=()=>{f.shown+=100;draw()}};
 const q=$('#otaq');q.oninput=()=>{f.q=q.value;f.shown=100;draw()};
 [['otaset','set'],['otar','r'],['otaf0','f0'],['otasort','sort']].forEach(([id,k])=>{const el=$('#'+id);if(el)el.onchange=e=>{f[k]=e.target.value;f.shown=100;draw()}});
 draw()}
async function viewTcgSealed(slug){const D=await otGame(slug);if(!D)return notFound();const g=D.g;const f=st.otsl&&st.otsl.g===slug?st.otsl:(st.otsl={g:slug,q:'',kind:'all',shown:100});
 const KS=OTSORD.filter(k=>D.P.some(x=>x.k===k));
 app.innerHTML=`<div class="w"><p class="crumb"><a href="#otcg">Other TCGs</a> / <a href="#tcg-${g.s}">${esc(g.n)}</a> / Sealed</p>${OTQUICK(g,'sealed')}${BHEAD('tcg-'+g.s,'Sealed products',`${fmt(D.P.length)} boxes, packs and decks, each with its own market. Newest sets first.`,BSRCH('otslq','Box or set',f.q,'Search sealed products'))}
 <div class="pchips pkskc" role="group" aria-label="Kind">${['all',...KS].map(k=>`<button type="button" class="pill${f.kind===k?' on':''}" data-otk="${esc(k)}" aria-pressed="${f.kind===k}">${k==='all'?'All':esc(OTSPL[k]||k)}</button>`).join('')}</div><div id="otslres"></div></div>`;
 const DA=x=>String(x||'').normalize('NFD').replace(/[̀-ͯ]/g,'').toLowerCase();
 const draw=()=>{const W=DA(f.q).split(/\s+/).filter(Boolean);let L=D.P.filter(x=>(f.kind==='all'||x.k===f.kind)&&(!W.length||W.every(w=>OTSRCH(x,DA).includes(w))));
  L=[...L].sort((a,b)=>b.s.i-a.s.i||otFair(b)-otFair(a));
  $('#otslres').innerHTML=`<p class="small agn">${fmt(L.length)} product${L.length===1?'':'s'}</p>${L.length?`<div class="aglist pksl">${L.slice(0,f.shown).map(x=>`<a href="${otHref(x)}"><span class="pksth">${otBox(x)}</span><b>${esc(x.t)}</b><span class="agc">${esc(x.s.n)}, ${esc(x.k.toLowerCase())}</span><span class="agy">${money(otsMarket(x,0).fair)}</span><span class="aggo">Market${CHEV}</span></a>`).join('')}</div>${L.length>f.shown?`<button type="button" class="btn ghost more" id="otslmore">Show ${fmt(Math.min(100,L.length-f.shown))} more</button>`:''}`:'<p class="empty">No products match.</p>'}`;
  const mo=$('#otslmore');if(mo)mo.onclick=()=>{f.shown+=100;draw()}};
 $('#otslq').oninput=e=>{f.q=e.target.value;f.shown=100;draw()};
 app.querySelectorAll('[data-otk]').forEach(b=>b.onclick=()=>{f.kind=b.dataset.otk;f.shown=100;app.querySelectorAll('[data-otk]').forEach(x=>{const on=x===b;x.classList.toggle('on',on);x.setAttribute('aria-pressed',on)});draw()});
 draw()}
async function viewOt(slug,id){
 const x=await otItem(slug,id);if(!x)return notFound();const g=x.g,sp=x.kd==='p',CL=sp?PKSCL:TCL;
 if(st.cond>=CL.length)st.cond=sp?0:TCNM;const eds=otEds(x)||[];if(st.ed>=Math.max(1,eds.length))st.ed=0;
 const M=sp?otsMarket(x,st.cond):otMarket(x,st.cond,st.ed),iid=otIid(x),uph=userPhoto(iid);
 const pr=!sp&&x.pr[st.ed]&&x.pr[st.ed].p,one=!sp&&x.pr.length===1&&x.pr[0].e!=='Normal'?x.pr[0].e:'';
 const facts=sp?[['Game',g.n],['Set',x.s.n],['Product',x.k],['Released',x.s.d],['Market price',x.p?money(x.p)+' (TCGplayer)':'']]
  :[['Game',g.n],['Set',x.s.n+(x.s.code?' ('+x.s.code+')':'')],['Number',x.n],['Rarity',x.r],...g.f.map((l,j)=>[l,x.fx[j]]),['Printing',one],['Released',x.s.d],['Market price',pr?money(pr)+' (TCGplayer'+(eds.length>1?', '+eds[st.ed]:'')+')':'']];
 itemPage({cat:'other-tcgs',sub:otSub(x),id:iid,crumb:`<a href="#otcg">Other TCGs</a> / <a href="#tcg-${g.s}">${esc(g.n)}</a> / <a href="#tcgset-${g.s}-${x.s.id}">${esc(x.s.n)}</a>`,
  art:uph?photoFig(uph,x.t,'Member photo'):sp?otBox(x,true):tcReal(otObj(x,true,st.ed),'',x.t),th:()=>otPic(x,false,st.ed),title:x.t,
  lede:sp?`${esc(g.n)} sealed product: ${esc(x.k.toLowerCase())}. ${esc(x.s.n)}${x.s.y?', '+x.s.y:''}.`:`${esc(g.n)}, ${esc(x.s.n)}${x.n?' '+esc(x.n):''}${x.r?', '+esc(x.r):''}.${x.s.y?' '+x.s.y+'.':''}`,
  facts:facts.filter(f=>f[1]),
  rels:`<div class="rels"><span><b>Set</b> <a href="#tcgset-${g.s}-${x.s.id}">${esc(x.s.n)}</a></span><span><b>Game</b> <a href="#tcg-${g.s}">${esc(g.n)}</a></span>${uph?'':photoChip({id:iid,title:x.t,sub:otSub(x),kind:'otcg',href:otHref(x)})}</div>`,
  CL,condLabel:(eds.length>1?eds[st.ed]+', ':'')+CL[st.cond],eds:sp?[]:eds,edName:'Printing',M,Rr:otRatings(x),tc:sp?`hsl(${otsCol(x)[0]} 52% 55%)`:otTint(x),thumbKind:sp?'pks':'tc',kindLabel:'Other TCGs',aboutLabel:sp?'product':'card',
  note:'Card name, number, rarity, set and market price come from TCGplayer\'s catalog (via tcgcsv.com). The picture is the card or product scan where we have one, otherwise a drawn stand-in. Other prices, people, distances and comments are sample data.',rerender:()=>viewOt(slug,id)});bindPhotoChip();
}
async function openOtFinder(side,then,opts){
 const box=$('#intm');const I=await otIdx();const verb={want:'you want',sell:'you have',like:'you want to review',dislike:'you want to review',own:'you own'}[side];
 let gs=st.otFg&&I.byS.has(st.otFg)?st.otFg:'yugioh';const DA=x=>String(x||'').normalize('NFD').replace(/[̀-ͯ]/g,'').toLowerCase();
 box.innerHTML=`<div class="sheet post find" role="dialog" aria-modal="true" aria-labelledby="fd-h"><div class="sheethd"><h2 id="fd-h">Find the card ${verb}</h2><button type="button" class="x" data-close="1" aria-label="Close">×</button></div>
 <div class="fxmore otfg">${I.G.map(g=>`<button type="button" class="pill${g.s===gs?' on':''}" data-otfg="${g.s}" aria-pressed="${g.s===gs}">${esc(g.n)}</button>`).join('')}</div>
 ${BSRCH('fdq','Card or box name, set or number','','Search cards')}<div class="fdres" id="fdres" role="list"></div>
 <div class="fdadd"><button type="button" class="fclear" data-gen="1"${opts&&opts.noGen?' hidden':''}>Or post it in Other TCGs without picking a card</button></div></div>`;
 const res=box.querySelector('#fdres'),q=box.querySelector('#fdq');
 const show=async()=>{const g=I.byS.get(gs),W=DA(q.value.trim()).split(/\s+/).filter(Boolean);
  if(!W.length){const L=[...g.top.slice(0,10),...g.tops.slice(0,3)];res.innerHTML='<p class="plab">Popular</p>'+L.map(x=>`<button type="button" role="listitem" data-otid="${x.id}"><b>${esc(x.t)}</b><span>${esc(otSub(x))}</span>${CHEV}</button>`).join('');}
  else{res.innerHTML='<p class="small">Searching…</p>';const D=await otGame(gs);if(D.g.s!==gs)return;
   const sc=x=>W.reduce((t,w)=>t+(DA(x.t)===w?6:DA(x.t).startsWith(w)?3:0),0)+Math.min(4,Math.log10(1+otFair(x)));
   let L=[...D.C,...D.P].filter(x=>W.every(w=>OTSRCH(x,DA).includes(w)));L.forEach(x=>x._sc=sc(x));L=L.sort((a,b)=>b._sc-a._sc).slice(0,30);
   res.innerHTML=L.length?L.map(x=>`<button type="button" role="listitem" data-otid="${x.id}"><b>${esc(x.t)}</b><span>${esc(otSub(x))}</span>${CHEV}</button>`).join(''):'<p class="small">Nothing matches. Try fewer words.</p>'}
  res.querySelectorAll('[data-otid]').forEach(b=>b.onclick=async()=>{const x=await otItem(gs,b.dataset.otid);if(x)then(otCtx(x))})};
 let tm;q.oninput=()=>{clearTimeout(tm);tm=setTimeout(show,180)};
 box.querySelectorAll('[data-otfg]').forEach(b=>b.onclick=()=>{gs=st.otFg=b.dataset.otfg;box.querySelectorAll('[data-otfg]').forEach(x=>{const on=x===b;x.classList.toggle('on',on);x.setAttribute('aria-pressed',on)});show()});
 show();box.hidden=false;if(!matchMedia('(max-width:760px)').matches)q.focus({preventScroll:true});
 box.querySelectorAll('[data-close]').forEach(b=>b.onclick=()=>{box.hidden=true});box.onclick=ev=>{if(ev.target===box)box.hidden=true};
 box.querySelector('[data-gen]').onclick=()=>{if(side==='like'||side==='dislike')openRate({side,cat:'other-tcgs'});else openPost({side:side==='want'?'bid':'sell',cat:'other-tcgs'})};
}
/* Admin → Market images → Other TCGs: picture coverage per game, then one game's cards with drawn and real */
async function viewAdminOtcg(){
 const SA=st.adm||(st.adm={}),A=SA.ot||(SA.ot={g:'yugioh',q:'',f:'all',n:60});const I=await otIdx();const D=await otGame(A.g);
 const tot=I.G.reduce((t,g)=>t+g.cards+g.sealed,0),pics=I.G.reduce((t,g)=>t+g.pics,0),pct=(a,b)=>Math.round(a*100/(b||1));
 app.innerHTML=`<div class="w adm"><p class="crumb"><a href="#me">Profile</a> / <a href="#admin" data-goadm="catalog">Admin console</a> / <a href="#admin-images">Market images</a> / Other TCGs</p>${admNav('images')}
 <h1>Images: Other TCGs</h1><p class="lede">Every card and sealed product with its two pictures: the drawn card, made by the app from the card's facts, and the real scan from TCGplayer's catalog.</p>
 <div class="admstats"><div><b>${fmt(tot)}</b><span>cards and products</span></div><div><b>${fmt(pics)}</b><span>with a real picture (${pct(pics,tot)}%)</span></div><div><b>${fmt(tot-pics)}</b><span>missing (${pct(tot-pics,tot)}%)</span></div></div>
 <div class="aglist"><p class="small">${I.G.map(g=>`${esc(g.n)}: ${fmt(g.pics)} of ${fmt(g.cards+g.sealed)}`).join(' · ')}</p></div>
 <div class="admbar"><select id="admog" aria-label="Game">${I.G.map(g=>`<option value="${g.s}"${A.g===g.s?' selected':''}>${esc(g.n)}</option>`).join('')}</select>${BSRCH('admq','Find a card',A.q,'Find a card')}
  <div class="admf" role="group" aria-label="Show">${[['all','All'],['real','Has real picture'],['n','Missing real picture']].map(([k,l])=>`<button type="button" data-af="${k}" aria-pressed="${A.f===k}" class="${A.f===k?'on':''}">${l}</button>`).join('')}</div></div>
 <p class="small" id="admcount"></p><div class="admlist" id="admlist"></div><div class="admmore" id="admmore"></div>
 <p class="small admnote">${window.CK_IMG&&CK_IMG.base?`Real images load from ${esc(CK_IMG.base)}/tcg/.`:'Real pictures are stored with the project but not hosted yet.'}</p></div>`;
 const pick=()=>{const q=A.q.trim().toLowerCase();return [...D.C,...D.P].filter(x=>(!q||x.t.toLowerCase().includes(q)||String(x.id)===q)&&(A.f==='all'||(A.f==='real'?x.pic:!x.pic)))};
 const draw=()=>{const L=pick();$('#admcount').textContent=`${fmt(L.length)} item${L.length===1?'':'s'}`;
  $('#admlist').innerHTML=L.length?L.slice(0,A.n).map(x=>{const u=otUrl(x);return `<div class="admrow"><div class="admpics"><figure><div class="admdrw">${x.kd==='p'?otBox({...x,pic:0}):otDraw(x)}</div><figcaption>Drawn</figcaption></figure><figure>${x.pic?(u?`<img src="${esc(u)}" alt="" loading="lazy">`:'<div class="admnone stored"><span>Stored, not hosted yet</span></div>'):'<div class="admnone"><span>No real image yet</span></div>'}<figcaption>Real</figcaption></figure></div>
   <div class="admtx"><a href="${otHref(x)}"><b>${esc(x.t)}</b></a><span>${esc(otSub(x))} · TCGplayer ${x.id}</span><i class="admtag ${x.pic?'ok':'none'}">${x.pic?'Scan':'No real picture'}</i></div></div>`}).join(''):'<p class="empty">Nothing matches.</p>';
  $('#admmore').innerHTML=L.length>A.n?`<button type="button" class="pbtn" id="admmorebtn">Show more (${fmt(L.length-A.n)} left)</button>`:'';const mb=$('#admmorebtn');if(mb)mb.onclick=()=>{A.n+=120;draw()}};
 const re=()=>{A.n=60;draw()};let t;$('#admq').oninput=e=>{A.q=e.target.value;clearTimeout(t);t=setTimeout(re,200)};
 $('#admog').onchange=e=>{A.g=e.target.value;A.n=60;viewAdminOtcg()};
 document.querySelectorAll('[data-af]').forEach(b=>b.onclick=()=>{A.f=b.dataset.af;document.querySelectorAll('[data-af]').forEach(x=>{const on=x===b;x.classList.toggle('on',on);x.setAttribute('aria-pressed',on)});re()});
 draw()}
/* refs and search helpers: an item from a game file already loaded, loading the games a list of refs needs, and every game (search index build) */
const otSync=k=>{const [s,id]=String(k).split('-');const g=otIdx.c&&otIdx.c.byS.get(s);return g&&g.D?g.D.byId.get(+id)||null:null};
async function otLoadRefs(refs){const S=new Set(refs.filter(r=>String(r).startsWith('ot:')).map(r=>r.slice(3).split('-')[0]));if(!S.size)return null;await otIdx();for(const s of S)await otGame(s).catch(()=>null);return otIdx.c}
async function otAll(){const I=await otIdx();await Promise.all(I.G.map(g=>otGame(g.s)));return I}
