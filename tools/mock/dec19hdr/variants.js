function mockHead(v){
 const hd=document.querySelector('#app .bkhd');if(!hd)return;
 const svg=window.__mksvg||(window.__mksvg=(document.querySelector('#app .bkhdic svg')||document.querySelector('.pubk svg')||{outerHTML:''}).outerHTML);
 const n=sel=>{const e=document.querySelector(sel);return e?e.textContent.trim():'0'};
 const want=n('#app .bkc3 .bkmh2 h2 span'),sell=n('#app .bkc2 .bkmh2 h2 span');
 const val=((document.querySelector('#app .bkc1')||{}).innerText||'').match(/\$[\d,]+/);const V=val?val[0]:'$0';
 const intro='Track market performance for what you own, bundle up your items for sale in one lot, or build wish lists and get what you want in bulk.';
 let st=document.getElementById('mkst');if(!st){st=document.createElement('style');st.id='mkst';document.head.appendChild(st)}
 const chips=`<div class="mkc"><span><small>Collection</small><b>${V}</b></span><span class="cs"><small>Selling</small><b>${sell}</b></span><span class="cw"><small>Want lists</small><b>${want}</b></span></div>`;
 const H={
 A:`<div class="mkA"><span class="tile">${svg}</span><div><h1>Baskets</h1><p class="lede">${intro}</p></div></div>`,
 B:`<div class="mkB"><div class="tx"><span class="eb">Your baskets</span><h1>Baskets</h1><p class="lede">${intro}</p>${chips}</div><span class="big">${svg}</span></div>`,
 C:`<div class="mkC"><div><h1>Baskets</h1><i class="ubar"><b></b><b></b><b></b></i><p class="lede">${intro}</p></div><span class="wm">${svg}</span></div>`,
 D:`<div class="mkD"><div class="lk"><span class="lkm">${svg}</span><h1>Baskets</h1></div><p class="lede">${intro}</p>${chips}</div>`};
 hd.innerHTML=H[v];hd.className='clhead bkhd mkh';
 st.textContent=`
 html body #app .bkhd.mkh:is(#zz,div){display:block!important;padding-top:26px}
 #app .mkh h1{font:700 40px/1.05 'Space Grotesk',sans-serif!important;letter-spacing:-.02em;margin:0}
 #app .mkh .lede{font-size:15px!important;margin:8px 0 0!important;max-width:none!important;color:var(--mist)}
 #app .mkh svg{display:block;width:100%;height:100%}
 /* A: app tile */
 #app .mkA{display:flex;align-items:center;gap:18px}
 #app .mkA .tile{flex:none;width:76px;height:76px;border-radius:22px;padding:10px;background:linear-gradient(140deg,color-mix(in srgb,var(--cobra) 30%,transparent),color-mix(in srgb,var(--kind) 26%,transparent));box-shadow:inset 0 0 0 1px rgba(255,255,255,.14),0 8px 20px rgba(0,0,0,.3)}
 /* B: banner */
 #app .mkB{position:relative;overflow:hidden;display:flex;align-items:center;justify-content:space-between;gap:20px;padding:22px 26px;border-radius:24px;background:linear-gradient(115deg,color-mix(in srgb,var(--cobra) 20%,var(--pg)) 0%,var(--pg) 55%,color-mix(in srgb,var(--kind) 18%,var(--pg)) 100%);box-shadow:inset 0 0 0 1px rgba(255,255,255,.1)}
 #app .mkB .eb{font:700 12px Inter,sans-serif;letter-spacing:.12em;text-transform:uppercase;color:var(--cobra)}
 #app .mkB .big{flex:none;width:150px;height:150px;transform:rotate(-8deg);filter:drop-shadow(0 12px 18px rgba(0,0,0,.35))}
 #app .mkc{display:flex;gap:8px;flex-wrap:wrap;margin-top:14px}
 #app .mkc span{display:flex;align-items:baseline;gap:8px;padding:6px 12px;border-radius:999px;background:rgba(255,255,255,.07);box-shadow:inset 0 0 0 1px rgba(255,255,255,.12)}
 #app .mkc small{font:500 12.5px Inter,sans-serif;color:var(--mist)}#app .mkc b{font:700 15px Inter,sans-serif;color:var(--bone)}
 #app .mkc .cs b{color:var(--kind)}#app .mkc .cw b{color:var(--cobra)}
 /* C: watermark */
 #app .mkC{position:relative;overflow:hidden;padding:6px 0 10px}
 #app .mkC .wm{position:absolute;right:-30px;top:-40px;width:250px;height:250px;opacity:.16;transform:rotate(-10deg);pointer-events:none}
 #app .mkC .ubar{display:flex;gap:4px;margin:10px 0 0}#app .mkC .ubar b{height:5px;border-radius:3px;width:46px;background:var(--cobra)}#app .mkC .ubar b:nth-child(2){width:28px;background:color-mix(in srgb,var(--cobra) 50%,var(--kind))}#app .mkC .ubar b:nth-child(3){width:16px;background:var(--kind)}
 /* D: lockup */
 #app .mkD .lk{display:flex;align-items:center;gap:12px}#app .mkD .lkm{flex:none;width:52px;height:52px}
 @media (max-width:760px){#app .mkh h1{font-size:30px!important}#app .mkB{padding:16px 18px}#app .mkB .big{width:84px;height:84px;position:absolute;right:10px;top:10px}#app .mkA .tile{width:58px;height:58px;border-radius:16px;padding:7px}#app .mkC .wm{width:170px;height:170px}#app .mkD .lkm{width:40px;height:40px}}
 `;}
