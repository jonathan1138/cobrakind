window.cvMock=(v,pop)=>{const css=document.getElementById('cvm')||document.head.appendChild(Object.assign(document.createElement('style'),{id:'cvm'}));
css.textContent=`
/* collection mode: the panel takes All my stuff's colour, so the card and the panel read as one thing */
#app .bmright.cvon .bmbox{border-color:#c8743a!important}html[data-theme=light] #app .bmright.cvon .bmbox{background:color-mix(in srgb,#000 97.5%,#c8743a)!important;border-color:color-mix(in srgb,#c8743a 35%,transparent)!important}html[data-theme=light] #app .bkmgrw.cvon .bkall2{box-shadow:inset 0 0 0 1.5px color-mix(in srgb,#c8743a 45%,transparent)!important}
#app .bkmgrw.cvon .bkall2{box-shadow:inset 0 0 0 2px #c8743a!important}
#app .cvband{display:flex;align-items:center;gap:10px;margin:-4px 0 12px;padding:9px 12px;border-radius:12px;font:600 13px/1.3 Inter,sans-serif}
#app .cvband b{white-space:nowrap;font:800 11px/1 Inter,sans-serif;letter-spacing:.1em;text-transform:uppercase;padding:5px 8px;border-radius:999px}
#app .cvband.each{background:rgba(0,0,0,.12);color:var(--bone)}html[data-theme=light] #app .cvband.each{background:color-mix(in srgb,#000 94%,#c8743a)}#app .cvband.each b{background:#c8743a;color:#fff}
#app .cvband.lots{background:rgba(27,111,140,.12);color:var(--bone)}#app .cvband.lots b{background:#1b6f8c;color:#fff}
#app .cvband i{font-style:normal;color:var(--mist);font-weight:500}
#app .cvmk{all:unset;cursor:pointer;display:inline-flex;align-items:center;gap:6px;border-radius:999px;padding:6px 12px;font:600 13px/1 Inter,sans-serif;color:var(--bone);box-shadow:inset 0 0 0 1.5px #c8743a}
#app .cvmk em{font-style:normal;background:#c8743a;color:#fff;border-radius:999px;padding:2px 7px;font-size:11.5px}
#app .cvact{display:flex;gap:6px;flex-wrap:wrap;margin:-2px 0 10px}
#app .cvact span{display:inline-flex;align-items:center;gap:6px;border-radius:999px;padding:5px 10px;font:600 12.5px/1 Inter,sans-serif;background:rgba(200,116,58,.2);color:var(--bone)}
#app .cvpop{position:absolute;z-index:30;right:0;top:44px;width:380px;border-radius:16px;padding:14px;background:#18223a;border:1px solid var(--hair);box-shadow:0 20px 50px rgba(0,0,0,.35);font-family:Inter,sans-serif}
html[data-theme=light] #app .cvpop{background:#000}
#app .cvpop h4{margin:0 0 4px;font:800 15px/1.2 Inter,sans-serif;color:var(--bone)}#app .cvpop p{margin:0 0 10px;color:var(--mist);font-size:12.5px}
#app .cvpop .cvq{display:block;border:1px solid var(--hair);border-radius:999px;padding:8px 12px;color:var(--mist);font-size:13px;margin-bottom:10px}
#app .cvpop .cvc{display:flex;flex-wrap:wrap;gap:8px}
#app .cvpop .cvc span{border-radius:999px;padding:7px 11px;font:600 13px/1 Inter,sans-serif;color:var(--bone);box-shadow:inset 0 0 0 1px var(--hair)}
#app .cvpop .cvc span.on{box-shadow:inset 0 0 0 2px #c8743a;background:rgba(200,116,58,.16)}
#app .cvpop .cvc span i{font-style:normal;color:var(--mist);margin-left:4px}
#app .cvpop .cvft{display:flex;justify-content:space-between;align-items:center;margin-top:12px;font:600 13px/1 Inter,sans-serif;color:var(--mist)}
#app .cvpop .cvft b{background:#0b2a35;color:#fff;border-radius:999px;padding:9px 14px}
html[data-theme=light] #app .cvact span{background:color-mix(in srgb,#000 92%,#c8743a)}html[data-theme=light] #app .cvmk{box-shadow:inset 0 0 0 1.5px color-mix(in srgb,#c8743a 55%,transparent)}html[data-theme=light] #app .cvmk em{background:color-mix(in srgb,#c8743a 75%,#000)}
`;
const R=document.querySelector('.bmright'),M=document.querySelector('.bkmgrw'),box=document.querySelector('#bkmgr');if(!R||!box)return 'no';
const bar=box.querySelector('.bmbar');
if(v==='coll'){R.classList.add('cvon');M.classList.add('cvon');if(document.documentElement.dataset.theme!=='light'){const a=getComputedStyle(document.querySelector('.bkmgrw .bkall2'));box.style.setProperty('background',a.background,'important')}
 box.querySelector('.bmh').insertAdjacentHTML('afterend','<div class="cvband each"><b>Each item</b>Everything you own, one row per item.<i>Tick items to sell them together, or set them public or private.</i></div>');
 const hd=box.querySelector('.bmhead span:nth-child(2)');if(hd)hd.textContent='Each item';
 const h3=box.querySelector('.bmh h3');if(h3)h3.firstChild.textContent='My collection · each item ';
 bar.style.position='relative';bar.querySelector('.bmq').insertAdjacentHTML('afterend','<button type="button" class="cvmk">Markets <em>2</em> ▾</button>');
 bar.insertAdjacentHTML('afterend','<div class="cvact"><span>Pinball machines ×</span><span>Retro video games ×</span></div>');
 if(pop)bar.insertAdjacentHTML('beforeend','<div class="cvpop"><h4>Show markets</h4><p>Pick one or more. Your collection shows only those.</p><span class="cvq">⌕ Find a market</span><div class="cvc"><span class="on">Pinball machines<i>2</i></span><span class="on">Retro video games<i>3</i></span><span>Cars<i>2</i></span><span>Phones<i>2</i></span><span>Funko Pop<i>4</i></span><span>Arcade machines<i>1</i></span><span>Sports cards<i>6</i></span></div><div class="cvft"><span>Clear</span><b>Show 5 items</b></div></div>');}
else{box.querySelector('.bmh').insertAdjacentHTML('afterend','<div class="cvband lots"><b>Lots</b>One row per basket.<i>One lot, one price. Open a basket to see what’s in it.</i></div>')}
return 'ok'};
