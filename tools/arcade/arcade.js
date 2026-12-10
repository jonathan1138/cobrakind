/* ---------- Arcade machines (Dec 10): every arcade video game, one market per game ----------
   Data: data/arcade.json, built by tools/arcade/build.py from MAME 0.289's driver source (title, maker, year, screen rotation)
   and the progetto-SNAPS support files (catver.ini genre, players.ini, series.ini, bestgames.ini). Parent sets plus the
   official clones sold under their own name (Pac-Man beside Puck Man); bootlegs, hacks, gambling, slot, medal, mahjong,
   electro-mechanical and adult machines are left out. Cartridge systems (PlayChoice-10, Mega-Tech, NSS) too.
   Routes: #arcade (home), #arcade-all, #armakers, #armk-<maker>, #argenres, #areras, #arseries, #arc-<set>.
   Refs (baskets, watchlist): arc:<set>. Item id: 'arc'+<set>. Format (cabinet / conversion / board) is the edition (st.ed);
   conditions are ACL. Pictures: generic cabinet (arcObjD), drawn cabinet (arcDraw, colours from the real flyer) and the real
   flyer or title screen (libretro-thumbnails MAME, hosted at <CK_IMG.base>/arcade/<set>.webp). */
LIVE['arcade-machines']='arcade';
const ACL=['Restored','Excellent','Working','Needs work','For parts'],ACM=[1.25,1.1,1,.55,.3],ACW=2;
const AERAS=[['Discrete','Before microprocessors, to 1977',0,1977],['Golden age','Space Invaders to the crash, 1978 to 1983',1978,1983],['Mid 80s','Laserdiscs, sit-downs and beat-em-ups, 1984 to 1989',1984,1989],['Fighting years','JAMMA boards and fighting games, 1990 to 1999',1990,1999],['Modern','PC-based and dedicated cabinets, 2000 on',2000,9999]];
const aEra=m=>m.ttl?'Discrete':!m.y?'':(AERAS.find(e=>m.y>=e[2]&&m.y<=e[3])||AERAS[4])[0];
const AERAC={'Discrete':'#6E6860','Golden age':'#837C71','Mid 80s':'#989184','Fighting years':'#ADA699','Modern':'#C3BCAF'};
const ARCC=['#C9A64C','#6F93B8','#B57B6F','#6FA78A','#88A8D2','#B5A46F','#6FA5AD','#C27A3E','#7E9E4E','#5E6FB0'];
const arcColor=m=>ARCC[hash(m.mf)%ARCC.length];
/* cartridge and board systems sell the game on its own as well as in a cabinet */
const AKIT={'Neo Geo MVS':'MVS cartridge','Sega NAOMI':'Cartridge or GD-ROM','Sega ST-V':'ST-V cartridge','Sammy Atomiswave':'Atomiswave cartridge','Capcom CPS-2':'CPS-2 B-board','Capcom CPS-3':'CPS-3 CD and cartridge','IGS PGM':'PGM cartridge'};
const arcEds=m=>AKIT[m.brd]?[AKIT[m.brd],'In a cabinet']:['Original cabinet','Conversion cabinet','Board only'];
/* well-known cabinets: fair value for a working original cabinet (sample prices, set by hand so the famous ones read true) */
const AFAME={pacman:2600,puckman:3400,mspacman:3000,galaga:2800,dkong:3200,dkongjr:2300,dkong3:1700,sf2:1300,sf2ce:1400,nbajam:2300,mk:1900,mk2:2100,simpsons:2700,tmnt:2700,
 centiped:1700,tempest:2600,robotron:2700,defender:2300,stargate:2300,asteroid:1700,astdelux:1400,pong:5200,invaders:2500,frogger:1700,digdug:1900,qbert:2700,joust:2500,missile:1700,
 outrun:3900,gauntlet:2500,gaunt2:2100,tron:3900,galaxian:1700,berzerk:1700,starwars:7800,dlair:5600,timeplt:1700,1942:1400,xmen:2900,kinst:2700,sf:3100,mvsc:1500,btime:1600,
 paperboy:2100,rampage:2300,xevious:1800,bublbobl:1600,punchout:3300,popeye:1900,zaxxon:2100,polepos:3600,polepos2:3100,spyhunt:2700,tapper:2900,cclimber:1900,bzone:3700,
 phoenix:1500,scramble:1500,mappy:1600,arkanoid:1600,ddragon:1900,rtype:1500,marble:2300,trackfld:1900,hangon:3200,aburner2:4200,sinistar:2900,jrpacman:1600,pengo:1700,
 elevator:1600,sfiii3:1900,tekken3:1600,crusnusa:1700,hydrthnd:2100,kinst2:2300,mslug:420,kof98:380,garou:520,mslug3:640,nbajamte:2300,wwfmania:1900,area51:1300,bbusters:1400,
 sharrier:3400,toki:1300,sunsetbl:1600,mk3:1800,umk3:2000,ssf2t:1400,sf2hf:1400,mpatrol:1700,moonpatrol:1700,tutankhm:1500,venture:1500,gorf:1700,wow:1900,bosco:1500,
 starforc:1200,kungfum:1500,lunar:1500,llander:2400,bwidow:2200,gravitar:2200,mhavoc:3600,esb:6500,indytemp:3200,'720':2500,apb:2000,klax:1400,cyberbal:1500};
const ABASE=y=>!y?900:y<=1977?1500:y<=1983?1150:y<=1989?950:y<=1999?820:1100;
function arcFair(m,ei){const key=ei||0;m._f=m._f||[];if(m._f[key]!=null)return m._f[key];const R=rng('arf'+m.k),kit=!!AKIT[m.brd],eds=arcEds(m),e=eds[key]||eds[0];
 let cab=AFAME[m.k]||AFAME[m.par];
 if(!cab){cab=ABASE(m.y)*(.45+(m.b||0)/100*1.05)*(.8+R()*.45);if(m.pl>=4)cab*=1.12;if(/Driving|Simulation/.test(m.g))cab*=1.3;if(m.pr)cab*=1.6;if(m.ttl)cab*=1.3}
 let v;if(kit){const cart=AFAME[m.k]&&AFAME[m.k]<1000?AFAME[m.k]:Math.max(35,(m.brd==='Neo Geo MVS'?60:90)+(m.b||0)/100*(m.brd==='Neo Geo MVS'?520:380)*(.7+R()*.6));
  v=key===0?cart:cart+(m.brd==='Neo Geo MVS'?650:900)}
 else v=e==='Conversion cabinet'?cab*.6:e==='Board only'?cab*(m.y&&m.y<=1985?.32:.4):cab;
 return m._f[key]=Math.max(25,v)}
