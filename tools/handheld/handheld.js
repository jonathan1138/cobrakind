/* ---------- Handheld electronic games (JD, Dec 22): every dedicated handheld and tabletop game, one market per game ----------
   Data: data/handheld.json, built by tools/handheld/build.py from MAME's handheld driver source (src/mame/handheld: year,
   maker, title, display type, model number from each driver's notes) and progetto-SNAPS catver.ini. Games only: Game & Watch,
   Tiger LCD, Mattel and Coleco LED sports, VFD tabletops, Simon-style games, electronic board games, LCD game watches.
   Virtual pets, toy gadgets and learning toys are held back for their own market (tools/handheld/handheld_other.json).
   Routes: #handheld (home), #handheld-all, #hhmakers, #hhmk-<maker>, #hhgenres, #hheras, #hhseries, #hh-<set>.
   Refs (baskets, watchlist): hh:<set>. Item id: 'hh'+<set>. Conditions HCL (no editions). Pictures: generic device (hhObjD),
   drawn device (hhDraw: the game's own shape, screen and buttons) and the real picture (libretro-thumbnails
   Handheld_Electronic_Game front scans, hosted at <CK_IMG.base>/handheld/<set>.webp). Reuses arcade's card/list CSS. */
LIVE['handheld-electronic-games']='handheld';
const HCL=['Sealed','Complete in box','Loose, working','Loose, needs work','For parts'],HCM=[2.6,1.6,1,.5,.22],HCW=2;
const HERAS=[['LED and lamps','The first handhelds, red LEDs and blinking lamps, to 1979',0,1979],['LCD boom','Game & Watch, VFD tabletops and pocket LCDs, 1980 to 1985',1980,1985],['Licensed LCD','Tiger and Konami movie and arcade tie-ins, 1986 to 1999',1986,1999],['Reissues','Mini replicas and new handhelds, 2000 on',2000,9999]];
const hEra=m=>!m.y?'':(HERAS.find(e=>m.y>=e[2]&&m.y<=e[3])||HERAS[3])[0];
const HERAC={'LED and lamps':'#B5574A','LCD boom':'#8A9A6E','Licensed LCD':'#6F93B8','Reissues':'#9B8E7A'};
const HHCC=['#C9A64C','#6F93B8','#B57B6F','#6FA78A','#88A8D2','#B5A46F','#6FA5AD','#C27A3E','#7E9E4E','#5E6FB0'];
const hhColor=m=>HHCC[hash(m.mf)%HHCC.length];
const HFORM=['Handheld','Tabletop','Game watch'];
const hhDisp=m=>m.disp==='LCD'?'LCD screen':m.disp==='VFD'?'VFD screen':m.disp==='LED'?'LED display':'';
/* well-known games: fair value for a loose working one (sample prices, set by hand so the famous ones read true) */
const HFAME={gnw_ball:260,gnw_fires:180,gnw_flagman:200,gnw_vermin:170,gnw_judge:190,gnw_manholeg:170,gnw_helmet:140,gnw_lion:150,gnw_octopus:150,gnw_pchute:130,
 gnw_chef:120,gnw_mmouse:120,gnw_egg:150,gnw_fire:110,gnw_tbridge:120,gnw_fireatk:130,gnw_stennis:150,gnw_opanic:110,gnw_dkong:140,gnw_mickdon:110,gnw_ghouse:110,
 gnw_dkjr:120,gnw_dkong2:120,gnw_mario:130,gnw_lboat:150,gnw_pinball:130,gnw_mariocm:110,gnw_mariocmt:260,gnw_snoopyp:220,gnw_popeyep:240,gnw_dkjrp:230,gnw_mbaway:230,
 gnw_mmousep:220,gnw_dkcirc:240,gnw_zelda:190,gnw_smb:90,gnw_climber:110,gnw_bfight:110,gnw_squish:120,gnw_bsweep:120,gnw_sbuster:110,gnw_gcliff:150,gnw_mariotj:140,
 gnw_boxing:120,gnw_dkhockey:140,gnw_dkong3:150,gnw_tfish:150,gnw_rshower:150,gnw_bjack:180,gnw_cgrab:130,gnw_ssparky:130,
 cpacman:190,cmspacmn:200,cdkong:180,cgalaxn:170,cfrogger:190,alnattck:110,h2hfootb:60,h2hbaskb:55,h2hbaseb:70,h2hhockey:60,cqback:50,amaztron:90,
 mfootb:60,mfootb2:55,mbaseb:45,mbaskb:45,mhockey:40,msoccer:40,autorace:80,misatk:55,msthawk:70,mdndclab:120,
 simon:35,bigtrak:120,comp4:45,mbdtower:180,bship:40,mmerlin:70,lostreas:60,stopthief:70,splitsec:40,bankshot:45,cnsector:110,pbqbert:120,pbmastm:30,
 tmpacman:130,tmtron:170,tmscramb:120,tcaveman:110,tccombat:90,kingman:100,bombman:100,alnchase:110,
 egalaxn2:130,epacman2:120,estargte:150,efootb4:90,ebball:45,ebball2:45,ebball3:50,einvader:60,esbattle:55,ebknight:80,
 galaxy2:120,astrocmd:110,edracula:100,efball:60,einspace:90,bbtime:140,bcclimbr:130,bpengo:110,bgalaxn:90,machiman:90,packmon:100,
 gckong:120,gdefender:130,gdigdug:140,gscobra:120,ginv1000:110,ghalien:100,gjungler:110,
 kgradius:45,kblades:35,kdribble:35,ktopgun:40,kst25:40,kbucky:45,kskatedie:35,kgarfld:35,knfl:30,kbottom9:30,kchqflag:30,knascar:30,
 tsonic2:35,tddragon2:30,tsf2010:28,tsjam:30,tskelwarr:28,rztoshden:25,dxfootb:35};
const HBASE=m=>m.disp==='VFD'?(m.form===1?110:80):m.disp==='LED'?(m.y&&m.y<=1979?45:38):/^gnw_/.test(m.k)?110:m.y>=2000?14:m.mf==='Tiger Electronics'?22:m.mf==='Konami'?28:m.mf==='Elektronika'?32:30;
function hhFair(m){if(m._f!=null)return m._f;const R=rng('hhf'+m.k);let v=HFAME[m.k]||HFAME[m.par];
 if(!v){v=HBASE(m)*(.75+R()*.6);if(m.form===1)v*=1.25;if(m.pr)v*=2.2}
 return m._f=Math.max(6,v)}
function hhMarket(m,ci){ci=Math.min(Math.max(0,ci),HCL.length-1);const R=rng('hhm'+m.k+'-'+ci);const fair=hhFair(m)*HCM[ci];
 const tags=['collector','retro handheld fan','reseller','completist','new member'];const P=shop=>{const x=person(R,tags,shop,HSHOPS);x.dl=R()<.25;return x};
 const nw=2+Math.floor(R()*3),nk=1+Math.floor(R()*3);
 const wants=[...Array(nw)].map(()=>({p:fair*(.66+R()*.26),d:3+Math.floor(R()*160),...P('buy list')})).sort((a,b)=>b.p-a.p);
 const wmax=wants[0].p;const offers=[...Array(nk)].map(()=>{let p=fair*(.92+R()*.42);if(p<=wmax)p=wmax*(1.04+R()*.08);return {p,d:3+Math.floor(R()*160),...P('store')}}).sort((a,b)=>a.p-b.p);
 const days=['Dec 18','Dec 9','Nov 27','Nov 12','Oct 30'];const prints=[0,1,2].map(k=>({p:fair*(.86+R()*.24),w:days[k+Math.floor(R()*2)],d:4+Math.floor(R()*140)}));
 const r=x=>x>100?Math.round(x/5)*5:Math.max(1,Math.round(x));[...wants,...offers,...prints].forEach(o=>o.p=r(o.p));
 const bw=wants[0].p;offers.forEach(o=>{if(o.p<=bw)o.p=bw+(bw>100?5:1)});
 return {fair:r(fair),wants,offers,prints,sales:1+Math.floor(R()*14)}}
