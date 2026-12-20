// Dec 20 mocks: All my stuff performance cards under the holdings. P1: tiles + chart stay beside, the rest below in 3 columns. P2: one column, everything below
window.pfMock=v=>{const W=document.querySelector('#app .pfw.pfwide'),A=W&&W.querySelector('.pfperf');if(!A)return 'no';
 const cards=[...A.querySelectorAll('.pfpc')],by=t=>cards.find(c=>(c.querySelector('h3')?.textContent||'').startsWith(t));
 const vs=by('You vs'),rise=by('Rising'),val=by('Where'),mk=by('Your markets');
 // markets-style card heads: title left, meta right, hairline under
 cards.forEach(c=>{const h=c.querySelector('h3');if(h&&!h.dataset.m){h.dataset.m=1;h.classList.add('mkh')}});
 c=document.getElementById('pfmock')||document.head.appendChild(Object.assign(document.createElement('style'),{id:'pfmock'}));
 const S=document.createElement('section');S.className='mkpf pfperf';S.innerHTML=`<div class="mkpfh"><h2>Performance</h2><span>4 items · 2 markets · 30 days</span></div><div class="mkpfg"></div>`;W.appendChild(S);const G=S.querySelector('.mkpfg');

 // rows: value, Paid, Public and the menu as centred columns
 document.querySelectorAll('#app .pfrv').forEach(r=>{if(r.dataset.m)return;r.dataset.m=1;const t=r.firstChild,sm=r.querySelector('small');const v=document.createElement('span');v.className='pfrvv';const b=document.createElement('b');b.textContent=t.textContent;t.remove();v.appendChild(b);if(sm)v.appendChild(sm);r.prepend(v)});
 const ROWS=`html body #app .pfr .pfrf:is(#zz#zz,div){display:grid!important;grid-template-columns:52px minmax(0,1fr) auto 34px;align-items:center!important;column-gap:14px}
 html body #app .pfr .pfrv:is(#zz#zz,span){display:grid!important;grid-template-columns:96px 92px 100px;align-items:center!important;justify-items:end;column-gap:12px;flex-direction:initial!important;margin:0!important}
 html body #app .pfrv .pfrvv{grid-column:1;display:flex;flex-direction:column;align-items:flex-end;line-height:1.25}html body #app .pfrv .pfrvv b{font:600 15px Inter,sans-serif}
 html body #app .pfrv .pfpdq:is(#zz,button){grid-column:2;margin:0!important}html body #app .pfrv .pfpub:is(#zz,button){grid-column:3;margin:0!important}
 html body #app .pfr .pfm:is(#zz,details){align-self:center!important;margin:0!important}`;
 const HDR=`html body #app .pfb .pfv:is(#zz#zz,div){align-items:flex-end;gap:28px}html body #app .pfb .pfsp:is(#zz#zz,div){flex:1 1 auto!important;max-width:640px!important;margin-left:auto;padding-right:6px}
 html body #app .pfb .pfspl:is(#zz,div){max-width:none!important;width:100%!important}html body #app .pfb .pfspl svg:is(#zz,svg){width:100%!important;height:80px!important}html body #app .pfb .pfv:is(#zz#zz,div){margin-top:-6px}html body #app .pfb .pfsp:is(#zz#zz#zz,div){padding-right:24px!important}`;
 const HEAD=`html body #app .pfpc h3.mkh:is(#zz#zz,h3){display:flex!important;align-items:baseline;justify-content:space-between;font:700 15.5px 'Space Grotesk',sans-serif!important;margin:-12px -14px 8px!important;padding:12px 14px 10px;border-bottom:1px solid var(--pfpl)}
 html body #app .pfpc h3.mkh small{font:500 12.5px Inter,sans-serif!important;color:var(--smoke)!important}
 html body #app .pfpc h3.pfph2.mkh:is(#zz#zz,h3){margin:14px -14px 8px!important;border-top:1px solid var(--pfpl)}
 html body #app .pfw.pfwide>.mkpf.pfperf:is(#zz#zz,section){grid-column:1/-1!important;grid-row:30!important;margin-top:28px;position:static!important;max-height:none!important;overflow:visible!important;top:auto!important}
 html body #app .mkpfh{display:flex;align-items:baseline;justify-content:space-between;padding:0 0 10px;margin-bottom:14px;border-bottom:1px solid var(--hair)}
 html body #app .mkpfh h2{font:700 22px 'Space Grotesk',sans-serif;margin:0}html body #app .mkpfh span{color:var(--smoke);font:500 13px Inter,sans-serif}
 html body #app .mkpf .pfpc{margin:0!important}`;
 if(v==='P1'){[rise,val,mk].forEach(x=>x&&G.appendChild(x));if(!A.querySelector('.mktot')){const t=document.createElement('div');t.className='mktot';t.innerHTML='<h2>Totals</h2><span>30 days</span>';A.prepend(t)}
  c.textContent=HEAD+`html body #app .pfw.pfwide>aside.pfperf:is(#zz,aside){grid-row:2/span 3!important}html body #app .mktot{display:flex;align-items:baseline;justify-content:space-between;padding:4px 0 8px;margin-bottom:10px;border-bottom:1px solid var(--hair)}html body #app .mktot h2{font:700 22px 'Space Grotesk',sans-serif;margin:0}html body #app .mktot span{color:var(--smoke);font:500 13px Inter,sans-serif}`+ROWS+`
  html body #app .mkpfg{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px;align-items:start}`}
 if(v==='P2'){document.querySelectorAll('#app .pfb .pfspl svg').forEach(g=>g.setAttribute('preserveAspectRatio','none'));const st=A.querySelector('.pfpst');G.appendChild(st);[vs,rise,val,mk].forEach(x=>x&&G.appendChild(x));
  c.textContent=HEAD+`html body #app .pfw.pfwide:is(#zz,div){grid-template-columns:minmax(0,1fr)!important}html body #app .pfw.pfwide>aside.pfperf:is(#zz,aside){display:none!important}
  html body #app .mkpfg{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px;align-items:stretch}
  html body #app .mkpfg>.pfpst:is(#zz,div){grid-column:1/-1;display:grid!important;grid-template-columns:repeat(6,minmax(0,1fr))!important;gap:10px!important;margin:0!important}
  html body #app .mkpfg>.pfpc:nth-child(2){grid-column:span 2}`+ROWS+HDR+`html body #app .mkpfg>.pfpc:nth-child(5){grid-column:span 2}`}
 return v};
