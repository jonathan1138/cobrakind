// The search services. Each result becomes a list of {t:title,p:price,s:store,x:tags and snippet}: nothing else is kept (no pictures, links or descriptions).
//   dfs    DataForSEO: Google Shopping, then ordinary Google results. Works through a queue: post, wait, collect
//   brave  Brave Search: ordinary results from its own index. Answers at once
// Keys: environment (DFS_LOGIN, DFS_PASSWORD, BRAVE_KEY) or ~/.cobrakind/search.json, written by `run.js setup`. Never in the repo.
const fs=require('fs'),os=require('os'),path=require('path'),KF=process.env.REF_KEYS||path.join(os.homedir(),'.cobrakind','search.json');
const keys=()=>{let k={};try{k=JSON.parse(fs.readFileSync(KF,'utf8'))}catch(e){}const E=process.env;return {login:E.DFS_LOGIN||k.login,password:E.DFS_PASSWORD||k.password,brave:E.BRAVE_KEY||k.brave,justtcg:E.JUSTTCG_API_KEY||k.justtcg}};
const saveKeys=o=>{fs.mkdirSync(path.dirname(KF),{recursive:true,mode:0o700});let k={};try{k=JSON.parse(fs.readFileSync(KF,'utf8'))}catch(e){}fs.writeFileSync(KF,JSON.stringify({...k,...o}),{mode:0o600});fs.chmodSync(KF,0o600);return KF};
const wait=ms=>new Promise(r=>setTimeout(r,ms)),stop=m=>Object.assign(Error(m),{stop:1});
const num=p=>typeof p==='number'?p:p&&typeof p==='object'&&!p.is_price_range&&typeof p.current==='number'?p.current:0;
const usd=x=>{const c=x.currency||(x.price&&x.price.currency);return !c||c==='USD'};
const host=u=>{try{return new URL(u).hostname.replace(/^www\./,'')}catch(e){return ''}};
const line=x=>({t:String(x.title||'').slice(0,200),p:num(x.price),s:String(x.seller||x.domain||host(x.url)||x.source||'').slice(0,60),x:[].concat(x.tags||[],x.snippet||[]).join(' ').slice(0,120)});
/* products sit at the top level or inside carousels. A monthly instalment is not a price */
const open=L=>(L||[]).flatMap(x=>!x?[]:Array.isArray(x.items)&&x.items.some(y=>y&&typeof y==='object')?open(x.items):[x]);
const flat=L=>open(L).filter(x=>x.title&&num(x.price)>0&&usd(x)&&!(x.price_multiplier>1)).map(line).filter(x=>x.s);