const HSHOPS=[['Pocket Pixel Retro','PP'],['LCD Lounge','LC'],['Batteries Not Included MKE','BN']];
const HLIKES=['Still plays great after all these years.','The sounds take me right back.','Fits in a pocket, perfect for a quick game.','The box art alone is worth it.','Simple, but I keep coming back to it.','A real piece of game history.','Easy to find working ones.','The screen is crisp and clear.'];
const HDISLIKES=['Battery doors and contacts corrode, check before you buy.','Screens fade or bleed with age.','Boxed copies cost a lot more.','Buttons get sticky on used ones.','Gets repetitive after a while.','Reproduction boxes are around, check what you buy.'];
function hhRatings(m){const R=rng('hhr'+m.k),fm=!!HFAME[m.k],like=fm?84+Math.floor(R()*13):56+Math.floor(R()*34),n=(fm?80:6)+Math.floor(R()*(fm?360:110));
 const tags=['owns it','owns 2','played it','collector','grew up with it'],TG=RATE_TAGS['handheld-electronic-games']||RATE_TAGS._,[P,Q]=revSplit(like,n);
 return {like,n,likes:pickMore(HLIKES,P,R,TG.like).map((t,k)=>({p:Math.round(n*.2/(k+1)),t,...person(R,tags)})).sort((a,b)=>b.p-a.p),dis:pickMore(HDISLIKES,Q,R,TG.dis).map((t,k)=>({p:Math.round(n*.08/(k+1))+1,t,...person(R,tags)})).sort((a,b)=>b.p-a.p),good:40+Math.floor(R()*45)}}
const hhSub=m=>[m.mf,m.y?String(m.ys||m.y):''].filter(Boolean).join(' ');
async function hhData(){if(hhData.c)return hhData.c;const D=await load('data/handheld.json');
 const R=D.r.map((r,i)=>({i,k:r[0],t:r[1],mf:D.m[r[2]],y:r[3],ys:r[4]||'',form:r[5],disp:r[6],g:D.g[r[7]],se:r[8]>=0?D.s[r[8]]:'',model:r[9],pr:r[10]&1,nw:r[10]&2?1:0,full:r[11],par:r[12],aka:r[13]}));
 const MK=new Map();R.forEach(m=>{let x=MK.get(m.mf);if(!x)MK.set(m.mf,x={n:m.mf,c:0,y0:9999,y1:0,L:[]});x.c++;x.L.push(m);if(m.y){x.y0=Math.min(x.y0,m.y);x.y1=Math.max(x.y1,m.y)}});
 const makers=[...MK.values()].sort((a,b)=>b.c-a.c);makers.forEach(x=>{if(x.y0===9999)x.y0=0});
 const SE=new Map();R.forEach(m=>{if(!m.se)return;let x=SE.get(m.se);if(!x)SE.set(m.se,x={n:m.se,L:[]});x.L.push(m)});
 return hhData.c={R,byK:new Map(R.map(m=>[m.k,m])),makers,series:[...SE.values()].filter(x=>x.L.length>1).sort((a,b)=>a.n.localeCompare(b.n)),G:D.g,src:D.src,ver:D.v}}
/* ---- pictures ----
   One drawing for every device, in a 100 x 136 frame like the arcade cabinets (so arcade's card and list styles fit):
   Game & Watch style (landscape, metal face plate, two buttons), pocket LCD (portrait, title band, pad and buttons), LED and
   VFD handhelds (dark screen with red LEDs or cyan/pink VFD glow), tabletop mini-arcade (small cabinet), game watch, and a
   Simon-style disc for the round memory games. Generic = the same shape in plain maker colours; Drawn = the game's own colours
   and screen. */
const hhPal=m=>{const [q0,q1,q2]=dpal(m.t+m.mf);return {a:q0,b:q1,c:q2}};
const hhLcdFigs=(x,y,w,h,seed,ink)=>{const R=rng('hhs'+seed);let s='';const n=3+Math.floor(R()*3);
 for(let i=0;i<n;i++){const fx=x+4+R()*(w-12),fy=y+4+R()*(h-12),fs=3+R()*4;s+=`<g fill="${ink}" opacity="${(.55+R()*.4).toFixed(2)}"><circle cx="${(fx+fs/2).toFixed(1)}" cy="${fy.toFixed(1)}" r="${(fs/3.2).toFixed(1)}"/><rect x="${fx.toFixed(1)}" y="${(fy+fs/3).toFixed(1)}" width="${fs.toFixed(1)}" height="${(fs*.9).toFixed(1)}" rx="${(fs/4).toFixed(1)}"/></g>`}
 s+=`<text x="${x+w-3}" y="${y+6}" text-anchor="end" font-family="'Press Start 2P',monospace" font-size="2.6" fill="${ink}" opacity=".75">12:00</text>`;return s};
const hhDots=(x,y,w,h,seed,cols)=>{const R=rng('hhd'+seed);let s='';const cx=Math.floor(w/5),cy=Math.floor(h/5);
 for(let i=0;i<cx;i++)for(let j=0;j<cy;j++){if(R()<.18){const c=cols[Math.floor(R()*cols.length)];s+=`<rect x="${(x+2+i*5).toFixed(1)}" y="${(y+2+j*5).toFixed(1)}" width="${R()<.5?2.6:1.6}" height="1.6" rx=".6" fill="${c}"/>`}}return s};
