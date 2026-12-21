// Dec 20 mock: phone item page picture options. opt(1) full width on top, opt(2) side by side filling, opt(3) full width gallery
window.phOpt=n=>{const g=document.querySelector('.ghead');if(!g)return 'no';const a=g.querySelector(':scope>.hasdrw');
 const css=document.getElementById('phopt')||document.head.appendChild(Object.assign(document.createElement('style'),{id:'phopt'}));
 const Z='html body #app .ghead.phx:is(#zz#zz#zz#zz#zz,div)',A='html body #app .ghead.phx>.hasdrw.rok:is(#zz#zz#zz#zz#zz#zz,div)',I='html body #app .ghead.phx>.hasdrw.rok>img.rimg:is(#zz#zz#zz#zz#zz#zz,img)';
 g.classList.add('phx');g.querySelectorAll('.phgal,.phth').forEach(e=>e.remove());
 if(n===1||n===3){css.textContent=`${Z}{grid-template-columns:1fr!important;grid-template-areas:"art" "info" "figs" "seg" "gp"!important;row-gap:14px!important}
  ${A}{max-width:none!important;width:100%!important;aspect-ratio:16/11!important;border-radius:20px!important;position:relative}
  ${I}{inset:16px!important;width:calc(100% - 32px)!important;height:calc(100% - 32px)!important}
  html body #app .ghead.phx .gi{text-align:left}
  html body #app .ghead .hasdrw.rok>.phgal:is(#zz#zz#zz#zz#zz#zz#zz,div){position:absolute;inset:0;pointer-events:none;z-index:6;visibility:visible!important;display:block!important}
  html body #app .phgal .dots{position:absolute;left:0;right:0;bottom:10px;display:flex;justify-content:center;gap:6px}
  html body #app .phgal .dots i{width:6px;height:6px;border-radius:50%;background:rgba(0,0,0,.25)}html body #app .phgal .dots i.on{width:16px;border-radius:3px;background:rgba(0,0,0,.6)}
  html body #app .phgal .cnt{position:absolute;right:12px;top:12px;padding:3px 9px;border-radius:999px;background:rgba(0,0,0,.55);color:#fff;font:600 11.5px Inter,sans-serif}
  html body #app .phgal .add{position:absolute;left:12px;top:12px;padding:5px 10px;border-radius:999px;background:rgba(255,255,255,.85);color:#111;font:600 11.5px Inter,sans-serif}
  html body #app .phth{grid-area:art;align-self:end;display:flex;gap:8px;margin:0 0 -54px;transform:translateY(54px)}
  html body #app .phth span{width:44px;height:44px;border-radius:10px;overflow:hidden;background:color-mix(in srgb,var(--bone) 8%,var(--pg));display:grid;place-items:center;font:600 10px Inter;color:var(--smoke);border:1px solid var(--hair)}
  html body #app .phth span.on{border:2px solid var(--kind)}html body #app .phth span img{width:100%;height:100%;object-fit:cover}`;
  if(n===3&&a){a.insertAdjacentHTML('beforeend','<div class="phgal"><span class="add">＋ Add photos</span><span class="cnt">1 / 3</span><div class="dots"><i class="on"></i><i></i><i></i></div></div>')}}
 else{css.textContent=`${Z}{grid-template-columns:46% minmax(0,1fr)!important;column-gap:14px!important;align-items:start!important}
  ${A}{max-width:none!important;width:100%!important;aspect-ratio:auto!important;height:auto!important;border-radius:14px!important;display:block;padding:10px;box-sizing:border-box}
  ${A}>:not(img.rimg){display:none!important}
  ${I}{position:static!important;display:block;width:100%!important;height:auto!important;border-radius:6px}`}
 return n};
