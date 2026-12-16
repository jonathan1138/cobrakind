# Dec 16: review sheet says Click to agree / Click to disagree, count under the review; review ladders have the lines
import sys;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet');sys.path.insert(0,'/home/claude/cobrakind/tools/check')
from harness import *
import gfonts
from playwright.sync_api import sync_playwright
F=0
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for light in [True,False]:
        ctx,pg,errs=page(b,True,light,'');gfonts.use(pg)
        pg.goto(BASE+'#g-snes-1887-reviews');pg.wait_for_timeout(3000)
        print('item lines',pg.evaluate("getComputedStyle(document.querySelector('.book.gbk .rvb .dpob')).borderTopWidth"))
        pg.evaluate("document.querySelectorAll('.rvb [data-rvk]')[1].click()");pg.wait_for_timeout(900)
        q=lambda:pg.evaluate("[document.querySelector('.rvsheet [data-rvag]').textContent,document.querySelector('.rvsheet .rvcount').textContent]")
        a=q();pg.screenshot(path=f'/tmp/ks/rvs_{"l" if light else "d"}.png')
        pg.evaluate("document.querySelector('.rvsheet [data-rvag]').click()");pg.wait_for_timeout(500);b2=q();print(a,'->',b2)
        if a[0]!='Click to agree' or b2[0]!='Click to disagree':F+=1
        pg.evaluate("document.querySelector('.rvsheet [data-rvag]').click()");pg.wait_for_timeout(300)
        pg.goto(BASE+'#games');pg.wait_for_timeout(3000)
        pg.evaluate("[...document.querySelectorAll('#band .mptabs .pill')].find(b=>b.textContent.trim()==='Reviews').click()");pg.wait_for_timeout(1500)
        r=pg.evaluate("getComputedStyle(document.querySelector('#band .mprvb2 .dpob')).borderTopWidth");print('market lines',r);F+=r!='1px'
        F+=len([e for e in errs if 'ERR_FAILED' not in e]);ctx.close()
    b.close()
print('FAILS',F)
