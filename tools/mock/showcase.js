(()=>{const h=document.querySelector('body>#app .bxhero');if(!h||h.querySelector('.mkband'))return;
 const EYE='<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M2 12s3.6-7 10-7 10 7 10 7-3.6 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/></svg>';
 const first=(h.querySelector('.bxown b')||{}).textContent.split(' ')[0];
 const band=document.createElement('div');band.className='mkband';band.innerHTML=EYE+`<span><b>On display, not for sale</b><small>${first} shares this to show it off. Save it, like it, or message ${first}.</small></span>`;
 h.querySelector('.bxhtop').after(band);
 const pl=document.createElement('div');pl.className='mkplac';pl.innerHTML=EYE.replace(/18/g,'15')+'<span>Showcase · view only</span><small>not for sale</small>';h.querySelector('h1').after(pl);
 const rb=document.createElement('div');rb.className='mkrib';rb.textContent='Not for sale';h.appendChild(rb);
 const ch=h.querySelector('.bxchip.show');if(ch){const e=document.createElement('span');e.className='mkeye';e.innerHTML=EYE.replace(/18/g,'13');ch.prepend(e)}
 const mt=h.querySelector('.bxmeta');if(mt){mt.dataset.o=mt.textContent}
 window.__scMode=m=>{const a=document.querySelector('body>#app');if(m)a.dataset.mock=m;else delete a.dataset.mock;
  if(mt)mt.textContent=m?mt.dataset.o.replace('about','valued at about'):mt.dataset.o;
  const hd=[...document.querySelectorAll('body>#app h2,body>#app h3')].find(x=>/In this basket|On display/.test(x.textContent));
  if(hd){if(!hd.dataset.o)hd.dataset.o=hd.innerHTML;hd.innerHTML=m?hd.dataset.o.replace('In this basket','<span class="mkon">On display</span>'):hd.dataset.o}}})()
