// Dec 20 mock: Lots vs Individual listings under All my stuff. view = lsale | lwant | isell | iwant
window.lotsMock=async view=>{const R0=1;
const R=document.querySelector('#app .bkrow3');if(!R)return 'no mgr';
const mine=myBaskets().filter(c=>!c.all&&!bkEnd(c));
const I=await collInfo([...new Set(mine.flatMap(c=>c.refs))]),CC=new Map(mine.map(c=>[c,bkCalc(c,I)]));
const lot=c=>bkMode(c)!=='pieces',W=c=>bkWant(c);
const bval=c=>{const C=CC.get(c);return C.fairLive||0};const PC=w=>mine.filter(c=>W(c)===w&&!lot(c)).flatMap(c=>CC.get(c).live.map(x=>({t:x.t,p:x.fair,from:c.name,href:x.href,mk:x.sub||'',art:x.art})));
const LS=mine.filter(c=>!W(c)&&lot(c)),LW=mine.filter(c=>W(c)&&lot(c));
const PS=[...PC(false),...st.posts.filter(p=>p.side==='sell').map(p=>({t:p.title,p:p.price,from:'',href:p.href,mk:p.condName||''}))];
const PW=[...PC(true),...st.posts.filter(p=>p.side==='bid').map(p=>({t:p.title,p:p.price,from:'',href:p.href,mk:p.condName||''}))];
const sum=L=>L.reduce((t,x)=>t+(x.p||0),0),done=myBaskets().filter(c=>!c.all&&bkEnd(c)).length;
const css=document.getElementById('lmock')||document.head.appendChild(Object.assign(document.createElement('style'),{id:'lmock'}));
css.textContent=`
html body #app .bmcards.lm{grid-template-columns:1fr 1fr!important;row-gap:10px}
html body #app .bmcards.lm .lmlab{grid-column:1/-1;margin:10px 2px -2px;font:700 11px/1 Inter,sans-serif;letter-spacing:.09em;text-transform:uppercase;color:var(--mist);display:flex;align-items:baseline;gap:8px}
html body #app .bmcards.lm .lmlab i{font-style:normal;font-weight:500;letter-spacing:0;text-transform:none;font-size:12px;opacity:.85}
html body #app .bmcards.lm .lmfoot{grid-column:1/-1;display:flex;gap:8px;margin-top:2px}
html body #app .bmcards.lm .lmfoot span{border:1px solid var(--hair);border-radius:999px;padding:7px 12px;font:600 13px/1 Inter,sans-serif;color:var(--bone)}
html body #app .bmcards.lm .lmfoot span b{margin-left:6px;color:var(--mist);font-weight:600}
html body #app .bms:has(>.lmfrom,>.lmone){border:0!important;background:none!important;padding:0!important}html body #app .lmfrom{display:inline-block;font:600 12px/1 Inter,sans-serif;border-radius:999px;padding:5px 9px;border:1px solid var(--hair);color:var(--mist);justify-self:start;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;max-width:130px}
html body #app .lmgh{display:flex;align-items:center;gap:8px;padding:10px 12px;background:rgba(255,255,255,.05);border-bottom:1px solid var(--hair);color:var(--bone);text-decoration:none;font:600 13px/1 Inter,sans-serif}html body #app .lmgh b{font-weight:700;font-size:14px}html body #app .lmgh span{color:var(--mist)}html body #app .lmgh em{margin-left:auto;font-style:normal;font-weight:800}html body #app .lmgh .lmgo{color:#1b6f8c;font-weight:700}html body #app .lmdots{font-style:normal;border:1px solid var(--hair);border-radius:999px;padding:3px 8px;color:var(--mist)}html body #app .lmone{font:600 12px/1 Inter,sans-serif;color:var(--mist)}
`;
const card=(k,l,b,i,c)=>`<button type="button" class="bmc${k===view?' on':''}"><small>${l}</small><b class="${c}">${b}</b><i>${i}</i></button>`;
const cards=R.querySelector('.bmcards');cards.classList.add('lm');
cards.innerHTML=`<div class="lmlab">Lots <i>sold or wanted as one bundle</i></div>`+
 card('lsale','For sale lots',money(sum(LS.map(c=>({p:bval(c)})))),`${trN(LS.length,'lot')} · ${LS.filter(bkOnMkt).length} live`,'k')+
 card('lwant','Want list lots',money(sum(LW.map(c=>({p:bval(c)})))),`${trN(LW.length,'lot')} · ${LW.filter(bkOnMkt).length} live`,'c')+
 `<div class="lmlab">Individual listings <i>one item, one price</i></div>`+
 card('isell','Selling',money(sum(PS)),`${trN(PS.length,'listing')}`,'k')+
 card('iwant','Wanting',money(sum(PW)),`${trN(PW.length,'listing')}`,'c')+
 `<div class="lmfoot"><span>Done<b>${done}</b></span></div>`;
// right side
{const iv=view[0]==='i',w=view==='lwant'||view==='iwant';const h2=[...R.querySelectorAll('.bkmh2 h2')].find(h=>/Your baskets/.test(h.textContent));if(h2)h2.firstChild.textContent=iv?'Your listings':'Your lots';const nb=R.querySelector('[data-mgrnew]');if(nb){nb.textContent=iv?(w?'＋ New want listing':'＋ New listing'):(w?'＋ New want list lot':'＋ New lot');nb.className='bknew2 '+(w?'bmw':'bms')}}
const box=R.querySelector('#bkmgr');const h3=box.querySelector('.bmh h3'),head=box.querySelector('.bmhead'),list=box.querySelector('.bmlist');
const bar=box.querySelector('.bmbar');
const G=view.endsWith('g');if(G)view=view.slice(0,-1);
if(view==='isell'||view==='iwant'){const L0=view==='isell'?PS:PW,L=G?L0.filter(x=>x.from):L0;
 h3.innerHTML=`${view==='isell'?'Selling':'Wanting'} <span>${trN(L.length,'listing')}</span>`;
 bar.querySelector('input').placeholder='Search your listings';
 bar.querySelectorAll('.bmf').forEach(b=>b.remove());bar.insertAdjacentHTML('beforeend',[['All',L0.length],['From a basket',L0.filter(x=>x.from).length],['Single',L0.filter(x=>!x.from).length]].map(([l,n],k)=>`<button type="button" class="bmf${(G?k===1:!k)?' on':''}">${l} <i>${n}</i></button>`).join(''));[].forEach((b,k)=>{b.innerHTML=k?['From a basket','Single'][k-1]+` <i>${k===1?L.filter(x=>x.from).length:L.filter(x=>!x.from).length}</i>`:`All <i>${L.length}</i>`;b.style.display=k>2?'none':''});
 
 head.innerHTML='<span></span><span>Listing</span><span>From</span><span>Market</span><span>Price</span><span></span>';
 const ROW=x=>`<a class="bmr lmr" href="${x.href||'#'}"><span></span><span class="bmart">${x.art?svgU(x.art):'<span style="display:block;width:44px;height:44px;border-radius:8px;background:var(--hair)"></span>'}</span><span class="bmtx"><b>${esc(x.t||'')}</b><small>${view==='isell'?'For sale':'Want'} · Live</small></span><span class="bms">${x.from?`<span class="lmfrom">${esc(x.from)}</span>`:'<span class="lmone">Single listing</span>'}</span><span class="bmu">${esc(x.mk||'')}</span><b class="bmv">${money(x.p||0)}</b></a>`;
 if(G){const g=[...new Set(L.map(x=>x.from))];list.innerHTML=g.map(n=>{const R=L.filter(x=>x.from===n),c=mine.find(c=>c.name===n);return `<div class="lmg"><a class="lmgh" href="#basket-${c?c.id:''}"><svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4"><path d="M6 9l6 6 6-6"/></svg><b>${esc(n)}</b><span>· ${trN(R.length,'listing')} · Live in Each Market</span><em>${money(R.reduce((t,x)=>t+(x.p||0),0))}</em><span class="lmgo">Open basket ›</span><i class="lmdots">⋯</i></a>${R.map(ROW).join('')}</div>`}).join('')}
 else list.innerHTML=L.slice(0,7).map(ROW).join('');
}else{const L=view==='lwant'?LW:LS;h3.innerHTML=`${view==='lwant'?'Want list lots':'For sale lots'} <span>${trN(L.length,'lot')}</span>`;
 [...list.querySelectorAll('.bmr')].forEach(r=>{const b=r.querySelector('.bmtx b');const c=mine.find(c=>c.name===(b&&b.textContent));if(!c||!L.includes(c))r.remove()})}
return {LS:LS.length,LW:LW.length,PS:PS.length,PW:PW.length,modes:mine.map(c=>c.name+':'+bkMode(c)+(W(c)?':w':''))}};