const KIND={shop:{path:'/v3/merchant/google/products',cost:.001,task:q=>({keyword:q,location_code:2840,language_code:'en',depth:40})},web:{path:'/v3/serp/google/organic',cost:.0012,task:q=>({keyword:q+' price',location_code:2840,language_code:'en',depth:10})}};
function dfs({fetch:F=fetch,sandbox=0,key=keys(),pause=wait,say=console.log}={}){const H=sandbox?'https://sandbox.dataforseo.com':'https://api.dataforseo.com';if(!key.login||!key.password)throw stop('No DataForSEO login yet. Run: node tools/refupdate/search/run.js setup');
 const auth='Basic '+Buffer.from(key.login+':'+key.password).toString('base64');
 /* reading is retried. Posting is not: a lost answer may still have been accepted and paid for, so the caller waits for it to turn up */
 async function call(p,body){for(let i=0;;i++){let r,j;try{r=await F(H+p,{method:body?'POST':'GET',headers:{authorization:auth,'content-type':'application/json'},...(body?{body:JSON.stringify(body)}:{})});j=await r.json()}catch(e){if(body)throw Object.assign(Error('no answer'),{lost:1});if(i>=6)throw stop('DataForSEO does not answer. Run it again later: it carries on where it was');await pause(1000*2**i);continue}
   /* right after sign-up some of their servers still say "not verified" while others already work. A refusal costs nothing, so it is safe to ask again */
  const T=j.tasks||[],c=j.status_code===40104||T.length&&T.every(t=>t.status_code===40104)?40104:j.status_code||r.status;if(c===40104){if(i>=30)throw stop('DataForSEO still says the account is not verified. Check app.dataforseo.com, or ask support@dataforseo.com. Nothing is lost: run it again later');if(!i)say('  DataForSEO says "not verified" on this one. Trying again every 20 seconds, up to 10 minutes');await pause(20000);continue}if(c===40100||r.status===401)throw stop('DataForSEO did not accept the login (use the API password from app.dataforseo.com/api-access)');if([40200,40210,402].includes(c))throw stop('DataForSEO: out of credit');if(c===40201)throw stop('DataForSEO paused the account: '+j.status_message);if(c===40202||r.status===429){if(i>=10)throw stop('DataForSEO: too many calls');await pause(60000);continue}if(c>=50000||r.status>=500){if(body)throw Object.assign(Error('server error'),{lost:1});if(i>=6)throw stop('DataForSEO server error '+c);await pause(1000*2**i);continue}if(c>=40000)throw stop('DataForSEO: '+c+' '+j.status_message);return j}}
 return {k:'dfs',queue:1,kinds:['shop','web'],cost:k=>KIND[k].cost,sandbox,
  async balance(){const j=await call('/v3/appendix/user_data'),r=((j.tasks||[])[0]||{}).result;return r&&r[0]&&r[0].money?r[0].money.balance:null},
  /* L: [{tag,q}] up to 100 → [{tag,id,cost}|{tag,bad}] */
  async post(kind,L){const j=await call(KIND[kind].path+'/task_post',L.map(x=>({...KIND[kind].task(x.q),tag:x.tag})));return (j.tasks||[]).map((t,i)=>{const tag=(t.data&&t.data.tag)||(L[i]||{}).tag;if([40200,40210].includes(t.status_code))throw stop('DataForSEO: out of credit');return t.status_code===20100||t.status_code===20000?{tag,id:t.id,cost:t.cost??KIND[kind].cost}:{tag,bad:t.status_code+' '+t.status_message}})},
  async ready(kind){const j=await call(KIND[kind].path+'/tasks_ready');return (j.tasks||[]).flatMap(t=>t.result||[]).map(r=>({id:r.id,tag:r.tag}))},
  /* null = still in the queue */
  async get(kind,id){const j=await call(KIND[kind].path+'/task_get/advanced/'+id),t=(j.tasks||[])[0]||{};if([40601,40602].includes(t.status_code))return null;if(t.status_code===40102)return [];if(t.status_code!==20000)return Object.assign([],{bad:t.status_code+' '+t.status_message});return (t.result||[]).flatMap(r=>flat(r.items))}}}

/* Brave: a page counts only when its text shows exactly one dollar price, else we would not know which one is the item's */
const dollars=s=>[...new Set([...String(s||'').matchAll(/(?:US ?)?\$ ?(\d{1,3}(?:,\d{3})+|\d+)(\.\d{2})?(?![\d,]*\s*(?:off|shipping|\/mo|per month|a month))/gi)].map(m=>+(m[1].replace(/,/g,'')+(m[2]||''))))].filter(v=>v>0);
function brave({fetch:F=fetch,key=keys(),pause=wait}={}){if(!key.brave)throw stop('No Brave key yet. Run: node tools/refupdate/search/run.js setup');
 return {k:'brave',queue:0,kinds:['web'],cost:()=>.005,async balance(){return null},async ask(kind,q){for(let i=0;;i++){let r;try{r=await F('https://api.search.brave.com/res/v1/web/search?'+new URLSearchParams({q:q+' price',count:'20',country:'us',search_lang:'en'}),{headers:{accept:'application/json','x-subscription-token':key.brave}})}catch(e){if(i>=5)throw stop('Brave does not answer');await pause(1000*2**i);continue}if([401,403,422].includes(r.status))throw stop('Brave did not accept the key or the request ('+r.status+')');if(r.status===402)throw stop('Brave: out of credit');if(r.status===429||r.status>=500){if(i>=6)throw stop('Brave: too many calls');await pause(2000*2**i);continue}
   const j=await r.json();return ((j.web||{}).results||[]).flatMap(x=>{const strip=s=>String(s||'').replace(/<[^>]+>/g,''),txt=[x.title,x.description,...(x.extra_snippets||[])].map(strip).join(' | '),D=dollars(txt);return D.length===1?[{t:strip(x.title).slice(0,200),p:D[0],s:host(x.url),x:''}]:[]})}}}}
module.exports={by:{dfs,brave},keys,saveKeys,flat,dollars,wait,KF};
