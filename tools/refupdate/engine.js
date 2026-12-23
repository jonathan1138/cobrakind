// The rules of the monthly update, with no network in them: clean listings, score sites, pick sites, average, stamp.
const med=L=>{const s=[...L].sort((a,b)=>a-b),k=s.length>>1;return s.length?s.length%2?s[k]:(s[k-1]+s[k])/2:NaN};
const mean=L=>L.reduce((a,b)=>a+b,0)/L.length,clamp=(v,a,b)=>Math.min(b,Math.max(a,v));
const hash=s=>{let h=2166136261;for(const c of String(s)){h^=c.codePointAt(0);h=Math.imul(h,16777619)}h^=h>>>13;h=Math.imul(h,1540483477);return(h^h>>>15)>>>0};
const N=s=>String(s||'').normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase().replace(/&/g,' and ').replace(/['’]/g,'').replace(/[^a-z0-9]+/g,' ').trim();
const WEAK=new Set(['the','a','an','of','and','for','in','on','to','with']);
/* listings that are not the item itself */
const NOT=/\b(parts?|repair|broken|as is|not working|untested|repro(duction)?|replica|bootleg|custom|proxy|poster|flyer|manual only|box only|case only|empty|lot of|bundle of|wanted|decal|sticker|keychain|t shirt|shirt|toy)\b/;
const NOTM={pinball:/\b(topper|backglass|translite|plastics?|playfield only|mod|mods only|rubbers?|led kit|ramp|key ?fob|art blades|board|virtual|1 ?up|arcade1up|mini)\b/,arcade:/\b(arcade1up|1 ?up|mini|quarter|marquee|side art|bezel|pcb|board|control panel|overlay|cocktail table top)\b/,phones:/\b(cases?|cover|screen protector|charger|housing|locked icloud|icloud locked|dummy)\b/,lego:/\b(instructions|no figs|no minifigures|incomplete|moc|lighting kit|light kit|display case|compatible)\b/};
/* does a listing title name this item? every real word and number of the item's name must be there; `not` = words of its other editions */
const matches=(title,item)=>{const T=N(title),W=new Set(T.split(' ')),need=N(item.name).split(' ').filter(w=>w&&!WEAK.has(w));if(!need.length||!need.every(w=>W.has(w)))return false;
 if((item.not||[]).some(x=>{const n=N(x);return n&&!N(item.name).includes(n)&&(' '+T+' ').includes(' '+n+' ')}))return false;return !NOT.test(T)&&!(NOTM[item.m]&&NOTM[item.m].test(T))};
/* listings: [{title,price,cond,cur,id,seen}] → prices we can use. The same copy listed twice counts once. */
const clean=(L,item)=>{const seen=new Set();let P=(L||[]).filter(x=>x.price>0&&(!x.cur||x.cur==='USD')&&matches(x.title||'',item)&&(!item.conds||!x.cond||item.conds.includes(x.cond))).filter(x=>{const k=x.id||N(x.title)+x.price;if(seen.has(k))return false;seen.add(k);return true});
 if(P.length>=3){const m=med(P.map(x=>x.price));P=P.filter(x=>x.price>=m*.5&&x.price<=m*2)}return P};
/* one site's word on one item */
const siteItem=P=>P.length?{v:med(P.map(x=>x.price)),n:P.length}:null;

/* ---- SITE QUALITY, 0 to 100, from the market's busiest items (the probe set) ----
   res: {site:{item:{v,n,fresh}}}   sites: {site:{price,origin}}   items: probe item ids
   agree 45: how close it sits to what the OTHER sites say for the same item (its own number never judges itself; same-origin sites are one voice; real sales count double)
   cover 25: share of the probe items it has   fresh 20: share of its listings seen new or changed in the last 45 days   depth 10: listings per item
   valid: at least 8 shared items, typically within 25% of the others, score 50+. Fewer than 3 independent voices in a market = nobody can be judged: 'unproven'. */
const NEED=8;
function score(res,sites,items){const K=Object.keys(res),voices=new Set(K.filter(k=>Object.keys(res[k]).length>=NEED).map(k=>sites[k].origin)),out={};
 K.forEach(k=>{const dev=[],bias=[];items.forEach(i=>{const me=res[k][i];if(!me)return;const O={};K.forEach(j=>{const r=res[j][i];if(j===k||!r||sites[j].origin===sites[k].origin)return;(O[sites[j].origin]=O[sites[j].origin]||[]).push([r.v,sites[j].price==='sold'?2:1])});
   const V=Object.values(O).flatMap(L=>{const v=med(L.map(x=>x[0])),w=Math.max(...L.map(x=>x[1]));return Array(w).fill(v)});if(Object.keys(O).length<2)return;const l=Math.log(me.v/med(V));dev.push(Math.abs(l));bias.push(l)});
  const have=items.filter(i=>res[k][i]),n=dev.length,d=n?med(dev):null,agree=n?Math.exp(-d/.25):0,cover=have.length/(items.length||1),fr=have.map(i=>res[k][i].fresh).filter(x=>x!=null),fresh=fr.length?mean(fr):.5,depth=have.length?clamp(Math.log2(1+mean(have.map(i=>res[k][i].n)))/3,0,1):0;
  const sc=Math.round(100*(.45*agree+.25*cover+.2*fresh+.1*depth)),state=voices.size<3||!n?'unproven':n>=NEED&&d<=Math.log(1.25)&&sc>=50?'valid':'low';
  out[k]={score:sc,state,off:n?Math.round((Math.exp(d)-1)*100):null,bias:n?Math.round((Math.exp(med(bias))-1)*100):null,cover:Math.round(cover*100),fresh:Math.round(fresh*100),shared:n}});return out}
/* smooth month to month so one odd month does not throw a good site out */
const settle=(now,before)=>{Object.keys(now).forEach(k=>{const b=before&&before[k];if(b&&b.score!=null)now[k].score=Math.round(now[k].score*.6+b.score*.4)});return now};

/* ---- which 3 to 5 sites an item asks this month: better sites come up more often, everyone gets a turn, the same item rotates month to month ---- */
function pick(item,month,sites,k=4){const L=sites.filter(s=>s.left>0).map(s=>{const u=(hash(month+'|'+item+'|'+s.k)+1)/4294967297;return [Math.pow(u,1/Math.max(5,s.score)),s.k]}).sort((a,b)=>b[0]-a[0]);return L.slice(0,clamp(k,3,5)).map(x=>x[1])}

/* ---- the average: each site first settles on its own middle price, then the sites are averaged by quality, so one big site cannot drown the rest ----
   A stamp needs 2 sites, or 3 listings on one. Else the item keeps what it had. A move over 40% from last month waits for a person. */
function stamp(R,scores,before,date){const S=Object.entries(R).filter(([,r])=>r&&r.n);const n=S.reduce((a,[,r])=>a+r.n,0);if(!S.length||(S.length<2&&n<3))return {state:'thin',n};
 let L=S;if(S.length>=3){const m=med(S.map(([,r])=>r.v));L=S.filter(([,r])=>r.v>=m*.6&&r.v<=m*1.67);if(L.length<2)return {state:'split',n}}
 const w=k=>Math.max(10,(scores[k]||{}).score||40),W=L.reduce((a,[k])=>a+w(k),0),p=L.reduce((a,[k,r])=>a+r.v*w(k),0)/W;
 const o={p:p<10?+p.toFixed(2):+p.toPrecision(3),n:L.reduce((a,[,r])=>a+r.n,0),s:L.length,d:date};
 return before&&before.p&&(o.p/before.p>1.4||before.p/o.p>1.4)?{state:'review',...o,was:before.p}:{state:'ok',...o}}

/* how often an item is looked up. rank: its place in the market by activity (0 = busiest) */
const tier=rank=>rank<500?'monthly':rank<3000?'quarterly':'formula';
const due=(id,rank,month)=>{const t=tier(rank);if(t==='monthly')return true;if(t==='quarterly'){const [y,m]=month.split('-').map(Number);return (y*12+m)%3===hash(id)%3}return false};
module.exports={med,mean,hash,N,matches,clean,siteItem,score,settle,pick,stamp,tier,due,NEED};
