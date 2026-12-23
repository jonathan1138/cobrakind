// How listings are fetched. One function per site: async (item, ctx) → [{title,price,cond,cur,id,seen}].
//   ebay   the official Browse API. Keys from the environment: EBAY_ID, EBAY_SECRET (never in the repo)
//   file   any site, from a CSV someone filled in by hand: tools/refupdate/state/import/<market>.csv (site,item,title,price,cond,date)
// A new site gets its own function here only after its rules are recorded in sites.js. `polite` is the only way out to a web page.
const fs=require('fs'),path=require('path'),UA='CobraKindRefBot/1.0 (+https://cobrakind.com; monthly price averages)';
const wait=ms=>new Promise(r=>setTimeout(r,ms));
/* robots.txt for our own name, else for everyone */
function robots(txt,url){const G=[];let g=null,last='';txt.split(/\r?\n/).forEach(l=>{const m=/^\s*(user-agent|allow|disallow)\s*:\s*(.*?)\s*(#.*)?$/i.exec(l);if(!m)return;const k=m[1].toLowerCase();if(k==='user-agent'){if(last!=='user-agent'){g={a:[],r:[]};G.push(g)}g.a.push(m[2].toLowerCase())}else if(g&&m[2])g.r.push([k,m[2]]);last=k});
 const mine=G.filter(x=>x.a.some(a=>a!=='*'&&'cobrakindrefbot'.includes(a))),R=(mine.length?mine:G.filter(x=>x.a.includes('*'))).flatMap(x=>x.r),p=new URL(url),t=p.pathname+p.search;let best=[-1,'allow'];
 R.forEach(([k,v])=>{const re=new RegExp('^'+v.replace(/[.+?^${}()|[\]\\]/g,'\\$&').replace(/\*/g,'.*').replace(/\\\$$/,'$'));if(re.test(t)&&(v.length>best[0]||v.length===best[0]&&k==='allow'))best=[v.length,k]});return best[1]==='allow'}
const RB={};
/* reads a page only when robots.txt allows it, says who we are, and stops for the day at the first refusal. No proxies, no pretending, no retries around a block. */
async function polite(url,site,F=fetch){const o=new URL(url).origin;if(!(o in RB)){const r=await F(o+'/robots.txt',{headers:{'user-agent':UA}});if(!r.ok&&r.status!==404)throw Object.assign(Error('robots.txt not readable'),{stop:1});RB[o]=r.ok?await r.text():''}
 if(!robots(RB[o],url))throw Object.assign(Error('robots.txt says no: '+url),{stop:1});const r=await F(url,{headers:{'user-agent':UA}});if([401,403,429,503].includes(r.status))throw Object.assign(Error(site.n+' refused ('+r.status+')'),{stop:1});if(!r.ok)throw Error('HTTP '+r.status);return r.text()}
let TK=null;
async function ebay(item,ctx={}){const F=ctx.fetch||fetch,E=ctx.env||process.env;if(!E.EBAY_ID||!E.EBAY_SECRET)throw Object.assign(Error('no eBay key'),{stop:1});
 if(!TK||TK.t<Date.now()){const r=await F('https://api.ebay.com/identity/v1/oauth2/token',{method:'POST',headers:{'content-type':'application/x-www-form-urlencoded',authorization:'Basic '+Buffer.from(E.EBAY_ID+':'+E.EBAY_SECRET).toString('base64')},body:'grant_type=client_credentials&scope='+encodeURIComponent('https://api.ebay.com/oauth/api_scope')});if(!r.ok)throw Object.assign(Error('eBay sign-in '+r.status),{stop:1});const j=await r.json();TK={k:j.access_token,t:Date.now()+(j.expires_in-120)*1000}}
 const q=new URLSearchParams({q:item.q.slice(0,100),limit:'50',filter:'buyingOptions:{FIXED_PRICE},priceCurrency:USD,itemLocationCountry:US'+(item.ebayCond?`,conditions:{${item.ebayCond}}`:'')});
 const r=await F('https://api.ebay.com/buy/browse/v1/item_summary/search?'+q,{headers:{authorization:'Bearer '+TK.k,'x-ebay-c-marketplace-id':'EBAY_US'}});if([401,403,429].includes(r.status))throw Object.assign(Error('eBay refused ('+r.status+')'),{stop:1});if(!r.ok)throw Error('eBay HTTP '+r.status);
 return ((await r.json()).itemSummaries||[]).map(x=>({title:x.title,price:+(x.price||{}).value,cur:(x.price||{}).currency,id:x.itemId,seen:(x.itemCreationDate||'').slice(0,10)}))}
/* hand-filled listings, all sites */
function file(dir,market){const f=path.join(dir,market+'.csv');if(!fs.existsSync(f))return null;const row=l=>{const o=[];let c='',q=0;for(const x of l){if(x==='"')q=!q;else if(x===','&&!q){o.push(c);c=''}else c+=x}o.push(c);return o.map(x=>x.trim())};
 const L=fs.readFileSync(f,'utf8').split(/\r?\n/).filter(Boolean),h=row(L.shift()),M={};L.forEach(l=>{const r=Object.fromEntries(row(l).map((v,i)=>[h[i],v]));const k=r.site+'|'+r.item;(M[k]=M[k]||[]).push({title:r.title,price:+r.price,cond:r.cond||'',seen:r.date||''})});return M}
module.exports={by:{ebay},file,polite,robots,wait,UA,reset:()=>{TK=null;for(const k in RB)delete RB[k]}};
