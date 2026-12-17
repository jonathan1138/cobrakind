(()=>{const A=document.querySelector('body>#app'),q=s=>A.querySelector(s),G=q('.ppg');
 const side=q('.ppside').outerHTML,ttl=q('.pphead h1').textContent,price=q('.ppprice').outerHTML,acts=q('.ppacts').outerHTML,mini=(q('.ppmini')||{outerHTML:''}).outerHTML;
 const W=q('.ppwho'),av=W.querySelector('.av').outerHTML,nm=W.querySelector('.ppwhor b').textContent,stars=(W.querySelector('.stars')||{outerHTML:''}).outerHTML,meta=W.querySelector('.ppwhor .small').textContent.split('.')[0];
 const facts=q('.ppfacts').outerHTML,mq=(q('.lpsx.under')||{outerHTML:''}).outerHTML;
 const car=q('.ppcarw');const arts=[...car.querySelectorAll('.cvbox')].slice(0,3).map(c=>c.outerHTML);
 const seller=`<div class="mkown">${av}<span class="mkwho"><b>${nm} ${stars}</b><small>${meta} · ${side}</small></span></div>`;
 const fan=`<div class="mkfan">${arts.map((a,i)=>`<span style="--i:${i}">${a}</span>`).join('')}</div>`;
 const V={
  v1:`<div class="mkslot"></div><section class="mkhero">${seller}<h1>${ttl}</h1>${price}${acts}${mini}</section>${facts}${mq}`,
  v2:`<section class="mkhero mkph"><div class="mkphoto mkslot"></div>${seller}<h1>${ttl}</h1>${price}${acts}${mini}</section>${facts}${mq}`,
  v3:`<section class="mkhero"><div class="mkht"><div class="mkhl">${seller}<h1>${ttl}</h1>${price}</div>${fan}</div>${acts}${mini}</section><div class="mkcar mkslot"></div>${facts}${mq}`};
 for(const k in V){const d=document.createElement('div');d.className='ppg offer mkv mk-'+k;d.innerHTML=V[k];G.parentNode.insertBefore(d,G)}
 window.__car=car;window.__carHome=[car.parentNode,car.nextSibling];
 G.classList.add('mkorig')})()
