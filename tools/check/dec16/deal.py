# Watch the spread close (Dec 16): strip in the deal box + History card; buyer and seller roles; agreed deal; phone + desk, light + dark
import sys,json,time;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet');sys.path.insert(0,'/home/claude/cobrakind/tools/check')
from harness import *
import gfonts
from playwright.sync_api import sync_playwright
now=int(time.time()*1000);H=3600000
A=now-6*H;S=now-9*H
th=[{"id":A,"with":{"n":"Pixel Pawn","ini":"PP","ac":"#77726A","st":4},"about":{"t":"The Legend of Zelda - A Link to the Past","d":30,"href":"#post-3dov6m","side":"offer","label":"For sale","price":219,"open":False,"itemHref":"#g-snes-1887","cond":"Complete in box"},
 "msgs":[{"from":"me","ts":now-5*H,"text":"Hi Pixel, would you take $190 for it?","offer":190,"kind":"offer"},
  {"from":"them","ts":now-4*H,"text":"Could you do $212?","counter":212},
  {"from":"me","ts":now-2*H,"text":"Meet me at $205?","offer":205,"kind":"offer"},
  {"from":"them","ts":now-1*H,"text":"Let's say $208 and it's yours.","counter":208}],"unread":1,"ts":now-1*H},
 {"id":S,"with":{"n":"Rosa Vega","ini":"RV","ac":"#5B7A8C","st":4},"about":{"t":"Super Metroid","d":12,"href":"#post-x1","side":"want","label":"Wanted","price":60,"open":False,"itemHref":"#g-snes-1887","cond":"Loose"},
 "msgs":[{"from":"me","ts":now-8*H,"text":"I have one, $80?","offer":80,"kind":"sell"},
  {"from":"them","ts":now-7*H,"text":"$68?","counter":68},
  {"from":"me","ts":now-6*H,"text":"$72 and it's yours","offer":72,"kind":"sell"},
  {"from":"them","ts":now-5*H,"text":"Deal at $72","deal":1,"price":72}],"unread":0,"ts":now-5*H}]
DL=[{"id":now-5*H,"role":"seller","with":{"n":"Rosa Vega","ini":"RV","ac":"#5B7A8C","st":4},"item":{"t":"Super Metroid","href":"#g-snes-1887","cond":"Loose"},"price":72,"step":0,"thread":S,"ts":now-5*H,"meet":None,"rated":0}]
INIT="try{localStorage.setItem('ck-threads',%s);localStorage.setItem('ck-deals',%s)}catch(e){}"%(json.dumps(json.dumps(th)),json.dumps(json.dumps(DL)))
F=0
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for ph in [True,False]:
     for light in [False,True]:
        T=('phone' if ph else 'desk')+'_'+('light' if light else 'dark')
        ctx,pg,errs=page(b,ph,light,INIT);gfonts.use(pg)
        if not ph:pg.set_viewport_size({'width':1280,'height':900})
        pg.goto(BASE+'#messages-%d'%A);pg.wait_for_timeout(3000)
        s=pg.evaluate("(()=>{const e=document.querySelector('section.flow .ngstrip');return e?e.innerText.replace(/\\s+/g,' '):null})()");print(T,'buy strip:',s)
        if not s or 'You $205' not in s or 'Pixel $208' not in s or '$3' not in s:F+=1
        pg.screenshot(path=f'/tmp/ks/deal_box_{T}.png')
        pg.click('section.flow [data-flhist]');pg.wait_for_timeout(2300)
        r=pg.evaluate("(()=>{const d=document.querySelector('.dsheet.ngsh');if(!d)return null;return {rows:d.querySelectorAll('.ngr').length,btn:[...d.querySelectorAll('.ngact .fb')].map(b=>b.textContent.trim()),hd:d.querySelector('.dph .hmsp').innerText,fits:d.scrollHeight<=d.clientHeight+1||getComputedStyle(d).overflowY!=='visible'}})()")
        print('  sheet',r);
        if not r or r['rows']!=5 or len(r['btn'])<2:F+=1
        pg.screenshot(path=f'/tmp/ks/deal_sheet_{T}.png')
        if ph and not light:
            # Counter from the sheet closes it and opens the real counter
            pg.evaluate("[...document.querySelectorAll('.ngact .fb')].find(b=>/Counter/.test(b.textContent)).click()");pg.wait_for_timeout(900)
            print('  after Counter: sheet gone',pg.evaluate("!document.querySelector('.dsheet.ngsh')"),'opened',pg.evaluate("!!document.querySelector('.dsheet,#offerSheet,[role=dialog]')"))
        pg.goto(BASE+'#messages-%d'%S);pg.wait_for_timeout(2500)
        s=pg.evaluate("(()=>{const e=document.querySelector('section.flow .ngstrip');return e?e.innerText.replace(/\\s+/g,' '):null})()");print('  sell strip:',s)
        if not s or 'Deal' not in s:F+=1
        pg.screenshot(path=f'/tmp/ks/deal_done_{T}.png')
        hb=pg.query_selector('section.flow [data-flhist]')
        if hb:
            hb.click();pg.wait_for_timeout(2000);print('  done sheet',pg.evaluate("(()=>{const d=document.querySelector('.dsheet.ngsh');return d?[d.querySelector('.dph').innerText.replace(/\\s+/g,' '),d.querySelectorAll('.ngdone').length]:null})()"))
            pg.screenshot(path=f'/tmp/ks/deal_donesheet_{T}.png')
        E=[e for e in errs if 'ERR_FAILED' not in e];print('  errs',E);F+=len(E)
        ctx.close()
    b.close()
print('FAILS',F)