function arcMarket(m,ci,ei){ci=Math.min(Math.max(0,ci),ACL.length-1);const R=rng('arm'+m.k+'-'+ci+'-'+(ei||0));const fair=arcFair(m,ei)*ACM[ci];
 const tags=['collector','home arcade','operator','restorer','new member'];const P=shop=>{const x=person(R,tags,shop,ASHOPS);x.dl=R()<.3;return x};
 const nw=2+Math.floor(R()*3),nk=1+Math.floor(R()*3);
 const wants=[...Array(nw)].map(()=>({p:fair*(.68+R()*.25),d:3+Math.floor(R()*160),...P('buy list')})).sort((a,b)=>b.p-a.p);
 const wmax=wants[0].p;const offers=[...Array(nk)].map(()=>{let p=fair*(.92+R()*.4);if(p<=wmax)p=wmax*(1.03+R()*.07);return {p,d:3+Math.floor(R()*160),...P('store')}}).sort((a,b)=>a.p-b.p);
 const days=['Dec 6','Nov 26','Nov 14','Oct 31','Oct 18'];const prints=[0,1,2].map(k=>({p:fair*(.88+R()*.22),w:days[k+Math.floor(R()*2)],d:4+Math.floor(R()*140)}));
 const r=x=>x>=500?Math.round(x/25)*25:x>100?Math.round(x/5)*5:Math.max(1,Math.round(x));[...wants,...offers,...prints].forEach(o=>o.p=r(o.p));
 const bw=wants[0].p;offers.forEach(o=>{if(o.p<=bw)o.p=bw+(bw>=500?25:5)});
 return {fair:r(fair),wants,offers,prints,sales:1+Math.floor(R()*(AKIT[m.brd]&&!ei?40:12))}}
const ASHOPS=[['Brew City Arcade Repair','BC'],['Joystick Junction','JJ'],['Coin-Op Classics MKE','CO']];
const ALIKES=['Plays exactly like I remember.','Still eats quarters at every party.','The cabinet art is gorgeous.','Easy to work on, parts are around.','Everyone who visits wants a game.','Controls feel tight and responsive.','The sound alone is worth it.','Great two-player game.'];
const ADISLIKES=['The monitor needs a rebuild sooner or later.','Heavy. Bring a friend and a dolly.','Reproduction art is everywhere, check what you buy.','Board repairs are getting expensive.','Gets repetitive after a while.','Hard to find one that has not been converted.'];
function arcRatings(m){const R=rng('arr'+m.k),fm=!!AFAME[m.k]||(m.b||0)>=90,like=fm?86+Math.floor(R()*12):56+Math.floor(R()*34),n=(fm?140:10)+Math.floor(R()*(fm?420:140));
 const tags=['owns it','owns 2','operator','played it','collector'],TG=RATE_TAGS['arcade-machines']||RATE_TAGS._,[P,Q]=revSplit(like,n);
 return {like,n,likes:pickMore(ALIKES,P,R,TG.like).map((t,k)=>({p:Math.round(n*.2/(k+1)),t,...person(R,tags)})).sort((a,b)=>b.p-a.p),dis:pickMore(ADISLIKES,Q,R,TG.dis).map((t,k)=>({p:Math.round(n*.08/(k+1))+1,t,...person(R,tags)})).sort((a,b)=>b.p-a.p),good:40+Math.floor(R()*45)}}
const arcSub=m=>[m.mf,m.y?String(m.ys||m.y):''].filter(Boolean).join(' ');
async function arcData(){if(arcData.c)return arcData.c;const D=await load('data/arcade.json');
 const R=D.r.map((r,i)=>({i,k:r[0],t:r[1],mf:D.m[r[2]],y:r[3],ys:r[4]||'',v:r[5],g:D.g[r[6]],sg:r[7],pl:r[8],se:r[9]>=0?D.s[r[9]]:'',b:r[10],pr:r[11]&1,nw:r[11]&2?1:0,ttl:r[11]&4?1:0,co:r[12],full:r[13],brd:r[14],par:r[15]}));
 const MK=new Map();R.forEach(m=>{let x=MK.get(m.mf);if(!x)MK.set(m.mf,x={n:m.mf,c:0,y0:9999,y1:0,L:[]});x.c++;x.L.push(m);if(m.y){x.y0=Math.min(x.y0,m.y);x.y1=Math.max(x.y1,m.y)}});
 const makers=[...MK.values()].sort((a,b)=>b.c-a.c);makers.forEach(x=>{if(x.y0===9999)x.y0=0});
 const SE=new Map();R.forEach(m=>{if(!m.se)return;let x=SE.get(m.se);if(!x)SE.set(m.se,x={n:m.se,L:[]});x.L.push(m)});
 return arcData.c={R,byK:new Map(R.map(m=>[m.k,m])),makers,series:[...SE.values()].filter(x=>x.L.length>1).sort((a,b)=>a.n.localeCompare(b.n)),G:D.g,src:D.src,ver:D.v}}
