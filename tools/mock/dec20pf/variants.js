// Dec 20 mocks: All my stuff performance cards under the holdings. P1: tiles + chart stay beside, the rest below in 3 columns. P2: one column, everything below
window.pfMock=v=>{const W=document.querySelector('#app .pfw.pfwide'),A=W&&W.querySelector('.pfperf');if(!A)return 'no';
 const cards=[...A.querySelectorAll('.pfpc')],by=t=>cards.find(c=>(c.querySelector('h3')?.textContent||'').startsWith(t));
 const vs=by('You vs'),rise=by('Rising'),val=by('Where'),mk=by('Your markets');
 // markets-style card heads: title left, meta right, hairline under
 cards.forEach(c=>{const h=c.querySelector('h3');if(h&&!h.dataset.m){h.dataset.m=1;h.classList.add('mkh')}});
 c=document.getElementById('pfmock')||document.head.appendChild(Object.assign(document.createElement('style'),{id:'pfmock'}));
 const S=document.createElement('section');S.className='mkpf pfperf';S.innerHTML=`<div class="mkpfh"><h2>Performance</h2><span>4 items · 2 markets · 30 days</span></div><div class="mkpfg"></div>`;W.appendChild(S);const G=S.querySelector('.mkpfg');
 const HEAD=`html body #app .pfpc h3.mkh:is(#zz#zz,h3){display:flex!important;align-items:baseline;justify-content:space-between;font:700 15.5px 'Space Grotesk',sans-serif!important;margin:-12px -14px 8px!important;padding:12px 14px 10px;border-bottom:1px solid var(--pfpl)}
 html body #app .pfpc h3.mkh small{font:500 12.5px Inter,sans-serif!important;color:var(--smoke)!important}
 html body #app .pfpc h3.pfph2.mkh:is(#zz#zz,h3){margin:14px -14px 8px!important;border-top:1px solid var(--pfpl)}
 html body #app .pfw.pfwide>.mkpf.pfperf:is(#zz#zz,section){grid-column:1/-1!important;grid-row:30!important;margin-top:28px;position:static!important;max-height:none!important;overflow:visible!important;top:auto!important}
 html body #app .mkpfh{display:flex;align-items:baseline;justify-content:space-between;padding:0 0 10px;margin-bottom:14px;border-bottom:1px solid var(--hair)}
 html body #app .mkpfh h2{font:700 22px 'Space Grotesk',sans-serif;margin:0}html body #app .mkpfh span{color:var(--smoke);font:500 13px Inter,sans-serif}
 html body #app .mkpf .pfpc{margin:0!important}`;
 if(v==='P1'){[rise,val,mk].forEach(x=>x&&G.appendChild(x));
  c.textContent=HEAD+`html body #app .pfw.pfwide>aside.pfperf:is(#zz,aside){grid-row:2/span 3!important}
  html body #app .mkpfg{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px;align-items:start}`}
 if(v==='P2'){const st=A.querySelector('.pfpst');G.appendChild(st);[vs,rise,val,mk].forEach(x=>x&&G.appendChild(x));
  c.textContent=HEAD+`html body #app .pfw.pfwide:is(#zz,div){grid-template-columns:minmax(0,1fr)!important}html body #app .pfw.pfwide>aside.pfperf:is(#zz,aside){display:none!important}
  html body #app .mkpfg{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px;align-items:stretch}
  html body #app .mkpfg>.pfpst:is(#zz,div){grid-column:1/-1;display:grid!important;grid-template-columns:repeat(6,minmax(0,1fr))!important;gap:10px!important;margin:0!important}
  html body #app .mkpfg>.pfpc:nth-child(2){grid-column:span 2}html body #app .mkpfg>.pfpc:nth-child(5){grid-column:span 2}`}
 return v};
