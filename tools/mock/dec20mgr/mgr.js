// Dec 20 mocks: Baskets manager without the grey gap under Collections. A: Collection on top, manager full width.
// B: a sticky sidebar (All my stuff, what needs you, filters) beside the manager. C: a fixed-height dashboard, the list scrolls inside
window.mgrMock=v=>{const R=document.querySelector('#app .bkrow3');if(!R)return 'no';
const css=document.getElementById('mgrmock')||document.head.appendChild(Object.assign(document.createElement('style'),{id:'mgrmock'}));
const SN=['SNES lot','Genesis does what','N64 four-player','Pinball parts bin','Game Boy in a box','Atari 2600 starter','PS1 greatest hits','Sega CD bundle','Neo Geo pocket set','Virtual Boy, all 14'];
const ST=[['Live as a Lot','s-lv'],['Live in Each Market','s-lv'],['Not posted','s-np'],['Live as a Lot','s-lv'],['Sold 2 of 5','s-sd'],['Not posted','s-np'],['Live in Each Market','s-lv'],['Offer waiting','s-of'],['Live as a Lot','s-lv'],['Not posted','s-np']];
const MK=['Retro video games','Retro video games','Retro video games','Pinball machines','Retro video games','Retro video games','Modern video games','Retro video games','Retro video games','Retro video games'];
const c0=R.querySelector('.bkc2 .bkr2'),art=c0?c0.querySelector('.bkmrc').outerHTML:'';
const rows=n=>Array.from({length:n},(_,i)=>`<a class="mg2r" href="javascript:void 0">${art}<span class="mg2t"><b>${SN[i]}</b><small>${2+i%5} items · ${MK[i]}</small></span><span class="mg2s ${ST[i][1]}">${ST[i][0]}</span><span class="mg2u">${['2h','1d','3d','5d','1w','2w','3w','1mo','1mo','2mo'][i]}</span><b class="mg2v">$${(348+i*417).toLocaleString()}</b><span class="mg2c">›</span></a>`).join('');
const N=10;
document.querySelectorAll('.hchips .cs b').forEach(b=>b.textContent=N);document.querySelectorAll('.hchips .cw b').forEach(b=>b.textContent='4');
const panel=(tall)=>`<div class="mg2box"><div class="mg2h"><div class="mg2tabs"><button class="on">Selling <i>${N}</i></button><button>Want lists <i>4</i></button></div><div class="mg2new"><button class="bknew2 mg2b sl">＋ New lot</button></div></div>
 <div class="mg2bar"><span class="mg2q">⌕&nbsp; Search your baskets</span><span class="mg2chip on">All</span><span class="mg2chip">Live <i>6</i></span><span class="mg2chip">Not posted <i>3</i></span><span class="mg2chip">Offers <i>1</i></span><span class="mg2sort">Newest ▾</span></div>
 <div class="mg2head"><span></span><span>Basket</span><span>Status</span><span>Updated</span><span>Value</span><span></span></div>
 <div class="mg2list${tall?' tall':''}">${rows(N)}</div>${tall?`<div class="mg2more">Showing 6 of ${N} · scroll the list, or <b>see them all ›</b></div>`:''}</div>`;
const B=`html body #app .mg2box{border:1px solid var(--hair);border-radius:16px;background:rgba(255,255,255,.03);padding:14px 16px 8px}
html[data-theme=light] body #app .mg2box{background:#000}
html body #app .mg2h{display:flex;align-items:center;justify-content:space-between;margin-bottom:12px}
html body #app .mg2tabs{display:inline-flex;gap:4px;padding:3px;border-radius:999px;box-shadow:inset 0 0 0 1px var(--hair)}
html body #app .mg2tabs button{border:0;background:none;color:var(--mist);font:600 14px Inter,sans-serif;padding:7px 14px;border-radius:999px}html body #app .mg2tabs button.on{background:rgba(255,255,255,.12);color:var(--bone)}html body #app .mg2tabs i{font-style:normal;color:var(--smoke);margin-left:4px}
html body #app .mg2b{display:inline-flex!important}
html body #app .mg2bar{display:flex;align-items:center;gap:8px;flex-wrap:wrap;padding-bottom:10px}
html body #app .mg2q{flex:1;min-width:200px;height:34px;display:flex;align-items:center;padding:0 12px;border-radius:999px;box-shadow:inset 0 0 0 1px var(--hair);color:var(--smoke);font:500 13px Inter,sans-serif}
html body #app .mg2chip{height:30px;display:inline-flex;align-items:center;gap:5px;padding:0 12px;border-radius:999px;box-shadow:inset 0 0 0 1px var(--hair);color:var(--mist);font:500 12.5px Inter,sans-serif}html body #app .mg2chip.on{background:rgba(255,255,255,.12);color:var(--bone)}html body #app .mg2chip i{font-style:normal;color:var(--smoke)}
html body #app .mg2sort{color:var(--mist);font:500 12.5px Inter,sans-serif;margin-left:4px}
html body #app .mg2head,html body #app .mg2r{display:grid;grid-template-columns:44px minmax(0,1fr) 150px 70px 90px 14px;align-items:center;gap:12px}
html body #app .mg2head{padding:8px 2px;border-top:1px solid var(--hair);border-bottom:1px solid var(--hair);font:600 11.5px Inter,sans-serif;color:var(--smoke);text-transform:uppercase;letter-spacing:.05em}html body #app .mg2head>:nth-child(5){text-align:right}
html body #app .mg2r{padding:9px 2px;border-bottom:1px solid var(--hair);text-decoration:none;color:var(--bone)}
html body #app .mg2r .bkmrc{width:44px!important;height:44px!important}
html body #app .mg2t{min-width:0;display:flex;flex-direction:column}html body #app .mg2t b{font:600 14.5px Inter,sans-serif;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}html body #app .mg2t small{color:var(--smoke);font:500 12px Inter,sans-serif;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
html body #app .mg2s{justify-self:start;font:600 11.5px Inter,sans-serif;padding:3px 9px;border-radius:999px;white-space:nowrap}
html body #app .mg2s.s-lv{color:var(--kind);box-shadow:inset 0 0 0 1px color-mix(in srgb,var(--kind) 55%,transparent)}html body #app .mg2s.s-np{color:var(--mist);box-shadow:inset 0 0 0 1px var(--hair)}html body #app .mg2s.s-sd{color:var(--like,var(--up));box-shadow:inset 0 0 0 1px color-mix(in srgb,var(--up) 50%,transparent)}html body #app .mg2s.s-of{color:#04110a;background:var(--up)}
html body #app .mg2u{color:var(--smoke);font:500 12.5px Inter,sans-serif}html body #app .mg2v{text-align:right;font:700 15px Inter,sans-serif}html body #app .mg2c{color:var(--smoke)}
html body #app .mg2list.tall{max-height:312px;overflow:auto}
html body #app .mg2more{padding:10px 2px 4px;color:var(--smoke);font:500 12.5px Inter,sans-serif}html body #app .mg2more b{color:var(--bone)}
html body #app .bkrow3>.bkc2,html body #app .bkrow3>.bkc3{display:none!important}
html body #app .mg2top h2{font:700 19px 'Space Grotesk',sans-serif;margin:0}html body #app .mg2top{display:flex;align-items:center;justify-content:space-between;min-height:30px;margin:0 0 10px}`;
const sec=(cls,inner)=>{let S=R.querySelector('.mg2sec');if(S)S.remove();S=document.createElement('section');S.className='bkcol mg2sec '+cls;S.innerHTML=inner;R.appendChild(S);return S};
let L='';
if(v==='A'){sec('a',`<div class="mg2top"><h2>Your baskets</h2></div>`+panel(false));
 L=`@media(min-width:761px){html body #app .bkrow3:is(#zz#zz,div){grid-template-columns:1fr!important;row-gap:26px!important}html body #app .bkrow3>.bkc1{order:0!important}
 html body #app .bkall2:is(#zz#zz,section){display:grid!important;grid-template-columns:minmax(230px,.9fr) minmax(0,1.7fr) 210px;align-items:center;column-gap:28px;padding:18px 22px!important;height:auto!important}
 html body #app .bkall2>.bka2t{grid-column:1;grid-row:1}html body #app .bkall2>.bka2v{grid-column:2;grid-row:1/3;margin:0!important}
 html body #app .bkall2>.bka2b:is(#zz,div){grid-column:3;grid-row:1/3;display:flex!important;flex-direction:column!important;gap:8px!important;margin:0!important}
 html body #app .bkall2>.bka2b>*{width:100%!important;height:42px!important;min-height:42px!important;flex:none!important}}`}
if(v==='B'){const side=`<div class="mg2side"><div class="mg2sh"><b>Needs you</b></div>
  <a class="mg2nd of"><span>Offer on <b>Sega CD bundle</b></span><i>$2,900</i></a><a class="mg2nd"><span><b>3 lots</b> not posted yet</span><i>›</i></a><a class="mg2nd"><span><b>2 items</b> without a Paid price</span><i>›</i></a>
  <div class="mg2sh"><b>Show</b></div><a class="mg2f on">All baskets <i>14</i></a><a class="mg2f">Live <i>6</i></a><a class="mg2f">Not posted <i>3</i></a><a class="mg2f">Sold <i>2</i></a><a class="mg2f">Want lists <i>4</i></a></div>`;
 R.querySelector('.bkc1').insertAdjacentHTML('beforeend',side);
 sec('b',`<div class="mg2top"><h2>Your baskets</h2></div>`+panel(false));
 L=`@media(min-width:761px){html body #app .bkrow3:is(#zz#zz,div){grid-template-columns:minmax(0,1fr) minmax(0,1.9fr)!important;align-items:start!important}
 html body #app .bkrow3>.bkc1:is(#zz,section){order:0!important;position:sticky;top:84px}html body #app .bkall2:is(#zz,section){height:auto!important}}
 html body #app .mg2side{margin-top:14px;border:1px solid var(--hair);border-radius:16px;padding:10px 12px 8px;background:rgba(255,255,255,.03)}html[data-theme=light] body #app .mg2side{background:#000}
 html body #app .mg2sh{padding:6px 4px;font:700 13px 'Space Grotesk',sans-serif;color:var(--mist);text-transform:uppercase;letter-spacing:.06em}html body #app .mg2sh+*{border-top:1px solid var(--hair)}
 html body #app .mg2nd,html body #app .mg2f{display:flex;align-items:center;justify-content:space-between;gap:8px;padding:9px 6px;border-bottom:1px solid var(--hair);color:var(--bone);font:500 13.5px Inter,sans-serif;text-decoration:none}
 html body #app .mg2nd i,html body #app .mg2f i{font-style:normal;color:var(--smoke)}html body #app .mg2nd.of i{color:#04110a;background:var(--up);border-radius:999px;padding:2px 9px;font-weight:700}
 html body #app .mg2f.on{background:rgba(255,255,255,.08);border-radius:10px;border-bottom-color:transparent;font-weight:700}html body #app .mg2f:last-child{border-bottom:0}`}
if(v==='C'){const tot=`<div class="mg2tiles"><div><small>For sale</small><b class="k">$14,560</b><i>10 lots · 6 live</i></div><div><small>Want lists</small><b class="c">$2,310</b><i>4 lists · 23 wants</i></div><div><small>Offers waiting</small><b>1</b><i>Sega CD bundle</i></div><div><small>Sold this month</small><b>$1,240</b><i>3 pieces</i></div></div>`;
 R.querySelector('.bkc1').insertAdjacentHTML('beforeend',tot);
 sec('c',`<div class="mg2top"><h2>Your baskets</h2></div>`+panel(true));
 L=`@media(min-width:761px){html body #app .bkrow3:is(#zz#zz,div){grid-template-columns:minmax(0,1fr) minmax(0,1.9fr)!important;align-items:start!important}
 html body #app .bkrow3>.bkc1:is(#zz,section){order:0!important}html body #app .bkall2:is(#zz,section){height:auto!important}}
 html body #app .mg2tiles{margin-top:12px;display:grid;grid-template-columns:1fr 1fr;gap:10px}
 html body #app .mg2tiles>div{border:1px solid var(--hair);border-radius:14px;padding:10px 12px;background:rgba(255,255,255,.03);display:flex;flex-direction:column;gap:2px}html[data-theme=light] body #app .mg2tiles>div{background:#000}
 html body #app .mg2tiles small{color:var(--mist);font:500 12.5px Inter,sans-serif}html body #app .mg2tiles b{font:700 20px 'Space Grotesk',sans-serif}html body #app .mg2tiles b.k{color:var(--kind)}html body #app .mg2tiles b.c{color:var(--cobra)}html body #app .mg2tiles i{font-style:normal;color:var(--smoke);font:500 12px Inter,sans-serif}`}
css.textContent=B+L;return v};
