# Dec 16: Level 2 rows scroll inside the card; middle/top/bottom lines; reviews too; phone + desk, light + dark
import sys;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet');sys.path.insert(0,'/home/claude/cobrakind/tools/check')
from harness import *
import gfonts
from playwright.sync_api import sync_playwright
F=0
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for ph in [True,False]:
     for light in [True,False]:
      for h in ['g-snes-1887','g-snes-1887-reviews']:
        T=('phone' if ph else 'desk')+('_l' if light else '_d')+('_rv' if 'rev' in h else '')
        ctx,pg,errs=page(b,ph,light,'');gfonts.use(pg)
        if not ph:pg.set_viewport_size({'width':1280,'height':900})
        pg.goto(BASE+'#'+h);pg.wait_for_timeout(3200)
        r=pg.evaluate("(()=>{const o=document.querySelector('.book.gbk .dpb .dpob');return {rows:o.querySelectorAll('.hmr').length,sh:o.scrollHeight,ch:o.clientHeight,all:!!document.querySelector('.dpb .dpall'),bt:getComputedStyle(o).borderTopWidth}})()");print(T,r)
        if r['all'] or r['sh']>r['ch']+1 or r['bt']!='1px':F+=1
        pg.evaluate("document.querySelector('.dpb').scrollIntoView({block:'start'});scrollBy(0,-60)");pg.wait_for_timeout(1600);pg.screenshot(path=f'/tmp/ks/scr_{T}.png')
        pg.evaluate("document.querySelector('.book.gbk .dpb .dpob').scrollTop=200");pg.wait_for_timeout(300);pg.screenshot(path=f'/tmp/ks/scr_{T}_down.png')
        E=[e for e in errs if 'ERR_FAILED' not in e];F+=len(E);ctx.close()
    b.close()
print('FAILS',F)
