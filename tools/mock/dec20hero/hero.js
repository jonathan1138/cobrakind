// Dec 20 mocks: one hero system for the top tabs. Spectrum banner, mark centred at 3/4 across (where Markets puts its mark), chips with each tab's numbers
window.heroMock=(tab,opts)=>{opts=opts||{};const st=document.getElementById('heromock')||document.head.appendChild(Object.assign(document.createElement('style'),{id:'heromock'}));
const bar=(x,y,w,c,d,dir)=>dir>0?`<rect x="${x}" y="${y}" width="${w}" height="7" rx="2" fill="var(--${c})"/><rect x="${x+w-5}" y="${y}" width="5" height="7" rx="1.5" fill="var(--${d})"/><rect x="${x+3}" y="${y+2.6}" width="${w*.42}" height="1.8" rx=".9" fill="var(--lgln)"/>`:`<rect x="${x}" y="${y}" width="${w}" height="7" rx="2" fill="var(--${c})"/><rect x="${x}" y="${y}" width="5" height="7" rx="1.5" fill="var(--${d})"/><rect x="${x+8}" y="${y+2.6}" width="${w*.42}" height="1.8" rx=".9" fill="var(--lgln)"/>`;
const MARK={
 watchlist:`<svg class="ckmark" viewBox="0 0 64 64" aria-hidden="true">${bar(4,30,24,'lga','lgad',1)}${bar(36,30,24,'lgb','lgbd',-1)}${bar(7,40,21,'lga','lgad',1)}${bar(36,40,21,'lgb','lgbd',-1)}${bar(10,50,18,'lga','lgad',1)}${bar(36,50,18,'lgb','lgbd',-1)}
  <path d="M6 22 L18 14 L27 19 L40 7 L50 11" fill="none" stroke="var(--lgsn)" stroke-width="4.2" stroke-linecap="round" stroke-linejoin="round"/><path d="M45 5 L56 6 L52 16 Z" fill="var(--lgsn)"/><circle cx="40" cy="7" r="2.4" fill="var(--lgeye)"/></svg>`,
 messages:`<svg class="ckmark" viewBox="0 0 64 64" aria-hidden="true"><path d="M5 8 h32 a5 5 0 0 1 5 5 v17 a5 5 0 0 1 -5 5 h-20 l-9 8 v-8 h-3 a5 5 0 0 1 -5 -5 v-17 a5 5 0 0 1 5 -5z" fill="var(--lga)"/><rect x="6" y="8" width="6" height="27" rx="2" fill="var(--lgad)" opacity=".9"/>
  <rect x="16" y="15" width="19" height="3" rx="1.5" fill="var(--lgln)"/><rect x="16" y="22" width="13" height="3" rx="1.5" fill="var(--lgln)"/>
  <path d="M27 24 h32 a5 5 0 0 1 5 5 v16 a5 5 0 0 1 -5 5 h-3 v8 l-9 -8 h-20 a5 5 0 0 1 -5 -5 v-16 a5 5 0 0 1 5 -5z" fill="var(--lgb)"/><rect x="56" y="24" width="6" height="26" rx="2" fill="var(--lgbd)" opacity=".9"/>
  <rect x="30" y="31" width="20" height="3" rx="1.5" fill="var(--lgln)"/><rect x="30" y="38" width="14" height="3" rx="1.5" fill="var(--lgln)"/><circle cx="44" cy="17" r="0" /></svg>`};
const chips=L=>`<div class="hchips">${L.map(([s,b,c])=>`<span${c?` class="${c}"`:''}><small>${s}</small><b>${b}</b></span>`).join('')}</div>`;
const T={watchlist:{h:'Eyes on<br>the prize.',p:'Follow prices in every market you care about. Watch the gap close between what people want and what they ask, then make your move.',c:[['Worth','$5,170 <i class="up">▲ 0.9%</i>'],['Watching','4'],['Your bids','1','cw'],['Rising','Contra <i class="up">▲ 7.5%</i>']]},
 messages:{h:'Let’s make<br>a deal.',p:'Every offer, counter and deal in one place, grouped by market. Reply while it’s hot and close it out.',c:[['Unread','2','cw'],['Your turn','2'],['Active','3'],['Done deals','0']]}};
const app=document.querySelector('#app');
// banner look, toned down on phones
const G=(a,b)=>`linear-gradient(115deg,color-mix(in srgb,var(--cobra) ${a}%,var(--pg)) 0%,var(--pg) 55%,color-mix(in srgb,var(--kind) ${b}%,var(--pg)) 100%)`;
let css=`html body #app .hban:is(#zz#zz#zz,div){position:relative;box-sizing:border-box;border-radius:24px;background:${G(16,15)}!important;box-shadow:inset 0 0 0 1px rgba(255,255,255,.1)!important}
@media(max-width:760px){html body #app .hban:is(#zz#zz#zz,div){border-radius:18px;background:${G(9,8)}!important}}`;
if(tab==='markets'){const h=app.querySelector('.w.hero.hubhd');h.classList.add('hban');
 css+=`@media(min-width:761px){html body #app .w.hero.hubhd.hban:is(#zz#zz#zz,div){width:auto!important;max-width:1132px!important;margin:22px auto 0!important;padding:26px 30px!important}}
 @media(max-width:760px){html body #app .w.hero.hubhd.hban:is(#zz#zz#zz,div){margin:12px 12px 0!important;padding:14px 12px 12px 16px!important;column-gap:8px!important}html body #app .w.hero.hubhd.hasmark.hban .hubmark:is(#zz#zz,div){width:clamp(96px,26vw,112px)!important}html body #app .w.hero.hubhd.hasmark.hban h1:is(#zz#zz,h1){max-width:calc(100% - clamp(96px,26vw,112px) - 8px)!important;font-size:clamp(32px,9.6vw,40px)!important}}`}
const build=(host,key,mark)=>{const t=T[key];const d=document.createElement('div');d.className='hhero hban';d.innerHTML=`<span class="hmk" aria-hidden="true">${mark}</span><div class="htx"><h1>${t.h}</h1><p class="lede">${t.p}</p>${chips(t.c)}</div>`;host.replaceWith(d);return d};
if(tab==='baskets'){const h=app.querySelector('.clhead.bkhd.bkhub');const mk=h.querySelector('.bkhbig').innerHTML,tx=h.querySelector('.bkhtx');
 const d=document.createElement('div');d.className='hhero hban';d.innerHTML=`<span class="hmk" aria-hidden="true">${mk}</span><div class="htx">${tx.innerHTML.replace('class="bkhch"','class="hchips"')}</div>`;h.replaceWith(d)}
if(tab==='watchlist'){const hd=app.querySelector('.wlhd');const tx=hd.querySelector('div');const ctl=[...hd.children].filter(x=>x!==tx);const d=build(tx,'watchlist',MARK.watchlist);hd.before(d);
 const row=document.createElement('div');row.className='hctl';row.innerHTML='<h2>Watching <span>4</span></h2>';ctl.forEach(c=>row.appendChild(c));hd.replaceWith(row);
 // group headers toned down: a plain band, no spectrum
 css+=`html body #app section.wlg>.wlgh:is(#zz#zz#zz,div){background:rgba(255,255,255,.07)!important}html[data-theme=light] body #app section.wlg>.wlgh:is(#zz#zz#zz,div){background:rgba(255,255,255,.07)!important}
 html body #app .hctl{display:flex;align-items:center;gap:10px;margin:26px 0 12px}html body #app .hctl h2{font:700 19px 'Space Grotesk',sans-serif;margin:0 auto 0 0}html body #app .hctl h2 span{color:var(--smoke);font-weight:500;margin-left:4px}html body #app .hctl>*{margin-top:0!important}
 @media(max-width:760px){html body #app .hctl{display:none!important}}`}
if(tab==='messages'){const hd=app.querySelector('.brhd');const tx=hd.querySelector('div');const ph=document.createElement('div');hd.before(ph);tx.remove();build(ph,'messages',MARK.messages);
 css+=`html body #app .hhero+.brhd{margin-top:18px!important}`}
// one hero layout for every tab: words on the left, the mark centred 3/4 across
css+=`html body #app .hhero:is(#zz#zz,div){display:block;margin:22px 0 0;padding:26px 30px;min-height:248px}
html body #app .hhero .htx{max-width:640px}
html body #app .hhero h1:is(#zz#zz,h1){font:700 54px/1.02 'Space Grotesk',sans-serif!important;letter-spacing:-.025em;margin:0!important}
html body #app .hhero .lede:is(#zz#zz,p){font-size:15px!important;color:var(--mist);margin:12px 0 0!important;max-width:60ch!important;white-space:normal}
html body #app .hhero .hchips{display:flex;gap:8px;flex-wrap:wrap;margin-top:14px}
html body #app .hhero .hchips>*{display:inline-flex;align-items:baseline;gap:8px;padding:5px 12px;border-radius:999px;background:rgba(255,255,255,.06);box-shadow:inset 0 0 0 1px rgba(255,255,255,.12);text-decoration:none;color:inherit}
html body #app .hhero .hchips small{font:500 12.5px Inter,sans-serif;color:var(--mist)}html body #app .hhero .hchips b{font:700 15px Inter,sans-serif;color:var(--bone)}
html body #app .hhero .hchips i{font-style:normal;font-size:12.5px;margin-left:4px}html body #app .hhero .hchips .cs b{color:var(--kind)}html body #app .hhero .hchips .cw b{color:var(--cobra)}
html body #app .hhero .hmk{position:absolute;left:75%;top:50%;width:196px;height:196px;transform:translate(-50%,-50%) rotate(-8deg);filter:drop-shadow(0 12px 18px rgba(0,0,0,.3))}
html body #app .hhero .hmk svg{display:block;width:100%;height:100%}
@media(max-width:1000px) and (min-width:761px){html body #app .hhero .hmk{left:auto;right:30px;transform:translateY(-50%) rotate(-8deg);width:150px;height:150px}}
@media(max-width:760px){html body #app .hhero:is(#zz#zz,div){margin:12px 0 0;padding:16px 16px 14px;min-height:0}
 html body #app .hhero::after{content:"";display:block;clear:both}
 html body #app .hhero .hmk{position:static;float:right;width:104px;height:104px;transform:rotate(-8deg);margin:-4px -4px 6px 10px;shape-outside:circle(48%)}
 html body #app .hhero h1:is(#zz#zz,h1){font-size:clamp(34px,10.4vw,42px)!important}
 html body #app .hhero .lede:is(#zz#zz,p){margin-top:8px!important}html body #app .hhero .hchips{clear:both}}`;
st.textContent=css;return tab};
