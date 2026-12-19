# Dec 19 audit (no changes): visit the main pages and pop-ups, phone and desktop, light; for every row of buttons report mixed
# heights / type sizes / weights / shapes, labels cut off, and small tap targets. Writes /tmp/aud/<device>_<page>.png + aud.json
import sys,json,time;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet');sys.path.insert(0,'/home/claude/cobrakind/tools/check')
from harness import *
import gfonts
from playwright.sync_api import sync_playwright
now=int(time.time()*1000)
posts=[{'id':now-10,'side':'bid','title':'Mega Man 2','price':140,'cat':'retro-video-games','href':'#g-nes-334','item':'nes334','condName':'Complete in box','cond':1,'days':'30 days','ts':now},
       {'id':now-20,'side':'sell','title':'F-Zero','price':380,'cat':'retro-video-games','href':'#g-snes-431','item':'snes431','condName':'Complete in box','cond':1,'days':'30 days','ts':now},
       {'id':now-30,'side':'bid','title':'Gorgar','price':2500,'cat':'pinball-machines','href':'#pm-1062','item':'pm1062','condName':'Excellent','cond':1,'days':'30 days','ts':now}]
I=lambda r:{'ref':r,'cond':'Complete in box','note':'','photos':[],'added':1}
colls=[{'id':'mystuff','name':'All my stuff','desc':'','side':'have','vis':'private','created':1,'all':1,'items':[I(r) for r in ['g:snes:1674','g:nes:334','pm:1062','g:snes:431']]},
 {'id':'lot1','name':'SNES lot','desc':'','side':'have','vis':'private','created':2,'items':[I(r) for r in ['g:snes:1674','g:snes:431']]},
 {'id':'wl1','name':'NES wants','desc':'','side':'want','vis':'private','created':3,'items':[I(r) for r in ['g:nes:334']]}]
watch=[{'ref':r,'c':1,'e':0,'at':now-k*1000,'t':''} for k,r in enumerate(['pm:1062','pm:829','g:snes:1674','g:nes:334'])]
INIT="try{localStorage.setItem('ck-posts',%s);localStorage.setItem('ck-colls',%s);localStorage.setItem('ck-watch',%s)}catch(e){}"%tuple(json.dumps(json.dumps(x)) for x in (posts,colls,watch))
INIT+=r"""try{const now=Date.now(),m=6e4;const W=(n,ini)=>({n,ini,ac:'#7a6',st:3});const A=(t,side,label,price,href)=>({t,d:30,href,itemHref:href,side,label,price,open:false,cond:''});
localStorage.setItem('ck-threads',JSON.stringify([{id:101,with:W('Dana K.','DK'),about:A('Namco Museum','have','For sale',32,'#g-snes-1674'),unread:0,ts:now-m,msgs:[{from:'me',ts:now-5*m,text:'Would you take $22?',offer:22,kind:'offer'},{from:'them',ts:now-4*m,text:'Could you do $27?',counter:27}]},
{id:102,with:W('Rosa V.','RV'),about:A('Gorgar','want','Wanted',2750,'#pm-1062'),unread:1,ts:now-2*m,msgs:[{from:'them',ts:now-2*m,text:'I have one'}]}]))}catch(e){}"""
TAB="(n=>{const t=[...document.querySelectorAll('[data-mpt]')].find(x=>x.textContent.trim().startsWith(n));if(t)t.click()})"
PAGES=[('home','#home',None),('market','#games',None),('mkt-stats','#games',TAB+"('Stats')"),('mkt-lots','#games',TAB+"('Lots')"),('mkt-reviews','#games',TAB+"('Reviews')"),('mkt-top100','#games',TAB+"('Top 100')"),
 ('item','#g-snes-431',None),('item-reviews','#g-snes-431',"document.querySelector('#app .msr').click()"),
 ('listing','#g-snes-431',"(()=>{const c=[...document.querySelectorAll('.hmbook .hmob .hmc.b')].find(x=>x.getBoundingClientRect().height>0&&!x.classList.contains('dpme'));c&&c.click()})()"),
 ('own-listing','#g-snes-431',"(()=>{const c=[...document.querySelectorAll('.hmbook .hmob .hmc.dpme')].find(x=>x.getBoundingClientRect().height>0);c&&c.click()})()"),
 ('sheet-post','#g-snes-431',"document.querySelector('#app [data-act=a]').click()"),
 ('sheet-offer','#g-snes-431',"(()=>{const c=[...document.querySelectorAll('.hmbook .hmob .hmc.b')].find(x=>x.getBoundingClientRect().height>0&&!x.classList.contains('dpme'));c&&c.click();setTimeout(()=>{const b=document.querySelector('.ppacts [data-pa=buy]');b&&b.click()},2200)})()"),
 ('watchlist','#watchlist',None),('baskets','#baskets',None),('basket-all','#basket-mystuff',None),('basket-lot','#coll-lot1',None),('basket-want','#coll-wl1',None),
 ('blotter','#me-posts',None),('messages','#messages',None),('chat','#messages-101',None),('profile','#me',None),('search','#search',None),
 ('pinball','#pinball',None),('pokemon','#pokemon',None),('all-games','#all-games',None),('jobs','#jobs',None)]
