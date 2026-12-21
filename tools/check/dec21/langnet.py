# Dec 21 (JD: "just add [the bad-language filter] everywhere"): a bad word is stopped in fields that call langBlock themselves (chat,
# new market) and in ones that don't (sign-up name, a rename prompt); a search box is never blocked.
import sys;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet')
from harness import *
from playwright.sync_api import sync_playwright
SEED=open('/home/claude/cobrakind/tools/check/chat/flow_shots.py').read().split('SEED=r"""')[1].split('"""')[0]
B2=BASE.replace('index.html','zz_mock.html');F=[]
NOTE="(()=>{const p=[...document.querySelectorAll('.pbad')].filter(e=>e.getClientRects().length&&!e.closest('.ckunder'));return p.map(e=>e.textContent.slice(0,60))})()"
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(b,True,False,SEED)
    pg.goto(B2+'#home');pg.wait_for_timeout(1200)
    # chat
    go(pg,'#messages-103',2000);pg.locator('#cmsg').fill('this is sh1t');n0=pg.evaluate("document.querySelectorAll('.w.inroom .bub,.w.inroom .msg').length")
    pg.keyboard.press('Enter') if False else pg.evaluate("(()=>{const b=document.querySelector('#compose button[type=submit],#compose .send,#compose button:last-of-type');b&&b.click()})()");pg.wait_for_timeout(600)
    r=pg.evaluate(NOTE);print('chat',r);
    if not r:F.append('chat not blocked')
    # sign-up (no own gate before?)
    go(pg,'#start',2000);pg.locator('#onbn').fill('Bitch Face');pg.wait_for_timeout(200)
    btn=pg.evaluate("(()=>{const b=[...document.querySelectorAll('#app button')].find(b=>/^(continue|next|start|save|join|create|done)/i.test(b.textContent.trim())&&b.getClientRects().length);if(!b)return null;b.click();return b.textContent.trim()})()");pg.wait_for_timeout(600)
    r=pg.evaluate(NOTE);print('sign-up via',btn,r,pg.evaluate("location.hash"))
    if not r:F.append('sign-up not blocked')
    # rename prompt
    go(pg,'#home',800);pg.evaluate("()=>{__ckEval(\"void ckAsk({title:'Rename',input:'x',ok:'Save'})\");return 1}");pg.wait_for_timeout(700)
    pg.locator('#cka-i').fill('fuckwit');pg.evaluate("(()=>{const b=[...document.querySelectorAll('#ckask button')].find(b=>/save/i.test(b.textContent));b&&b.click()})()");pg.wait_for_timeout(500)
    r=pg.evaluate(NOTE);open_=pg.evaluate("!document.getElementById('ckask').hidden");print('prompt',r,'still open',open_)
    if not r or not open_:F.append('prompt not blocked')
    pg.evaluate("document.getElementById('ckask').hidden=true")
    # new market name
    go(pg,'#new-market',2000);print('nm buttons',pg.evaluate("[...document.querySelectorAll('body>#app button,body>#app [role=button]')].filter(b=>b.getClientRects().length).map(b=>b.textContent.trim().slice(0,24))"))
    pg.locator('body>#app #nmname').fill('Shit Market');pg.wait_for_timeout(200)
    print('clicked',pg.evaluate("(()=>{const b=[...document.querySelectorAll('body>#app [data-startit]')].find(b=>b.getClientRects().length)||[...document.querySelectorAll('body>#app button')].find(b=>/^(start|create|post|go)/i.test(b.textContent.trim())&&b.getClientRects().length);if(!b)return null;b.disabled=false;b.click();return b.outerHTML.slice(0,120)})()"));pg.wait_for_timeout(600)
    r=pg.evaluate(NOTE);print('new market',r)
    if not r:F.append('new market not blocked')
    # search must pass
    go(pg,'#search',1500);pg.locator('body>#app #srq').fill('bitch');pg.keyboard.press('Enter');pg.wait_for_timeout(500);r=pg.evaluate(NOTE);print('search',r)
    if r:F.append('search blocked')
    F.extend([e for e in errs if 'ERR_FAILED' not in e][:3]);ctx.close();b.close()
print('FAILS',len(F),F)
