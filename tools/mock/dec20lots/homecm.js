window.cmMock=()=>{const H=document.querySelector('#app .bkhow3.hmhow3');if(!H)return 'no how';
document.querySelectorAll('.cmx').forEach(e=>e.remove());
const go=document.querySelector('#app .hmh3go');H.style.display='none';if(go)go.style.display='none';
const cb=document.querySelector('#app .hmcta .hmbtn.cy');if(cb)cb.textContent='Manage your collection';
const ico=(document.querySelector('a[href="#baskets"] svg')||{}).outerHTML||'';
const css=document.getElementById('cmmock')||document.head.appendChild(Object.assign(document.createElement('style'),{id:'cmmock'}));
css.textContent=`
#app .cmx{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:28px;align-items:center;margin:8px 0 28px;font-family:Inter,sans-serif;color:var(--bone)}
#app .cmx .k{font:700 11px/1 Inter,sans-serif;letter-spacing:.1em;text-transform:uppercase;color:#c8743a}
#app .cmx h2{margin:8px 0 6px;font:800 30px/1.1 Inter,sans-serif;letter-spacing:-.015em}
#app .cmx>div>p{margin:0 0 14px;color:var(--mist);font-size:14.5px;line-height:1.5;max-width:46ch}
#app .cmx ol{list-style:none;margin:0 0 16px;padding:0;display:flex;flex-direction:column;gap:10px}
#app .cmx ol li{display:grid;grid-template-columns:26px 1fr;gap:10px;align-items:start}
#app .cmx ol li>i{font-style:normal;width:24px;height:24px;border-radius:50%;display:grid;place-items:center;font:700 12px/1 Inter,sans-serif;color:#fff;background:#b8561a}
#app .cmx ol li:nth-child(2)>i{background:#4d5a3a}#app .cmx ol li:nth-child(3)>i{background:#1b6f8c}
#app .cmx ol b{display:block;font:700 14.5px/1.3 Inter,sans-serif}
#app .cmx ol small{display:block;color:var(--mist);font-size:13px;line-height:1.4;margin-top:2px}
#app .cmx .cta{display:flex;gap:10px;flex-wrap:wrap}
#app .cmx .cta a{white-space:nowrap;display:inline-flex;align-items:center;gap:8px;border-radius:999px;padding:10px 16px;font:700 13.5px/1 Inter,sans-serif;text-decoration:none;border:1.5px solid #1b6f8c;color:#1b6f8c}
#app .cmx .cta a.p{background:#0b2a35;border-color:#0b2a35;color:#fff}

#app .cmx .pn{border:1px solid var(--hair);border-radius:22px;background:#18223a;padding:16px;display:flex;flex-direction:column;gap:10px;box-shadow:0 10px 30px rgba(0,0,0,.18)}
html[data-theme=light] #app .cmx .pn{background:#000}
#app .cmx .pnh{display:flex;justify-content:space-between;align-items:center;font:700 13px/1 Inter,sans-serif}
#app .cmx .pnh span{font:600 11px/1 Inter,sans-serif;border:1px solid var(--hair);border-radius:999px;padding:4px 8px;color:var(--mist)}
#app .cmx .all{border-radius:16px;padding:12px 14px;background:rgba(200,116,58,.16);display:grid;grid-template-columns:1fr auto;align-items:end;gap:6px}
#app .cmx .all small{grid-column:1/-1;color:var(--mist);font-size:12px}#app .cmx .all b{font:800 24px/1 Inter,sans-serif}
#app .cmx .all em{font-style:normal;color:#3d9b5a;font-size:12px;display:block;margin-top:4px}
#app .cmx .lab{font:700 10.5px/1 Inter,sans-serif;letter-spacing:.09em;text-transform:uppercase;color:var(--mist);margin:4px 2px -2px}
#app .cmx .r{display:grid;grid-template-columns:1fr auto auto;gap:10px;align-items:center;border:1px solid var(--hair);border-radius:12px;padding:9px 12px}
#app .cmx .r b{font:700 13.5px/1.2 Inter,sans-serif;display:block}#app .cmx .r small{color:var(--mist);font-size:12px}
#app .cmx .r .t{font:600 11.5px/1 Inter,sans-serif;border-radius:999px;padding:5px 9px;border:1px solid #1b6f8c;color:#1b6f8c;white-space:nowrap}
#app .cmx .r .t.w{border-color:#b8561a;color:#b8561a}
#app .cmx .r .v{font:800 14px/1 Inter,sans-serif}
@media(max-width:760px){#app .cmx{grid-template-columns:1fr;gap:16px;margin:4px 0 22px}#app .cmx h2{font-size:26px}#app .cmx .cta a{flex:1;justify-content:center}}`;
const spark=`<svg width="120" height="34" viewBox="0 0 120 34" fill="none"><path d="M2 22 L14 20 L22 26 L32 18 L40 24 L52 14 L62 19 L74 10 L84 16 L96 6 L106 12 L118 4" stroke="#3d9b5a" stroke-width="2" stroke-linejoin="round"/></svg>`;
H.insertAdjacentHTML('beforebegin',`<section class="cmx"><div><div class="k">Baskets</div><h2>Your collection, managed.</h2><p>Track what you own and what it’s worth. When it’s time to sell or buy, bundle it into a basket and post it, as one lot or piece by piece.</p>
<ol><li><i>1</i><span><b>Track it</b><small>Everything you own in All my stuff, valued every day from real deals.</small></span></li>
<li><i>2</i><span><b>Bundle it</b><small>Pick items for a lot to sell, or build a want list of what you’re after.</small></span></li>
<li><i>3</i><span><b>Post it</b><small>One price for the whole lot, or each piece as its own listing in its own market.</small></span></li></ol>
<div class="cta"><a class="p" href="#baskets">${ico} Open my baskets</a><a href="#baskets">Start a want list</a></div></div>
<div class="pn"><div class="pnh">All my stuff<span>Sample</span></div>
<div class="all"><div><b>$5,450</b><em>▲ $33 (0.6%) this month</em></div>${spark}<small>5 items · 5 on your profile</small></div>
<div class="lab">Lots</div>
<div class="r"><span><b>SNES lot</b><small>2 items · one price</small></span><span class="t">For sale lot</span><span class="v">$315</span></div>
<div class="r"><span><b>NES set wants</b><small>2 wants · one bid</small></span><span class="t w">Want list lot</span><span class="v">$435</span></div>
<div class="lab">Individual listings</div>
<div class="r"><span><b>Gorgar</b><small>From Pinball pair · Pinball machines</small></span><span class="t">Selling</span><span class="v">$3,230</span></div>
<div class="r"><span><b>Mega Man 2</b><small>Single listing · Retro video games</small></span><span class="t w">Wanting</span><span class="v">$140</span></div>
</div></section>`);
return 'ok'};
