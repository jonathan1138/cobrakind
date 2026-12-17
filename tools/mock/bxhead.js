(()=>{const A=document.querySelector('body>#app'),q=s=>A.querySelector(s),H=q('.bxsh2');
 const av=q('.bxown .av').outerHTML,chip=q('.bxown .bxchip').outerHTML,ttl=q('.bxsh2 h1').textContent,meta=q('.bxmeta').textContent,
  price=q('.bxprice').outerHTML,how=q('.bxhow').outerHTML,bar=q('.bxbar').outerHTML,desc=(q('.bxabout p')||{}).textContent||'';
 const arts=[...A.querySelectorAll('.bxli .bxlt')].map(t=>t.firstElementChild?t.firstElementChild.outerHTML:'');
 const tiles=(n,c)=>arts.slice(0,n).map((a,i)=>`<span class="mkt ${c||''}" style="--i:${i}">${a}</span>`).join('');
 const stars='<span class="mkst">★★★★<i>★</i></span>';
 const who=`<span class="mkwho"><b>Rob M.</b><small>${stars} 133 deals · 2 baskets</small></span>`,who2=`<span class="mkwho"><b>Rob M.</b><small>${stars} 133 deals</small></span>`;
 const V={
  v1:`<div class="mkban">${tiles(6)}<span class="mkfade"></span>${chip}</div>
      <div class="mkown1">${av}${who}</div>
      <h1>${ttl}</h1><p class="mkdesc">${desc}</p><p class="bxmeta">${meta}</p>${price}${bar}`,
  v2:`<div class="mkhero"><div class="mkhtop"><div class="mkhl"><div class="mkown2">${av}${who2}</div><h1>${ttl}</h1><p class="mkdesc">${desc}</p><p class="bxmeta">${meta}</p></div>
      <div class="mkfan">${tiles(3,'f')}</div></div>${price.replace('class="bxprice','class="bxprice mkin')}${bar}</div>`,
  v3:`<div class="mkband"><div class="mkbt">${chip}<span class="mkbx">Basket</span></div><h1>${ttl}</h1><p class="mkdesc">${desc}</p>
      <div class="mkown3">${av}${who}</div><div class="mkpeek">${tiles(5)}</div></div>
      <div class="mkfloat">${price}</div>${bar}`,
  v4:`<div class="mkseller">${av}${who}${chip}</div><div class="mkshelf">${tiles(6,'s')}</div>
      <h1>${ttl}</h1><p class="mkdesc">${desc} · <span>${meta}</span></p>${price}${bar}`};
 for(const k in V){const d=document.createElement('section');d.className='bxsh2 mkv mk-'+k;d.innerHTML=V[k];H.parentNode.insertBefore(d,H)}
 H.classList.add('mkorig')})()
