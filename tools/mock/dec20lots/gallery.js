window.galMock=(who,tag)=>{const css=document.getElementById('galm')||document.head.appendChild(Object.assign(document.createElement('style'),{id:'galm'}));
css.textContent=`
#app .pchd .galbtn{all:unset;cursor:pointer;margin-left:auto;display:inline-flex;align-items:center;gap:8px;border-radius:999px;padding:9px 15px;background:#0b2a35;color:#fff;font:700 13.5px/1 Inter,sans-serif;outline:2px dashed #c8743a;outline-offset:3px}
.galw{position:fixed;inset:0;z-index:9000;background:rgba(5,8,14,.72);display:flex;justify-content:center;padding:28px;overflow:auto;font-family:Inter,sans-serif}
.gal{width:min(1180px,100%);border-radius:26px;background:#0e1524;color:#f2efe8;padding:26px 28px 32px;box-shadow:0 30px 80px rgba(0,0,0,.5);height:max-content}
.galh{display:flex;align-items:center;gap:14px}.galh .av{width:52px;height:52px;border-radius:50%;display:grid;place-items:center;background:#d8d2c6;color:#222;font:800 18px/1 Inter,sans-serif}
.galh h2{margin:0;font:800 30px/1.1 Inter,sans-serif;letter-spacing:-.02em}.galh small{display:block;margin-top:4px;opacity:.7;font-size:13.5px}
.galh .galx{margin-left:auto;display:flex;gap:8px;align-items:center}.galh .galx b{white-space:nowrap;border-radius:999px;padding:9px 15px;background:#0b2a35;color:#fff;font-size:13.5px}.galh .galx i{font-style:normal;width:38px;height:38px;border-radius:50%;display:grid;place-items:center;border:1px solid rgba(128,128,128,.4);font-size:18px}
.galtags{display:flex;gap:8px;flex-wrap:wrap;margin:18px 0 14px}.galtags span{border-radius:999px;padding:8px 13px;font:600 13px/1 Inter,sans-serif;border:1px solid rgba(128,128,128,.35)}.galtags span.on{background:#c8743a;border-color:#c8743a;color:#fff}.galtags span i{font-style:normal;opacity:.7;margin-left:5px}
.galsub{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;margin-bottom:20px}
.galsc{border-radius:18px;overflow:hidden;border:1px solid rgba(128,128,128,.3);background:rgba(128,128,128,.08)}
.galsc .galcv{display:grid;grid-template-columns:2fr 1fr;grid-template-rows:1fr 1fr;gap:3px;height:150px}.galsc .galcv>*:first-child{grid-row:1/3}.galsc .galcv>*{overflow:hidden;background:#222}
.galsc .galcv>div,.galt{position:relative}.galsc .galcv>div>*,.galt>:first-child:not(.cap){position:absolute!important;inset:0!important;width:100%!important;height:100%!important;margin:0!important;max-width:none!important;border-radius:0!important}
.galsc .galcv svg,.galsc .galcv img,.galt svg,.galt img{width:100%!important;height:100%!important;object-fit:cover;display:block}
.galsc .tx{padding:10px 12px}.galsc b{display:block;font:800 15px/1.2 Inter,sans-serif}.galsc small{opacity:.7;font-size:12.5px}
.galsec{display:flex;align-items:baseline;gap:10px;margin:6px 0 10px}.galsec h3{margin:0;font:800 18px/1.2 Inter,sans-serif}.galsec small{opacity:.65}
.galm{display:grid;grid-template-columns:repeat(5,1fr);grid-auto-rows:150px;grid-auto-flow:dense;gap:8px}
.galt{position:relative;border-radius:14px;overflow:hidden;background:#1c2536}.galt.big{grid-column:span 2;grid-row:span 2}.galt.wide{grid-column:span 2}
.galt .cap{position:absolute;left:0;right:0;bottom:0;padding:22px 10px 8px;background:linear-gradient(transparent,rgba(0,0,0,.72));color:#fff;font:700 13px/1.25 Inter,sans-serif}
.galt .cap small{display:block;font-weight:500;opacity:.8;font-size:11.5px}
.galt .fs{position:absolute;top:8px;left:8px;border-radius:999px;padding:4px 8px;background:#1b6f8c;color:#fff;font:700 11px/1 Inter,sans-serif}
.galt .tg{position:absolute;top:8px;right:8px;border-radius:999px;padding:4px 8px;background:rgba(0,0,0,.55);color:#fff;font:600 11px/1 Inter,sans-serif}
.galbd{margin-top:20px;border-top:1px solid rgba(128,128,128,.3);padding-top:14px;display:flex;justify-content:space-between;opacity:.85;font:600 14px/1.3 Inter,sans-serif}
`;
const hd=document.querySelector('.pccard .pchd');if(hd&&!hd.querySelector('.galbtn'))hd.insertAdjacentHTML('beforeend','<button type="button" class="galbtn">▦ View collection gallery</button>');
const rows=[...document.querySelectorAll('.pccard a.pcrow')].map(a=>({art:(a.querySelector('.pcart')||{}).innerHTML||'',t:(a.querySelector('b')||{}).textContent||'',s:(a.querySelector('small')||{}).textContent||'',fs:/For sale/.test(a.textContent)}));
if(who===0)return rows.length;
const name=(document.querySelector('#app h1')||{}).textContent||'Member';const ini=name.split(/\s+/).map(w=>w[0]).join('').slice(0,2);
const T=['Kid me','Boxed','Virtual Boy','Weird hardware'];
const tile=(x,k)=>`<div class="galt${k===0?' big':k===5||k===11?' wide':''}">${x.art}${x.fs?'<i class="fs">For sale</i>':''}${k%4===1?`<i class="tg">${T[k%T.length]}</i>`:''}<div class="cap">${x.t}<small>${x.s}</small></div></div>`;
const sub=(t,n,b,I)=>`<div class="galsc"><div class="galcv">${I.map(x=>`<div>${x.art}</div>`).join('')}</div><div class="tx"><b>${t}</b><small>${n} items · their photos · board ${b}</small></div></div>`;
const el=document.createElement('div');el.className='galw';
el.innerHTML=`<div class="gal"><div class="galh"><span class="av">${ini}</span><div><h2>${name}’s collection</h2><small>${rows.length} items · prices aren’t shown · photos from ${name.split(' ')[0]}</small></div><div class="galx"><b>＋ Follow</b><i>×</i></div></div>
<div class="galtags"><span class="${tag?'':'on'}">All<i>${rows.length}</i></span>${T.map((t,k)=>`<span class="${tag===t?'on':''}">${t}<i>${[4,6,13,3][k]}</i></span>`).join('')}</div>
${tag?'':`<div class="galsec"><h3>Sub-collections</h3><small>made with ${name.split(' ')[0]}’s tags</small></div><div class="galsub">${sub('Kid me',4,5,rows.slice(0,3))}${sub('Boxed',6,2,rows.slice(3,6))}${sub('Weird hardware',3,9,rows.slice(6,9))}</div>`}
<div class="galsec"><h3>${tag||'Everything'}</h3><small>${tag?'a sub-collection':'tap any piece to see it up close'}</small></div>
<div class="galm">${(tag?rows.slice(0,6):rows).map(tile).join('')}</div>
<div class="galbd"><span>Collection Message Board · 4</span><span>Say something about this collection ›</span></div></div>`;
document.body.appendChild(el);el.querySelectorAll('svg').forEach(v=>{if(v.getAttribute('viewBox'))v.setAttribute('preserveAspectRatio','xMidYMid slice')});return rows.length};