const hhTxt=(x,y,t,fs,col,max)=>`<text x="${x}" y="${y}" text-anchor="middle" font-family="Inter,sans-serif" font-weight="800" font-size="${fs}" fill="${col}"${String(t).length*fs*.6>max?` textLength="${max}" lengthAdjust="spacingAndGlyphs"`:''}>${esc(String(t))}</text>`;
const hhShort=t=>String(t).replace(/^Game & Watch: /,'').replace(/^Micro Vs\. System: /,'').replace(/\s*\(.*\)$/,'').slice(0,28);
function hhShape(m,o){ // o.body, o.trim, o.plain, o.id
 const k=m.k,t=hhShort(m.t),P=o.plain?null:hhPal(m),body=o.body,trim=o.trim,ink='#2E3A2A',id=o.id;
 const sh=`<ellipse cx="50" cy="128" rx="40" ry="2" fill="#000" opacity=".35"/>`;
 /* Simon and other round memory games */
 if(/^(simon|ssimon|psimon|mmerlin)$/.test(k)||/simon/i.test(m.t)){const C=['#3DAE6B','#E0463A','#E9C46A','#3D7BD9'];
  return `${sh}<circle cx="50" cy="66" r="38" fill="#1A1B20"/>${C.map((c,j)=>`<path d="M50 66 L${50+36*Math.cos((j*90-90)*Math.PI/180)} ${66+36*Math.sin((j*90-90)*Math.PI/180)} A36 36 0 0 1 ${50+36*Math.cos((j*90)*Math.PI/180)} ${66+36*Math.sin((j*90)*Math.PI/180)}Z" fill="${o.plain?gbMix(c,'#1A1B20',.35):c}" stroke="#1A1B20" stroke-width="2.4"/>`).join('')}<circle cx="50" cy="66" r="13" fill="#1A1B20"/>${hhTxt(50,68,t.toUpperCase(),3.6,'#F6F3EA',22)}`}
 /* game watch */
 if(m.form===2){return `${sh}<rect x="38" y="6" width="24" height="124" rx="6" fill="${trim}"/><rect x="24" y="38" width="52" height="58" rx="12" fill="${body}" stroke="#0B0C10" stroke-width=".8"/><rect x="31" y="47" width="38" height="30" rx="3" fill="#B9C3A4"/>${o.plain?'':hhLcdFigs(31,47,38,30,k,ink)}${hhTxt(50,88,t,3.4,'#F6F3EA',40)}<circle cx="78" cy="56" r="2" fill="${trim}"/><circle cx="78" cy="78" r="2" fill="${trim}"/>`}
 /* tabletop mini-arcade */
 if(m.form===1){const scr=m.disp==='LCD'?`<rect x="30" y="38" width="40" height="34" fill="#B9C3A4"/>${o.plain?'':hhLcdFigs(30,38,40,34,k,ink)}`:`<rect x="30" y="38" width="40" height="34" fill="#07080C"/>${o.plain?'':hhDots(30,38,40,34,k,['#7FE8FF','#FF7AB0','#FFE27A','#8AF08A'])}`;
  return `${sh}<path d="M24 12 H76 L80 118 H20 Z" fill="${body}" stroke="#0B0C10" stroke-width=".8"/><rect x="26" y="14" width="48" height="16" rx="1.4" fill="${trim}"/>${hhTxt(50,25,t,5.2,'#17181B',44)}
  <rect x="27" y="35" width="46" height="40" rx="3" fill="#0B0C10"/>${scr}<path d="M22 80 H78 L80 92 H20Z" fill="${gbMix(body,'#0B0C10',.35)}"/><circle cx="36" cy="86" r="3.2" fill="#17181B"/><circle cx="36" cy="84.4" r="2.2" fill="#E0463A"/><circle cx="62" cy="86" r="2.4" fill="#F6F3EA"/><circle cx="69" cy="86" r="2.4" fill="#F6F3EA"/>
  <text x="50" y="110" text-anchor="middle" font-family="Inter,sans-serif" font-size="3.4" font-weight="800" fill="#C9CBD1" letter-spacing=".5">${esc(m.mf.toUpperCase().slice(0,24))}</text>`}
 /* Game & Watch style: landscape, face plate, two big buttons */
 if(/^gnw_/.test(k)&&!/^gnw_(dkong|dkong2|mario|lboat|opanic|ghouse|mickdon|gcliff|zelda|smb|sbuster|bsweep|squish|climber|bfight|tfish|rshower|dkcirc|dkjrp|mbaway|mmousep|snoopyp|popeyep|boxing|dkhockey|dkong3)$/.test(k)||(m.disp==='LCD'&&m.se==='Elektronika')){
  return `${sh}<rect x="6" y="38" width="88" height="58" rx="4" fill="${body}" stroke="#0B0C10" stroke-width=".8"/><rect x="10" y="42" width="80" height="50" rx="2.4" fill="${trim}"/>
  <rect x="26" y="47" width="48" height="36" rx="2" fill="#0B0C10"/><rect x="28" y="49" width="44" height="32" fill="#B9C3A4"/>${o.plain?'':hhLcdFigs(28,49,44,32,k,ink)}
  <circle cx="17" cy="80" r="4.4" fill="#17181B"/><circle cx="17" cy="79" r="3.6" fill="#D2403A"/><circle cx="83" cy="80" r="4.4" fill="#17181B"/><circle cx="83" cy="79" r="3.6" fill="#D2403A"/>
  ${[0,1,2].map(j=>`<rect x="78" y="${49+j*5}" width="8" height="2.6" rx="1.3" fill="#9A9DA4"/>`).join('')}${hhTxt(50,90,t,3.4,'#2A2C31',44)}
  <text x="17" y="51" text-anchor="middle" font-family="Inter,sans-serif" font-size="2.6" font-weight="800" fill="#2A2C31">${esc(m.se==='Game & Watch'?'GAME&WATCH':m.mf.toUpperCase().slice(0,10))}</text>`}
 /* dual-screen clamshell (Game & Watch Multi Screen and friends) */
 if(/^gnw_(dkong|dkong2|mario|lboat|opanic|ghouse|mickdon|gcliff|zelda|sbuster|bsweep|squish|climber|bfight|tfish|rshower)$/.test(k)){
  return `${sh}<rect x="14" y="8" width="72" height="56" rx="3" fill="${body}" stroke="#0B0C10" stroke-width=".8"/><rect x="24" y="14" width="52" height="40" rx="2" fill="#0B0C10"/><rect x="26" y="16" width="48" height="36" fill="#B9C3A4"/>${o.plain?'':hhLcdFigs(26,16,48,36,k+'u',ink)}
  <rect x="14" y="66" width="72" height="56" rx="3" fill="${body}" stroke="#0B0C10" stroke-width=".8"/><rect x="24" y="70" width="52" height="38" rx="2" fill="#0B0C10"/><rect x="26" y="72" width="48" height="34" fill="#B9C3A4"/>${o.plain?'':hhLcdFigs(26,72,48,34,k+'d',ink)}
  <path d="M17 88h6v-3h3v6h-3v3h-6v-3h-3v-6h3z" fill="#17181B" transform="translate(-3 2)"/><circle cx="81" cy="92" r="3.6" fill="#D2403A" stroke="#17181B" stroke-width=".8"/>${hhTxt(50,118,t,3.4,'#2A2C31',60)}`}
 /* tall pocket LCD (Tiger, Konami, Panorama Game & Watch...) */
 if(m.disp==='LCD'){const dark=o.plain?gbMix(body,'#0B0C10',.25):gbMix(P.b,'#0B0C10',.2);
  return `${sh}<rect x="18" y="6" width="64" height="118" rx="7" fill="${body}" stroke="#0B0C10" stroke-width=".8"/><rect x="22" y="10" width="56" height="18" rx="3" fill="${dark}"/>${hhTxt(50,22,t,5.2,'#F6F3EA',52)}
  <rect x="24" y="32" width="52" height="42" rx="3" fill="#0B0C10"/><rect x="26" y="34" width="48" height="38" fill="#B9C3A4"/>${o.plain?'':hhLcdFigs(26,34,48,38,k,ink)}
  <path d="M32 88h6v-5h5v6h-5v5h-5v-5h-6v-6h5z" fill="#17181B" transform="translate(-2 2)"/><circle cx="62" cy="94" r="4" fill="${trim}" stroke="#17181B" stroke-width=".8"/><circle cx="71" cy="87" r="4" fill="${trim}" stroke="#17181B" stroke-width=".8"/>
  ${[0,1,2,3].map(j=>`<rect x="${31+j*10}" y="108" width="7" height="2.4" rx="1.2" fill="#5B5E66"/>`).join('')}<text x="50" y="119" text-anchor="middle" font-family="Inter,sans-serif" font-size="2.8" font-weight="800" fill="#C9CBD1" letter-spacing=".4">${esc(m.mf.toUpperCase().slice(0,22))}</text>`}
 /* LED and VFD handhelds (Mattel football, Entex, Coleco) and unknown */
 const vfd=m.disp==='VFD',cols=vfd?['#7FE8FF','#FF7AB0','#FFE27A','#8AF08A']:['#FF3B30','#FF5A4F'];
 return `${sh}<path d="M22 6 H78 Q86 6 86 16 V112 Q86 124 74 124 H26 Q14 124 14 112 V16 Q14 6 22 6Z" fill="${body}" stroke="#0B0C10" stroke-width=".8"/><rect x="20" y="10" width="60" height="16" rx="2.4" fill="${trim}"/>${hhTxt(50,21.4,t,5,'#17181B',56)}
 <rect x="22" y="30" width="56" height="44" rx="3" fill="#07080C"/>${o.plain?'':hhDots(22,30,56,44,k,cols)}<rect x="22" y="30" width="56" height="44" rx="3" fill="#fff" opacity=".04"/>
 ${[0,1,2,3].map(j=>`<rect x="${26+j*13}" y="84" width="9" height="9" rx="2" fill="${j===3?'#E0463A':'#2A2C31'}" stroke="#0B0C10" stroke-width=".5"/>`).join('')}
 <circle cx="36" cy="104" r="4.4" fill="#2A2C31" stroke="#0B0C10" stroke-width=".5"/><circle cx="64" cy="104" r="4.4" fill="#2A2C31" stroke="#0B0C10" stroke-width=".5"/><text x="50" y="119" text-anchor="middle" font-family="Inter,sans-serif" font-size="2.8" font-weight="800" fill="${gbMix(body,'#F6F3EA',.7)}" letter-spacing=".4">${esc(m.mf.toUpperCase().slice(0,22))}</text>`}
