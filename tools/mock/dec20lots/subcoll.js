window.scMock=w=>{const css=document.getElementById('scm')||document.head.appendChild(Object.assign(document.createElement('style'),{id:'scm'}));
css.textContent=`.scm{outline:2px dashed #c8743a;outline-offset:3px;border-radius:10px}
#app .bkexk.sccol{background:#c8743a!important;color:#fff!important}
#app .scsub{display:inline-block;margin-top:2px;font:700 11.5px/1 Inter,sans-serif;border-radius:999px;padding:4px 8px;background:rgba(200,116,58,.18);color:var(--bone)}
#app .sctags{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin:-2px 0 10px}
#app .sctags>b{font:700 11px/1 Inter,sans-serif;letter-spacing:.09em;text-transform:uppercase;color:var(--mist);margin-right:2px}
#app .sctags span{border-radius:999px;padding:6px 11px;font:600 12.5px/1 Inter,sans-serif;color:var(--bone);box-shadow:inset 0 0 0 1px var(--hair);background:rgba(255,255,255,.04)}
#app .sctags span.on{box-shadow:inset 0 0 0 2px #c8743a;background:rgba(200,116,58,.16)}
#app .sctags span i{font-style:normal;color:var(--mist);margin-left:4px}
#app .sctags span.nw{box-shadow:inset 0 0 0 1.5px dashed;color:#c8743a}
#app .sctg{display:inline-flex;gap:4px;margin-left:6px}#app .sctg i{font-style:normal;font:600 11px/1 Inter,sans-serif;border-radius:999px;padding:3px 7px;background:rgba(200,116,58,.18);color:var(--bone)}
#app .sctg i.add{background:none;box-shadow:inset 0 0 0 1px var(--hair);color:var(--mist)}
#app .scpop{position:absolute;z-index:30;width:300px;border-radius:14px;padding:12px;background:#18223a;border:1px solid var(--hair);box-shadow:0 18px 44px rgba(0,0,0,.35);font-family:Inter,sans-serif}
html[data-theme=light] #app .scpop{background:#000}
#app .scpop h4{margin:0 0 8px;font:800 14px/1.2 Inter,sans-serif;color:var(--bone)}#app .scpop .row{display:flex;flex-wrap:wrap;gap:6px}
#app .scpop .row span{border-radius:999px;padding:6px 10px;font:600 12.5px/1 Inter,sans-serif;color:var(--bone);box-shadow:inset 0 0 0 1px var(--hair)}#app .scpop .row span.on{box-shadow:inset 0 0 0 2px #c8743a;background:rgba(200,116,58,.16)}
#app .scpop .nt{margin-top:10px;display:flex;gap:6px}#app .scpop .nt em{flex:1;font-style:normal;border:1px solid var(--hair);border-radius:999px;padding:7px 10px;color:var(--mist);font-size:12.5px}#app .scpop .nt b{border-radius:999px;padding:7px 12px;background:#0b2a35;color:#fff;font-size:12.5px}
#app .scsc{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;margin:0 0 12px}
#app .scsc>div{border-radius:14px;padding:10px 12px;box-shadow:inset 0 0 0 1px var(--hair);background:rgba(255,255,255,.04);font-family:Inter,sans-serif}
#app .scsc b{display:block;font:800 14px/1.2 Inter,sans-serif;color:var(--bone)}#app .scsc small{color:var(--mist);font-size:12px}
#app .scsc>div.nw{box-shadow:inset 0 0 0 1.5px #c8743a;display:grid;place-items:center;color:#c8743a;font:700 13px/1 Inter,sans-serif}
`;
if(w==='ex'){// Baskets: Explore gets Collections
 const bar=document.querySelector('#bkex [data-exk=want]');if(bar){bar.insertAdjacentHTML('afterend','<button type="button" class="pill on scm" aria-pressed="true">Collections <small>6</small></button>');document.querySelectorAll('#bkex [data-exk]').forEach(b=>b.classList.remove('on'))}
 const h=document.querySelector('#bkex h2');if(h)h.textContent='Explore baskets and collections';
 const row=document.querySelector('#bkex .bkexc')&&document.querySelector('#bkex .bkexc').parentElement;
 const D=[['Ben K.','Virtual Boy, all of it','19 pieces · a collection','Sub-collection: Boxed'],['Kim L.','Game Boy carts I grew up with','34 pieces · a collection','Sub-collection: Kid me'],['Retro Corner','The back room','52 pieces · a collection',''],['Maya P.','Family NES','10 pieces · a collection','Sub-collection: Zapper games'],['Priya S.','Sega, mostly blue','12 pieces · a collection','']];
 row&&row.querySelectorAll('.bkexc').forEach((c,k)=>{const d=D[k%D.length];c.classList.add('scm');const kk=c.querySelector('.bkexk');if(kk){kk.textContent='Collection';kk.classList.add('sccol')}
  const t=c.querySelector('.bkext');if(t)t.textContent=d[1];const p=c.querySelector('.bkexp');if(p)p.innerHTML=`<b style="font-size:14px">${d[2]}</b>${d[3]?`<br><span class="scsub">${d[3]}</span>`:''}`;
  const o=c.querySelector('.bkexo');if(o)o.innerHTML=o.innerHTML.replace(/<\/i>[^<]*$/,'</i>'+d[0]+' · board '+(3+k))});
 const m=document.querySelector('#bkex .bkexh small, #bkex [class*=bkexm] small');return 'ok'}
if(w==='mkt'){const seg=document.querySelector('#app .mplseg');if(seg){seg.querySelectorAll('button').forEach(b=>{b.classList.remove('on')});seg.insertAdjacentHTML('beforeend','<button type="button" class="on scm" role="tab">Collections <small>6</small></button>')}
 const r=document.querySelector('#app .mplrule');if(r){r.innerHTML='<b>Collections.</b> What members own in this market, and the sub-collections they made with their tags. Not for sale as a lot: tap a piece to see if it’s listed.';r.classList.add('scm')}
 document.querySelectorAll('#app .lotrs .lotr').forEach((a,k)=>{const D=[['Ben K.','Virtual Boy, all of it','Boxed'],['Kim L.','Game Boy carts I grew up with','Kid me'],['Retro Corner','The back room',''],['Maya P.','Family NES','Zapper games'],['Priya S.','Sega, mostly blue',''],['Rob M.','Atari 2600 cart wall','Activision only']][k%6];
  const kk=a.querySelector('.lotk');if(kk)kk.innerHTML=`Collection · ${12+k*3} pieces${D[2]?` · <b class="lot1p">sub-collection: ${D[2]}</b>`:''}`;const t=a.querySelector('.lott');if(t)t.textContent=D[1];const p=a.querySelector('.lotp');if(p)p.innerHTML='<b style="font-size:15px">Prices aren’t shown</b>';const s=a.querySelector('small');if(s)s.textContent=D[0]+' · board '+(2+k)+' · Follow'});return 'ok'}
if(w==='tags'){const box=document.querySelector('#bkmgr');const band=box&&box.querySelector('.bmbar');if(!band)return 'no';
 band.insertAdjacentHTML('afterend',`<div class="sctags scm"><b>Tags</b><span class="on">Boxed<i>3</i></span><span>Kid me<i>2</i></span><span>Pinball wall<i>2</i></span><span class="nw">＋ New tag</span></div>
  <div class="scsc scm"><div><b>Boxed</b><small>3 items · 2 photos · board 1 · Public</small></div><div><b>Kid me</b><small>2 items · 0 photos · board 0 · Private</small></div><div class="nw">＋ Make a sub-collection from a tag</div></div>`);
 const rows=[...box.querySelectorAll('.bmr.it')];const T=[['Boxed','Pinball wall'],['Pinball wall'],['Boxed','Kid me'],['Kid me'],['Boxed']];
 rows.forEach((r,k)=>{const b=r.querySelector('.bmtx b');if(b)b.insertAdjacentHTML('beforeend',`<span class="sctg">${(T[k]||[]).map(t=>`<i>${t}</i>`).join('')}<i class="add">＋ tag</i></span>`)});
 const r0=rows[2];if(r0){const rr=r0.getBoundingClientRect(),br=box.getBoundingClientRect();box.style.position='relative';box.insertAdjacentHTML('beforeend',`<div class="scpop scm" style="left:${Math.round(rr.left-br.left+260)}px;top:${Math.round(rr.top-br.top+44)}px"><h4>Tags for F-Zero</h4><div class="row"><span class="on">Boxed ✓</span><span class="on">Kid me ✓</span><span>Pinball wall</span></div><div class="nt"><em>New tag…</em><b>Add</b></div></div>`)}
 return 'ok'}
};
