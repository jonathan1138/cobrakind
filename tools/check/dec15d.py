# JD Dec 15: the Popular lists in the find sheets (Post a want / Place a sell) run A to Z
import sys;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet')
from harness import *
from playwright.sync_api import sync_playwright
import re
def cmp(a,b):
    A=re.findall(r'\d+|\D+',a);B=re.findall(r'\d+|\D+',b)
    for p,q in zip(A,B):
        if p.isdigit() and q.isdigit():
            if int(p)!=int(q):return -1 if int(p)<int(q) else 1
        elif p!=q:return -1 if p<q else 1
    return (len(A)>len(B))-(len(A)<len(B))
key=lambda t:re.sub(r'^[^A-Za-z0-9]+','',t).lower()
ok=True
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(b,True,False,'');pg.goto(BASE);pg.wait_for_timeout(1500)
    for h in ['games','modern','pinball','arcade','phones','pokemon','mtg','cars','funko','fx-minis','fx-plush']:
        for side in ['a','b']:
            go(pg,h,2600)
            if not pg.locator('.mhl>.mjrow>.mjpost.'+side).count():print('  (no button)',h,side);continue
            pg.locator('.mhl>.mjrow>.mjpost.'+side).click();pg.wait_for_timeout(1800)
            T=pg.evaluate("(()=>{const p=[...document.querySelectorAll('#intm .plab')].find(x=>['Popular','Most valuable'].includes(x.textContent.trim()));if(!p)return null;return [...p.parentElement.querySelectorAll('[role=listitem] b')].map(b=>b.textContent.trim())})()")
            if T is None:print('  no Popular list',h,side);pg.keyboard.press('Escape');pg.wait_for_timeout(500);continue
            K=[key(x) for x in T];bad=[(x,y) for x,y in zip(K,K[1:]) if cmp(x,y)>0]
            print(('PASS ' if not bad else 'FAIL '),h,side,len(T),T[:4],bad[:2]);ok=ok and not bad
            pg.keyboard.press('Escape');pg.wait_for_timeout(500)
    print('errs',[e for e in errs if 'ERR_FAILED' not in e]);b.close()
print('ALL PASS' if ok else 'SOME FAIL')
