// Dec 20 mock: full collection page — wide header, holdings table (12-row cap), Totals row, then Performance
window.collMock=(mode)=>{hubCss();const P=document.querySelector('.pfw.pfwide');if(!P)return 'no pfw';
 const css=document.getElementById('collmock')||document.head.appendChild(Object.assign(document.createElement('style'),{id:'collmock'}));css.textContent=`
 html body #app .pfw.pfwide.cm20:is(#zz#zz,div){display:flex!important;flex-direction:column;gap:18px}
 html body #app .cm20>.pfh:is(#zz#zz,section){display:none!important}
 html body #app .cm20>.pfperf:not(.pfbelow):is(#zz#zz,aside){display:grid!important;grid-template-columns:repeat(6,minmax(0,1fr));gap:12px;width:auto!important;position:static!important;max-height:none!important}
 html body #app .cm20>aside.pfperf .pftot{grid-column:1/-1;margin:0!important}
 html body #app .cm20>aside.pfperf .pfpst:is(#zz#zz,div){display:contents!important}
 html body #app .cm20>aside.pfperf .pfpcol{grid-column:1/-1}
 html body #app .cm20 .pfpt>b:is(#zz#zz,b){font:600 20px/1.25 Inter,sans-serif!important;letter-spacing:-.01em;font-variant-numeric:tabular-nums}
 html body #app .cm20 .pfb .pfv b,html body #app .cm20 .pfb .pfv>span:first-child{font-family:Inter,sans-serif!important;font-weight:600!important}
 #app .mk20.ct{border-radius:20px;background:var(--pg);box-shadow:0 0 0 1px var(--hair);padding:16px 18px 10px}
 #app .mk20 .ctt{display:grid;grid-template-columns:28px minmax(0,2.4fr) 1.3fr 1.2fr 1.3fr 104px 112px 96px 26px;column-gap:14px;align-items:center}
 #app .mk20 .ctt.th span:nth-child(n+7):not(:last-child){justify-content:flex-end}
 #app .mk20 .ctt.tr{height:62px}
 #app .mk20 .crows{max-height:calc(12 * 62px);overflow:auto;scrollbar-width:thin}
 #app .mk20 .cb{width:18px;height:18px;border-radius:5px;border:1.5px solid var(--smoke)}
 #app .mk20 .sw{display:inline-flex;align-items:center;gap:7px;height:28px;padding:0 11px 0 5px;border-radius:999px;font:600 12.5px Inter,sans-serif;border:1px solid color-mix(in srgb,var(--like) 45%,transparent);color:var(--like);background:color-mix(in srgb,var(--like) 8%,transparent)}
 #app .mk20 .sw i{width:30px;height:18px;border-radius:999px;background:var(--like);position:relative}#app .mk20 .sw i:after{content:'';position:absolute;right:2px;top:2px;width:14px;height:14px;border-radius:50%;background:var(--pg)}
 #app .mk20 .sw.off{color:var(--smoke);border-color:var(--hair);background:transparent}#app .mk20 .sw.off i{background:var(--hair)}#app .mk20 .sw.off i:after{right:auto;left:2px}
 #app .mk20 .cpp{justify-self:end;font:600 14.5px Inter,sans-serif;font-variant-numeric:tabular-nums;color:var(--bone)}
 #app .mk20 .cpp.set{font:600 12.5px Inter,sans-serif;color:var(--cobra);padding:4px 10px;border-radius:999px;border:1px dashed color-mix(in srgb,var(--cobra) 60%,transparent);white-space:nowrap}
 #app .mk20 .vv{justify-self:end;text-align:right}#app .mk20 .vv b{display:block;font:600 14.5px Inter,sans-serif;font-variant-numeric:tabular-nums}#app .mk20 .vv i{font:600 12px Inter,sans-serif;font-style:normal}
 #app .mk20 .tgs{display:flex;gap:5px;flex-wrap:nowrap;overflow:hidden}#app .mk20 .tgs span{font:600 12px Inter,sans-serif;padding:3px 9px;border-radius:999px;background:var(--hair);white-space:nowrap}#app .mk20 .tgs span.add{background:transparent;border:1px dashed var(--hair);color:var(--smoke)}
 #app .mk20 .bk{font:600 12px Inter,sans-serif;padding:3px 9px;border-radius:999px;border:1px solid color-mix(in srgb,var(--kind) 50%,transparent);color:var(--kind);white-space:nowrap;justify-self:start}
 #app .mk20 .nb{font:500 13px Inter,sans-serif;color:var(--smoke)}
 #app .mk20 .bar{display:flex;align-items:center;gap:10px;margin-bottom:12px}#app .mk20 .bar .q{flex:1;max-width:none;margin:0}#app .mk20 .dd{height:34px;padding:0 14px;border-radius:999px;border:1px solid var(--hair);display:flex;align-items:center;font:600 13.5px Inter,sans-serif;color:var(--bone);white-space:nowrap}
 html body #app .cm20>.pfb:is(#zz#zz,section){width:auto!important;max-width:none!important;grid-column:auto!important}
 html body #app .cm20>.pfbelow:is(#zz#zz,section){width:auto!important;max-width:none!important}
 html body #app .cm20 :is(.pfpmg b,.pfpr b,.pfbg b,.pfpst b):is(#zz#zz,b){font-family:Inter,sans-serif!important;font-weight:600!important;font-variant-numeric:tabular-nums}
 #app .mk20 .cmore{color:var(--smoke);font:700 18px Inter;text-align:center}
 #app .mk20.ct .mh{display:flex;align-items:center;gap:10px;margin-bottom:12px}#app .mk20.ct .mh b{font:700 17px 'Space Grotesk',sans-serif}#app .mk20.ct .mh small{font:500 13px Inter,sans-serif;color:var(--smoke)}
 #app .mk20.ct .q{flex:1;height:34px;border-radius:999px;border:1px solid var(--hair);display:flex;align-items:center;padding:0 12px;font:500 13.5px Inter,sans-serif;color:var(--smoke)}
 `;
 P.classList.add('cm20');const B=P.querySelector('.pfb');if(B){B.style.setProperty('width','auto','important');B.style.setProperty('max-width','none','important');B.style.setProperty('align-self','stretch','important')}document.querySelectorAll('.mk20.ct').forEach(e=>e.remove());
 const imgs=[...document.querySelectorAll('.pfh svg.drw')].map(i=>i.outerHTML.replace('<svg ','<svg preserveAspectRatio="xMidYMid slice" '));const iv=i=>imgs[i%Math.max(1,imgs.length)]||'';
 const it=[['Gorgar','Williams pinball · Complete in box','Pinball machines','Pinball pair',['Boxed'],1,'$2,750','$3,230','+1.0%'],['Fathom','Bally pinball · Complete in box','Pinball machines','Pinball pair',[],1,'','$1,670','+0.8%'],['F-Zero','SNES · Complete in box','Retro video games','SNES lot',['Boxed','Atari'],1,'$190','$276','−4.6%'],['Contra','NES · Complete in box','Retro video games','',['Atari'],1,'','$206','+0.5%'],['Super Mario World','SNES · Complete in box','Retro video games','SNES lot',[],0,'$40','$71','+0.9%']];
 const mock=[['Tetris','Game Boy · Loose','Retro video games','',[],0,'$12','$18','+2.1%'],['Metroid II','Game Boy · Complete','Retro video games','',['Boxed'],1,'','$64','+0.3%'],['Pokémon Blue','Game Boy · Cart only','Retro video games','',[],1,'$25','$48','+1.4%'],['Pokémon Crystal','Game Boy Color · Cart','Retro video games','',[],1,'','$92','−0.7%'],['Eight Ball Deluxe','Bally pinball · Working','Pinball machines','',[],0,'$3,100','$3,450','+0.2%'],['Black Knight','Williams pinball · Working','Pinball machines','',[],1,'','$4,100','+1.1%'],['Xenon','Bally pinball · Working','Pinball machines','',[],1,'','$2,900','−0.4%'],['NES Zapper','NES accessory · Loose','Retro video games','',[],1,'$8','$22','+0.9%']];
 const all=it.concat(mode==='many'?mock:[]);
 const row=(r,i)=>`<div class="ctt tr"><span class="cb"></span><span class="n"><span class="tm">${iv(i)}</span><span class="tt"><b>${r[0]}</b><small>${r[1]}</small></span></span><span class="tx">${r[2]}</span><span>${r[3]?`<span class="bk">${r[3]}</span>`:'<span class="nb">No basket</span>'}</span><span class="tgs">${r[4].map(t=>`<span>${t}</span>`).join('')||'<span class="add">＋ Tag</span>'}</span><span><span class="sw${r[5]?'':' off'}"><i></i>${r[5]?'Public':'Private'}</span></span><span class="cpp${r[6]?'':' set'}">${r[6]||'Set'}</span><span class="vv"><b>${r[7]}</b><i class="${r[8][0]=='−'?'dn':'up'}">${r[8]}</i></span><span class="cmore">⋯</span></div>`;
 const T=`<section class="mk20 ct"><div class="mh"><b>Holdings</b><small>${all.length} items</small></div>
  <div class="bar"><span class="q">⌕ Search your collection</span><span class="dd">Filters ▾</span><span class="dd">Tags ▾</span></div>
  <div class="ctt th"><span></span><span>Item <i>▲▼</i></span><span>Market <i>▲▼</i></span><span>In basket <i>▲▼</i></span><span>Tags</span><span>Showing <i>▲▼</i></span><span>Price you paid <i>▲▼</i></span><span class="on">Value <i>▼</i></span><span></span></div>
  <div class="crows">${all.map(row).join('')}</div>
  <div class="more"><span>${all.length>12?`Showing 12 of ${all.length}. Scroll for more`:`${all.length} items`}</span><span>Click a column to sort</span></div></section>`;
 P.querySelector('.pfh').insertAdjacentHTML('afterend',T);
 return 'ok'};
