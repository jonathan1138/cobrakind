// Dec 20 mocks: Baskets desktop layout (L1 cap + see all, L2 collection on top, L3 manager), hero like Markets, header buttons, spectrum
window.bkMock=(lay,spec)=>{
const css=document.getElementById('bkmock')||document.head.appendChild(Object.assign(document.createElement('style'),{id:'bkmock'}));
const R=document.querySelector('#app .bkrow3');if(!R)return 'no row';
// fill: more baskets so the lists are long (clones with other names)
const SN=['Genesis does what','N64 four-player','Pinball parts bin','Game Boy in a box','Atari 2600 starter','PS1 greatest hits'],WN=['NES black box','Zelda everything','Pokémon gen 1','SNES RPGs'];
const fill=(sel,names,n)=>{const cb=R.querySelector(sel+' .bkcb'),c0=cb.querySelector('.bkr2');if(cb.dataset.f)return;cb.dataset.f=1;for(let i=0;i<n;i++){const c=c0.cloneNode(true);c.querySelector('.bkmrt b').textContent=names[i%names.length];const v=c.querySelector('.bkr2v');if(v)v.textContent='$'+(180+i*137).toLocaleString();cb.insertBefore(c,cb.querySelector('.bkghost'))}};
fill('.bkc2',SN,6);fill('.bkc3',WN,3);document.querySelectorAll('.bkhch .cs b').forEach(b=>b.textContent='7');document.querySelectorAll('.bkhch .cw b').forEach(b=>b.textContent='4');R.querySelectorAll('.bkc2 .bkmh2 h2 span').forEach(b=>b.textContent='7');R.querySelectorAll('.bkc3 .bkmh2 h2 span').forEach(b=>b.textContent='4');
const H=`
/* hero like Markets: text, then the mark right beside it */
@media(min-width:761px){html body #app .clhead.bkhd.bkhub:is(#zz#zz#zz,div){grid-template-columns:minmax(0,max-content) auto!important;justify-content:start!important;align-items:center!important;column-gap:clamp(28px,4.5vw,88px)!important}
html body #app .bkhub>.bkhtx:is(#zz,div){max-width:640px}
html body #app .bkhub>.bkhbig:is(#zz#zz,span){width:clamp(170px,19vw,196px)!important;height:clamp(170px,19vw,196px)!important;margin:0!important;justify-self:start!important;align-self:center!important}}
/* header buttons: one style for all three, the dashed tiles go */
@media(min-width:761px){html body #app .bkrow3 .bkmh2 .bknew2:is(#zz#zz#zz#zz#zz#zz,button){display:inline-flex!important}
html body #app .bkrow3 .bkghost:is(#zz#zz#zz#zz,button){display:none!important}
html body #app .bkrow3 .bkc2 .bknew2:is(#zz#zz#zz#zz#zz#zz,button)::after{content:''}
}`;
const SEE=(sel,k,label)=>{const cb=R.querySelector(sel+' .bkcb');cb.querySelectorAll('.bkr2').forEach((c,i)=>c.classList.toggle('mkhide',i>=k));let a=cb.querySelector('.mksee');if(!a){a=document.createElement('a');a.className='mksee';a.href='javascript:void 0';cb.appendChild(a)}const n=cb.querySelectorAll('.bkr2').length;a.innerHTML=`See all ${n} ${label} <span>›</span>`;a.style.display=n>k?'':'none'};
const SEECSS=`html body #app .bkcb>.bkr2.mkhide:is(#zz#zz#zz#zz,div){display:none!important}html body #app .mksee{display:flex;align-items:center;justify-content:center;gap:6px;height:44px;border-radius:12px;border:1px solid var(--hair);color:var(--bone);font:600 13.5px Inter,sans-serif;text-decoration:none;background:rgba(255,255,255,.03)}html body #app .mksee span{color:var(--smoke)}`;
let L='';
if(lay==='L1'){SEE('.bkc2',3,'lots for sale');SEE('.bkc3',3,'want lists');
 L=`@media(min-width:761px){html body .bkrow3:is(#zz,div){align-items:start!important}html body #app .bkall2:is(#zz,section){height:auto!important}}${SEECSS}`}
if(lay==='L2'){SEE('.bkc2',4,'lots for sale');SEE('.bkc3',4,'want lists');
 L=`@media(min-width:761px){html body .bkrow3:is(#zz#zz,div){grid-template-columns:1fr 1fr!important;align-items:start!important;row-gap:26px!important}
 html body .bkrow3>.bkc1:is(#zz,section){grid-column:1/-1;order:0!important}html body .bkrow3>.bkc3{order:1!important}html body .bkrow3>.bkc2{order:2!important}
 html body #app .bkall2:is(#zz#zz,section){display:grid!important;grid-template-columns:minmax(220px,.9fr) minmax(0,1.6fr) 220px;align-items:center;column-gap:28px;padding:18px 22px!important;height:auto!important}
 html body #app .bkall2>.bka2t{grid-column:1;grid-row:1}html body #app .bkall2>.bka2v{grid-column:2;grid-row:1/3;margin:0!important}
 html body #app .bkall2>.bka2b:is(#zz,div){grid-column:3;grid-row:1/3;display:flex!important;flex-direction:column!important;gap:8px!important;margin:0!important}
 html body #app .bkall2>.bka2b>*{width:100%!important;height:42px!important;min-height:42px!important;flex:none!important}}${SEECSS}`}
if(lay==='L3'){
 if(!R.querySelector('.mkmgr')){const P=document.createElement('section');P.className='bkcol mkmgr';
  const rows=(sel,kind)=>[...R.querySelectorAll(sel+' .bkr2')].map(c=>{const t=c.querySelector('.bkmrt b').textContent,m=c.querySelector('.bkmrt small')?.textContent||'',v=c.querySelector('.bkr2v')?.textContent||'',s=c.querySelector('.bkr2s')?.textContent||'',art=c.querySelector('.bkmrc').outerHTML;return `<a class="mgr ${kind}" href="javascript:void 0">${art}<span class="mgt"><b>${t}</b><small>${m}</small></span><span class="mgs">${s}</span><b class="mgv">${v}</b><span class="mgc">›</span></a>`}).join('');
  P.innerHTML=`<div class="bkmh2 mgtop"><h2>Your baskets</h2></div><div class="mgbox"><div class="bkmh2 mgh"><div class="mgtabs"><button class="on">Selling <i>7</i></button><button>Want lists <i>4</i></button></div><button type="button" class="bknew2 mgnew">＋ New lot</button></div>
  <div class="mgbar"><span class="mgq">⌕ Search your baskets</span><span class="mgchip on">All</span><span class="mgchip">Live</span><span class="mgchip">Not posted</span><span class="mgsort">Newest ▾</span></div>
  <div class="mglist">${rows('.bkc2','sl')}</div></div>`;R.appendChild(P)}
 L=`@media(min-width:761px){html body .bkrow3:is(#zz#zz,div){grid-template-columns:minmax(0,1fr) minmax(0,1.5fr)!important;align-items:start!important}
 html body .bkrow3>.bkc2,html body .bkrow3>.bkc3{display:none!important}html body .bkrow3>.bkc1{order:0!important;position:sticky;top:84px}html body .bkrow3>.mkmgr{order:1}
 html body #app .bkall2:is(#zz,section){height:auto!important}}
 html body #app .mgbox{border:1px solid var(--hair);border-radius:16px;background:rgba(255,255,255,.03);padding:14px 16px 8px}html body #app .mgtop h2{font:700 19px 'Space Grotesk',sans-serif;margin:0}html body #app .mgtop{display:flex;align-items:center;min-height:30px;margin:6px 0 10px!important}
 html body #app .mgh{display:flex;align-items:center;justify-content:space-between;margin:0 0 12px!important}
 html body #app .mgtabs{display:inline-flex;gap:4px;padding:3px;border-radius:999px;box-shadow:inset 0 0 0 1px var(--hair)}
 html body #app .mgtabs button{border:0;background:none;color:var(--mist);font:600 14px Inter,sans-serif;padding:7px 14px;border-radius:999px}
 html body #app .mgtabs button.on{background:rgba(255,255,255,.12);color:var(--bone)}html body #app .mgtabs i{font-style:normal;color:var(--smoke);margin-left:4px}
 html body #app .mgnew{display:inline-flex!important}
 html body #app .mgbar{display:flex;align-items:center;gap:8px;padding:0 0 10px;border-bottom:1px solid var(--hair);flex-wrap:wrap}
 html body #app .mgq{flex:1;min-width:180px;height:34px;display:flex;align-items:center;padding:0 12px;border-radius:999px;box-shadow:inset 0 0 0 1px var(--hair);color:var(--smoke);font:500 13px Inter,sans-serif}
 html body #app .mgchip{height:30px;display:inline-flex;align-items:center;padding:0 12px;border-radius:999px;box-shadow:inset 0 0 0 1px var(--hair);color:var(--mist);font:500 12.5px Inter,sans-serif}html body #app .mgchip.on{background:rgba(255,255,255,.12);color:var(--bone)}
 html body #app .mgsort{color:var(--mist);font:500 12.5px Inter,sans-serif;margin-left:4px}
 html body #app .mglist{max-height:430px;overflow:auto}
 html body #app .mgr{display:grid;grid-template-columns:44px minmax(0,1fr) auto 80px 14px;align-items:center;gap:12px;padding:9px 2px;border-bottom:1px solid var(--hair);text-decoration:none;color:var(--bone)}
 html body #app .mgr .bkmrc{width:44px!important;height:44px!important}
 html body #app .mgt{min-width:0;display:flex;flex-direction:column}html body #app .mgt b{font:600 14.5px Inter,sans-serif;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}html body #app .mgt small{color:var(--smoke);font:500 12px Inter,sans-serif}
 html body #app .mgs{font:500 12px Inter,sans-serif;color:var(--kind);white-space:nowrap}html body #app .mgv{text-align:right;font:700 15px Inter,sans-serif}html body #app .mgc{color:var(--smoke)}`}
const S={0:'',
 B:`html body #app .clhead.bkhd.bkhub:is(#zz#zz#zz#zz,div){padding:26px 30px!important;margin-top:22px!important;border-radius:24px!important;background:linear-gradient(115deg,color-mix(in srgb,var(--cobra) 16%,var(--pg)) 0%,var(--pg) 55%,color-mix(in srgb,var(--kind) 15%,var(--pg)) 100%)!important;box-shadow:inset 0 0 0 1px rgba(255,255,255,.1)!important}`,
 M:`html body #app .w.hero.hubhd:is(#zz#zz#zz,div){padding:26px 30px!important;margin-top:22px!important;border-radius:24px!important;background:linear-gradient(115deg,color-mix(in srgb,var(--cobra) 16%,var(--pg)) 0%,var(--pg) 55%,color-mix(in srgb,var(--kind) 15%,var(--pg)) 100%)!important;box-shadow:inset 0 0 0 1px rgba(255,255,255,.1)!important}`};
css.textContent=H+L+(S[spec]||'');return lay+'/'+spec};
