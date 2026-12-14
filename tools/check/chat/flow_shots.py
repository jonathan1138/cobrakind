import sys,json;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet')
from harness import *
from playwright.sync_api import sync_playwright
LT='light' in sys.argv;OPEN='open' in sys.argv;PH='desktop' not in sys.argv
SEED=r"""try{const now=Date.now(),m=6e4;const W=(n,ini)=>({n,ini,ac:'#7a6',st:3});
const A=(t,side,label,price,href)=>({t,d:30,href,itemHref:href,side,label,price,open:false,cond:''});
localStorage.setItem('ck-threads',JSON.stringify([
{id:101,with:W('Dana K.','DK'),about:A('Namco Museum','have','For sale',32,'#g-snes-1674'),unread:0,ts:now-m,msgs:[
 {from:'me',ts:now-5*m,text:'Hi Dana, would you take $22 for it? When could we meet?',offer:22,kind:'offer'},
 {from:'them',ts:now-5*m+1000,text:'Thanks for the offer. Could you do $27?',counter:27},
 {from:'me',ts:now-m,text:'How about 21'},{from:'them',ts:now-m+1000,text:'Sounds good.'}]},
{id:102,with:W('Dana K.','DK'),about:A('Donkey Kong Bananza','want','Wanted',28,'#g-snes-1671'),unread:0,ts:now-2*m,msgs:[
 {from:'me',ts:now-3*m,text:'Hi Dana, I have one. Happy to send photos.',offer:26,kind:'sell'},
 {from:'them',ts:now-2*m,text:"$26 works for me. Confirm below and it's a deal.",deal:1,price:26}]},
{id:103,with:W('Sam P.','SP'),about:A('Super Metroid','have','For sale',90,'#g-snes-1887'),unread:0,ts:now-3*m,msgs:[
 {from:'me',ts:now-26*60*m,text:'Is this still available?'},{from:'them',ts:now-3*m,text:"Yes, it's still available. When works for you to come see it?"}]},
{id:104,with:W('Lee T.','LT'),about:A('Chrono Trigger','have','For sale',210,'#g-snes-340'),unread:0,ts:now-4*m,msgs:[
 {from:'me',ts:now-4*m,text:'Would you take $180?',offer:180,kind:'offer'}]},
{id:105,with:W('Ana R.','AR'),about:A('Earthbound','have','For sale',150,'#g-snes-1849'),unread:0,ts:now-6*m,msgs:[
 {from:'me',ts:now-9*m,text:'Hi Ana, would you take $150?',offer:150,kind:'buy',closed:1},
 {from:'them',ts:now-8*m,text:"$150 works for me. Confirm below and it's a deal.",deal:1,price:150,dealId:9001},
 {from:'me',ts:now-8*m+500,text:'Confirmed. Deal at $150.'},{from:'sys',ts:now-8*m+600,text:'Deal confirmed by both of you at $150. Next: arrange the handoff.',dealId:9001}]}]));
localStorage.setItem('ck-trades',JSON.stringify([{id:7001,dir:'in',status:'pending',thread:106,ts:now-30*m,with:{n:'Mike R.',ini:'MR',ac:'#7a6',st:3},post:{t:'California Games',itemHref:'#g-snes-1674',href:'#g-snes-1674',side:'have',label:'For sale',price:40,open:false,cond:'',key:'x'},give:[{t:'California Games',ref:'g:snes:1674',v:40,lock:1}],get:[{t:'Golf',ref:'g:snes:1671',v:35}],cash:0,hist:[{ts:now-30*m,by:'them',what:'Offered a trade'}],msg:''}]));
{const T=JSON.parse(localStorage.getItem('ck-threads'));T.push({id:106,with:W('Mike R.','MR'),about:Object.assign(A('California Games','have','For sale',40,'#g-snes-1674'),{mine:1}),unread:0,ts:now-30*m,msgs:[{from:'them',ts:now-30*m,text:'Hi, would you take this for your California Games?',trade:7001,tr:'offer'}]});localStorage.setItem('ck-threads',JSON.stringify(T))}
localStorage.setItem('ck-deals',JSON.stringify([{id:9001,role:'buyer',with:{n:'Ana R.',ini:'AR',ac:'#7a6',st:3},item:{t:'Earthbound',href:'#g-snes-1849',cond:''},price:150,step:1,thread:105,ts:now-8*m,meet:null,rated:0}]))}catch(e){}"""
tag=('l' if LT else 'k')+('p' if PH else 'd')+('o' if OPEN else '')
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(b,PH,LT,SEED+(";localStorage.setItem('ck-flopen','1')" if OPEN else ''))
    pg.goto(BASE+'#home');pg.wait_for_timeout(1500)
    for i in [101,102,103,104,105,106]:
        go(pg,'#messages-%d'%i,1500);pg.screenshot(path=f'/tmp/flow/{tag}_{i}.png')
        print(i,pg.evaluate("(()=>{const f=document.querySelector('.thpane .flow');return [f?f.className:'none',f?f.innerText.replace(/\\s+/g,' ').slice(0,140):'',document.querySelectorAll('[data-dealbtn]').length,[...document.querySelectorAll('.thpane .fb')].map(b=>Math.round(b.getBoundingClientRect().height)).join(','),Math.round(document.querySelector('#compose').getBoundingClientRect().bottom),innerHeight]})()"))
    go(pg,'#deal-9001',1500);pg.screenshot(path=f'/tmp/flow/{tag}_deal.png')
    print([e for e in errs if 'ERR_FAILED' not in e][:5])