/* Generic: one plain device in the maker's colour */
function hhObjD(m,big){const c=hhColor(m),id='hg'+(++arcObjD.n);
 const svg=`<svg viewBox="0 0 100 136" aria-hidden="true">${hhShape(m,{id,plain:true,body:`color-mix(in srgb,${c} 40%,#2A2C31)`,trim:`color-mix(in srgb,${c} 70%,#F6F3EA)`})}</svg>`;
 return `<div class="arob hhob${big?' big':''}" style="--mc:${c}" role="img" aria-label="${esc(m.t)}, ${esc(hhSub(m))} handheld game">${svg}</div>`}
/* Drawn: the game's own device in its own colours, with its screen lit */
function hhDraw(m){const id='hd'+(++arcObjD.n),P=hhPal(m),gw=/^gnw_/.test(m.k);
 const body=gw?['#9AA0A8','#B08A52','#C9CED6','#7A2E2E','#2F4E8C','#D9A43A'][hash(m.k)%6]:gbMix(P.a,'#1A1B20',.35),trim=gw?'#DCDFE3':gbMix(P.c,'#F6F3EA',.35);
 return `<svg class="gbox" viewBox="0 0 100 136" role="img" aria-label="${esc(m.t)} (drawn)"><rect width="100" height="136" fill="#141311"/>${hhShape(m,{id,body,trim})}</svg>`}
function hhObj(m,big){const f=artReady('handheld'),A=IMGART.handheld,a=A&&A[m.k];return artTag(imgShow(hhObjD(m,big),'handheld',()=>hhDraw(m),a&&imgBase()?`${imgBase()}/handheld/${m.k}.webp`:null,a?'libretro':null),f,()=>hhObj(m,big))}
const hhCard=m=>`<a class="fkcard arcardl" href="#hh-${m.k}" aria-label="${esc(m.t)}, ${esc(hhSub(m))}">${hhObj(m)}<small>${esc(hhSub(m))}, ${money(hhMarket(m,HCW).fair)}</small></a>`;
function hhCtx(m){return {finder:'handheld',item:'hh'+m.k,href:'#hh-'+m.k,title:m.t,sub:hhSub(m),cat:'handheld-electronic-games',conds:HCL,cond:HCW,eds:null,edName:'',thumb:thumb(hhColor(m),'hh'),mk:(ci)=>hhMarket(m,ci)}}
function hhRows(m){const k=hhMarket(m,HCW),R=rng('bandh'+m.k),w=k.wants[0],o=k.offers[0],gapAbs=o.p-w.p,base={t:m.t,plat:hhSub(m),href:`#hh-${m.k}-market`,gap:gapAbs/k.fair,gapAbs,tags:[m.mf,m.g],th:()=>hhObj(m)};
 return {a:{...base,price:w.p,d:w.d,age:1+Math.floor(R()*240),n:k.wants.length,stars:w.st,vs:0,dl:w.dl?1:0},b:{...base,price:o.p,d:o.d,age:1+Math.floor(R()*240),n:k.offers.length,stars:o.st,vs:(o.p-k.fair)/k.fair,dl:o.dl?1:0}}}
async function hhBand(){const D=await hhData();const top=D.R.filter(m=>HFAME[m.k]);const spread=D.R.filter((m,k)=>k%9===0).slice(0,40);
 const A=[],B=[];[...new Set([...top,...spread])].forEach(m=>{const x=hhRows(m),e=emptySide('hh-'+m.k);if(!e.includes('a'))A.push(x.a);if(!e.includes('b'))B.push(x.b)});return {a:A,b:B}}
async function hhRated(){const D=await hhData();const C=D.R.filter((m,k)=>HFAME[m.k]||k%13===0).map(m=>ratedRow('hh'+m.k,'#hh-'+m.k+'-reviews',m.t,hhSub(m),hhRatings(m),[m.mf,m.g],()=>hhObj(m))).filter(x=>x.n>=30).sort((a,b)=>b.n-a.n).slice(0,200);return {a:C,b:C}}
const HHSRCH=(m,DA)=>m._s||(m._s=(x=>x+' '+DA(m.t).replace(/[^a-z0-9]+/g,''))(DA(m.t+' '+m.mf+' '+(m.full||'')+' '+m.k+' '+m.g+' '+(m.se||'')+' '+(m.disp||'')+' '+HFORM[m.form]+' '+(m.model||'')+' '+(m.aka||'')+' '+(m.y||''))));
const hhLinks=cur=>brPanel('Browse handheld games',cur,[['handheld-all','All games',BRC.hh?'Search '+fmt(BRC.hh):'Search them all','#9BB4E0'],['hhmakers','By maker',BRC.hmk?fmt(BRC.hmk)+' companies':'Every company','#C9A64C'],['hhgenres','By genre','Sports, space, arcade ports','#8FBF93'],['hheras','By era','LEDs to reissues','#E07F5A'],['hhseries','By series','Game & Watch, Tiger and more','#88A8D2']]);
const HHQUICK=D=>`<div class="brbar brtop"><a class="brbrowse" href="#handheld"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 12h4l3-7 4 14 3-7h4"/></svg><b>Market</b></a><div class="brgrp"><p class="brlab"><svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M15.5 8.5l-2 5-5 2 2-5z"/></svg>Explore</p><div class="brquick b5"><a href="#handheld-all" style="--mc:#9BB4E0"><b>All games</b><small>Search ${fmt(D.R.length)}</small></a><a href="#hhmakers" style="--mc:#C9A64C"><b>By maker</b><small>${fmt(D.makers.length)} companies</small></a><a href="#hhgenres" style="--mc:#8FBF93"><b>By genre</b><small>Sports, space, arcade ports</small></a><a href="#hheras" style="--mc:#E07F5A"><b>By era</b><small>LEDs to reissues</small></a><a href="#hhseries" style="--mc:#88A8D2"><b>By series</b><small>Game & Watch, Tiger and more</small></a></div></div></div>`;
const HHGRAILS=['gnw_ball','gnw_dkong','cpacman','mfootb','simon','tmtron','gnw_zelda','cdkong','mbdtower','gnw_octopus','egalaxn2','tmpacman'];
/* hero: a Game & Watch style handheld whose screen shows the order book, wants in gold and sellers in jade */
function hhScene(){
 const rows=[0,1,2,3,4].map(j=>`<rect x="${206-j*9}" y="${150+j*16}" width="${44+j*9}" height="9" rx="2" fill="#C9A64C" opacity="${(.95-j*.14).toFixed(2)}"/><rect x="262" y="${150+j*16}" width="${40+j*11}" height="9" rx="2" fill="#5FB49C" opacity="${(.95-j*.14).toFixed(2)}"/>`).join('');
 return `<svg viewBox="0 0 520 430" role="img" aria-label="A Game & Watch style handheld whose screen shows a gold and jade order book">${DEFS}${SCGLOW(260,215,230,165,400,170)}
 <rect x="70" y="100" width="380" height="250" rx="18" fill="#8E949C"/><rect x="84" y="114" width="352" height="222" rx="10" fill="#DCDFE3"/>
 <rect x="150" y="130" width="220" height="150" rx="8" fill="#0B0C10"/><rect x="160" y="138" width="200" height="134" fill="#B9C3A4"/>${rows}
 <text x="352" y="160" text-anchor="end" font-family="'Press Start 2P',monospace" font-size="10" fill="#2E3A2A" opacity=".75">12:00</text>
 <circle cx="116" cy="290" r="22" fill="#17181B"/><circle cx="116" cy="286" r="18" fill="#D2403A"/><circle cx="404" cy="290" r="22" fill="#17181B"/><circle cx="404" cy="286" r="18" fill="#D2403A"/>
 ${[0,1,2].map(j=>`<rect x="384" y="${134+j*20}" width="40" height="10" rx="5" fill="#9A9DA4"/>`).join('')}
 <text x="110" y="150" text-anchor="middle" font-family="Inter,sans-serif" font-size="13" font-weight="800" fill="#2A2C31">GAME</text><text x="110" y="166" text-anchor="middle" font-family="Inter,sans-serif" font-size="13" font-weight="800" fill="#2A2C31">MARKET</text>
 <text x="260" y="318" text-anchor="middle" font-family="Inter,sans-serif" font-size="14" font-weight="800" fill="#2A2C31" letter-spacing="2">WANTS · SELLERS</text></svg>`}
async function viewHandheld(){
 const D=await hhData();BRC.hh=D.R.length;BRC.hmk=D.makers.length;const grails=HHGRAILS.map(k=>D.byK.get(k)).filter(Boolean);
 app.innerHTML=`<div class="w"><p class="crumb"><a href="#home">Markets</a> / <a href="#m-items">Collectibles</a> / Handheld electronic games</p></div>
 <div class="w hero" style="padding-top:14px"><div>${HHQUICK(D).replace('class="brbrowse"','class="brbrowse on" aria-current="page"')}<h1>Handheld games, every one.</h1><p class="lede">${fmt(D.R.length)} games from ${fmt(D.makers.length)} makers<span class="ldx">, from Mattel's red-LED football to Game &amp; Watch, Tiger LCDs and the tabletop mini-arcades. Each game has its own market for sealed, boxed and loose copies, with condition and price</span>.</p>
 </div><div class="heroart">${hhScene()}</div></div>
 <div id="band"></div>
 <div class="w">${dealBar()}
 <section class="sec"><div class="sechd"><h2>Grails</h2><p class="small">The handhelds people hunt for</p></div><div class="fkshelf arshelf">${grails.map(hhCard).join('')}</div></section>
 <p class="note">Game titles, makers, years, screen types and model numbers come from MAME's handheld driver list. Prices, people and distances are sample data.</p></div>`;
 bindDeal('handheld');vwMarket('handheld-electronic-games');await mpMount('handheld');
}
async function viewHhAll(preset){
 const D=await hhData();BRC.hh=D.R.length;BRC.hmk=D.makers.length;const f=st.hha=Object.assign({q:'',g:'all',mk:'all',era:'all',dp:'all',fm:'all',se:'all',sort:'az',shown:100},st.hha||{});if(preset){Object.assign(f,{g:'all',mk:'all',era:'all',dp:'all',fm:'all',se:'all',sort:'az'},preset,{shown:100})}
 const MKS=D.makers.filter(x=>x.c>=4).map(x=>x.n).sort((a,b)=>a.localeCompare(b,undefined,{sensitivity:'base'})),SES=D.series.map(x=>x.n);
 const title=f.g!=='all'?f.g:f.era!=='all'?f.era:f.se!=='all'?f.se:'All games';
 app.innerHTML=`<div class="w"><p class="crumb"><a href="#handheld">Handheld electronic games</a> / ${esc(title)}</p>${hhLinks('handheld-all')}${BHEAD('handheld',esc(title),`Search ${fmt(D.R.length)} handheld and tabletop games by name, maker, year or series. Pick one to open its market.`,BSRCH('hhaq','Name, maker or year, like donkey kong or tiger 1991',f.q,'Search handheld games'))}
 <div class="agbar nos ag3"><select id="hhag" aria-label="Genre"><option value="all">All genres</option>${D.G.map(g=>`<option${f.g===g?' selected':''}>${esc(g)}</option>`).join('')}</select>
 <select id="hhamk" aria-label="Maker"><option value="all">All makers</option>${MKS.map(n=>`<option${f.mk===n?' selected':''}>${esc(n)}</option>`).join('')}</select>
 <select id="hhaera" aria-label="Era"><option value="all">All eras</option>${HERAS.map(([e])=>`<option${f.era===e?' selected':''}>${esc(e)}</option>`).join('')}</select>
 <select id="hhadp" aria-label="Screen"><option value="all">Any screen</option>${['LCD','VFD','LED'].map(d=>`<option value="${d}"${f.dp===d?' selected':''}>${d==='LED'?'LED display':d+' screen'}</option>`).join('')}</select>
 <select id="hhafm" aria-label="Type"><option value="all">Any type</option>${HFORM.map((n,j)=>`<option value="${j}"${f.fm===String(j)?' selected':''}>${n}</option>`).join('')}</select>
 <select id="hhase" aria-label="Series"><option value="all">Any series</option>${SES.map(n=>`<option${f.se===n?' selected':''}>${esc(n)}</option>`).join('')}</select>
 <select id="hhasort" aria-label="Sort"><option value="az"${f.sort==='az'?' selected':''}>A to Z</option><option value="best"${f.sort==='best'?' selected':''}>Best known first</option><option value="new"${f.sort==='new'?' selected':''}>Newest first</option><option value="old"${f.sort==='old'?' selected':''}>Oldest first</option><option value="val"${f.sort==='val'?' selected':''}>Highest value</option></select></div>
 <div id="hhares"></div></div>`;
 const DA=x=>String(x||'').normalize('NFD').replace(/[̀-ͯ]/g,'').toLowerCase();
 const draw=()=>{const W=DA(f.q).split(/\s+/).filter(Boolean);
  let L=D.R.filter(m=>(f.g==='all'||m.g===f.g)&&(f.mk==='all'||m.mf===f.mk)&&(f.era==='all'||hEra(m)===f.era)&&(f.dp==='all'||m.disp===f.dp)&&(f.fm==='all'||String(m.form)===f.fm)&&(f.se==='all'||m.se===f.se)&&(!W.length||W.every(w=>HHSRCH(m,DA).includes(w))));
  const by={best:(a,b)=>(HFAME[b.k]||0)-(HFAME[a.k]||0)||a.t.localeCompare(b.t),az:(a,b)=>a.t.replace(/^[^A-Za-z0-9]+/,'').localeCompare(b.t.replace(/^[^A-Za-z0-9]+/,'')),new:(a,b)=>(b.y||0)-(a.y||0)||a.t.localeCompare(b.t),old:(a,b)=>(a.y||9999)-(b.y||9999)||a.t.localeCompare(b.t),val:(a,b)=>hhFair(b)-hhFair(a)};L=[...L].sort(by[f.sort]||by.az);
  const CC=[{k:'t',l:'Game',v:m=>m.t},{k:'s',l:'Maker, year',v:m=>m.mf+' '+(m.y||'')},{k:'v',l:'Market',v:m=>hhMarket(m,HCW).fair,d:'d'}];L=colSort(L,f,CC);
  $('#hhares').innerHTML=`<p class="small agn">${fmt(L.length)} game${L.length===1?'':'s'}${L.length>f.shown?`, showing ${fmt(f.shown)}`:''}</p>${L.length?`<div class="aglist arl">${colHead(CC,f)}${L.slice(0,f.shown).map(m=>`<a href="#hh-${m.k}" style="--mc:${hhColor(m)}"><b>${esc(m.t)}</b><span class="agc">${esc(m.mf)}${m.y?', '+(m.ys||m.y):''}${m.disp?', '+esc(m.disp):''}</span><span class="agy">${money(hhMarket(m,HCW).fair)}</span><span class="aggo">Market${CHEV}</span></a>`).join('')}</div>${L.length>f.shown?`<button type="button" class="btn ghost more" id="hhamore">Show ${fmt(Math.min(100,L.length-f.shown))} more</button>`:''}`:'<p class="empty">No games match. Try fewer words or clear a filter.</p>'}`;
  bindCols($('#hhares'),f,CC,draw);const mo=$('#hhamore');if(mo)mo.onclick=()=>{f.shown+=100;draw()}};
 const q=$('#hhaq');q.oninput=()=>{f.q=q.value;f.shown=100;draw()};
 [['hhag','g'],['hhamk','mk'],['hhaera','era'],['hhadp','dp'],['hhafm','fm'],['hhase','se'],['hhasort','sort']].forEach(([id,k])=>{$('#'+id).onchange=e=>{f[k]=e.target.value;f.shown=100;draw()}});
 draw();
}
async function viewHhMakers(){
 const D=await hhData();BRC.hh=D.R.length;BRC.hmk=D.makers.length;const L=D.makers.filter(x=>x.n!=='Unknown');
 const srt=st.hmSort||'az';const card=x=>`<a class="mkcard" href="#hhmk-${slug(x.n)}" style="--gt:color-mix(in srgb,${HHCC[hash(x.n)%HHCC.length]} 16%,#121110);--mc:${HHCC[hash(x.n)%HHCC.length]}"><b>${esc(x.n)}</b><span class="small">${fmt(x.c)} game${x.c>1?'s':''}${x.y1?`, ${x.y0===x.y1?x.y0:x.y0+' to '+x.y1}`:''}</span></a>`;
 const draw=v=>azGrid(srt==='big'?L.slice(0,v?300:150):L,card,v,srt);
 app.innerHTML=`<div class="w"><p class="crumb"><a href="#handheld">Handheld electronic games</a> / By maker</p>${hhLinks('hhmakers')}${BHEAD('handheld','Makers',`${fmt(L.length)} companies, from Mattel and Coleco to Nintendo, Tiger and Konami.`,'')}${BSRCH('hmq','Find a maker','','Find a maker')}
 ${azSeg(srt)}<div id="hmgrid">${draw('')}</div></div>`;bindAz();
 app.querySelectorAll('[data-azs]').forEach(b=>b.onclick=()=>{st.hmSort=b.dataset.azs;viewHhMakers()});
 const i=$('#hmq');i.oninput=()=>{$('#hmgrid').innerHTML=draw(i.value.trim().toLowerCase());bindAz()};
}
async function viewHhMaker(s){
 const D=await hhData();const mk=D.makers.find(x=>slug(x.n)===s);if(!mk)return notFound();
 const L=[...mk.L].sort((a,b)=>(a.y||9999)-(b.y||9999)||a.t.localeCompare(b.t));
 const card=m=>`<a class="fkcard arcardl armkc" href="#hh-${m.k}" aria-label="${esc(m.t)}${m.y?', '+(m.ys||m.y):''}">${hhObj(m)}<small><b>${esc(hhShort(m.t))}</b>${m.y?(m.ys||m.y)+', ':''}${money(hhMarket(m,HCW).fair)}</small></a>`;
 const few=L.length<=8,top=[...mk.L].sort((a,b)=>(HFAME[b.k]||0)-(HFAME[a.k]||0)||a.t.localeCompare(b.t)).slice(0,8);
 const n=`${fmt(mk.c)} game${mk.c>1?'s':''}`;
 app.innerHTML=`<div class="w"><p class="crumb"><a href="#handheld">Handheld electronic games</a> / <a href="#hhmakers">Makers</a> / ${esc(mk.n)}</p>${hhLinks('hhmakers')}${BHEAD('hhmakers',esc(mk.n),`${n}${mk.y1?`, made ${mk.y0===mk.y1?'in '+mk.y0:`from ${mk.y0} to ${mk.y1}`}`:''}.`,'')}
 ${few?`<section class="sec"><div class="sechd"><h2>${mk.c>1?`All ${n}, oldest first`:'Its one game'}</h2></div><div class="fkshelf arshelf armkgrid">${L.map(card).join('')}</div></section>`
 :`<section class="sec"><div class="sechd"><h2>Best known</h2></div><div class="fkshelf arshelf">${top.map(card).join('')}</div></section>
 <section class="sec"><div class="sechd"><h2>All ${n}, oldest first</h2></div>
 <div class="aglist arl">${L.map(m=>`<a href="#hh-${m.k}" style="--mc:${hhColor(m)}"><b>${esc(m.t)}</b><span class="agc">${m.y?(m.ys||m.y)+', ':''}${esc(m.g.toLowerCase())}</span><span class="agy">${money(hhMarket(m,HCW).fair)}</span><span class="aggo">Market${CHEV}</span></a>`).join('')}</div></section>`}</div>`;
}
async function viewHhGroups(kind){
 const D=await hhData(),isG=kind==='g';const by={};D.R.forEach(m=>{const k=isG?m.g:hEra(m);if(k)(by[k]=by[k]||[]).push(m)});
 const G=isG?Object.keys(by).sort((a,b)=>azKey(a).localeCompare(azKey(b))):HERAS.map(e=>e[0]).filter(e=>by[e]);
 const desc=e=>isG?'':(HERAS.find(x=>x[0]===e)||[])[1]||'';
 app.innerHTML=`<div class="w"><p class="crumb"><a href="#handheld">Handheld electronic games</a> / ${isG?'By genre':'By era'}</p>${hhLinks(isG?'hhgenres':'hheras')}${BHEAD('handheld',isG?'Genres':'Eras',isG?'Handheld games grouped by what you play: sports, space shooters, arcade ports and memory games.':'From red LEDs and blinking lamps to Game & Watch, Tiger LCDs and today’s mini replicas. Open one to browse its games.','')}${BSRCH('hgq','Search all handheld games','','Search handheld games')}
 <div class="eragrid${isG?' gengrid':''}">${G.map((g,ix)=>{const L=by[g];const top=[...L].sort((a,b)=>(HFAME[b.k]||0)-(HFAME[a.k]||0)||a.t.localeCompare(b.t)).slice(0,5);const ys=L.map(m=>m.y).filter(Boolean),nm=new Set(L.map(m=>m.mf)).size;const c=isG?HHCC[ix%HHCC.length]:HERAC[g];
  return `<section class="mgrp" style="--gt:color-mix(in srgb,${c} 18%,#121110);--mc:${c}"><div class="mgh"><h2>${esc(g)}</h2><span class="small">${fmt(L.length)} games</span></div><p class="erad">${desc(g)?esc(desc(g)):`${ys.length?`${Math.min(...ys)} to ${Math.max(...ys)}, `:''}${fmt(nm)} maker${nm===1?'':'s'}`}</p>
  <div class="eratop">${top.map(m=>`<a href="#hh-${m.k}"><b>${esc(m.t)}</b><small>${esc(hhSub(m))}</small></a>`).join('')}</div>
  <a class="pbtn" href="#handheld-all" data-hgo="${esc(g)}">Browse all ${fmt(L.length)}${CHEV}</a></section>`}).join('')}</div></div>`;
 app.querySelectorAll('[data-hgo]').forEach(a=>a.onclick=()=>{st.hha={...(st.hha||{}),q:'',g:isG?a.dataset.hgo:'all',era:isG?'all':a.dataset.hgo,mk:'all',se:'all',shown:100}});
 const q=$('#hgq');if(q)q.onkeydown=e=>{if(e.key==='Enter'){e.preventDefault();st.hha={...(st.hha||{}),q:q.value,g:'all',era:'all',mk:'all',se:'all',shown:100};NAV.h='handheld-all'}};
}
async function viewHhSeries(){
 const D=await hhData();const v=st.hsQ||'';
 app.innerHTML=`<div class="w"><p class="crumb"><a href="#handheld">Handheld electronic games</a> / By series</p>${hhLinks('hhseries')}${BHEAD('handheld','Series',`${fmt(D.series.length)} series and lines, A to Z: Game & Watch, Tiger LCD, Coleco Mini-Arcade and more.`,'')}
 ${SLBAR('hsq','Find a series, like game & watch',v)}<div id="hsg"></div></div>`;
 const draw=()=>{const q=(st.hsQ||'').toLowerCase().trim();const G=new Map();
  D.series.filter(x=>!q||x.n.toLowerCase().includes(q)||x.L.some(m=>m.t.toLowerCase().includes(q))).forEach(x=>{const k=/^[A-Za-z]/.test(x.n)?x.n[0].toUpperCase():'#';if(!G.has(k))G.set(k,[]);G.get(k).push(x)});
  const keys=[...G.keys()].sort((a,b)=>a==='#'?-1:b==='#'?1:a.localeCompare(b));
  setLists($('#hsg'),$('#hsqall'),'hsOpen',keys.map(k=>({key:k,title:k==='#'?'0 to 9':k,sub:`${G.get(k).length} series`,items:G.get(k).flatMap(x=>{const L=[...x.L].sort((a,b)=>(a.y||9999)-(b.y||9999));return L.map(m=>({href:'#hh-'+m.k,n:m.t,meta:`${x.n}, ${hhSub(m)}`}))})})),!!q)};
 $('#hsq').oninput=e=>{st.hsQ=e.target.value;draw()};draw()}
async function viewHh(k){
 const D=await hhData();const m=D.byK.get(k);if(!m)return notFound();const CL=HCL;if(st.cond>=CL.length)st.cond=HCW;
 const M=hhMarket(m,st.cond),uph=userPhoto('hh'+k);
 const facts=[['Maker',m.mf],['Year',m.ys||(m.y?String(m.y):'')],['Genre',m.g],['Type',HFORM[m.form]],['Screen',hhDisp(m)],['Series',m.se],['Model no.',m.model],['Era',hEra(m)],['Also sold as',m.aka],['Note',m.pr?'Prototype':'']].filter(x=>x[1]);
 itemPage({cat:'handheld-electronic-games',sub:hhSub(m),id:'hh'+k,crumb:`<a href="#handheld">Handheld electronic games</a> / <a href="#hhmk-${slug(m.mf)}">${esc(m.mf)}</a>`,art:uph?photoFig(uph,m.t,'Member photo'):hhObj(m,true),th:()=>hhObj(m),title:m.t,
  lede:`${esc(m.mf)}${m.y?', '+esc(m.ys||m.y):''}. ${esc(m.g)}, ${esc(HFORM[m.form].toLowerCase())}${m.disp?' with '+(m.disp==='LED'?'an LED display':'a'+(m.disp==='LCD'?'n':'')+' '+m.disp+' screen'):''}.`,
  facts,rels:`<div class="rels"><span><b>MAME</b> ${esc(m.k)}${m.full?' ('+esc(m.full)+')':''}</span>${uph?'':photoChip({id:'hh'+k,title:m.t,sub:hhSub(m),kind:'handheld',href:'#hh-'+k})}</div>`,
  CL,condLabel:CL[st.cond],eds:null,edName:'',M,Rr:hhRatings(m),tc:hhColor(m),thumbKind:'hh',kindLabel:'Handheld electronic games',aboutLabel:'game',
  note:'Title, maker, year, screen type and model number come from MAME’s handheld driver list. Prices, people, distances and comments are sample data.',rerender:()=>viewHh(k)});bindPhotoChip();
}
async function openHhFinder(side,then,opts){
 const box=$('#intm');const D=await hhData();const verb={want:'you want',sell:'you have',like:'you want to review',dislike:'you want to review',own:'you own'}[side];
 const DA=x=>String(x||'').normalize('NFD').replace(/[̀-ͯ]/g,'').toLowerCase();
 box.innerHTML=`<div class="sheet post find" role="dialog" aria-modal="true" aria-labelledby="fd-h"><div class="sheethd"><h2 id="fd-h">Find the handheld game ${verb}</h2><button type="button" class="x" data-close="1" aria-label="Close">×</button></div>
 <p class="small">Search ${fmt(D.R.length)} handheld and tabletop games by name, maker or year, like "donkey kong" or "tiger 1991".</p>${BSRCH('fdq','Name, maker or year','','Search handheld games')}<div class="fdres" id="fdres" role="list"></div>
 <div class="fdadd"><button type="button" class="fclear" data-gen="1"${opts&&opts.noGen?' hidden':''}>Or post it in the handheld games category without picking a game</button></div></div>`;
 const res=box.querySelector('#fdres'),q=box.querySelector('#fdq');
 const show=()=>{const v=DA(q.value.trim());const W=v.split(/\s+/).filter(Boolean);
  let L=W.length?D.R.filter(m=>W.every(w=>HHSRCH(m,DA).includes(w))):D.R.filter(m=>HFAME[m.k]).sort((a,b)=>HFAME[b.k]-HFAME[a.k]).slice(0,10);
  if(W.length){const sc=m=>W.reduce((t,w)=>t+(DA(m.t)===w?6:DA(m.t).startsWith(w)?3:DA(m.t).split(/[^a-z0-9]+/).includes(w)?2:0),0)+(HFAME[m.k]?2:0);L.forEach(m=>m._sc=sc(m));L=[...L].sort((a,b)=>b._sc-a._sc)}
  L=L.slice(0,30);
  if(!W.length)L=popAZ(L);res.innerHTML=(W.length?'':'<p class="plab">Popular</p>')+(L.length?L.map(m=>`<button type="button" role="listitem" data-hhk="${esc(m.k)}"><b>${esc(m.t)}</b><span>${esc(hhSub(m))}, ${esc(m.g.toLowerCase())}</span>${CHEV}</button>`).join(''):'<p class="small">Nothing matches. Try fewer words.</p>');
  res.querySelectorAll('[data-hhk]').forEach(b=>b.onclick=()=>then(hhCtx(D.byK.get(b.dataset.hhk))))};
 q.oninput=show;show();box.hidden=false;if(!matchMedia('(max-width:760px)').matches)q.focus({preventScroll:true});
 box.querySelectorAll('[data-close]').forEach(b=>b.onclick=()=>{box.hidden=true});box.onclick=ev=>{if(ev.target===box)box.hidden=true};
 box.querySelector('[data-gen]').onclick=()=>{if(side==='like'||side==='dislike')openRate({side,cat:'handheld-electronic-games'});else openPost({side:side==='want'?'bid':'sell',cat:'handheld-electronic-games'})};
}
/* Admin → Market images → Handheld: every game with its drawn device and its real picture (front scan) */
function admHhReal(k,a){if(!a)return `<div class="admnone"><span>No real image yet</span></div>`;
 const b=window.CK_IMG&&CK_IMG.base;return b?`<img src="${esc(b)}/handheld/${esc(k)}.webp" alt="" loading="lazy" onerror="this.replaceWith(Object.assign(document.createElement('div'),{className:'admnone',innerHTML:'<span>Not found at the hosted address</span>'}))">`:`<div class="admnone stored"><span>Stored, not hosted yet</span></div>`}
async function viewAdminHandheld(){
 const SA=st.adm||(st.adm={}),A=SA.hh||(SA.hh={q:'',g:'all',f:'all',n:60});
 const [D,ART]=await Promise.all([hhData(),load('data/art/handheld.json').catch(()=>({}))]);IMGART.handheld=IMGART.handheld||ART;
 const stat=m=>ART[m.k]?'real':'n';const cnt={all:D.R.length,real:0,n:0};D.R.forEach(m=>cnt[stat(m)]++);const pct=x=>Math.round(x*100/(cnt.all||1));
 app.innerHTML=`<div class="w adm"><p class="crumb"><a href="#me">Profile</a> / <a href="#admin" data-goadm="catalog">Admin console</a> / <a href="#admin-images">Market images</a> / Handheld</p>${admNav('images')}
 <h1>Images: Handheld electronic games</h1>
 <p class="lede">Every game with its two pictures: the drawn device, made by the app from the game's facts (shape, screen type, maker), and the real picture, a front scan of the actual unit where there is one.</p>
 <div class="admstats"><div><b>${fmt(cnt.all)}</b><span>games</span></div><div><b>${fmt(cnt.real)}</b><span>with a real picture (${pct(cnt.real)}%)</span></div><div><b>${fmt(cnt.n)}</b><span>missing a real picture (${pct(cnt.n)}%)</span></div></div>
 <div class="admbar">${BSRCH('admq','Find a game',A.q,'Find a game')}
  <select id="admpk" aria-label="Genre"><option value="all">All genres</option>${D.G.map(g=>`<option${A.g===g?' selected':''}>${esc(g)}</option>`).join('')}</select>
  <div class="admf" role="group" aria-label="Show">${[['all','All'],['real','Has real picture'],['n','Missing real picture']].map(([k,l])=>`<button type="button" data-af="${k}" aria-pressed="${A.f===k}" class="${A.f===k?'on':''}">${l}</button>`).join('')}</div>
  <button type="button" class="pbtn sm" id="admcsv">Download this list (CSV)</button></div>
 <p class="small" id="admcount"></p><div class="admlist arcl" id="admlist"></div><div class="admmore" id="admmore"></div>
 <p class="small admnote">${window.CK_IMG&&CK_IMG.base?`Real images load from ${esc(CK_IMG.base)}.`:'Real pictures are stored with the project but not hosted yet.'} Front scans come from the libretro-thumbnails Handheld Electronic Game collection.</p></div>`;
 const pick=()=>{const q=A.q.trim().toLowerCase();return D.R.filter(m=>(A.g==='all'||m.g===A.g)&&(!q||m.t.toLowerCase().includes(q)||m.mf.toLowerCase().includes(q)||m.k===q)&&(A.f==='all'||stat(m)===A.f))};
 const draw=()=>{const L=pick();$('#admcount').textContent=`${fmt(L.length)} game${L.length===1?'':'s'}`;
  $('#admlist').innerHTML=L.length?L.slice(0,A.n).map(m=>{const a=ART[m.k];
   return `<div class="admrow"><div class="admpics"><figure><div class="admdrw">${hhDraw(m)}</div><figcaption>Drawn</figcaption></figure><figure>${admHhReal(m.k,a)}<figcaption>Real</figcaption></figure></div>
   <div class="admtx"><a href="#hh-${m.k}"><b>${esc(m.t)}</b></a><span>${esc(hhSub(m))} · MAME ${esc(m.k)}</span><i class="admtag ${a?'ok':'none'}">${a?'Front scan':'No real picture'}</i></div></div>`}).join(''):'<p class="empty">No games match.</p>';
  $('#admmore').innerHTML=L.length>A.n?`<button type="button" class="pbtn" id="admmorebtn">Show more (${fmt(L.length-A.n)} left)</button>`:'';
  const mb=$('#admmorebtn');if(mb)mb.onclick=()=>{A.n+=120;draw()}};
 const re=()=>{A.n=60;draw()};
 let t;$('#admq').oninput=e=>{A.q=e.target.value;clearTimeout(t);t=setTimeout(re,200)};
 $('#admpk').onchange=e=>{A.g=e.target.value;re()};
 document.querySelectorAll('[data-af]').forEach(b=>b.onclick=()=>{A.f=b.dataset.af;document.querySelectorAll('[data-af]').forEach(x=>{const on=x===b;x.classList.toggle('on',on);x.setAttribute('aria-pressed',on)});re()});
 $('#admcsv').onclick=()=>{const L=pick(),qq=v=>'"'+String(v).replace(/"/g,'""')+'"';
  admCsv('handheld-images-'+(A.f==='all'?'all':A.f==='n'?'missing':'real')+'.csv',[['MAME set','Game','Maker','Year','Genre','Real picture','Upload path','App route'].join(',')].concat(L.map(m=>{const a=ART[m.k];return [m.k,qq(m.t),qq(m.mf),m.y||'',qq(m.g),a?'Front scan':'Missing',qq(a?'handheld/'+m.k+'.webp':''),qq('#hh-'+m.k)].join(',')})))};
 draw()}
