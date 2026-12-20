window.olMock=w=>{const st0=document.getElementById('olm')||document.head.appendChild(Object.assign(document.createElement('style'),{id:'olm'}));
st0.textContent=`.olm{outline:2px dashed #c8743a;outline-offset:3px;border-radius:6px}
.olrule{display:flex;align-items:center;gap:10px;border-radius:12px;padding:10px 12px;background:rgba(200,116,58,.14);font:500 13.5px/1.4 Inter,sans-serif;color:var(--bone);margin:8px 0}
.olrule b{font-weight:800;white-space:nowrap}.olrule i{font-style:normal;color:var(--mist)}
.olsub{display:block;font:500 12px/1.35 Inter,sans-serif;color:var(--mist);margin-top:4px}
.olchip{display:inline-block;font:700 11px/1 Inter,sans-serif;border-radius:999px;padding:4px 8px;background:rgba(200,116,58,.16);color:var(--bone);margin-left:6px;vertical-align:middle}`;
const mk=(el,html,pos='afterend')=>{if(!el)return null;el.insertAdjacentHTML(pos,html);return el};
const rule='<div class="olrule olm"><b>One lot, one price.</b><i>A lot sells as a whole: the buyer takes everything in it.</i></div>';
if(w==='gl'){// Go live sheet, Lot picked
 const b=document.querySelectorAll('#intm [data-glm]');if(b[0]){b[0].querySelector('b').textContent='Piece it out';b[0].classList.add('olm');b[0].insertAdjacentHTML('beforeend','<span class="olsub">Each item its own listing and price, in its own market. Buyers pick pieces.</span>')}if(b[1]){b[1].querySelector('b').textContent='One lot, one price';b[1].classList.add('olm');b[1].insertAdjacentHTML('beforeend','<span class="olsub">Everything together at one price. The buyer takes it all.</span>')}{const g=[...document.querySelectorAll('#intm .gll')].find(e=>/Post this/.test(e.textContent));if(g)g.textContent='How do you want to sell it?'}
 const LOT=!!document.querySelector('#intm [data-glm=lot][aria-checked=true]');const n=document.querySelector('#intm .glnote');if(n&&!LOT){n.classList.add('olm');n.innerHTML='<b>Pieced out.</b> Each item goes up as its own listing in its own market, at its own price. Buyers can buy one piece. Edit it or cancel it anytime from the basket.'}else if(n){n.classList.add('olm');n.innerHTML='<b>One lot, one price.</b> The lot goes up in Retro video games, under Lots, at one price for everything in it. Buyers make an offer on the whole lot, not on pieces. Edit it or cancel it anytime from the basket.'}
 const t=document.querySelector('#intm .gltot>span');if(t&&LOT)t.firstChild.textContent='Lot price · one price for all 2';return 'ok'}
if(w==='lt'){// market Lots tab
 const tb=document.querySelector('#app .mplots');const seg=tb&&tb.querySelector('.seg,[role=tablist]');mk(seg||tb&&tb.firstElementChild,rule);
 tb&&tb.querySelectorAll('a[href^="#basket-"]').forEach((a,k)=>{if(k>3)return;const m=[...a.querySelectorAll('*')].find(e=>/^Lot ·/.test((e.textContent||'').trim())&&e.children.length===0);if(m){m.innerHTML=m.textContent.replace(/^Lot · (\d+) pieces/,'Lot · $1 pieces · <b>one price</b>');m.classList.add('olm')}});return 'ok'}
if(w==='lp'){// a member's lot page
 const pr=[...document.querySelectorAll('#app *')].find(e=>e.children.length===0&&/whole or by the piece/.test(e.textContent||''));if(pr){pr.textContent=pr.textContent.replace('whole or by the piece','one lot, one price');pr.classList.add('olm')}
 const lbl=[...document.querySelectorAll('#app *')].find(e=>e.children.length===0&&(e.textContent||'').trim()==='Basket price');if(lbl){lbl.textContent='Lot price · everything in it';lbl.classList.add('olm')}
 const p=[...document.querySelectorAll('#app p')].find(e=>/Pieces are priced at fair value/.test(e.textContent||''));if(p){p.innerHTML='<b>One lot, one price.</b> You buy everything in this lot together, for one price. Make an offer on the whole lot. Nothing is final until you both agree.';p.classList.add('olm')}
 document.querySelectorAll('#app *').forEach(e=>{if(e.children.length===0&&(e.textContent||'').trim()==='Listed'){e.textContent='In the lot';e.classList.add('olm')}});
 const ih=[...document.querySelectorAll('#app *')].find(e=>e.children.length===0&&(e.textContent||'').trim()==='In this basket');if(ih){ih.textContent='In this lot';ih.insertAdjacentHTML('afterend','<span class="olchip olm">one price for all</span>')}
 return 'ok'}
if(w==='bl'){// your live lot's page
 const s=document.querySelector('#app .pfstat');if(s){s.innerHTML=s.innerHTML.replace(/Lot of[^·]*·\s*\$315/,'One lot, one price: $315').replace('Lot of','One lot, one price ·');s.classList.add('olm')}
 const ih=[...document.querySelectorAll('#app *')].find(e=>/^In this lot/.test((e.textContent||'').trim())&&e.children.length<=1&&e.tagName!=='SECTION');if(ih)ih.insertAdjacentHTML('beforeend','<span class="olchip olm">one price for all 2: $315</span>');
 const n=[...document.querySelectorAll('#app *')].find(e=>e.children.length===0&&/Posted in market/.test(e.textContent||''));
 return 'ok'}
if(w==='nc'){// New Sell Lot sheet
 const d=[...document.querySelectorAll('#intm small, #intm span, #intm p')].find(e=>/A lot for sale, posted as a bundle/.test(e.textContent||''));if(d){d.textContent='One lot, one price. Or each piece on its own';d.classList.add('olm')}
 const h=[...document.querySelectorAll('#intm *')].find(e=>e.children.length===0&&(e.textContent||'').trim()==='It holds');if(h)h.insertAdjacentHTML('beforebegin','<div class="olrule olm"><b>One lot, one price.</b><i>Set one price for the whole lot. A buyer takes everything in it.</i></div>');
 return 'ok'}
if(w==='mgr'){const l=document.querySelector('.bmcards .bmlab i');if(l){l.textContent='one lot, one price';l.classList.add('olm')}
 document.querySelectorAll('#bkmgr .bms.zl').forEach(c=>{if(/as a Lot/.test(c.textContent)){c.textContent=c.textContent+' · one price';c.classList.add('olm')}});
 const t=document.querySelector('.bmright .bknew2.bms');if(t)t.title='One lot, one price';return 'ok'}
if(w==='home'){const li=document.querySelectorAll('#app .hmcm ol li small');if(li[2]){li[2].innerHTML='<b>One lot, one price</b>, or piece it out: each item its own listing in its own market.';li[2].classList.add('olm')}
 const r=document.querySelector('#app .hmcmp .r small');if(r){r.textContent='2 items · one lot, one price';r.classList.add('olm')}return 'ok'}
};