/* ---- pictures ---- */
const AGENT=g=>/Driving/.test(g)?'wheel':/Ball & Paddle/.test(g)?'spin':'stick';
function arcCab(m,o){ // shared cabinet geometry: o.side / o.mq / o.bz / o.cp / o.lo colours, o.screen (svg), o.title, o.ttl (title colour), o.meta
 const V=m.v,sx=V?40:27,sy=V?28.5:31,sw=V?34:60,sh=V?40:34,ctl=AGENT(m.g),st=o.st||'';
 const pl=Math.max(1,Math.min(4,m.pl||2)),gun=/gun/i.test(m.sg||''),tb=/trackball/i.test(m.sg||'')||/^(centiped|missile|marble|millpac|gt\d|golfgo)/.test(m.k);
 let c='';const cpY=76;
 if(ctl==='wheel')c=`<circle cx="58" cy="${cpY}" r="6.4" fill="none" stroke="#17181B" stroke-width="2.6"/><circle cx="58" cy="${cpY}" r="1.6" fill="#17181B"/><path d="M58 ${cpY-6.4}V${cpY+6.4}M51.6 ${cpY}H64.4" stroke="#17181B" stroke-width="1.4"/>`;
 else if(ctl==='spin')c=`<circle cx="58" cy="${cpY}" r="3.6" fill="#D9DADD" stroke="#17181B" stroke-width=".8"/><circle cx="58" cy="${cpY}" r="1.3" fill="#8A8D93"/><circle cx="70" cy="${cpY}" r="1.8" fill="#E0463A"/>`;
 else if(gun)c=`<path d="M38 ${cpY-2}h9l1 2h-4l-1 4h-3z" fill="#2A2C31" stroke="#0B0C10" stroke-width=".5"/><path d="M78 ${cpY-2}h-9l-1 2h4l1 4h3z" fill="#2A2C31" stroke="#0B0C10" stroke-width=".5"/>`;
 else if(tb)c=`<circle cx="58" cy="${cpY}" r="3.8" fill="#E9C46A" stroke="#17181B" stroke-width=".8"/><circle cx="56.6" cy="${cpY-1.4}" r="1.1" fill="#fff" opacity=".55"/><circle cx="46" cy="${cpY}" r="1.7" fill="#E0463A"/><circle cx="70" cy="${cpY}" r="1.7" fill="#E0463A"/>`;
 else{const xs=pl>=4?[30,46,62,78]:pl===1?[52]:[40,68];
  c=xs.map((x,j)=>`<line x1="${x}" y1="${cpY}" x2="${x}" y2="${cpY-4.4}" stroke="#2A2C31" stroke-width="1.1"/><circle cx="${x}" cy="${cpY-4.8}" r="${pl>=4?1.7:2.1}" fill="${['#E0463A','#3D7BD9','#E9C46A','#3DAE6B'][j%4]}" stroke="#0B0C10" stroke-width=".4"/>`
   +(pl>=4?`<circle cx="${x+5}" cy="${cpY-.6}" r="1.1" fill="#F6F3EA"/>`:`<circle cx="${x+6}" cy="${cpY-1}" r="1.3" fill="#F6F3EA"/><circle cx="${x+9.6}" cy="${cpY-1.4}" r="1.3" fill="#F6F3EA"/>`)).join('')}
 return `<path d="M8 6 L22 3 L22 132 L8 128 Z" fill="${o.side}" stroke="#0B0C10" stroke-width=".6"/>${o.sideArt||''}
  <rect x="22" y="3" width="72" height="22" fill="#0B0C10"/><rect x="24" y="5" width="68" height="18" rx="1" fill="${o.mq}"/>${o.title}
  <path d="M22 25 H94 V71 H22Z" fill="${o.bz}"/><rect x="${sx-2}" y="${sy-2}" width="${sw+4}" height="${sh+4}" rx="3" fill="#0B0C10"/>
  <g><clipPath id="${o.id}s"><rect x="${sx}" y="${sy}" width="${sw}" height="${sh}" rx="2.4"/></clipPath><g clip-path="url(#${o.id}s)"><rect x="${sx}" y="${sy}" width="${sw}" height="${sh}" fill="#07080C"/>${o.screen||''}
  ${Array.from({length:Math.ceil(sh/1.6)},(_,j)=>`<rect x="${sx}" y="${(sy+j*1.6).toFixed(1)}" width="${sw}" height=".5" fill="#000" opacity=".28"/>`).join('')}
  <rect x="${sx}" y="${sy}" width="${sw}" height="${sh}" fill="url(#${o.id}g)"/></g></g>
  <defs><radialGradient id="${o.id}g" cx=".5" cy=".45" r=".7"><stop offset=".55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".6"/></radialGradient></defs>
  <path d="M14 71 H98 L94 83 H18 Z" fill="${o.cp}" stroke="#0B0C10" stroke-width=".6"/>${c}
  <path d="M22 83 H94 V132 H22Z" fill="${o.lo}"/><rect x="47" y="93" width="22" height="24" rx="1.2" fill="#1A1B20" stroke="#0B0C10" stroke-width=".6"/>
  <rect x="51" y="97" width="5" height="7.6" rx=".6" fill="#0B0C10"/><rect x="60" y="97" width="5" height="7.6" rx=".6" fill="#0B0C10"/><rect x="52.4" y="98.4" width="2.2" height="4.8" fill="#E8432E"/><rect x="61.4" y="98.4" width="2.2" height="4.8" fill="#E8432E"/>
  <rect x="53" y="108" width="10" height="5" rx=".6" fill="#2A2C31"/>${o.meta?`<text x="58" y="126.6" text-anchor="middle" font-family="Inter,sans-serif" font-size="3.4" font-weight="800" fill="${st||'#C9CBD1'}" letter-spacing=".5">${esc(o.meta)}</text>`:''}
  <ellipse cx="52" cy="134" rx="44" ry="1.6" fill="#000" opacity=".35"/>`}
const aTitle=(t,col,stroke,maxFs=9)=>{const s=String(t);
 const lines=s.length>16&&s.indexOf(' ')>0?(()=>{const w=s.split(' ');let a='',b='';w.forEach(x=>{if((a+' '+x).trim().length<=Math.ceil(s.length/2)+3&&!b)a=(a+' '+x).trim();else b=(b+' '+x).trim()});return [a,b.slice(0,26)]})():[s.slice(0,26)];
 const n=Math.max(...lines.map(x=>x.length)),fs=Math.min(maxFs,64/(n*.58)*(lines.length>1?.92:1)),y0=lines.length>1?13.2-fs*.12:15.4+fs*.32;
 return lines.map((x,j)=>`<text x="58" y="${(lines.length>1?y0+j*fs*1.02:y0).toFixed(1)}" text-anchor="middle" font-family="Space Grotesk,sans-serif" font-weight="700" font-size="${fs.toFixed(1)}" fill="${col}"${stroke?` stroke="${stroke}" stroke-width="${(fs*.14).toFixed(2)}" paint-order="stroke" stroke-linejoin="round"`:''}${x.length*fs*.58>64?' textLength="64" lengthAdjust="spacingAndGlyphs"':''}>${esc(x)}</text>`).join('')};
