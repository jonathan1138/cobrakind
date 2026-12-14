import sys;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet')
from harness import *
from playwright.sync_api import sync_playwright
SEED=open('/home/claude/cobrakind/tools/check/chat/flow_shots.py').read().split('SEED=r"""')[1].split('"""')[0]
SEED+=r""";try{const now=Date.now(),m=6e4;const T=JSON.parse(localStorage.getItem('ck-threads'));
T.push({id:201,with:{n:'Luis M.',ini:'LM',ac:'#7a6',st:4},about:{t:'Godzilla',d:30,href:'#pm-6215',itemHref:'#pm-6215',side:'have',label:'For sale',price:10720,open:false,cond:''},unread:0,ts:now-m,msgs:[
 {from:'me',ts:now-3*m,text:'Would you take $9,800?',offer:9800,kind:'offer'},{from:'them',ts:now-2*m,text:'Could you do $10,300?',counter:10300}]});
T.push({id:202,with:{n:'Kim L.',ini:'KL',ac:'#7a6',st:4},about:{t:'A Boy and His Blob',d:30,href:'#g-nes-1',itemHref:'#g-snes-1674',side:'want',label:'Wanted',price:28,open:false,cond:''},unread:0,ts:now-m,msgs:[
 {from:'me',ts:now-3*m,text:'I have one.',offer:34,kind:'sell'},{from:'them',ts:now-2*m,text:'I can do $30.',counter:30}]});
localStorage.setItem('ck-threads',JSON.stringify(T))}catch(e){}"""
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(b,True,False,SEED+";localStorage.setItem('ck-agg','[\"m:items\"]')")
    pg.goto(BASE+'#home');pg.wait_for_timeout(1500)
    for h in ['#messages-201','#messages-202']:
        go(pg,h,1200);pg.locator('.flow [data-cnt]').tap();pg.wait_for_timeout(900)
        r=pg.evaluate("[document.querySelector('#ct-h').textContent,document.querySelector('#ctp').value,document.querySelector('[data-cinc] b').textContent,document.querySelector('#ctpn').textContent,document.querySelector('#ctm').value]")
        pg.locator('[data-st=\"-1\"]').tap();pg.wait_for_timeout(100);r.append(pg.evaluate("document.querySelector('#ctp').value"))
        pg.locator('[data-cinc]').tap();pg.wait_for_timeout(100);r.append(pg.evaluate("document.querySelector('[data-cinc] b').textContent"))
        print(h,r);pg.screenshot(path=f'/tmp/ks/tk_{h[-3:]}.png');pg.locator('#intm [data-close]').first.tap();pg.wait_for_timeout(300)
    go(pg,'#m-aggregator',2500);go(pg,'#post-16vl4ci',2000);pg.locator('.ppdock .btn').first.tap();pg.wait_for_timeout(800)
    print('listing', pg.evaluate("[document.querySelector('#ctp').value,document.querySelector('[data-cinc] b').textContent]"))
    go(pg,'#new-market',1500);print('form tick',pg.evaluate("!!document.querySelector('#nmtk')"))
    print([e for e in errs if 'ERR_FAILED' not in e][:3])
