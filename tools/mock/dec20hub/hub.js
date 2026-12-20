// Dec 20 mock: Baskets page = Collections hub (centered card + grey totals wings) + Your lots and listings (cards left, manager right)
window.spk=(seed,up,c,bars)=>{let x=seed*9301%233,v=50,p=[];for(let i=0;i<30;i++){x=(x*9301+49297)%233280;v+=(x/233280-.5)*16+(up?.6:-.6);v=Math.max(12,Math.min(88,v));p.push(v)}
 if(bars)return `<svg viewBox="0 0 120 34" preserveAspectRatio="none">${p.map((v,i)=>`<rect x="${i*4}" y="${34-v*.34}" width="2.6" height="${v*.34}" fill="${c}" opacity=".55"/>`).join('')}</svg>`;
 const d=p.map((v,i)=>`${i?'L':'M'}${(i*120/29).toFixed(1)} ${(34-v*.34).toFixed(1)}`).join('');
 return `<svg viewBox="0 0 120 34" preserveAspectRatio="none"><path d="${d}L120 34L0 34Z" fill="${c}" opacity=".12"/><path d="${d}" fill="none" stroke="${c}" stroke-width="1.6" vector-effect="non-scaling-stroke"/></svg>`};
window.hubCss=()=>{const css=document.getElementById('hubmock')||document.head.appendChild(Object.assign(document.createElement('style'),{id:'hubmock'}));css.textContent=`
#app .mk20,#app .mk20 *{box-sizing:border-box;font-family:Inter,sans-serif}
#app .mk20{--wing:color-mix(in srgb,var(--bone) 5.5%,transparent);--card:var(--pg);--num:600}
#app .mk20 .sh{display:flex;align-items:center;justify-content:space-between;gap:12px;margin:0 0 12px}
#app .mk20 .sh h2{margin:0;font:700 20px/1.2 'Space Grotesk',sans-serif;letter-spacing:-.01em;color:var(--bone)}
#app .mk20 .sh h2 small{font:500 13px Inter,sans-serif;color:var(--smoke);margin-left:8px;letter-spacing:0}
#app .mk20 .pill{display:inline-flex;align-items:center;gap:6px;height:32px;padding:0 14px;border-radius:999px;font:600 13.5px Inter,sans-serif;border:1px solid var(--hair);background:var(--card);color:var(--bone)}
#app .mk20 .pill.c{color:var(--kind);border-color:color-mix(in srgb,var(--kind) 45%,transparent);background:color-mix(in srgb,var(--kind) 8%,var(--card))}
#app .mk20 .pill.k{color:var(--cobra);border-color:color-mix(in srgb,var(--cobra) 45%,transparent);background:color-mix(in srgb,var(--cobra) 8%,var(--card))}
/* hub */
#app .mk20 .hub{display:grid;grid-template-columns:1fr minmax(0,1.55fr) 1fr;gap:0;border-radius:24px;background:var(--wing);padding:14px;align-items:stretch}
#app .mk20 .wing{display:flex;flex-direction:column;gap:0;padding:4px 18px;justify-content:center}
#app .mk20 .wing .wh{font:600 11.5px Inter,sans-serif;letter-spacing:.08em;text-transform:uppercase;color:var(--smoke);margin:4px 0 6px}
#app .mk20 .st{display:grid;grid-template-columns:1fr 92px;grid-template-rows:auto auto auto;column-gap:10px;padding:12px 0;border-top:1px solid var(--hair)}
#app .mk20 .wing .st:first-of-type{border-top:0}
#app .mk20 .st small{grid-column:1;font:500 13px Inter,sans-serif;color:var(--mist)}
#app .mk20 .st b{grid-column:1;font:var(--num) 20px/1.25 Inter,sans-serif;font-variant-numeric:tabular-nums;color:var(--bone);letter-spacing:-.01em}
#app .mk20 .st i{grid-column:1;font:600 12.5px Inter,sans-serif;font-style:normal}
#app .mk20 .st svg{grid-column:2;grid-row:1/4;width:92px;height:40px;align-self:center}
#app .mk20 .up{color:var(--like)}#app .mk20 .dn{color:var(--dislike)}#app .mk20 .c{color:var(--kind)}#app .mk20 .k{color:var(--cobra)}
#app .mk20 .st b.c{color:var(--kind)}#app .mk20 .st b.k{color:var(--cobra)}#app .mk20 .st b.up{color:var(--like)}
#app .mk20 .cc{position:relative;display:flex;flex-direction:column;gap:12px;padding:20px 22px;border-radius:20px;background:color-mix(in srgb,var(--kind) 12%,var(--card));box-shadow:0 0 0 1px color-mix(in srgb,var(--kind) 28%,transparent),0 10px 28px rgba(0,0,0,.25);text-decoration:none;color:var(--bone);cursor:pointer}
#app .mk20 .cc .top{display:flex;align-items:center;gap:12px}
#app .mk20 .cc .top .ph{display:grid;grid-template-columns:repeat(2,26px);gap:3px}
#app .mk20 .mk20 svg{}#app .mk20 :is(.ph,.strip,.tm)>span svg,#app .mk20 .tm svg{display:block;width:100%;height:100%}#app .mk20 .cc .top .ph span{overflow:hidden;width:26px;height:26px;border-radius:6px;background-size:cover;background-position:center;background-color:var(--hair)}
#app .mk20 .cc .top b{display:block;font:700 17px/1.2 'Space Grotesk',sans-serif}
#app .mk20 .cc .top small{display:block;font:500 13px Inter,sans-serif;color:var(--mist);margin-top:2px}
#app .mk20 .cc .top em{margin-left:auto;font:600 13.5px Inter,sans-serif;font-style:normal;color:var(--kind);white-space:nowrap}
#app .mk20 .cc .mid{display:flex;align-items:flex-end;gap:18px}
#app .mk20 .cc .mid .v b{display:block;font:600 34px/1.1 Inter,sans-serif;letter-spacing:-.02em;font-variant-numeric:tabular-nums}
#app .mk20 .cc .mid .v i{font:600 13px Inter,sans-serif;font-style:normal}
#app .mk20 .cc .mid svg{flex:1;height:58px}
#app .mk20 .cc .strip{display:grid;grid-template-columns:repeat(8,1fr);gap:6px}
#app .mk20 .cc .strip span{overflow:hidden;aspect-ratio:1;border-radius:9px;background-size:cover;background-position:center;background-color:var(--hair)}
#app .mk20 .cc .bt{display:flex;gap:10px}
#app .mk20 .cc .bt span{flex:1;display:flex;align-items:center;justify-content:center;height:42px;border-radius:999px;font:700 14px Inter,sans-serif}
#app .mk20 .cc .bt .a{background:#c8743a;color:#fff}html[data-theme=light] #app .mk20 .cc .bt .a{background:#3a8bc5}
#app .mk20 .cc .bt .b{background:var(--bone);color:var(--pg)}
#app .mk20 .vs{grid-column:1/-1;display:flex;align-items:center;gap:14px;margin:12px 4px 0;padding:10px 14px;border-radius:14px;background:var(--card);box-shadow:0 0 0 1px var(--hair)}
#app .mk20 .vs b{font:700 14px Inter,sans-serif}#app .mk20 .vs small{font:500 13px Inter,sans-serif;color:var(--mist)}#app .mk20 .vs svg{flex:1;height:30px}#app .mk20 .vs em{font:600 14px Inter,sans-serif;font-style:normal}
#app .mk20 .div{height:1px;background:var(--hair);margin:30px 0 26px}
/* lots + manager */
#app .mk20 .ll{display:grid;grid-template-columns:360px minmax(0,1fr);gap:22px;align-items:start}
#app .mk20 .ll .bmcards{margin:0}
#app .mk20 .mg{border-radius:20px;background:var(--card);box-shadow:0 0 0 1px var(--hair);padding:16px 18px 10px}
#app .mk20 .mg .mh{display:flex;align-items:center;gap:10px;margin-bottom:12px}
#app .mk20 .mg .mh b{font:700 17px 'Space Grotesk',sans-serif}#app .mk20 .mg .mh small{font:500 13px Inter,sans-serif;color:var(--smoke)}
#app .mk20 .mg .q{flex:1;max-width:260px;margin-left:auto;height:34px;border-radius:999px;border:1px solid var(--hair);display:flex;align-items:center;padding:0 12px;font:500 13.5px Inter,sans-serif;color:var(--smoke)}
#app .mk20 .tb{display:grid;grid-template-columns:minmax(0,2.2fr) 1.1fr 1.1fr 92px 20px;column-gap:12px;align-items:center}
#app .mk20 .th{padding:8px 0;border-bottom:1px solid var(--hair)}
#app .mk20 .th span{font:600 11.5px Inter,sans-serif;letter-spacing:.07em;text-transform:uppercase;color:var(--smoke);display:flex;align-items:center;gap:4px;cursor:pointer;white-space:nowrap}
#app .mk20 .tb.th span:nth-child(4){justify-content:flex-end}
#app .mk20 .th span i{font-style:normal;font-size:9px;opacity:.45}
#app .mk20 .th span.on{color:var(--bone)}#app .mk20 .th span.on i{opacity:1;color:var(--kind)}
#app .mk20 .rows{max-height:calc(8 * 58px);overflow:auto;scrollbar-width:thin}
#app .mk20 .tr{height:58px;border-bottom:1px solid var(--hair)}
#app .mk20 .tr:last-child{border-bottom:0}
#app .mk20 .tr .n{display:flex;align-items:center;gap:10px;min-width:0}
#app .mk20 .tr .n .tt{min-width:0}#app .mk20 .tr .n .tm{overflow:hidden;flex:none;width:38px;height:38px;border-radius:8px;background-size:cover;background-position:center;background-color:var(--hair)}
#app .mk20 .tr .n b{display:block;font:600 14.5px Inter,sans-serif;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
#app .mk20 .tr .n small{display:block;font:500 12.5px Inter,sans-serif;color:var(--smoke);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
#app .mk20 .tr .tg{justify-self:start;font:600 12px Inter,sans-serif;padding:3px 9px;border-radius:999px;border:1px solid color-mix(in srgb,var(--kind) 50%,transparent);color:var(--kind);white-space:nowrap}
#app .mk20 .tr .tx{font:500 13px Inter,sans-serif;color:var(--mist);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
#app .mk20 .tr .pr{text-align:right;font:600 14.5px Inter,sans-serif;font-variant-numeric:tabular-nums}
#app .mk20 .tr .ch{color:var(--smoke);font-size:16px}
#app .mk20 .more{display:flex;justify-content:space-between;font:500 12.5px Inter,sans-serif;color:var(--smoke);padding:10px 2px 2px}
#app .mk20 .empty{display:flex;flex-direction:column;align-items:center;text-align:center;gap:10px;padding:34px 20px 30px}
#app .mk20 .empty .ic{width:54px;height:54px;border-radius:16px;display:grid;place-items:center;background:color-mix(in srgb,var(--kind) 12%,transparent);color:var(--kind);font:700 24px Inter}
#app .mk20 .empty b{font:700 16px 'Space Grotesk',sans-serif}#app .mk20 .empty p{margin:0;max-width:420px;font:500 13.5px/1.5 Inter,sans-serif;color:var(--mist)}
#app .mk20 .empty .bb{display:flex;gap:10px;margin-top:4px}
#app .mk20 .anno{margin:10px 0 0;padding:8px 12px;border-radius:10px;border:1px dashed color-mix(in srgb,var(--cobra) 60%,transparent);font:500 12.5px/1.45 Inter,sans-serif;color:var(--mist)}
#app .mk20 .anno b{color:var(--cobra);font-weight:700}
`};
window.hubMock=(mode)=>{hubCss();const W=document.querySelector('.bkw2');const R=document.querySelector('.bkrow3');if(!W||!R)return 'no';
 document.querySelectorAll('.mk20').forEach(e=>e.remove());
 const imgs=[...document.querySelectorAll('.bkall2 svg.drw, .bkexr svg.drw')].map(i=>i.outerHTML.replace('<svg ','<svg preserveAspectRatio="xMidYMid slice" '));
 const im=i=>'';const iv=i=>imgs.length?imgs[i%imgs.length]:'';
 const st=(l,v,cl,ch,up,s,bars)=>`<div class="st"><small>${l}</small><b class="${cl}">${v}</b><i class="${up?'up':'dn'}">${up?'▲':'▼'} ${ch}</i>${spk(s,up,up?'var(--like)':'var(--dislike)',bars)}</div>`;
 const hub=`<section class="mk20"><div class="sh"><h2>Collections<small>past month</small></h2><span class="pill">＋ Add to collection</span></div>
 <div class="hub">
  <div class="wing"><div class="wh">What it's worth</div>${st('Collection value','$5,450','','0.6%',1,3)}${st('Sell-now value','$4,800','c','0.6%',1,5)}${st('Gain on what you paid','+$1,870','up','3.3%',1,7)}</div>
  <a class="cc"><div class="top"><span class="ph">${[0,1,2,3].map(i=>`<span>${iv(i)}</span>`).join('')}</span><span><b>All my stuff</b><small>5 items · 2 markets · 5 on your profile</small></span><em>Open collection ›</em></div>
   <div class="mid"><span class="v"><b>$5,450</b><i class="up">▲ $33 (0.6%) this month</i></span>${spk(11,1,'var(--like)')}</div>
   <div class="strip">${[0,1,2,3,4,5,6,7].map(i=>`<span>${iv(i+3)}</span>`).join('')}</div>
   <div class="bt"><span class="a">↗ Performance</span><span class="b">Sell some</span></div></a>
  <div class="wing"><div class="wh">Who wants it</div>${st('Buyers wanting yours','16','k','1.7%',1,9)}${st('Demand for yours','1.78×','k','4.6%',1,13)}${st('Sold lately','15','','21%',0,17,1)}</div>
  <div class="vs"><b>You vs your markets</b><small>both start at 100, 30 days</small>${spk(21,0,'var(--cobra)')}<em class="dn">−0.3 pts</em></div>
 </div>
 ${mode==='anno'?`<p class="anno"><b>Mock.</b> The whole centre card opens the full collection page. Grey wings carry the six totals and You vs your markets sits under them. All figures use one number font (Inter 600): 20px in the wings, 34px for the one hero value.</p>`:''}
 <div class="div"></div>
 <div class="sh"><h2>Your lots and listings</h2><span style="display:flex;gap:8px"><span class="pill c">＋ New Sell Lot</span><span class="pill k">＋ New Want Lot</span></span></div>
 <div class="ll"><div class="lc"></div><div class="mg"></div></div></section>`;
 R.insertAdjacentHTML('beforebegin',hub);const M=document.querySelector('.mk20');
 const cards=R.querySelector('.bmcards');if(cards)M.querySelector('.lc').appendChild(cards);R.style.display="none";R.classList.add("mkhid");
 const rows=[['SNES lot','For sale · 2 items','Live as a Lot','Retro video games','$348'],['Gorgar','Selling · part of Pinball pair lot','Posted','Pinball machines','$3,230'],['Fathom','Selling · part of Pinball pair lot','Posted','Pinball machines','$1,670'],['F-Zero','Selling','Posted','Retro video games','$276'],['NES want list','Want lot · 2 wants','Live as a Lot','Retro video games','$482'],['Black Knight','Want','Looking','Pinball machines','$2,100'],['Eight Ball Deluxe','Want · part of NES want list','Looking','Pinball machines','$650'],['Contra','Selling','Posted','Retro video games','$206'],['Super Mario World','Selling','Posted','Retro video games','$71'],['Tetris','Want','Looking','Retro video games','$18']];
 const g=M.querySelector('.mg');
 if(mode==='empty'){g.innerHTML=`<div class="mh"><b>Want list lots</b><small>0 lots</small></div><div class="tb th"><span>Basket</span><span>Status</span><span>Markets</span><span class="on">Value <i>▼</i></span><span></span></div>
  <div class="empty"><span class="ic">＋</span><b>No want lots yet</b><p>A want lot is one list of things you're after, at one price. Sellers can fill the whole thing in one deal. Start one and it lands here.</p><div class="bb"><span class="pill k">＋ New Want Lot</span><span class="pill">How lots work</span></div></div>`}
 else g.innerHTML=`<div class="mh"><b>Everything you have out there</b><small>${rows.length} · lots and listings</small><span class="q">⌕ Search your lots and listings</span></div>
  <div class="tb th"><span>Basket or item <i>▲▼</i></span><span>Status <i>▲▼</i></span><span>Markets <i>▲▼</i></span><span class="on">Value <i>▼</i></span><span></span></div>
  <div class="rows">${rows.map((r,i)=>`<div class="tb tr"><span class="n"><span class="tm">${iv(i+1)}</span><span class="tt"><b>${r[0]}</b><small>${r[1]}</small></span></span><span><span class="tg">${r[2]}</span></span><span class="tx">${r[3]}</span><span class="pr">${r[4]}</span><span class="ch">›</span></div>`).join('')}</div>
  <div class="more"><span>Showing 8 of ${rows.length}. Scroll for more</span><span>Click a column to sort</span></div>`;
 return 'ok'};