/* Generic: one plain cabinet for every game, tinted by the maker, with the title on the marquee */
function arcObjD(m,big,kind){const c=arcColor(m),id='ag'+(++arcObjD.n);
 const svg=`<svg viewBox="0 0 100 136" aria-hidden="true">${arcCab(m,{id,side:`color-mix(in srgb,${c} 45%,#1A1B20)`,mq:`color-mix(in srgb,${c} 70%,#F6F3EA)`,bz:'#24262C',cp:'#2E3036',lo:`color-mix(in srgb,${c} 30%,#1A1B20)`,title:aTitle(m.t,'#17181B',null),meta:arcSub(m).toUpperCase().slice(0,26),
  screen:`<text x="${m.v?57:57}" y="${m.v?50:49}" text-anchor="middle" font-family="'Press Start 2P',monospace" font-size="2.6" fill="#7FD3FF">INSERT COIN</text>`})}</svg>`;
 return `<div class="arob${big?' big':''}${kind==='s'?' arsn':''}" style="--mc:${c}" role="img" aria-label="${esc(m.t)}, ${esc(arcSub(m))} arcade machine">${svg}</div>`}
arcObjD.n=0;
/* Drawn: the game's own cabinet in the colours of its real flyer: side art and screen from the flyer's colour layout,
   marquee in its top colours, the title in its stand-out colour, controls by genre and players, screen turned for vertical games */
function arcDraw(m){let lay=d2lay('arcade',m.k);const A=IMGART.arcade,a=A&&A[m.k];
 if(!lay){const c=arcColor(m),[q0,q1,q2]=dpal(m.t+m.mf);lay=D2.synth('ar'+m.k,[a&&a[1]||gbMix(c,'#14161C',.45),a&&a[2]||q0,a&&a[3]||q1,a&&a[4]||q2],[5,7])}
 const id='ad'+(++arcObjD.n),avg=L=>'#'+[0,1,2].map(i=>Math.round(L.reduce((s,g)=>s+parseInt(g.slice(1+i*2,3+i*2),16),0)/L.length).toString(16).padStart(2,'0')).join('');
 const lum=h=>{const v=[1,3,5].map(i=>parseInt(h.slice(i,i+2),16)/255);return .2126*v[0]+.7152*v[1]+.0722*v[2]};
 const viv=h=>{const v=[1,3,5].map(i=>parseInt(h.slice(i,i+2),16)/255),mx=Math.max(...v),mn=Math.min(...v);return (mx-mn)*mx};
 /* the marquee is lit: the flyer's most vivid colour, brightened when the flyer is mostly dark */
 let mq=[...new Set(lay.grid)].sort((x,y)=>viv(y)-viv(x))[0]||avg(lay.grid.slice(0,lay.cols*2));if(viv(mq)<.12)mq=avg(lay.grid.slice(0,lay.cols*2));if(lum(mq)<.18)mq=gbMix(mq,'#FFFFFF',.3);
 let tc=lay.title;for(let k=0;k<6&&Math.abs(lum(tc)-lum(mq))<.3;k++)tc=gbMix(tc,lum(mq)>.45?'#0B0C10':'#FFFFFF',.35);
 const st=lum(tc)>.45?'#101114':'#F6F3EA',side=gbMix(lay.left||lay.frame,'#0B0C10',.25),lo=gbMix(lay.frame,'#0B0C10',.45),bz=gbMix(lay.frame,'#0B0C10',.7),cp=gbMix(lay.grid[lay.grid.length-1],'#1A1B20',.35);
 const V=m.v,sx=V?40:27,sy=V?28.5:31,sw=V?34:60,sh=V?40:34;
 const sideArt=`<clipPath id="${id}p"><path d="M8.6 7 L21.4 4.2 L21.4 131 L8.6 127.2 Z"/></clipPath><g clip-path="url(#${id}p)" opacity=".92">${D2.field(lay,8,3,14,129,id+'f')}</g>`;
 const screen=`<g opacity=".62">${D2.field(lay,sx,sy,sw,sh,id+'q')}</g><text x="${sx+sw/2}" y="${sy+5}" text-anchor="middle" font-family="'Press Start 2P',monospace" font-size="2.2" fill="#F6F3EA">1UP   HI-SCORE</text><text x="${sx+sw/2}" y="${sy+sh-4}" text-anchor="middle" font-family="'Press Start 2P',monospace" font-size="2.4" fill="#FFE27A">INSERT COIN</text>`;
 const svg=`<svg class="gbox" viewBox="0 0 100 136" role="img" aria-label="${esc(m.t)} cabinet (drawn)"><rect width="100" height="136" fill="#141311"/>${arcCab(m,{id,side,sideArt,mq,bz,cp,lo,title:`<rect x="24" y="5" width="68" height="18" rx="1" fill="url(#${id}m)"/><defs><linearGradient id="${id}m" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".22"/><stop offset="1" stop-color="#000" stop-opacity=".12"/></linearGradient></defs>`+aTitle(m.t,tc,st),screen,meta:arcSub(m).toUpperCase().slice(0,26),st:gbMix(lo,'#FFFFFF',.7)})}</svg>`;
 return d2tag(svg,'arcade|'+m.k,()=>arcDraw(m))}
function arcObj(m,big){const f=artReady('arcade'),A=IMGART.arcade,a=A&&A[m.k];return artTag(imgShow(arcObjD(m,big,a&&a[0]),'arcade',()=>arcDraw(m),a&&imgBase()?`${imgBase()}/arcade/${m.k}.webp`:null,a?'libretro':null),f,()=>arcObj(m,big))}
const arcCard=m=>`<a class="fkcard arcardl" href="#arc-${m.k}" aria-label="${esc(m.t)}, ${esc(arcSub(m))}">${arcObj(m)}<small>${esc(arcSub(m))}, ${money(arcMarket(m,ACW,0).fair)}</small></a>`;
function arcCtx(m){const eds=arcEds(m);return {finder:'arcade',item:'arc'+m.k,href:'#arc-'+m.k,title:m.t,sub:arcSub(m),cat:'arcade-machines',conds:ACL,cond:ACW,eds,edName:'Format',thumb:thumb(arcColor(m),'arc'),mk:(ci,e)=>arcMarket(m,ci,e||0)}}
function arcRows(m){const k=arcMarket(m,ACW,0),R=rng('banda'+m.k),w=k.wants[0],o=k.offers[0],gapAbs=o.p-w.p,base={t:m.t,plat:arcSub(m),href:`#arc-${m.k}-market`,gap:gapAbs/k.fair,gapAbs,tags:[m.mf,m.g],th:()=>arcObj(m)};
 return {a:{...base,price:w.p,d:w.d,age:1+Math.floor(R()*240),n:k.wants.length,stars:w.st,vs:0,dl:w.dl?1:0},b:{...base,price:o.p,d:o.d,age:1+Math.floor(R()*240),n:k.offers.length,stars:o.st,vs:(o.p-k.fair)/k.fair,dl:o.dl?1:0}}}
async function arcBand(){const D=await arcData();const top=D.R.filter(m=>AFAME[m.k]);const spread=D.R.filter((m,k)=>(m.b||0)>=80&&k%17===0).slice(0,50);
 const A=[],B=[];[...new Set([...top,...spread])].forEach(m=>{const x=arcRows(m),e=emptySide('arc-'+m.k);if(e!=='a')A.push(x.a);if(e!=='b')B.push(x.b)});return {a:A,b:B}}
