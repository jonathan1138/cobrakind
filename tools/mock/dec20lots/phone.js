window.phMock=()=>{const R=document.querySelector('.pubk .bkrow3');if(!R)return 'no sheet';
const c2=R.querySelector('.bkc2'),c3=R.querySelector('.bkc3');
const css=document.getElementById('phmock')||document.head.appendChild(Object.assign(document.createElement('style'),{id:'phmock'}));
css.textContent=`
.pubk .phlab{font:700 11px/1 Inter,sans-serif;letter-spacing:.09em;text-transform:uppercase;color:var(--mist);margin:14px 16px 8px}
.pubk .phr{display:grid;grid-template-columns:44px 1fr auto;gap:10px;align-items:center;margin:0 12px 8px;border:1px solid var(--hair);border-radius:14px;padding:10px 12px;color:var(--bone);font-family:Inter,sans-serif}
.pubk .phr .a{width:44px;height:44px;border-radius:8px;background:var(--hair);overflow:hidden}.pubk .phr .a img,.pubk .phr .a svg{width:100%;height:100%;object-fit:cover}
.pubk .phr b{display:block;font:700 15px/1.2 Inter,sans-serif}.pubk .phr small{display:block;color:var(--mist);font-size:12.5px;margin-top:3px}
.pubk .phr .f{display:inline-block;margin-top:5px;font:600 11.5px/1 Inter,sans-serif;border:1px solid var(--hair);border-radius:999px;padding:4px 8px;color:var(--mist)}
.pubk .phr .v{font:800 15px/1 Inter,sans-serif;text-align:right}.pubk .phr .v i{display:block;font:600 11px/1 Inter,sans-serif;color:var(--mist);font-style:normal;margin-top:5px}
.pubk .phdone{margin:10px 12px 14px;display:flex;justify-content:space-between;border:1px solid var(--hair);border-radius:14px;padding:12px 14px;font:700 14px/1 Inter,sans-serif;color:var(--bone)}
.pubk .phdone span{color:var(--mist);font-weight:600}`;
// header chips: one row
const ch=document.querySelector('.pubk ~ * .hchips, .clhead .hchips, .hchips');if(ch){const b=[...ch.children];if(b[1])b[1].innerHTML=b[1].innerHTML.replace(/Selling/,'Lots').replace(/>\s*\d+\s*</,'>2<');if(b[2])b[2].innerHTML=b[2].innerHTML.replace(/Want lists/,'Listings').replace(/>\s*\d+\s*</,'>6<')}
// Lots fold
const h2=c2.querySelector('.bkmh2 h2');h2.innerHTML='Lots <span>· 2</span>';c2.querySelector('.bknew2').textContent='＋ New lot';
const cb2=c2.querySelector('.bkcb'),cb3=c3.querySelector('.bkcb');
const card=n=>[...R.querySelectorAll('.bkcb>*')].find(x=>x.textContent.includes(n));
const sl=card('SNES lot'),wl=card('NES set wants');
cb2.innerHTML='';cb2.insertAdjacentHTML('beforeend','<div class="phlab">For sale lots · 1</div>');if(sl)cb2.appendChild(sl);cb2.insertAdjacentHTML('beforeend','<div class="phlab">Want list lots · 1</div>');if(wl)cb2.appendChild(wl);
// Individual listings fold
const h3=c3.querySelector('.bkmh2 h2');h3.innerHTML='Individual listings <span>· 6</span>';const nb=c3.querySelector('.bknew2');nb.textContent='＋ New listing';
const art=t=>{const im=[...document.querySelectorAll('img[alt]')].find(i=>(i.alt||'').includes(t));return im?`<img src="${im.src}" alt="">`:''};
const row=(t,sub,from,p)=>`<div class="phr"><span class="a">${art(t)}</span><span><b>${t}</b><small>${sub}</small><span class="f">${from}</span></span><span class="v">${p}</span></div>`;
cb3.innerHTML='<div class="phlab">Selling · 3</div>'+row('Gorgar','Pinball machines','From Pinball pair','$3,230')+row('Fathom','Pinball machines','From Pinball pair','$1,670')+row('F-Zero','Retro video games','Single listing','$380')
 +'<div class="phlab">Wanting · 3</div>'+row('Contra','Retro video games','From NES wants','$206')+row('Mega Man 2','Retro video games','Single listing','$140')+row('Gorgar','Pinball machines','Single listing','$2,500')
 +'<div class="phdone">Done<span>0 sold or filled ›</span></div>';
return 'ok'};
