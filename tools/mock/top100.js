(()=>{const app=document.querySelector('body>#app');const old=app.querySelector('.mkt');if(old)old.remove();
 const rows=[...app.querySelectorAll('.hlist .mptr')];if(!rows.length)return 'no rows';
 const Q=['Tight controls','Still holds up','Great soundtrack','Perfect length','Endless replay','Iconic levels','Beautiful art','Fair challenge'];
 const N=['A bit short','Hard to find boxed','Steep price now','Slow start'];
 const L=rows.map(r=>{const sm=r.querySelector('.hti small');const mv=sm.querySelector('*');return {rk:+r.querySelector('.hrk').textContent,th:r.children[1].outerHTML,t:r.querySelector('.hti b').textContent,
  sub:sm.textContent.replace(/\s*[▲▼]\s*\d+\s*$/,'').trim(),mv:(sm.textContent.match(/([▲▼])\s*(\d+)/)||[]),ex:(r.querySelector('.mpx')||{}).textContent||'',sc:+r.querySelector('.mpsc b').textContent,rv:r.querySelector('.mpsc small').textContent.replace(' reviews',''),href:r.querySelector('.hti').getAttribute('href')}});
 const rec=x=>Math.min(99,Math.max(55,x.sc-2+(x.rk*7%5)));
 const mv=x=>x.mv.length?`<span class="mkmv ${x.mv[1]==='▲'?'u':'d'}">${x.mv[1]}${x.mv[2]}</span>`:'';
 const bar=x=>`<div class="mkrec"><small><span><em>${rec(x)}%</em> recommend</span><span>${x.rv} reviews</span></small><div class="mkbar"><i style="width:${rec(x)}%"></i></div></div>`;
 const MC=['#F5B82E','#C9CED6','#D08A4E'];
 const pod=L.slice(0,3).map((x,i)=>`<a class="mkpc" href="${x.href}" style="--mc:${MC[i]}"><span class="mkbig">${i+1}</span><div class="mkth">${x.th}</div><div class="mktx"><b>${x.t}</b><small>${x.sub}${mv(x)}</small><small>${x.ex}</small></div><span></span>
  <div class="mkfoot"><div class="mkring" style="--p:${x.sc}"><b>${x.sc}</b></div>${bar(x)}</div><p class="mkq">Most said <b>“${Q[i*3%Q.length]}”</b> · least liked <s>“${N[i%N.length]}”</s></p></a>`).join('');
 const row=x=>`<a class="mkr" href="${x.href}"><span class="hrk">${x.rk}</span><div class="mkth">${x.th}</div><div class="mktx"><b>${x.t}</b><small>${x.sub}${mv(x)}</small><small>${x.ex}</small></div>${bar(x)}<div class="mksc"><b>${x.sc}</b><small>score</small></div></a>`;
 const d=document.createElement('div');d.className='mkt';d.innerHTML=`<div class="mkpod">${pod}</div><div class="mkls">${L.slice(3,15).map(row).join('')}</div>`;
 app.querySelector('.hlist').after(d);return L.length})()
