window.bmsMock=v=>{const H=document.querySelector('#app .hero');if(!H)return 'no hero';
document.querySelectorAll('.bmsx').forEach(e=>e.remove());
const ico=(document.querySelector('a[href="#baskets"] svg')||{}).outerHTML||'';
const css=document.getElementById('bmsmock')||document.head.appendChild(Object.assign(document.createElement('style'),{id:'bmsmock'}));
css.textContent=`
#app .bmsx{box-sizing:border-box;margin:14px 0 4px;border:1px solid var(--hair);border-radius:22px;background:#18223a;color:var(--bone);font-family:Inter,sans-serif}
#app .bmsx .k{font:700 11px/1 Inter,sans-serif;letter-spacing:.1em;text-transform:uppercase;color:#c8743a}
#app .bmsx h3{margin:6px 0 4px;font:800 24px/1.15 Inter,sans-serif;letter-spacing:-.01em}
#app .bmsx p{margin:0;color:var(--mist);font-size:14px;line-height:1.45}
#app .bmsx .go{display:inline-flex;align-items:center;gap:8px;border-radius:999px;padding:11px 18px;font:700 14px/1 Inter,sans-serif;background:#0b2a35;color:#fff;text-decoration:none;white-space:nowrap}
#app .bmsx .g2{background:transparent;color:var(--bone);border:1px solid var(--hair)}
#app .bmsx .st{display:flex;gap:10px}
#app .bmsx .st>div{flex:1;border:1px solid var(--hair);border-radius:14px;padding:12px 14px;min-width:0}
#app .bmsx .st b{display:flex;align-items:center;gap:8px;font:700 14px/1.2 Inter,sans-serif}
#app .bmsx .st b i{font-style:normal;width:22px;height:22px;border-radius:50%;display:grid;place-items:center;font-size:12px;background:var(--hair)}
#app .bmsx .st small{display:block;margin-top:4px;color:var(--mist);font-size:12.5px;line-height:1.35}
#app .bmsx .bmme{display:flex;gap:18px;align-items:baseline;font-size:13px;color:var(--mist)}
#app .bmsx .bmme b{font:800 20px/1 Inter,sans-serif;color:var(--bone);margin-right:4px}
html[data-theme=light] #app .bmsx{background:#000}html[data-theme=light] #app .bmsx.B{background:linear-gradient(135deg,rgba(55,139,197,.10),rgba(215,135,105,.10)),#000}
/* A: one band under the hero */
#app .bmsx.A{display:grid;grid-template-columns:minmax(0,1.05fr) minmax(0,1.5fr) auto;gap:22px;align-items:center;padding:20px 22px}
#app .bmsx.A .ic{display:none}
#app .bmsx.A .cta{display:flex;flex-direction:column;gap:8px;align-items:stretch}
/* B: hero split into two cards */
#app .bmsrow{display:grid;grid-template-columns:1.25fr 1fr;gap:14px;align-items:stretch}
#app .bmsrow>.hero{margin:0!important;position:relative!important;overflow:hidden}#app .bmsrow>.hero h1,#app .bmsrow>.hero h2{font-size:52px!important}
#app .bmsx.B{margin:0;padding:24px 24px 20px;display:flex;flex-direction:column;gap:12px;background:linear-gradient(135deg,rgba(200,116,58,.14),rgba(40,120,150,.14)),#18223a}
#app .bmsx.B h3{font-size:30px}
#app .bmsx.B .st{flex-direction:column;gap:6px}
#app .bmsx.B .st>div{padding:8px 12px;border-radius:12px}
#app .bmsx.B .st small{display:inline;margin:0 0 0 6px}
#app .bmsx.B .row{display:flex;gap:8px;margin-top:auto}
@media(max-width:760px){
#app .bmsx.A{grid-template-columns:1fr;gap:14px;padding:18px 16px;margin:12px 0}
#app .bmsx.A h3{font-size:21px}
#app .bmsx.A .st{flex-direction:column;gap:6px}
#app .bmsx.A .st>div{padding:9px 12px}
#app .bmsx.A .st small{display:inline;margin-left:6px}
#app .bmsx.A .cta{flex-direction:row}
#app .bmsx.A .cta .go{flex:1;justify-content:center}
}`;
const steps=`<div class="st"><div><b><i>1</i>Track it</b><small>Everything you own in All my stuff, valued every day.</small></div><div><b><i>2</i>Bundle it</b><small>Drag items into baskets: a lot to sell, or a want list.</small></div><div><b><i>3</i>Post it</b><small>One price for the lot, or each piece in its own market.</small></div></div>`;
const me=`<div class="bmme"><span><b>$59,360</b>36 items</span><span><b>4</b>lots live</span><span><b>1</b>want list</span></div>`;
const r=H.getBoundingClientRect(),pr=H.parentNode.getBoundingClientRect();const ins=innerWidth>760?24:0,fit=e=>{e.style.marginLeft=(r.left-pr.left+ins)+'px';e.style.width=(r.width-2*ins)+'px'};
if(v==='A'){H.insertAdjacentHTML('afterend',`<section class="bmsx A"><div><div class="k">Baskets · new</div><h3>Your collection, managed.</h3><p>Track what you own, bundle it, and post it as one lot or piece by piece. Free.</p></div>${steps}<div class="cta"><a class="go" href="#baskets">${ico} Open my baskets</a><a class="go g2" href="#baskets">How it works</a></div></section>`);fit(H.nextElementSibling)}
else{const row=document.createElement('div');row.className='bmsrow bmsx0';H.parentNode.insertBefore(row,H);fit(row);row.appendChild(H);row.insertAdjacentHTML('beforeend',`<section class="bmsx B"><div><div class="k">Baskets · new</div><h3>Your collection, managed.</h3><p>Track it, bundle it, post it. One lot or piece by piece.</p></div>${me}${steps}<div class="row"><a class="go" href="#baskets">${ico} Open my baskets</a></div></section>`)}
return 'ok'};