async function arcRated(){const D=await arcData();const C=D.R.filter((m,k)=>AFAME[m.k]||(m.b||0)>=90&&k%3===0||k%41===0).map(m=>ratedRow('ar'+m.k,'#arc-'+m.k+'-reviews',m.t,arcSub(m),arcRatings(m),[m.mf,m.g],()=>arcObj(m))).filter(x=>x.n>=40).sort((a,b)=>b.n-a.n).slice(0,300);return {a:C,b:C}}
const ARSRCH=(m,DA)=>m._s||(m._s=DA(m.t+' '+m.mf+' '+(m.co||'')+' '+(m.full||'')+' '+m.k+' '+m.g+' '+(m.sg||'')+' '+(m.se||'')+' '+(m.brd||'')+' '+(m.y||'')));
const arcLinks=cur=>brPanel('Browse arcade games',cur,[['arcade-all','All games',BRC.arc?'Search '+fmt(BRC.arc):'Search them all','#9BB4E0'],['armakers','By maker',BRC.amk?fmt(BRC.amk)+' companies':'Every company','#C9A64C'],['argenres','By genre','Shooters, fighters, drivers','#8FBF93'],['areras','By era','Pong to today','#E07F5A'],['arseries','By series','Pac-Man, Street Fighter and more','#88A8D2']]);
const ARQUICK=D=>`<div class="brbar brtop"><a class="brbrowse" href="#arcade"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round" aria-hidden="true"><rect x="3.5" y="3.5" width="7" height="7" rx="1.6"/><rect x="13.5" y="3.5" width="7" height="7" rx="1.6"/><rect x="3.5" y="13.5" width="7" height="7" rx="1.6"/><rect x="13.5" y="13.5" width="7" height="7" rx="1.6"/></svg><b>Browse</b></a><div class="brgrp"><p class="brlab"><svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/></svg>Search</p><div class="brquick b5"><a href="#arcade-all" style="--mc:#9BB4E0"><b>All games</b><small>Search ${fmt(D.R.length)}</small></a><a href="#armakers" style="--mc:#C9A64C"><b>By maker</b><small>${fmt(D.makers.length)} companies</small></a><a href="#argenres" style="--mc:#8FBF93"><b>By genre</b><small>Shooters, fighters, drivers</small></a><a href="#areras" style="--mc:#E07F5A"><b>By era</b><small>Pong to today</small></a><a href="#arseries" style="--mc:#88A8D2"><b>By series</b><small>Pac-Man, Street Fighter and more</small></a></div></div></div>`;
const ARGRAILS=['starwars','pacman','dkong','tron','mspacman','galaga','dlair','outrun','robotron','tmnt','simpsons','pong'];
async function viewArcade(){
 const D=await arcData();BRC.arc=D.R.length;BRC.amk=D.makers.length;const grails=ARGRAILS.map(k=>D.byK.get(k)).filter(Boolean);
 app.innerHTML=`<div class="w"><p class="crumb"><a href="#home">Markets</a> / <a href="#m-items">Collectibles</a> / Arcade machines</p></div>
 <div class="w hero" style="padding-top:14px"><div>${ARQUICK(D).replace('class="brbrowse"','class="brbrowse on" aria-current="page"')}<h1>Arcade machines, every game.</h1><p class="lede">${fmt(D.R.length)} games from ${fmt(D.makers.length)} makers<span class="ldx">, from Pong to today's dedicated cabinets. Each game has its own market for original cabinets, conversions and boards, with condition as the filter. Big and heavy, so the board shows how far away each one is</span>.</p>
 </div><div class="heroart archero">${arcObj(D.byK.get('pacman')||D.R[0],true)}</div></div>
 ${bandToggle()}<div id="band"></div>
 <div class="w">${dealBar()}
 <section class="sec"><div class="sechd"><h2>Grails</h2><p class="small">The cabinets people hunt for</p></div><div class="fkshelf arshelf">${grails.map(arcCard).join('')}</div></section>
 <p class="note">Game titles, makers, years, screen orientation and players come from MAME's driver list (${esc(D.ver)}) and the progetto-SNAPS support files. Prices, people and distances are sample data.</p></div>`;
 mountBand({mk:'arcade-machines',titles:['Wanted near you','For sale near you'],market:arcBand,rated:arcRated,deliver:1});bindDeal('arcade');bindBand(()=>viewArcade());
}
async function viewArcAll(preset){
 const D=await arcData();BRC.arc=D.R.length;BRC.amk=D.makers.length;const f=st.ara=Object.assign({q:'',g:'all',mk:'all',era:'all',scr:'all',pl:'all',brd:'all',sort:'best',shown:100},st.ara||{});if(preset){Object.assign(f,{g:'all',mk:'all',era:'all',scr:'all',pl:'all',brd:'all',sort:'best'},preset,{shown:100})}
 const MKS=D.makers.filter(x=>x.c>=8).map(x=>x.n).sort((a,b)=>a.localeCompare(b,undefined,{sensitivity:'base'})),BRDS=[...new Set(D.R.map(m=>m.brd).filter(Boolean))].sort();
 const title=f.g!=='all'?f.g+' games':f.era!=='all'?f.era:'All games';
 app.innerHTML=`<div class="w"><p class="crumb"><a href="#arcade">Arcade machines</a> / ${esc(title)}</p>${arcLinks('arcade-all')}${BHEAD('arcade',esc(title),`Search ${fmt(D.R.length)} arcade games by name, maker, year or series. Pick one to open its market.`,BSRCH('araq','Name, maker or year, like galaga or capcom 1991',f.q,'Search arcade games'))}
 <div class="agbar nos ag3"><select id="arag" aria-label="Genre"><option value="all">All genres</option>${D.G.map(g=>`<option${f.g===g?' selected':''}>${esc(g)}</option>`).join('')}</select>
 <select id="aramk" aria-label="Maker"><option value="all">All makers</option>${MKS.map(n=>`<option${f.mk===n?' selected':''}>${esc(n)}</option>`).join('')}</select>
 <select id="araera" aria-label="Era"><option value="all">All eras</option>${AERAS.map(([e])=>`<option${f.era===e?' selected':''}>${esc(e)}</option>`).join('')}</select>
 <select id="arascr" aria-label="Screen"><option value="all">Any screen</option><option value="v"${f.scr==='v'?' selected':''}>Vertical screen</option><option value="h"${f.scr==='h'?' selected':''}>Horizontal screen</option></select>
 <select id="arapl" aria-label="Players"><option value="all">Any players</option><option value="1"${f.pl==='1'?' selected':''}>1 player</option><option value="2"${f.pl==='2'?' selected':''}>2 players</option><option value="3"${f.pl==='3'?' selected':''}>3 or more</option></select>
 <select id="arabrd" aria-label="Board"><option value="all">Any board</option>${BRDS.map(b=>`<option${f.brd===b?' selected':''}>${esc(b)}</option>`).join('')}</select>
 <select id="arasort" aria-label="Sort"><option value="best"${f.sort==='best'?' selected':''}>Best known first</option><option value="az"${f.sort==='az'?' selected':''}>A to Z</option><option value="new"${f.sort==='new'?' selected':''}>Newest first</option><option value="old"${f.sort==='old'?' selected':''}>Oldest first</option><option value="val"${f.sort==='val'?' selected':''}>Highest value</option></select></div>
 <div id="arares"></div></div>`;
 const DA=x=>String(x||'').normalize('NFD').replace(/[̀-ͯ]/g,'').toLowerCase();
 const draw=()=>{const W=DA(f.q).split(/\s+/).filter(Boolean);
  let L=D.R.filter(m=>(f.g==='all'||m.g===f.g)&&(f.mk==='all'||m.mf===f.mk)&&(f.era==='all'||aEra(m)===f.era)&&(f.scr==='all'||(f.scr==='v')===!!m.v)&&(f.pl==='all'||(f.pl==='3'?m.pl>=3:String(m.pl)===f.pl))&&(f.brd==='all'||m.brd===f.brd)&&(!W.length||W.every(w=>ARSRCH(m,DA).includes(w))));
  const by={best:(a,b)=>(b.b||0)-(a.b||0)||(AFAME[b.k]||0)-(AFAME[a.k]||0)||a.t.localeCompare(b.t),az:(a,b)=>a.t.replace(/^[^A-Za-z0-9]+/,'').localeCompare(b.t.replace(/^[^A-Za-z0-9]+/,'')),new:(a,b)=>(b.y||0)-(a.y||0)||a.t.localeCompare(b.t),old:(a,b)=>(a.y||9999)-(b.y||9999)||a.t.localeCompare(b.t),val:(a,b)=>arcFair(b)-arcFair(a)};L=[...L].sort(by[f.sort]||by.best);
  const CC=[{k:'t',l:'Game',v:m=>m.t},{k:'s',l:'Maker, year',v:m=>m.mf+' '+(m.y||'')},{k:'v',l:'Market',v:m=>arcMarket(m,ACW,0).fair,d:'d'}];L=colSort(L,f,CC);
  $('#arares').innerHTML=`<p class="small agn">${fmt(L.length)} game${L.length===1?'':'s'}${L.length>f.shown?`, showing ${fmt(f.shown)}`:''}</p>${L.length?`<div class="aglist arl">${colHead(CC,f)}${L.slice(0,f.shown).map(m=>`<a href="#arc-${m.k}" style="--mc:${arcColor(m)}"><b>${esc(m.t)}</b><span class="agc">${esc(m.mf)}${m.y?', '+(m.ys||m.y):''}${m.g?', '+esc(m.g.toLowerCase()):''}</span><span class="agy">${money(arcMarket(m,ACW,0).fair)}</span><span class="aggo">Market${CHEV}</span></a>`).join('')}</div>${L.length>f.shown?`<button type="button" class="btn ghost more" id="aramore">Show ${fmt(Math.min(100,L.length-f.shown))} more</button>`:''}`:'<p class="empty">Nothing matches. Try fewer words or clear a filter.</p>'}`;
  bindCols($('#arares'),f,CC,draw);const mo=$('#aramore');if(mo)mo.onclick=()=>{f.shown+=100;draw()}};
 const q=$('#araq');q.oninput=()=>{f.q=q.value;f.shown=100;draw()};
 [['arag','g'],['aramk','mk'],['araera','era'],['arascr','scr'],['arapl','pl'],['arabrd','brd'],['arasort','sort']].forEach(([id,k])=>{$('#'+id).onchange=e=>{f[k]=e.target.value;f.shown=100;draw()}});
 draw();
}
async function viewArcMakers(){
 const D=await arcData();BRC.arc=D.R.length;BRC.amk=D.makers.length;const L=D.makers.filter(x=>x.n!=='Unknown');
 const srt=st.amSort||'az';const card=x=>`<a class="mkcard" href="#armk-${slug(x.n)}" style="--gt:color-mix(in srgb,${ARCC[hash(x.n)%ARCC.length]} 16%,#121110);--mc:${ARCC[hash(x.n)%ARCC.length]}"><b>${esc(x.n)}</b><span class="small">${fmt(x.c)} game${x.c>1?'s':''}${x.y1?`, ${x.y0===x.y1?x.y0:x.y0+' to '+x.y1}`:''}</span></a>`;
 const draw=v=>azGrid(srt==='big'?L.slice(0,v?300:150):L,card,v,srt);
 app.innerHTML=`<div class="w"><p class="crumb"><a href="#arcade">Arcade machines</a> / By maker</p>${arcLinks('armakers')}${BHEAD('arcade','Makers',`${fmt(L.length)} companies, from Atari and Namco to Raw Thrills.`,'')}${BSRCH('amq','Find a maker','','Find a maker')}
 ${azSeg(srt)}<div id="amgrid">${draw('')}</div></div>`;bindAz();
 app.querySelectorAll('[data-azs]').forEach(b=>b.onclick=()=>{st.amSort=b.dataset.azs;viewArcMakers()});
 const i=$('#amq');i.oninput=()=>{$('#amgrid').innerHTML=draw(i.value.trim().toLowerCase());bindAz()};
}
async function viewArcMaker(s){
 const D=await arcData();const mk=D.makers.find(x=>slug(x.n)===s);if(!mk)return notFound();
 const L=[...mk.L].sort((a,b)=>(a.y||9999)-(b.y||9999)||a.t.localeCompare(b.t));
 const top=[...mk.L].sort((a,b)=>(AFAME[b.k]||0)-(AFAME[a.k]||0)||(b.b||0)-(a.b||0)).slice(0,8);
 app.innerHTML=`<div class="w"><p class="crumb"><a href="#arcade">Arcade machines</a> / <a href="#armakers">Makers</a> / ${esc(mk.n)}</p>${arcLinks('armakers')}${BHEAD('armakers',esc(mk.n),`${fmt(mk.c)} game${mk.c>1?'s':''}${mk.y1?`, made from ${mk.y0} to ${mk.y1}`:''}. Oldest first.`,'')}
 <section class="sec"><div class="sechd"><h2>Best known</h2></div><div class="fkshelf arshelf">${top.map(arcCard).join('')}</div></section>
 <div class="aglist arl">${L.map(m=>`<a href="#arc-${m.k}" style="--mc:${arcColor(m)}"><b>${esc(m.t)}</b><span class="agc">${m.y?(m.ys||m.y)+', ':''}${esc(m.g.toLowerCase())}</span><span class="agy">${money(arcMarket(m,ACW,0).fair)}</span><span class="aggo">Market${CHEV}</span></a>`).join('')}</div></div>`;
}
async function viewArcGenres(){
 const D=await arcData();const by={};D.R.forEach(m=>(by[m.g]=by[m.g]||[]).push(m));const G=Object.keys(by).sort((a,b)=>by[b].length-by[a].length);
 app.innerHTML=`<div class="w"><p class="crumb"><a href="#arcade">Arcade machines</a> / By genre</p>${arcLinks('argenres')}${BHEAD('arcade','Genres','Arcade games grouped by how they play, from shooters and fighters to drivers and quiz machines.','')}${BSRCH('agq','Search all arcade games','','Search arcade games')}
 <div class="eragrid gengrid">${G.map((g,ix)=>{const L=by[g];const top=[...L].sort((a,b)=>(AFAME[b.k]||0)-(AFAME[a.k]||0)||(b.b||0)-(a.b||0)).slice(0,5);const ys=L.map(m=>m.y).filter(Boolean),nm=new Set(L.map(m=>m.mf)).size;const c=ARCC[ix%ARCC.length];
  return `<section class="mgrp" style="--gt:color-mix(in srgb,${c} 18%,#121110);--mc:${c}"><div class="mgh"><h2>${esc(g)}</h2><span class="small">${fmt(L.length)} games</span></div><p class="erad">${ys.length?`${Math.min(...ys)} to ${Math.max(...ys)}, `:''}${fmt(nm)} maker${nm===1?'':'s'}</p>
  <div class="eratop">${top.map(m=>`<a href="#arc-${m.k}"><b>${esc(m.t)}</b><small>${esc(arcSub(m))}</small></a>`).join('')}</div>
  <a class="pbtn" href="#arcade-all" data-gog="${esc(g)}">Browse all ${fmt(L.length)}${CHEV}</a></section>`}).join('')}</div></div>`;
 app.querySelectorAll('[data-gog]').forEach(a=>a.onclick=()=>{st.ara={...(st.ara||{}),q:'',g:a.dataset.gog,mk:'all',era:'all',shown:100}});
 const q=$('#agq');if(q)q.onkeydown=e=>{if(e.key==='Enter'){e.preventDefault();st.ara={...(st.ara||{}),q:q.value,g:'all',era:'all',mk:'all',shown:100};NAV.h='arcade-all'}};
}
async function viewArcEras(){
 const D=await arcData();const by={};D.R.forEach(m=>{const e=aEra(m);if(e)(by[e]=by[e]||[]).push(m)});
 app.innerHTML=`<div class="w"><p class="crumb"><a href="#arcade">Arcade machines</a> / By era</p>${arcLinks('areras')}${BHEAD('arcade','Eras','How the arcade changed, from Pong’s logic boards to today’s dedicated cabinets. Open an era to browse its games.','')}${BSRCH('aeq','Search all arcade games','','Search arcade games')}
 <div class="eragrid">${AERAS.map(([e,d])=>{const L=by[e]||[];const top=[...L].sort((a,b)=>(AFAME[b.k]||0)-(AFAME[a.k]||0)||(b.b||0)-(a.b||0)).slice(0,5);const ys=L.map(m=>m.y).filter(Boolean);
  return `<section class="mgrp" style="--gt:color-mix(in srgb,${AERAC[e]} 20%,#121110);--mc:${AERAC[e]}"><div class="mgh"><h2>${esc(e)}</h2><span class="small">${fmt(L.length)} games${ys.length?`, ${Math.min(...ys)} to ${Math.max(...ys)}`:''}</span></div><p class="erad">${esc(d)}</p>
  <div class="eratop">${top.map(m=>`<a href="#arc-${m.k}"><b>${esc(m.t)}</b><small>${esc(arcSub(m))}</small></a>`).join('')}</div>
  <a class="pbtn" href="#arcade-all" data-goera="${esc(e)}">Browse all ${fmt(L.length)}${CHEV}</a></section>`}).join('')}</div></div>`;
 app.querySelectorAll('[data-goera]').forEach(a=>a.onclick=()=>{st.ara={...(st.ara||{}),q:'',era:a.dataset.goera,g:'all',mk:'all',shown:100}});
 const q=$('#aeq');if(q)q.onkeydown=e=>{if(e.key==='Enter'){e.preventDefault();st.ara={...(st.ara||{}),q:q.value,era:'all',g:'all',shown:100};NAV.h='arcade-all'}};
}
async function viewArcSeries(){
 const D=await arcData();const v=st.asQ||'';
 app.innerHTML=`<div class="w"><p class="crumb"><a href="#arcade">Arcade machines</a> / By series</p>${arcLinks('arseries')}${BHEAD('arcade','Series',`${fmt(D.series.length)} series with more than one game, A to Z. Open a letter to see them.`,'')}
 ${SLBAR('asq','Find a series, like pac-man',v)}<div id="asg"></div></div>`;
 const draw=()=>{const q=(st.asQ||'').toLowerCase().trim();const G=new Map();
  D.series.filter(x=>!q||x.n.toLowerCase().includes(q)||x.L.some(m=>m.t.toLowerCase().includes(q))).forEach(x=>{const k=/^[A-Za-z]/.test(x.n)?x.n[0].toUpperCase():'#';if(!G.has(k))G.set(k,[]);G.get(k).push(x)});
  const keys=[...G.keys()].sort((a,b)=>a==='#'?-1:b==='#'?1:a.localeCompare(b));
  setLists($('#asg'),$('#asqall'),'asOpen',keys.map(k=>({key:k,title:k==='#'?'0 to 9':k,sub:`${G.get(k).length} series`,items:G.get(k).flatMap(x=>{const L=[...x.L].sort((a,b)=>(a.y||9999)-(b.y||9999));return L.map(m=>({href:'#arc-'+m.k,n:m.t,meta:`${x.n}, ${arcSub(m)}`}))})})),!!q)};
 $('#asq').oninput=e=>{st.asQ=e.target.value;draw()};draw()}
