import sys,json,time;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet')
from harness import *
from playwright.sync_api import sync_playwright
now=int(time.time()*1000);H=3600000
th=[{"id":now-6*H,"with":{"n":"Pixel Pawn","ini":"PP","ac":"#77726A","st":4},"about":{"t":"The Legend of Zelda - A Link to the Past","d":30,"href":"#post-3dov6m","side":"offer","label":"For sale","price":219,"open":False,"itemHref":"#g-snes-1887","cond":"Complete in box"},
 "msgs":[{"from":"me","ts":now-5*H,"text":"Hi Pixel, would you take $190 for it? When could we meet?","offer":190,"kind":"offer"},
  {"from":"them","ts":now-4*H,"text":"Thanks for the offer. Could you do $212?","counter":212},
  {"from":"me","ts":now-2*H,"text":"Meet me at $205? I can pick up this week.","offer":205,"kind":"offer"},
  {"from":"them","ts":now-1*H,"text":"Let's say $208 and it's yours.","counter":208}],"unread":1,"ts":now-1*H}]
INIT="try{localStorage.setItem('ck-threads',%s)}catch(e){}"%json.dumps(json.dumps(th))
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for light in [False,True]:
        T='light' if light else 'dark'
        ctx,pg,errs=page(b,True,light,INIT);pg.goto(BASE+'#messages-%d'%(now-6*H));pg.wait_for_timeout(3500)
        M='/home/claude/cobrakind/tools/mock/'
        pg.add_style_tag(content=open(M+'l2depth.css').read()+open(M+'more.css').read());pg.add_script_tag(content=open(M+'more.js').read())
        print('in',pg.evaluate("ckMockDealIn()"));pg.wait_for_timeout(500)
        pg.screenshot(path='/tmp/ks/ngin_box_'+T+'.png')
        pg.click('[data-flhist]');pg.wait_for_timeout(2200);pg.screenshot(path='/tmp/ks/ngin_sheet_'+T+'.png')
        ctx.close()
        continue
        print(pg.evaluate("(()=>{const out=[];const w=(e,d)=>{out.push('  '.repeat(d)+e.tagName+'.'+String(e.className).slice(0,40)+' h'+Math.round(e.getBoundingClientRect().height)+' '+(e.children.length?'':e.textContent.trim().slice(0,50)));if(d<4)[...e.children].forEach(x=>w(x,d+1))};w(document.querySelector('#app'),0);return out.slice(0,90).join('\\n')})()"))
    b.close()
