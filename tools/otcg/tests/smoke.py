# Other TCGs: every page in phone/desktop x dark/light, no page errors, something drawn. CKROOT = the copy to test.
import os,sys;os.makedirs('/tmp/otshots',exist_ok=True)
sys.path+=['/home/claude/cobrakind/tools/check/l2sheet','/home/claude/cobrakind/tools/check']
os.environ.setdefault('CKROOT','/home/claude/cobrakind')
from harness import *
from playwright.sync_api import sync_playwright
R=['#otcg','#tcg-yugioh','#tcg-yugioh-all','#tcg-yugioh-sets','#tcg-yugioh-sealed','#tcgset-yugioh-24808','#ot-yugioh-731532','#ot-yugioh-21792','#ot-yugioh-21792-reviews','#ot-yugioh-530853','#tcg-lorcana','#ot-lorcana-672472-market','#tcg-onepiece-all','#tcg-riftbound','#tcg-metazoo-sealed','#admin-otcg','#admin-images','#home']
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
                if new or not t:out[(phone,light,h)]=(t,new[:3])
                if not light and h in('#otcg','#tcg-yugioh','#ot-yugioh-21792','#tcgset-yugioh-24808','#ot-yugioh-530853','#tcg-yugioh-all','#admin-otcg'):
                    pg.screenshot(path=f"/tmp/otshots/{'ph' if phone else 'dt'}_{h[1:]}.png",full_page=False)
            ctx.close()
    b.close()
for k,v in out.items():print(k,v)
print('PROBLEMS',len(out))
