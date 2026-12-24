# Coins and Bullion: every page in phone/desktop x dark/light, no page errors, something drawn. CKROOT = the copy to test.
import os,sys;os.makedirs('/tmp/cnshots',exist_ok=True)
sys.path+=['/home/claude/cobrakind/tools/check/l2sheet','/home/claude/cobrakind/tools/check']
os.environ.setdefault('CKROOT','/home/claude/cobrakind')
from harness import *
import json as _j
MORGAN=next(i for i,x in enumerate(_j.load(open(os.environ['CKROOT']+'/data/coins.json'))['s']) if x[0]=='Morgan dollar')
from playwright.sync_api import sync_playwright
R=['#coins','#coins-all',f'#coinser-{MORGAN}','#cn-morgan-dollar-1893s','#cn-morgan-dollar-1893s-reviews','#cn-wheat-cent-1909s-vdb-on-reverse-market','#cn-kennedy-half-dollar-1974d',
   '#bullion','#bullion-all','#bulp-0','#bu-american-silver-eagle-2026','#bu-american-gold-eagle-1986-market','#admin-coins','#admin-images','#lego','#home']
out={}
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for phone in (False,True):
        for light in (False,True):
            ctx,pg,errs=page(b,phone,light);pg.goto(BASE+'#home');pg.wait_for_timeout(2500)
            for h in R:
                n=len(errs);go(pg,h,1800)
                t=pg.evaluate("()=>{const a=document.getElementById('app');return a?a.innerText.slice(0,120).replace(/\\s+/g,' '):''}")
                new=[e for e in errs[n:] if 'ERR_FAILED' not in e and 'Failed to load resource' not in e]
                if new or not t or 'not found' in t.lower():out[(phone,light,h)]=(t,new[:3])
                if not light and h in('#coins','#cn-morgan-dollar-1893s','#coins-all',f'#coinser-{MORGAN}','#bullion','#bu-american-silver-eagle-2026'):
                    pg.screenshot(path=f"/tmp/cnshots/{'ph' if phone else 'dt'}_{h[1:]}.png",full_page=False)
            ctx.close()
    b.close()
for k,v in out.items():print(k,v)
print('PROBLEMS',len(out))
