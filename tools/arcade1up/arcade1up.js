/* ---------- Arcade1Up (JD, Dec 24): every Arcade1Up machine, one market per model ----------
   Data: data/arcade1up.json, built by tools/arcade1up/build.py from tools/arcade1up/list.txt. Home machines only; original arcade cabinets are
   the Arcade machines market. Routes: #arcade1up (home), #arcade1up-all, #auptypes, #aupfams, #aup-<key>. Refs (baskets, watchlist): aup:<key>.
   Item id: 'aup'+<key>. key = the id in the data file. Conditions AUCL (no editions). Pictures: a drawn machine by type; no photos yet.
   Reuses the arcade and handheld card and list styles. Reference prices: REFP.est('a1up',...) when the price layer is in, else the same sum here. */
LIVE['arcade1up']='arcade1up';
const AUCL=['New in box','Assembled, like new','Used, working','Used, needs work','For parts'],AUCM=[1.45,1.15,1,.55,.25],AUCW=2;
const AUFAM=[['Pac-Man and Namco',/pac-m|galaga|dig dug|pac-mania|namco|ridge racer|time crisis/i,'#E9C46A'],['Mortal Kombat',/mortal kombat/i,'#B5574A'],['Street Fighter and Capcom',/street fighter|capcom|final fight/i,'#6F93B8'],['Marvel',/marvel|x-men/i,'#C2554A'],
 ['Turtles, Simpsons and Konami',/turtles|simpsons|frogger/i,'#6FA78A'],['Star Wars',/star wars/i,'#9BA6B5'],['Atari',/atari|asteroids|centipede|pong/i,'#C27A3E'],['Sports and golf',/nba|nfl|golden tee|wwe/i,'#88A8D2'],['Midway and Rare',/rampage|joust|killer instinct/i,'#B57B6F'],
 ['Driving and shooting',/outrun|fast|buck|terminator/i,'#6FA5AD'],['More games',/./,'#9B8E7A']];