SCAN=r"""(()=>{const ROOTS=[...document.querySelectorAll('#app, #intm:not([hidden]), body>header, body>nav')];
const vis=e=>{const r=e.getBoundingClientRect();if(r.width<8||r.height<8)return false;const c=getComputedStyle(e);if(c.visibility==='hidden'||c.display==='none'||+c.opacity===0)return false;if(e.closest('[hidden],[aria-hidden=true],.ulapp,.ckunder'))return false;return true};
const isBtn=e=>{if(e.matches('button,[role=button],[role=tab],input[type=submit],.pill,.btn'))return true;if(e.tagName!=='A')return false;const c=getComputedStyle(e);return (c.borderStyle!=='none'&&parseFloat(c.borderWidth)>0)||(c.backgroundColor!=='rgba(0, 0, 0, 0)')};
const B=[];ROOTS.forEach(R=>R.querySelectorAll('button,a,[role=button],[role=tab]').forEach(e=>{if(!isBtn(e)||!vis(e))return;if(e.closest('svg'))return;const r=e.getBoundingClientRect(),c=getComputedStyle(e);
 const txt=(e.innerText||e.getAttribute('aria-label')||'').trim().replace(/\s+/g,' ').slice(0,40);
 const lab=[...e.querySelectorAll('*')].filter(x=>x.children.length==0&&x.textContent.trim());const fsz=lab.length?getComputedStyle(lab[0]).fontSize:c.fontSize;
 B.push({t:txt,cls:(e.className&&typeof e.className==='string'?e.className:'').split(' ').slice(0,3).join('.'),tag:e.tagName,x:Math.round(r.left+scrollX),y:Math.round(r.top+scrollY),w:Math.round(r.width),h:Math.round(r.height),fs:c.fontSize,lfs:fsz,fw:c.fontWeight,rad:c.borderTopLeftRadius,cut:e.scrollWidth>e.clientWidth+2||[...e.querySelectorAll('*')].some(x=>x.scrollWidth>x.clientWidth+2&&getComputedStyle(x).textOverflow==='ellipsis'),par:e.parentElement?((e.parentElement.className&&typeof e.parentElement.className==='string')?e.parentElement.className.split(' ')[0]:e.parentElement.tagName):''})}));
return {B,docW:document.documentElement.scrollWidth,docH:document.documentElement.scrollHeight}})()"""
out={}
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for dev,phone in (('phone',True),('desk',False)):
        for name,route,act in PAGES:
            ctx,pg,errs=page(b,phone,True,INIT);gfonts.use(pg)
            if not phone: pg.set_viewport_size({'width':1280,'height':900})
            try:
                pg.goto(BASE+'#home');pg.wait_for_timeout(900)
                if route!='#home': go(pg,route,3000)
                if act: pg.evaluate(act);pg.wait_for_timeout(3200)
                r=pg.evaluate(SCAN);out[dev+'_'+name]=r
                pg.screenshot(path=f'/tmp/aud/{dev}_{name}.png',full_page=True)
                print(dev,name,len(r['B']),'buttons',pg.evaluate('location.hash'))
            except Exception as e: print(dev,name,'ERR',str(e)[:120])
            ctx.close()
    b.close()
json.dump(out,open('/tmp/aud/aud.json','w'))