async function viewArc(k){
 const D=await arcData();const m=D.byK.get(k);if(!m)return notFound();const CL=ACL;if(st.cond>=CL.length)st.cond=ACW;const eds=arcEds(m);if(st.ed>=eds.length)st.ed=0;
 const M=arcMarket(m,st.cond,st.ed),uph=userPhoto('arc'+k);
 const facts=[['Maker',m.co||m.mf],['Year',m.ys||(m.y?String(m.y):'')],['Genre',m.g+(m.sg?', '+m.sg:'')],['Players',m.pl?String(m.pl):''],['Screen',m.v?'Vertical':'Horizontal'],['Board',m.brd],['Series',m.se],['Era',aEra(m)],['Note',m.pr?'Prototype':m.ttl?'Discrete logic, no CPU':'']].filter(x=>x[1]);
 itemPage({cat:'arcade-machines',sub:arcSub(m),id:'arc'+k,crumb:`<a href="#arcade">Arcade machines</a> / <a href="#armk-${slug(m.mf)}">${esc(m.mf)}</a>`,art:uph?photoFig(uph,m.t,'Member photo'):arcObj(m,true),th:()=>arcObj(m),title:m.t,
  lede:`${esc(m.co||m.mf)}${m.y?', '+esc(m.ys||m.y):''}. ${esc(m.g)}${m.pl?`, ${m.pl} player${m.pl>1?'s':''}`:''}, ${m.v?'vertical':'horizontal'} screen.`,
  facts,rels:`<div class="rels"><span><b>MAME</b> ${esc(m.k)}${m.full?' ('+esc(m.full)+')':''}</span>${uph?'':photoChip({id:'arc'+k,title:m.t,sub:arcSub(m),kind:'arcade',href:'#arc-'+k})}</div>`,
  CL,condLabel:(eds.length>1?eds[st.ed]+', ':'')+CL[st.cond],eds,edName:'Format',M,Rr:arcRatings(m),tc:arcColor(m),thumbKind:'arc',kindLabel:'Arcade machines',aboutLabel:'game',
  note:'Title, maker, year, genre and players come from MAME’s driver list and the progetto-SNAPS support files. Prices, people, distances and comments are sample data.',rerender:()=>viewArc(k)});bindPhotoChip();
}
async function openArcFinder(side,then,opts){
 const box=$('#intm');const D=await arcData();const verb={want:'you want',sell:'you have',like:'you want to review',dislike:'you want to review',own:'you own'}[side];
 const DA=x=>String(x||'').normalize('NFD').replace(/[̀-ͯ]/g,'').toLowerCase();
 box.innerHTML=`<div class="sheet post find" role="dialog" aria-modal="true" aria-labelledby="fd-h"><div class="sheethd"><h2 id="fd-h">Find the arcade game ${verb}</h2><button type="button" class="x" data-close="1" aria-label="Close">×</button></div>
 <p class="small">Search ${fmt(D.R.length)} arcade games by name, maker or year, like "galaga" or "capcom 1991".</p>${BSRCH('fdq','Name, maker or year','','Search arcade games')}<div class="fdres" id="fdres" role="list"></div>
 <div class="fdadd"><button type="button" class="fclear" data-gen="1"${opts&&opts.noGen?' hidden':''}>Or post it in the arcade category without picking a game</button></div></div>`;
 const res=box.querySelector('#fdres'),q=box.querySelector('#fdq');
 const show=()=>{const v=DA(q.value.trim());const W=v.split(/\s+/).filter(Boolean);
  let L=W.length?D.R.filter(m=>W.every(w=>ARSRCH(m,DA).includes(w))):D.R.filter(m=>AFAME[m.k]).sort((a,b)=>AFAME[b.k]-AFAME[a.k]).slice(0,10);
  if(W.length){const sc=m=>W.reduce((t,w)=>t+(DA(m.t)===w?6:DA(m.t).startsWith(w)?3:DA(m.t).split(/[^a-z0-9]+/).includes(w)?2:0),0)+((m.b||0)/50)+(AFAME[m.k]?2:0);L.forEach(m=>m._sc=sc(m));L=[...L].sort((a,b)=>b._sc-a._sc)}
  L=L.slice(0,30);
  res.innerHTML=(W.length?'':'<p class="plab">Popular</p>')+(L.length?L.map(m=>`<button type="button" role="listitem" data-ark="${esc(m.k)}"><b>${esc(m.t)}</b><span>${esc(arcSub(m))}, ${esc(m.g.toLowerCase())}</span>${CHEV}</button>`).join(''):'<p class="small">Nothing matches. Try fewer words.</p>');
  res.querySelectorAll('[data-ark]').forEach(b=>b.onclick=()=>then(arcCtx(D.byK.get(b.dataset.ark))))};
 q.oninput=show;show();box.hidden=false;q.focus();
 box.querySelectorAll('[data-close]').forEach(b=>b.onclick=()=>{box.hidden=true});box.onclick=ev=>{if(ev.target===box)box.hidden=true};
 box.querySelector('[data-gen]').onclick=()=>{if(side==='like'||side==='dislike')openRate({side,cat:'arcade-machines'});else openPost({side:side==='want'?'bid':'sell',cat:'arcade-machines'})};
}
/* Admin → Market images → Arcade: every game with its drawn cabinet and its real picture (flyer, else title screen) */
const ARC_K={f:['Flyer','ok'],s:['Title screen','chk']};
function admArcReal(k,a){if(!a)return `<div class="admnone"><span>No real image yet</span></div>`;
 const b=window.CK_IMG&&CK_IMG.base;return b?`<img src="${esc(b)}/arcade/${esc(k)}.webp" alt="" loading="lazy"${a[0]==='s'?' style="image-rendering:pixelated"':''} onerror="this.replaceWith(Object.assign(document.createElement('div'),{className:'admnone',innerHTML:'<span>Not found at the hosted address</span>'}))">`:`<div class="admnone stored"><span>Stored, not hosted yet</span></div>`}