const auFamOf=t=>AUFAM.find(f=>f[1].test(/marvel vs|x-men vs/i.test(t)?'marvel':t));
const AULC=['#C9A64C','#6F93B8','#B57B6F','#6FA78A','#88A8D2','#B5A46F','#6FA5AD','#C27A3E','#7E9E4E','#9BB4E0'];
const auColor=m=>auFamOf(m.t)[2];
const AUTY={'Cabinet':'The standard machine, about four feet tall','Seated cabinet':'Sit-down driving machines','Legacy Edition':'12 to 14 games in one machine','Pro Series':'Close to full size, with arcade-grade parts','Deluxe':'Five feet tall, no riser needed','XL':'Wider and taller','Classic SE':'Smaller screen, lower price','Supreme Series':'The 2026 line with a 19 inch screen','Ultra Series':'2026 machines','Head-to-Head table':'Two players face to face','Cocktail and pub table':'Sit-down and stand-around tables','Countercade':'Tabletop machines','Partycade':'Hangs on a wall or a door','Pinball':'Digital pinball at three-quarter size','Kids':'Small machines for children','Other':'Game tables, claw machine and plug and play'};
const AUGRAILS=['marvel_super_heroes_2019','the_simpsons_2021','star_wars_2019','killer_instinct_pro_2022','teenage_mutant_ninja_turtles_2019','tron_2022','marvel_vs_capcom_2_2022','x_men_2021','dragons_lair_2021','street_fighter_ii_big_blue_2021','outrun_seated_2020','attack_from_mars_pinball_2021'];
const auTop=m=>AUGRAILS.includes(m.k);
function auFair(m){if(m._f!=null)return m._f;let v;if(typeof REFP!=='undefined'&&REFP.F&&REFP.F.a1up)v=REFP.est('a1up',{n:m.t,l:m.l,y:m.y,lp:m.lp},0,m.k);
 else{v=m.lp*(2026-m.y<=1?.75:/cade$/.test(m.l)&&m.l!=='Cabinet'?.55:.6);if(m.y<=2024)v*=/marvel super heroes$|killer instinct|simpsons|x-men$|marvel vs|tron$|star wars$|turtles|dragon's lair/i.test(m.t)?1.45:/big blue|terminator|nba jam|seated/i.test(m.t)?1.2:1}return m._f=Math.max(15,v)}
const AUSHOPS=[['Riser Room Games','RR'],['Basement Arcade MKE','BA'],['Second Quarter Resale','SQ']];
function auMarket(m,ci){ci=Math.min(Math.max(0,ci),AUCL.length-1);const R=rng('aum'+m.k+'-'+ci),fair=auFair(m)*AUCM[ci];
 const tags=['home arcade fan','collector','game room builder','reseller','new member'];const P=shop=>{const x=person(R,tags,shop,AUSHOPS);x.dl=R()<.12;return x};
 const nw=2+Math.floor(R()*3),nk=1+Math.floor(R()*3);
 const wants=[...Array(nw)].map(()=>({p:fair*(.66+R()*.26),d:3+Math.floor(R()*90),...P('buy list')})).sort((a,b)=>b.p-a.p);
 const wmax=wants[0].p,offers=[...Array(nk)].map(()=>{let p=fair*(.92+R()*.4);if(p<=wmax)p=wmax*(1.04+R()*.08);return {p,d:3+Math.floor(R()*90),...P('store')}}).sort((a,b)=>a.p-b.p);
 const days=['Dec 18','Dec 9','Nov 27','Nov 12','Oct 30'],prints=[0,1,2].map(k=>({p:fair*(.86+R()*.24),w:days[k+Math.floor(R()*2)],d:4+Math.floor(R()*80)}));
 const r=x=>x>100?Math.round(x/5)*5:Math.max(1,Math.round(x));[...wants,...offers,...prints].forEach(o=>o.p=r(o.p));
 const bw=wants[0].p;offers.forEach(o=>{if(o.p<=bw)o.p=bw+(bw>100?5:1)});
 return {fair:r(fair),wants,offers,prints,sales:1+Math.floor(R()*12)}}
const AULIKES=['Went together in about an hour.','Fits where a full-size cabinet never would.','The artwork looks great in the game room.','Kids and grown-ups both fight over it.','The riser makes it the right height for adults.','Online play still works on mine.','Light enough to move on your own.','Much cheaper than the real thing.'];
const AUDISLIKES=['The stock buttons feel cheap, most people swap them.','Too short without the riser.','The screen has to be viewed straight on.','Particle board swells if it gets wet, check the corners.','The control panel art wears off on used ones.','The speaker is weak.','Moving a built one is awkward.','Check that all the screws and the riser come with it.'];
function auRatings(m){const R=rng('aur'+m.k),fm=auTop(m),like=fm?82+Math.floor(R()*13):60+Math.floor(R()*30),n=(fm?90:8)+Math.floor(R()*(fm?340:120));
 const tags=['owns it','owns 3','built it','collector','plays weekly'],TG=RATE_TAGS['arcade1up']||RATE_TAGS._,[P,Q]=revSplit(like,n);
 return {like,n,likes:pickMore(AULIKES,P,R,TG.like).map((t,k)=>({p:Math.round(n*.2/(k+1)),t,...person(R,tags)})).sort((a,b)=>b.p-a.p),dis:pickMore(AUDISLIKES,Q,R,TG.dis).map((t,k)=>({p:Math.round(n*.08/(k+1))+1,t,...person(R,tags)})).sort((a,b)=>b.p-a.p),good:40+Math.floor(R()*45)}}
const auSub=m=>m.l+(m.y?', '+m.y:'');
async function auData(){if(auData.c)return auData.c;const D=await load('data/arcade1up.json');
 const R=D.r.map(r=>({k:r[0],t:r[1],l:D.lines[r[2]],y:r[3],mn:r[4],lp:r[5],ok:r[6]}));R.forEach(m=>m.fam=auFamOf(m.t)[0]);
 const grp=(L,f)=>L.map(n=>({n,L:R.filter(m=>f(m)===n)})).filter(x=>x.L.length);
 return auData.c={R,byK:new Map(R.map(m=>[m.k,m])),types:grp(D.lines,m=>m.l),fams:grp(AUFAM.map(f=>f[0]),m=>m.fam),ver:D.v}}
/* ---- pictures: one drawing per type of machine, in the 100 x 136 frame the arcade cards use. plain = quiet colours, else the machine's own colours ---- */
const auScr=(x,y,w,h,seed)=>{const R=rng('aus'+seed),C=['#FFE27A','#7FE8FF','#FF7AB0','#8AF08A','#F6F3EA'];let s=`<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="1.4" fill="#07080C"/>`;
 for(let i=0;i<Math.round(w*h/52);i++){const a=1.4+R()*2.6;s+=`<rect x="${(x+2+R()*(w-6)).toFixed(1)}" y="${(y+2+R()*(h-6)).toFixed(1)}" width="${a.toFixed(1)}" height="1.6" rx=".6" fill="${C[Math.floor(R()*C.length)]}" opacity="${(.5+R()*.5).toFixed(2)}"/>`}return s};
const auName=t=>String(t).replace(/^Arcade1Up /,'').replace(/ (Countercade|Partycade( Plus)?|Pinball|Deluxe|Head-to-Head|Pub Table|Cocktail Table|Supreme|Classic SE|Seated|Pro|Ultra)\b.*$/,'').replace(/\s*\(.*\)$/,'').replace(/^(Capcom|Midway|Atari|Bandai Namco) Legacy /,'').slice(0,26);
const auTxt=(x,y,t,fs,col,max)=>`<text x="${x}" y="${y}" text-anchor="middle" font-family="Inter,sans-serif" font-weight="700" font-size="${fs}" fill="${col}"${String(t).length*fs*.6>max?` textLength="${max}" lengthAdjust="spacingAndGlyphs"`:''}>${esc(t)}</text>`;
function auShape(m,o){const {body,trim}=o,n=auName(m.t),dk=gbMix(body.startsWith('#')?body:'#3A3D44','#0B0C10',.45),st=`stroke="#0B0C10" stroke-width=".8"`,scr=(x,y,w,h)=>o.plain?`<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="1.4" fill="#0B0C10"/>`:auScr(x,y,w,h,m.k);
 const sh=(w,y)=>`<ellipse cx="50" cy="${y||129}" rx="${w}" ry="2" fill="#000" opacity=".35"/>`,stick=(x,y,c)=>`<rect x="${x-.6}" y="${y-5}" width="1.2" height="5" fill="#9A9DA4"/><circle cx="${x}" cy="${y-5.6}" r="2" fill="${c}"/>`,btn=(x,y,c)=>`<circle cx="${x}" cy="${y}" r="1.7" fill="${c}"/>`;
 const pad=(x,y,w)=>stick(x+w*.14,y,'#E0463A')+btn(x+w*.28,y-1,'#F6F3EA')+btn(x+w*.36,y-1,'#F6F3EA')+stick(x+w*.62,y,'#3D7BD9')+btn(x+w*.76,y-1,'#F6F3EA')+btn(x+w*.84,y-1,'#F6F3EA');
 if(m.l==='Pinball')return `${sh(34)}<rect x="30" y="8" width="40" height="34" rx="2" fill="${body}" ${st}/>${scr(33,11,34,24)}${auTxt(50,40,n,3.6,'#F6F3EA',34)}<path d="M29 46 H71 L77 100 H23Z" fill="${dk}" ${st}/><path d="M33 49 H67 L71 95 H29Z" fill="#07080C"/>${o.plain?'':[[42,60],[56,58],[50,70],[40,78],[60,80]].map(([x,y],i)=>`<circle cx="${x}" cy="${y}" r="3" fill="${['#FFE27A','#FF7AB0','#7FE8FF','#8AF08A','#E0463A'][i]}"/>`).join('')}<path d="M40 90l7 3M60 90l-7 3" stroke="#F6F3EA" stroke-width="1.6"/><rect x="25" y="100" width="4" height="28" fill="#9A9DA4"/><rect x="71" y="100" width="4" height="28" fill="#9A9DA4"/>`;
 if(/table/i.test(m.l)||/Game Table/.test(m.t))return `${sh(36,118)}<path d="M20 50 H80 L90 72 H10Z" fill="${body}" ${st}/><path d="M32 53 H68 L73 69 H27Z" fill="#07080C"/>${o.plain?'':auScr(34,54,32,13,m.k)}<rect x="12" y="72" width="76" height="12" rx="1.5" fill="${trim}"/>${auTxt(50,80.4,n,4.6,'#17181B',64)}<path d="M26 84h48l-4 33H30z" fill="${dk}" ${st}/>`;
 if(m.l==='Countercade')return `${sh(30,112)}<path d="M26 32 H74 L78 110 H22Z" fill="${body}" ${st}/><rect x="28" y="35" width="44" height="11" rx="1.4" fill="${trim}"/>${auTxt(50,42.6,n,4.6,'#17181B',40)}${scr(30,50,40,29)}<path d="M25 84 H75 L77 96 H23Z" fill="${dk}"/>${pad(24,93,52)}`;
 if(m.l==='Partycade')return `<path d="M36 6 V20 M64 6 V20" stroke="#9A9DA4" stroke-width="2"/><rect x="22" y="18" width="56" height="96" rx="3" fill="${body}" ${st}/><rect x="26" y="22" width="48" height="13" rx="1.4" fill="${trim}"/>${auTxt(50,31,n,4.8,'#17181B',44)}${scr(27,39,46,42)}<rect x="19" y="88" width="62" height="17" rx="2" fill="${dk}" ${st}/>${pad(20,99,60)}`;
 if(m.l==='Seated cabinet')return `${sh(40)}<path d="M12 14 H56 V126 H8 V60Z" fill="${body}" ${st}/><rect x="14" y="17" width="39" height="12" rx="1.4" fill="${trim}"/>${auTxt(33.5,25.4,n,4.6,'#17181B',35)}${scr(15,33,36,30)}<circle cx="34" cy="78" r="8" fill="none" stroke="#17181B" stroke-width="3"/><path d="M64 126 V96 H84 V62 q0-6 6-6 v70z" fill="${dk}" ${st}/>`;
 if(m.t==='Arcade1Up Claw Machine')return `${sh(30)}<rect x="24" y="10" width="52" height="116" rx="3" fill="${body}" ${st}/><rect x="28" y="13" width="44" height="11" rx="1.4" fill="${trim}"/>${auTxt(50,21,'Claw',5,'#17181B',38)}<rect x="28" y="28" width="44" height="54" fill="#BFD6E6" opacity=".35"/><path d="M50 28v14m-5 8 5-8 5 8" stroke="#DCDFE3" stroke-width="1.6" fill="none"/>${[33,42,51,60,67].map((x,i)=>`<circle cx="${x}" cy="77" r="4.4" fill="${AULC[i]}"/>`).join('')}<rect x="26" y="88" width="48" height="12" fill="${dk}"/>${stick(38,97,'#E0463A')}${btn(60,95,'#F6F3EA')}`;
 const big=/Deluxe|Pro|Supreme|Ultra|XL/.test(m.l),kid=m.l==='Kids',four=/4-player|Turtles|Simpsons|X-Men$|NBA Jam$|NFL/.test(m.t),t0=kid?44:big?6:12,h=126-t0,y=f=>t0+h*f,x0=kid?30:22,x1=100-x0,rise=!big&&!kid;
 return `${sh(32)}<path d="M${x0} ${t0} H${x1} L${x1} ${y(.42)} L${x1+4} ${y(.5)} V126 H${x0-4} V${y(.5)} L${x0} ${y(.42)}Z" fill="${body}" ${st}/><rect x="${x0+3}" y="${y(.025)}" width="${x1-x0-6}" height="${h*.1}" rx="1.4" fill="${trim}"/>${auTxt(50,y(.095),n,kid?4.4:5.4,'#17181B',x1-x0-10)}
  ${scr(x0+5,y(.16),x1-x0-10,h*.25)}<path d="M${x0-(four?6:2)} ${y(.47)} H${x1+(four?6:2)} L${x1+(four?8:5)} ${y(.56)} H${x0-(four?8:5)}Z" fill="${dk}" ${st}/>${pad(x0-1,y(.54),x1-x0+2)}<rect x="40" y="${y(.67)}" width="20" height="${h*.16}" rx="1.4" fill="#0B0C10" opacity=".55"/><rect x="43" y="${y(.7)}" width="4" height="${h*.07}" fill="#E0463A" opacity=".8"/><rect x="53" y="${y(.7)}" width="4" height="${h*.07}" fill="#E0463A" opacity=".8"/>${rise?`<path d="M${x0-4} ${y(.87)} H${x1+4}" stroke="#0B0C10" stroke-width="1"/>`:''}`}
function auObjD(m,big){const c=auColor(m);return `<div class="arob hhob${big?' big':''}" style="--mc:${c}" role="img" aria-label="${esc(m.t)}, ${esc(auSub(m))}"><svg viewBox="0 0 100 136" aria-hidden="true">${auShape(m,{plain:true,body:gbMix(c,'#2A2C31',.62),trim:gbMix(c,'#F6F3EA',.3)})}</svg></div>`}
function auDraw(m){const [a,,b]=dpal(m.t+m.l);return `<svg class="gbox" viewBox="0 0 100 136" role="img" aria-label="${esc(m.t)} (drawn)"><rect width="100" height="136" fill="#141311"/>${auShape(m,{body:gbMix(gbMix(a,auColor(m),.4),'#1A1B20',.3),trim:gbMix(b,'#F6F3EA',.4)})}</svg>`}
const auObj=(m,big)=>imgShow(auObjD(m,big),'a1up',()=>auDraw(m),null,null);
const auCard=m=>`<a class="fkcard arcardl armkc" href="#aup-${m.k}" aria-label="${esc(m.t)}, ${esc(auSub(m))}">${auObj(m)}<small><b>${esc(m.t)}</b>${m.y}, ${money(auMarket(m,AUCW).fair)}</small></a>`;
function auCtx(m){return {finder:'a1up',item:'aup'+m.k,href:'#aup-'+m.k,title:'Arcade1Up '+m.t.replace(/^Arcade1Up /,''),sub:auSub(m),cat:'arcade1up',conds:AUCL,cond:AUCW,eds:null,edName:'',thumb:thumb(auColor(m),'hh'),mk:ci=>auMarket(m,ci)}}
function auRows(m){const k=auMarket(m,AUCW),R=rng('bandau'+m.k),w=k.wants[0],o=k.offers[0],gapAbs=o.p-w.p,base={t:m.t,plat:'Arcade1Up '+auSub(m),href:`#aup-${m.k}-market`,gap:gapAbs/k.fair,gapAbs,tags:[m.l,m.fam],th:()=>auObj(m)};
 return {a:{...base,price:w.p,d:w.d,age:1+Math.floor(R()*240),n:k.wants.length,stars:w.st,vs:0,dl:w.dl?1:0},b:{...base,price:o.p,d:o.d,age:1+Math.floor(R()*240),n:k.offers.length,stars:o.st,vs:(o.p-k.fair)/k.fair,dl:o.dl?1:0}}}
async function auBand(){const D=await auData(),A=[],B=[];[...new Set([...D.R.filter(auTop),...D.R.filter((m,k)=>k%5===0)])].forEach(m=>{const x=auRows(m),e=emptySide('aup-'+m.k);if(!e.includes('a'))A.push(x.a);if(!e.includes('b'))B.push(x.b)});return {a:A,b:B}}
async function auRated(){const D=await auData();const C=D.R.map(m=>ratedRow('aup'+m.k,'#aup-'+m.k+'-reviews',m.t,'Arcade1Up '+auSub(m),auRatings(m),[m.l,m.fam],()=>auObj(m))).filter(x=>x.n>=30).sort((a,b)=>b.n-a.n).slice(0,120);return {a:C,b:C}}
const AUSRCH=(m,DA)=>m._s||(m._s=(x=>x+' '+DA(m.t).replace(/[^a-z0-9]+/g,''))(DA('arcade1up arcade 1up '+m.t+' '+m.l+' '+m.fam+' '+m.mn.join(' ')+' '+m.y)));
const auLinks=cur=>brPanel('Browse Arcade1Up',cur,[['arcade1up-all','All machines',BRC.au?'Search '+fmt(BRC.au):'Search them all','#9BB4E0'],['auptypes','By type','Cabinets, countercades, tables','#C9A64C'],['aupfams','By game family','Pac-Man, Marvel, Turtles','#8FBF93']]);
const AUQUICK=D=>`<div class="brbar brtop"><a class="brbrowse on" href="#arcade1up" aria-current="page"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 12h4l3-7 4 14 3-7h4"/></svg><b>Market</b></a><div class="brgrp"><p class="brlab"><svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M15.5 8.5l-2 5-5 2 2-5z"/></svg>Explore</p><div class="brquick b3"><a href="#arcade1up-all" style="--mc:#9BB4E0"><b>All machines</b><small>Search ${fmt(D.R.length)}</small></a><a href="#auptypes" style="--mc:#C9A64C"><b>By type</b><small>Cabinets, tables</small></a><a href="#aupfams" style="--mc:#8FBF93"><b>By game family</b><small>Pac-Man, Marvel</small></a></div></div></div>`;
/* hero: three home machines, the middle one showing the order book */
function auScene(){const at=(m,x,y,s)=>`<g transform="translate(${x} ${y}) scale(${s})">${auShape(m,{body:m.c,trim:'#E8DFC8',plain:true})}</g>`;
 const rows=[0,1,2,3].map(j=>`<rect x="${226-j*7}" y="${118+j*15}" width="${30+j*7}" height="8" rx="2" fill="#C9A64C" opacity="${(.95-j*.15).toFixed(2)}"/><rect x="264" y="${118+j*15}" width="${28+j*8}" height="8" rx="2" fill="#5FB49C" opacity="${(.95-j*.15).toFixed(2)}"/>`).join('');
 return `<svg viewBox="0 0 520 430" role="img" aria-label="Three home arcade machines, one showing a gold and jade order book">${DEFS}${SCGLOW(260,215,230,165,400,170)}${at({k:'h1',t:'Wants',l:'Countercade',c:'#6B4B3E'},20,150,1.9)}${at({k:'h3',t:'Sellers',l:'Pinball',c:'#3F5B52'},316,96,2.3)}${at({k:'h2',t:'Market',l:'Deluxe',c:'#3E5672'},110,10,3)}${rows}</svg>`}
const auRow=m=>`<a href="#aup-${m.k}" style="--mc:${auColor(m)}"><b>${esc(m.t)}</b><span class="agc">${esc(m.l)}, ${m.y}</span><span class="agy">${money(auMarket(m,AUCW).fair)}</span><span class="aggo">Market${CHEV}</span></a>`;
async function viewArcade1up(){
 const D=await auData();BRC.au=D.R.length;const G=AUGRAILS.map(k=>D.byK.get(k)).filter(Boolean),N=[...D.R].filter(m=>m.y>=2026);
 app.innerHTML=`<div class="w"><p class="crumb"><a href="#home">Markets</a> / <a href="#m-items">Collectibles</a> / Arcade1Up</p></div>
 <div class="w hero" style="padding-top:14px"><div>${AUQUICK(D)}<h1>Arcade1Up, every machine.</h1><p class="lede">${fmt(D.R.length)} home arcade machines since 2018<span class="ldx">: cabinets, countercades, partycades, tables and pinball. Each has its own market, new in box or used</span>.</p></div><div class="heroart">${auScene()}</div></div>
 <div id="band"></div>
 <div class="w">${dealBar()}
 <section class="sec"><div class="sechd"><h2>Hard to find</h2><p class="small">Out of production and still wanted</p></div><div class="fkshelf arshelf">${G.map(auCard).join('')}</div></section>
 ${N.length?`<section class="sec"><div class="sechd"><h2>New in 2026</h2></div><div class="fkshelf arshelf">${N.map(auCard).join('')}</div></section>`:''}
 <p class="note">Looking for the original coin-op machines? They are in <a href="#arcade">Arcade machines</a>. Prices, people and distances are sample data. Cobra Kind is not connected with Arcade1Up.</p></div>`;
 bindDeal('a1up');vwMarket('arcade1up');await mpMount('a1up');
}
async function viewAuAll(preset){
 const D=await auData();BRC.au=D.R.length;const f=st.aua=Object.assign({q:'',l:'all',fam:'all',sort:'az',shown:100},st.aua||{});if(preset)Object.assign(f,{l:'all',fam:'all',sort:'az'},preset,{shown:100});
 const title=f.l!=='all'?f.l:f.fam!=='all'?f.fam:'All machines',opt=(L,v)=>L.map(x=>`<option${v===x.n?' selected':''}>${esc(x.n)}</option>`).join('');
 app.innerHTML=`<div class="w"><p class="crumb"><a href="#arcade1up">Arcade1Up</a> / ${esc(title)}</p>${auLinks('arcade1up-all')}${BHEAD('arcade1up',esc(title),`Search ${fmt(D.R.length)} machines by name, type, year or model number.`,BSRCH('auaq','Name, year or model number',f.q,'Search Arcade1Up machines'))}
 <div class="agbar nos ag3"><select id="aual" aria-label="Type"><option value="all">All types</option>${opt(D.types,f.l)}</select><select id="auaf" aria-label="Game family"><option value="all">All game families</option>${opt(D.fams,f.fam)}</select>
 <select id="auas" aria-label="Sort">${[['az','A to Z'],['new','Newest first'],['old','Oldest first'],['val','Highest value']].map(([k,l])=>`<option value="${k}"${f.sort===k?' selected':''}>${l}</option>`).join('')}</select></div><div id="auares"></div></div>`;
 const DA=x=>String(x||'').normalize('NFD').replace(/[̀-ͯ]/g,'').toLowerCase();
 const draw=()=>{const W=DA(f.q).split(/\s+/).filter(Boolean),az=(a,b)=>a.t.localeCompare(b.t);
  let L=D.R.filter(m=>(f.l==='all'||m.l===f.l)&&(f.fam==='all'||m.fam===f.fam)&&(!W.length||W.every(w=>AUSRCH(m,DA).includes(w))));
  L=[...L].sort({az,new:(a,b)=>b.y-a.y||az(a,b),old:(a,b)=>a.y-b.y||az(a,b),val:(a,b)=>auFair(b)-auFair(a)}[f.sort]||az);
  const CC=[{k:'t',l:'Machine',v:m=>m.t},{k:'s',l:'Type, year',v:m=>m.l+' '+m.y},{k:'v',l:'Market',v:m=>auMarket(m,AUCW).fair,d:'d'}];L=colSort(L,f,CC);
  $('#auares').innerHTML=`<p class="small agn">${fmt(L.length)} machine${L.length===1?'':'s'}</p>${L.length?`<div class="aglist arl">${colHead(CC,f)}${L.slice(0,f.shown).map(auRow).join('')}</div>${L.length>f.shown?`<button type="button" class="btn ghost more" id="auamore">Show ${fmt(L.length-f.shown)} more</button>`:''}`:'<p class="empty">No machines match. Try fewer words or clear a filter.</p>'}`;
  bindCols($('#auares'),f,CC,draw);const mo=$('#auamore');if(mo)mo.onclick=()=>{f.shown+=100;draw()}};
 const q=$('#auaq');q.oninput=()=>{f.q=q.value;f.shown=100;draw()};[['aual','l'],['auaf','fam'],['auas','sort']].forEach(([id,k])=>{$('#'+id).onchange=e=>{f[k]=e.target.value;f.shown=100;draw()}});draw();
}
async function viewAuGroups(kind){
 const D=await auData();BRC.au=D.R.length;const T=kind==='l',G=T?D.types:D.fams;
 app.innerHTML=`<div class="w"><p class="crumb"><a href="#arcade1up">Arcade1Up</a> / ${T?'By type':'By game family'}</p>${auLinks(T?'auptypes':'aupfams')}${BHEAD('arcade1up',T?'Types':'Game families',T?'From the standard cabinet to countercades, tables and pinball.':'Machines grouped by the games they play.','')}
 <div class="eragrid gengrid">${G.map((g,i)=>{const c=T?AULC[i%AULC.length]:AUFAM.find(x=>x[0]===g.n)[2],top=[...g.L].sort((a,b)=>auTop(b)-auTop(a)||auFair(b)-auFair(a)).slice(0,5),y=g.L.map(m=>m.y),a=Math.min(...y),b=Math.max(...y);
  return `<section class="mgrp" style="--gt:color-mix(in srgb,${c} 18%,#121110);--mc:${c}"><div class="mgh"><h2>${esc(g.n)}</h2><span class="small">${fmt(g.L.length)} machine${g.L.length===1?'':'s'}</span></div><p class="erad">${T&&AUTY[g.n]?esc(AUTY[g.n])+', ':''}${a===b?a:a+' to '+b}</p><div class="eratop">${top.map(m=>`<a href="#aup-${m.k}"><b>${esc(m.t)}</b><small>${esc(T?String(m.y):auSub(m))}</small></a>`).join('')}</div><a class="pbtn" href="#arcade1up-all" data-ago="${esc(g.n)}">Browse all ${fmt(g.L.length)}${CHEV}</a></section>`}).join('')}</div></div>`;
 app.querySelectorAll('[data-ago]').forEach(a=>a.onclick=()=>{st.aua={...(st.aua||{}),q:'',l:T?a.dataset.ago:'all',fam:T?'all':a.dataset.ago,shown:100}});
}
async function viewAu(k){
 const D=await auData(),m=D.byK.get(k);if(!m)return notFound();if(st.cond>=AUCL.length)st.cond=AUCW;const M=auMarket(m,st.cond),uph=userPhoto('aup'+k);
 const facts=[['Type',m.l],['Year',String(m.y)],['Game family',m.fam],['Model no.',m.mn.join(', ')],['About',AUTY[m.l]]].filter(x=>x[1]);
 itemPage({cat:'arcade1up',sub:'Arcade1Up '+auSub(m),id:'aup'+k,crumb:`<a href="#arcade1up">Arcade1Up</a> / <a href="#auptypes">${esc(m.l)}</a>`,art:uph?photoFig(uph,m.t,'Member photo'):auObj(m,true),th:()=>auObj(m),title:m.t,
  lede:`Arcade1Up ${esc(m.l)}, ${m.y}.`,facts,rels:uph?'':`<div class="rels">${photoChip({id:'aup'+k,title:m.t,sub:'Arcade1Up '+auSub(m),kind:'a1up',href:'#aup-'+k})}</div>`,
  CL:AUCL,condLabel:AUCL[st.cond],eds:null,edName:'',M,Rr:auRatings(m),tc:auColor(m),thumbKind:'hh',kindLabel:'Arcade1Up',aboutLabel:'machine',
  note:`${m.ok?'':'We are still confirming the year and details of this machine. '}Prices, people, distances and comments are sample data. Cobra Kind is not connected with Arcade1Up.`,rerender:()=>viewAu(k)});bindPhotoChip();
}
async function openAuFinder(side,then,opts){
 const box=$('#intm'),D=await auData(),verb={want:'you want',sell:'you have',like:'you want to review',dislike:'you want to review',own:'you own'}[side];
 const DA=x=>String(x||'').normalize('NFD').replace(/[̀-ͯ]/g,'').toLowerCase();
 box.innerHTML=`<div class="sheet post find" role="dialog" aria-modal="true" aria-labelledby="fd-h"><div class="sheethd"><h2 id="fd-h">Find the Arcade1Up machine ${verb}</h2><button type="button" class="x" data-close="1" aria-label="Close">×</button></div>
 <p class="small">Search ${fmt(D.R.length)} machines by name, type or model number.</p>${BSRCH('fdq','Name, type or model number','','Search Arcade1Up machines')}<div class="fdres" id="fdres" role="list"></div>
 <div class="fdadd"><button type="button" class="fclear" data-gen="1"${opts&&opts.noGen?' hidden':''}>Or post it in the Arcade1Up category without picking a machine</button></div></div>`;
 const res=box.querySelector('#fdres'),q=box.querySelector('#fdq');
 const show=()=>{const W=DA(q.value.trim()).split(/\s+/).filter(Boolean);let L=W.length?D.R.filter(m=>W.every(w=>AUSRCH(m,DA).includes(w))):popAZ(D.R.filter(auTop));
  if(W.length)L=[...L].sort((a,b)=>DA(b.t).startsWith(W[0])-DA(a.t).startsWith(W[0])||a.t.length-b.t.length);L=L.slice(0,30);
  res.innerHTML=(W.length?'':'<p class="plab">Popular</p>')+(L.length?L.map(m=>`<button type="button" role="listitem" data-auk="${esc(m.k)}"><b>${esc(m.t)}</b><span>${esc(auSub(m))}</span>${CHEV}</button>`).join(''):'<p class="small">Nothing matches. Try fewer words.</p>');
  res.querySelectorAll('[data-auk]').forEach(b=>b.onclick=()=>then(auCtx(D.byK.get(b.dataset.auk))))};
 q.oninput=show;show();box.hidden=false;if(!matchMedia('(max-width:760px)').matches)q.focus({preventScroll:true});
 box.querySelectorAll('[data-close]').forEach(b=>b.onclick=()=>{box.hidden=true});box.onclick=ev=>{if(ev.target===box)box.hidden=true};
 box.querySelector('[data-gen]').onclick=()=>{if(side==='like'||side==='dislike')openRate({side,cat:'arcade1up'});else openPost({side:side==='want'?'bid':'sell',cat:'arcade1up'})};
}
