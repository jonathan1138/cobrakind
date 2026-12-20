// Dec 20 mock (B+C): view cards under All my stuff drive the manager on the right. Views: My collection (items), For sale, Want lists, Offers, Not posted, Sold
window.comboMock=view=>{const R=document.querySelector('#app .bkrow3');if(!R)return 'no';
const css=document.getElementById('cbmock')||document.head.appendChild(Object.assign(document.createElement('style'),{id:'cbmock'}));
const c1=R.querySelector('.bkc1'),hd=c1.querySelector('.bkmh2');
const art=(R.querySelector('.bkc2 .bkr2 .bkmrc')||{}).outerHTML||'';
const IA=[...c1.querySelectorAll('.bkall2 .bkmrc>span')].map(s=>s.innerHTML);
document.querySelectorAll('.hchips .cs b').forEach(b=>b.textContent='10');document.querySelectorAll('.hchips .cw b').forEach(b=>b.textContent='4');
// the view cards
const V=[['coll','My collection','$3,780','4 items · 4 on profile',''],['sale','For sale','$14,560','10 lots · 6 live','k'],['want','Want lists','$2,310','4 lists · 23 wants','c'],['offer','Offers waiting','1','Sega CD bundle','g'],['znp','Not posted','3','lots ready to post',''],['sold','Sold','$1,240','3 pieces this month','']];
c1.querySelectorAll('.cbtiles').forEach(e=>e.remove());
c1.insertAdjacentHTML('beforeend',`<div class="cbtiles">${V.map(([k,l,b,i,c])=>`<a class="cbt${k===view?' on':''}" href="javascript:void 0"><small>${l}</small><b class="${c}">${b}</b><i>${i}</i></a>`).join('')}</div>`);
// right side: the same header as Collections (cloned, so the font and height match)
R.querySelectorAll('.cbsec').forEach(e=>e.remove());
const S=document.createElement('section');S.className='bkcol cbsec';const H=hd.cloneNode(true);H.querySelector('h2').textContent='Your baskets';
const nb=H.querySelector('.bknew2');if(nb){nb.removeAttribute('data-stadd');nb.textContent=view==='want'?'＋ New want list':view==='coll'?'＋ Add to collection':'＋ New lot';nb.classList.add(view==='want'?'cw2':view==='coll'?'cc2':'cs2')}
H.querySelectorAll('svg').forEach(x=>x.remove());S.appendChild(H);
const SN=['SNES lot','Genesis does what','N64 four-player','Pinball parts bin','Game Boy in a box','Atari 2600 starter','PS1 greatest hits','Sega CD bundle','Neo Geo pocket set','Virtual Boy, all 14'];
const STs=[['Live as a Lot','zlv'],['Live in Each Market','zlv'],['Not posted','znp'],['Live as a Lot','zlv'],['Sold 2 of 5','zsd'],['Not posted','znp'],['Live in Each Market','zlv'],['Offer waiting','zof'],['Live as a Lot','zlv'],['Not posted','znp']];
const MKs=['Retro video games','Retro video games','Retro video games','Pinball machines','Retro video games','Retro video games','Modern video games','Retro video games','Retro video games','Retro video games'];
const IN=['Super Mario World','Contra','F-Zero','Gorgar'],IM=['Retro video games','Retro video games','Retro video games','Pinball machines'],IC=['Complete in box · SNES 1992','Complete in box · NES 1988','Complete in box · SNES 1992','Excellent · Williams 1979'],IS=[['Public','zpb'],['Public','zpb'],['In SNES lot','zlv'],['Public','zpb']],IV=['$71','$206','$276','$3,230'],IP=['','$150','','$2,900'];
let title,chips,head,rows,bar='';
if(view==='coll'){title=['My collection','4 items'];chips=[['All',4,1],['Public',4],['Private',0],['In a lot',1],['Not in a lot',3],['No Paid price',2]];head=['','','Item','Status','Paid','Value',''];
 rows=IN.map((n,i)=>`<label class="cbr it"><input type="checkbox"${i===0||i===1?' checked':''}><span class="bkmrc n1"><span>${IA[i]||''}</span></span><span class="cbtx"><b>${n}</b><small>${IC[i]} · ${IM[i]}</small></span><span class="cbs ${IS[i][1]}">${IS[i][0]}</span><span class="cbu">${IP[i]||'<em>Set</em>'}</span><b class="cbv">${IV[i]}</b><span class="cbc">⋯</span></label>`).join('');
 bar=`<div class="cbsel"><b>2 selected</b><button class="sl">Sell as a lot</button><button>Sell each</button><button>Make private</button><button class="x">Clear</button></div>`}
else{const keep=view==='znp'?[2,5,9]:view==='offer'?[7]:view==='sold'?[4]:[0,1,2,3,4,5,6,7,8,9];const isW=view==='want';
 const WN=['NES black box','Zelda everything','Pokémon gen 1','SNES RPGs'];
 title=isW?['Want lists','4 lists']:view==='sale'?['For sale','10 lots']:view==='offer'?['Offers waiting','1 lot']:view==='znp'?['Not posted','3 lots']:['Sold','1 lot'];
 chips=isW?[['All',4,1],['Live',2],['Not posted',2],['Found some',1]]:[['All',10,view==='sale'],['Live',6,view==='live'],['Not posted',3,view==='znp'],['Offers',1,view==='offer'],['Sold some',1,view==='sold']];
 head=['','','Basket','Status','Updated','Value',''];
 const L=isW?[0,1,2,3]:keep;
 rows=L.map(i=>{const n=isW?WN[i]:SN[i],st=isW?[['Live in Each Market','zlv'],['Not posted','znp'],['Live in Each Market','zlv'],['Found 2 of 6','zsd']][i]:STs[i];return `<a class="cbr" href="javascript:void 0"><span></span>${art}<span class="cbtx"><b>${n}</b><small>${isW?(3+i)+' wants':(2+i%5)+' items'} · ${MKs[i]}</small></span><span class="cbs ${st[1]}">${st[0]}</span><span class="cbu">${['2h','1d','3d','5d','1w','2w','3w','1mo','1mo','2mo'][i]}</span><b class="cbv">$${(isW?(206+i*311):(348+i*417)).toLocaleString()}</b><span class="cbc">›</span></a>`}).join('')}
S.insertAdjacentHTML('beforeend',`<div class="cbbox"><div class="cbh"><h3>${title[0]} <span>${title[1]}</span></h3><span class="cbsort">Newest ▾</span></div>
 <div class="cbbar"><span class="cbq">⌕&nbsp; Search ${view==='coll'?'your collection':'your baskets'}</span>${chips.map(([l,n,on])=>`<span class="cbchip${on?' on':''}">${l} <i>${n}</i></span>`).join('')}</div>
 ${bar}<div class="cbhead${view==='coll'?' it':''}">${head.map(h=>`<span>${h}</span>`).join('')}</div><div class="cblist">${rows}</div></div>`);
R.appendChild(S);
css.textContent=`@media(min-width:761px){html body #app .bkrow3:is(#zz#zz,div){grid-template-columns:minmax(0,1fr) minmax(0,1.9fr)!important;align-items:start!important}
 html body #app .bkrow3>.bkc1:is(#zz,section){order:0!important}html body #app .bkrow3>.bkc2,html body #app .bkrow3>.bkc3{display:none!important}html body #app .bkall2:is(#zz,section){height:auto!important}}
html body #app .cbtiles{margin-top:12px;display:grid;grid-template-columns:1fr 1fr;gap:10px}
html body #app .cbt{border:1px solid var(--hair);border-radius:14px;padding:10px 12px;background:rgba(255,255,255,.03);display:flex;flex-direction:column;gap:2px;text-decoration:none;color:var(--bone);cursor:pointer}
html[data-theme=light] body #app .cbt,html[data-theme=light] body #app .cbbox{background:#000}
html body #app .cbt.on{box-shadow:inset 0 0 0 2px var(--bone);border-color:transparent}
html body #app .cbt small{color:var(--mist);font:600 12.5px Inter,sans-serif}html body #app .cbt b{font:700 20px 'Space Grotesk',sans-serif}html body #app .cbt b.k{color:var(--kind)}html body #app .cbt b.c{color:var(--cobra)}html body #app .cbt b.g{color:var(--up)}html body #app .cbt i{font-style:normal;color:var(--smoke);font:500 12px Inter,sans-serif}
html body #app .cbsec .bknew2.cs2{color:var(--kind)!important}html body #app .cbsec .bknew2.cw2{color:var(--cobra)!important}
html body #app .cbbox{border:1px solid var(--hair);border-radius:16px;background:rgba(255,255,255,.03);padding:14px 16px 8px}
html body #app .cbh{display:flex;align-items:baseline;justify-content:space-between;margin-bottom:10px}html body #app .cbh h3{margin:0;font:700 17px 'Space Grotesk',sans-serif}html body #app .cbh h3 span{color:var(--smoke);font:500 13px Inter,sans-serif;margin-left:6px}html body #app .cbsort{color:var(--mist);font:500 12.5px Inter,sans-serif}
html body #app .cbbar{display:flex;align-items:center;gap:8px;flex-wrap:wrap;padding-bottom:10px}
html body #app .cbq{flex:1 1 200px;height:34px;display:flex;align-items:center;padding:0 12px;border-radius:999px;box-shadow:inset 0 0 0 1px var(--hair);color:var(--smoke);font:500 13px Inter,sans-serif}
html body #app .cbchip{height:30px;display:inline-flex;align-items:center;gap:5px;padding:0 12px;border-radius:999px;box-shadow:inset 0 0 0 1px var(--hair);color:var(--mist);font:500 12.5px Inter,sans-serif}html body #app .cbchip.on{background:rgba(255,255,255,.12);color:var(--bone)}html body #app .cbchip i{font-style:normal;color:var(--smoke)}
html body #app .cbsel{display:flex;align-items:center;gap:8px;padding:8px 10px;margin:0 0 8px;border-radius:12px;background:rgba(255,255,255,.07)}html body #app .cbsel b{font:700 13.5px Inter,sans-serif;margin-right:auto}
html body #app .cbsel button{border:0;border-radius:999px;padding:6px 12px;font:600 12.5px Inter,sans-serif;background:rgba(255,255,255,.1);color:var(--bone)}html body #app .cbsel button.sl{background:var(--kind);color:#04110a}html body #app .cbsel button.x{background:none;color:var(--mist)}
html body #app .cbhead,html body #app .cbr{display:grid;grid-template-columns:18px 44px minmax(0,1fr) 140px 64px 84px 14px;align-items:center;gap:12px}

html body #app .cbhead{padding:8px 2px;border-top:1px solid var(--hair);border-bottom:1px solid var(--hair);font:600 11.5px Inter,sans-serif;color:var(--smoke);text-transform:uppercase;letter-spacing:.05em}html body #app .cbhead>:nth-child(6){text-align:right}
html body #app .cbr{padding:9px 2px;border-bottom:1px solid var(--hair);text-decoration:none;color:var(--bone)}html body #app .cbr input{width:16px;height:16px;accent-color:var(--kind)}
html body #app .cbr .bkmrc{width:44px!important;height:44px!important}
html body #app .cbtx{min-width:0;display:flex;flex-direction:column}html body #app .cbtx b{font:600 14.5px Inter,sans-serif;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}html body #app .cbtx small{color:var(--smoke);font:500 12px Inter,sans-serif;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
html body #app .cbs{justify-self:start;font:600 11.5px Inter,sans-serif;padding:3px 9px;border-radius:999px;white-space:nowrap}
html body #app .cbs.zlv{color:var(--kind);box-shadow:inset 0 0 0 1px color-mix(in srgb,var(--kind) 55%,transparent)}html body #app .cbs.znp,html body #app .cbs.zpb{color:var(--mist);box-shadow:inset 0 0 0 1px var(--hair)}html body #app .cbs.zsd{color:var(--up);box-shadow:inset 0 0 0 1px color-mix(in srgb,var(--up) 50%,transparent)}html body #app .cbs.zof{color:#04110a;background:var(--up)}
html body #app .cbu{color:var(--smoke);font:500 12.5px Inter,sans-serif}html body #app .cbu em{font-style:normal;color:var(--ckm);font-weight:600}html body #app .cbv{text-align:right;font:700 15px Inter,sans-serif}html body #app .cbc{color:var(--smoke)}`;
return view};