async function viewAdminArcade(){
 const SA=st.adm||(st.adm={}),A=SA.arc||(SA.arc={q:'',g:'all',f:'all',n:60});
 const [D,ART]=await Promise.all([arcData(),load('data/art/arcade.json').catch(()=>({}))]);IMGART.arcade=IMGART.arcade||ART;
 const stat=m=>{const a=ART[m.k];return a?(a[0]==='s'?'s':'real'):'n'};
 const cnt={all:D.R.length,real:0,s:0,n:0};D.R.forEach(m=>{const s=stat(m);if(s==='n')cnt.n++;else{cnt.real++;if(s==='s')cnt.s++}});
 const pct=x=>Math.round(x*100/(cnt.all||1));
 app.innerHTML=`<div class="w adm"><p class="crumb"><a href="#me">Profile</a> / <a href="#admin" data-goadm="catalog">Admin console</a> / <a href="#admin-images">Market images</a> / Arcade</p>${admNav('images')}
 <h1>Images: Arcade machines</h1>
 <p class="lede">Every game with its two pictures: the drawn cabinet, made by the app from the game's facts and the real picture's colours, and the real picture. The real picture is the original sales flyer where there is one, otherwise the game's title screen.</p>
 <div class="admstats"><div><b>${fmt(cnt.all)}</b><span>games</span></div><div><b>${fmt(cnt.real)}</b><span>with a real picture (${pct(cnt.real)}%)</span></div><div><b>${fmt(cnt.s)}</b><span>title screen only, no flyer</span></div><div><b>${fmt(cnt.n)}</b><span>missing a real picture (${pct(cnt.n)}%)</span></div></div>
 <div class="admbar">${BSRCH('admq','Find a game',A.q,'Find a game')}
  <select id="admpk" aria-label="Genre"><option value="all">All genres</option>${D.G.map(g=>`<option${A.g===g?' selected':''}>${esc(g)}</option>`).join('')}</select>
  <div class="admf" role="group" aria-label="Show">${[['all','All'],['real','Has real picture'],['s','Title screen only'],['n','Missing real picture']].map(([k,l])=>`<button type="button" data-af="${k}" aria-pressed="${A.f===k}" class="${A.f===k?'on':''}">${l}</button>`).join('')}</div>
  <button type="button" class="pbtn sm" id="admcsv">Download this list (CSV)</button></div>
 <p class="small" id="admcount"></p><div class="admlist arcl" id="admlist"></div><div class="admmore" id="admmore"></div>
 <p class="small admnote">${window.CK_IMG&&CK_IMG.base?`Real images load from ${esc(CK_IMG.base)}.`:'Real pictures are stored with the project but not hosted yet, so this page shows where each one is. After hosting, real pictures appear here.'} Flyers and title screens come from the libretro-thumbnails MAME collection.</p></div>`;
 const pick=()=>{const q=A.q.trim().toLowerCase();return D.R.filter(m=>(A.g==='all'||m.g===A.g)&&(!q||m.t.toLowerCase().includes(q)||m.mf.toLowerCase().includes(q)||m.k===q)&&(A.f==='all'||(A.f==='real'?stat(m)!=='n':stat(m)===A.f)))};
 const draw=()=>{const L=pick();$('#admcount').textContent=`${fmt(L.length)} game${L.length===1?'':'s'}`;
  $('#admlist').innerHTML=L.length?L.slice(0,A.n).map(m=>{const a=ART[m.k],k=a?ARC_K[a[0]]:['No real picture','none'];
   return `<div class="admrow"><div class="admpics"><figure><div class="admdrw">${arcDraw(m)}</div><figcaption>Drawn</figcaption></figure><figure>${admArcReal(m.k,a)}<figcaption>Real</figcaption></figure></div>
   <div class="admtx"><a href="#arc-${m.k}"><b>${esc(m.t)}</b></a><span>${esc(arcSub(m))} · MAME ${esc(m.k)}</span><i class="admtag ${k[1]}">${k[0]}</i></div></div>`}).join(''):'<p class="empty">No games match.</p>';
  $('#admmore').innerHTML=L.length>A.n?`<button type="button" class="pbtn" id="admmorebtn">Show more (${fmt(L.length-A.n)} left)</button>`:'';
  const mb=$('#admmorebtn');if(mb)mb.onclick=()=>{A.n+=120;draw()}};
 const re=()=>{A.n=60;draw()};
 let t;$('#admq').oninput=e=>{A.q=e.target.value;clearTimeout(t);t=setTimeout(re,200)};
 $('#admpk').onchange=e=>{A.g=e.target.value;re()};
 document.querySelectorAll('[data-af]').forEach(b=>b.onclick=()=>{A.f=b.dataset.af;document.querySelectorAll('[data-af]').forEach(x=>{const on=x===b;x.classList.toggle('on',on);x.setAttribute('aria-pressed',on)});re()});
 $('#admcsv').onclick=()=>{const L=pick(),qq=v=>'"'+String(v).replace(/"/g,'""')+'"';
  admCsv('arcade-images-'+(A.f==='all'?'all':A.f==='n'?'missing':A.f==='s'?'title-screen-only':'real')+'.csv',[['MAME set','Game','Maker','Year','Genre','Real picture','Source file','Upload path','App route'].join(',')].concat(L.map(m=>{const a=ART[m.k];return [m.k,qq(m.t),qq(m.mf),m.y||'',qq(m.g),qq(a?ARC_K[a[0]][0]:'Missing'),qq(a?a[5]:''),qq(a?'arcade/'+m.k+'.webp':''),qq('#arc-'+m.k)].join(',')})))};
 draw()}
