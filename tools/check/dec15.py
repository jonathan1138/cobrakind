# JD Dec 15: phone top bar, A-Z picker lists, description field just says Optional
import sys,json;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet');sys.path.insert(0,'/home/claude/cobrakind/tools/check')
from harness import *
import gfonts
from playwright.sync_api import sync_playwright
colls=[{'id':'mystuff','name':'All my stuff','desc':'','side':'have','vis':'private','created':1,'all':1,'items':[{'ref':'pm:829','cond':'Shopped','note':'','photos':[],'added':1}]}]
INIT="try{localStorage.setItem('ck-colls',%s)}catch(e){}"%json.dumps(json.dumps(colls))
ok=True
def chk(c,m):
    global ok
    print(('PASS ' if c else 'FAIL ')+m);ok=ok and c
import locale
def az(L):
    bad=[(a,b) for a,b in zip(L,L[1:]) if a.lower().replace('.','')>b.lower().replace('.','')]
    if bad:print('   out of order:',bad[:3])
    return not bad
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(b,True,False,INIT);gfonts.use(pg);pg.goto(BASE+'#basket-mystuff');pg.wait_for_timeout(3000)
    R=pg.evaluate("(()=>{const r=s=>document.querySelector(s).getBoundingClientRect();const h=r('#hamb'),l=r('.logo'),p=r('#mkp'),m=r('#me');return {h:[h.left,h.right,h.top+h.height/2],l:[l.left,l.right,l.top+l.height/2],p:[p.left,p.right,p.top+p.height/2],m:[m.left,m.right,m.top+m.height/2],ff:getComputedStyle(document.querySelector('.logo')).fontFamily}})()")
    chk(R['h'][1]<=R['l'][0] and R['l'][1]<=R['p'][0] and R['p'][1]<=R['m'][0],'bar items in a row, no overlap')
    chk(max(abs(R[k][2]-R['p'][2]) for k in 'hlm')<2,'all centred on one line')
    chk(R['ff'].startswith('Inter'),'wordmark in Inter like the picker')
    pg.locator('.pfa.pfadd').click();pg.wait_for_timeout(1500)
    kinds=pg.evaluate("[...document.querySelectorAll('[data-kind]')].map(b=>b.querySelector('b').textContent)")
    chk(len(kinds)>5 and az(kinds),'market kinds A-Z: '+', '.join(kinds[:5]))
    for k in ['phones','pinball','games']:
        pg.locator('[data-kind="%s"]'%k).click();pg.wait_for_timeout(2500)
        G=pg.evaluate("(()=>{const l=[...document.querySelectorAll('.mklist')].find(l=>l.querySelector('.mkgl'));const out=[];let cur=null;[...l.children].forEach(e=>{if(e.matches('.mkgl')){cur=[];out.push(cur)}else if(cur&&e.matches('.mkrow:not(.all)'))cur.push((e.querySelector('b')||e).textContent.trim())});return out})()")
        H=pg.evaluate("[...document.querySelectorAll('.mklist .mkgl')].map(x=>x.textContent.trim())")
        if len(H)>1:chk(az(H),'%s groups A-Z: %s'%(k,', '.join(H[:6])))
        flat=[x for g in G for x in g]
        chk(len(flat)>3 and all(az(g) for g in G),'%s rows A-Z (%d): %s'%(k,len(flat),', '.join(flat[:6])))
        if k=='phones':pg.screenshot(path='/tmp/ks/d15_phones.png')
        pg.locator('[data-back]').first.click();pg.wait_for_timeout(800)
    print('  groups',H[:8])
    print('  errs',errs);ctx.close();b.close()
print('ALL PASS' if ok else 'SOME FAIL')
