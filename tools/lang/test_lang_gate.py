"""Bad-language gate (Dec 7): drives each surface through the UI and checks that offensive text is
blocked with a red outline and a masked note, and that clean text still goes through.
Run with the server up (bash tools/check/srv.sh). Screenshots land in /tmp/lang_*.png."""
import asyncio,sys,re
from playwright.async_api import async_playwright
U='http://localhost:8765/'
NOTE="(()=>{const n=[...document.querySelectorAll('.pbad')].filter(e=>e.offsetParent);return n.map(e=>e.textContent)})()"
FLAG="document.querySelectorAll('.pbadf').length"
res=[]
def ok(name,cond,extra=''):
    res.append((name,bool(cond)));print(('PASS ' if cond else 'FAIL ')+name,extra)
async def run(br,w,h,mob,th):
    ctx=await br.new_context(viewport={'width':w,'height':h},device_scale_factor=2 if mob else 1,is_mobile=mob,has_touch=mob)
    await ctx.add_init_script(f"try{{localStorage.setItem('ck.theme','{th}')}}catch(e){{}}")
    pg=await ctx.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    tag=f'{w}_{th}'
    async def tap(sel):
        await pg.locator(sel).first.click()
    # 1. first message to a member (contact sheet), then the chat composer
    await pg.goto(U+'#u-dana-k');await pg.wait_for_timeout(2200)
    await tap('[data-mmsg]');await pg.wait_for_timeout(500)
    await pg.fill('#ctm','Hey you dumbass, still have it?');await tap('[data-send]');await pg.wait_for_timeout(400)
    n=await pg.evaluate(NOTE);ok(f'{tag} contact blocked',(await pg.evaluate("!document.querySelector('#intm').hidden")) and any('d*' in x for x in n),n)
    await pg.screenshot(path=f'/tmp/lang_contact_{tag}.png')
    await pg.fill('#ctm','Hi Dana, is it still around?');await pg.wait_for_timeout(100)
    ok(f'{tag} contact note clears on typing',(await pg.evaluate(FLAG))==0 and not await pg.evaluate(NOTE))
    await tap('[data-send]');await pg.wait_for_timeout(1500)
    if not pg.url.split('#')[1].startswith('messages-'):
        await pg.goto(U+'#messages');await pg.wait_for_timeout(800);await tap('a.thr')
    await pg.wait_for_timeout(1200)
    ok(f'{tag} clean contact sent',pg.url.split('#')[1].startswith('messages-'),pg.url)
    cnt=lambda:pg.evaluate("document.querySelectorAll('#msgs .msg.mine').length")
    before=await cnt()
    await pg.fill('#cmsg','what a sh1t deal');await pg.press('#cmsg','Enter');await pg.wait_for_timeout(500)
    n=await pg.evaluate(NOTE);after=await cnt()
    ok(f'{tag} chat blocked',after==before and any('s*' in x for x in n) and await pg.evaluate("document.activeElement&&document.activeElement.id==='cmsg'"),(before,after,n))
    await pg.screenshot(path=f'/tmp/lang_chat_{tag}.png')
    await pg.fill('#cmsg','Sounds good, thanks');await pg.press('#cmsg','Enter');await pg.wait_for_timeout(600)
    ok(f'{tag} clean chat sent',(await cnt())==before+1 and not await pg.evaluate(NOTE))
    # 2. new basket and rename (ckAsk)
    await pg.goto(U+'#baskets');await pg.wait_for_timeout(1500)
    await tap('[data-newcoll]');await pg.wait_for_timeout(400)
    await pg.fill('#ncn','Bullshit games');await tap('#ncgo');await pg.wait_for_timeout(300)
    n=await pg.evaluate(NOTE);ok(f'{tag} basket name blocked',any('b*' in x for x in n) and not await pg.evaluate("document.querySelector('#intm').hidden"),n)
    await pg.screenshot(path=f'/tmp/lang_basket_{tag}.png')
    await pg.fill('#ncn','Lang test basket');await tap('#ncgo');await pg.wait_for_timeout(1500)
    ok(f'{tag} clean basket created','#basket-' in pg.url,pg.url)
    bkurl=pg.url
    # 3. catalog addition: blocked, then a second tap sends it with a language flag
    await pg.goto(U+'#funko-all');await pg.wait_for_timeout(2500)
    if await pg.locator('[data-addfk]').count():
        await tap('[data-addfk]');await pg.wait_for_timeout(500)
        await pg.fill('[data-cf="title"]','Dick Tracy Pop');await pg.wait_for_timeout(100)
        go=pg.locator('#intm [data-go]')
        dis=await go.is_disabled()
        if dis:
            # fill any required text fields so the button turns on
            for sel in await pg.evaluate("[...document.querySelectorAll('#intm input[type=text][data-cf]')].filter(i=>!i.value).map(i=>'[data-cf=\"'+i.dataset.cf+'\"]')"):
                if 'fair' in sel: continue
                await pg.fill('#intm '+sel,'42')
            for sel in await pg.evaluate("[...document.querySelectorAll('#intm select[data-cf]')].map(i=>'[data-cf=\"'+i.dataset.cf+'\"]')"):
                v=await pg.evaluate(f"(()=>{{const s=document.querySelector('#intm {sel}');const o=[...s.options].find(o=>o.value);return o?o.value:''}})()")
                if v: await pg.select_option('#intm '+sel,v)
        await go.click();await pg.wait_for_timeout(300)
        n=await pg.evaluate(NOTE);ok(f'{tag} catalog title flagged once',any('again' in x for x in n),n)
        await pg.screenshot(path=f'/tmp/lang_catalog_{tag}.png')
        await go.click();await pg.wait_for_timeout(600)
        held=await pg.evaluate("(()=>{const r=JSON.parse(localStorage.getItem('ck-reqs')||'[]');return r[0]&&r[0].lang})()")
        ok(f'{tag} catalog second tap sends with flag',await pg.evaluate("document.querySelector('#intm').hidden") and held,held)
        # the moderator sees which words to check
        await pg.goto(U+'#admin');await pg.wait_for_timeout(1500)
        await pg.locator('.admsum',has_text='Dick Tracy Pop').first.click();await pg.wait_for_timeout(500)
        t=await pg.evaluate("(document.querySelector('.admlang')||{}).textContent||''")
        ok(f'{tag} admin shows the language flag','d***' in t,t)
    else: ok(f'{tag} catalog addition reachable',False)
    # rename basket through ckAsk
    await pg.goto(bkurl);await pg.wait_for_timeout(1800)
    if await pg.locator('[data-rename]').count():
        await tap('[data-rename]');await pg.wait_for_timeout(300);await pg.fill('#cka-i','My sh!t list');await tap('[data-cky]');await pg.wait_for_timeout(300)
        ok(f'{tag} rename blocked',await pg.evaluate("!document.querySelector('#ckask').hidden") and any('s*' in x for x in await pg.evaluate(NOTE)))
        await pg.screenshot(path=f'/tmp/lang_rename_{tag}.png')
        await pg.fill('#cka-i','Lang test renamed');await pg.press('#cka-i','Enter');await pg.wait_for_timeout(500)
        ok(f'{tag} clean rename saved',await pg.evaluate("document.querySelector('#ckask').hidden"))
    else: ok(f'{tag} rename button found',False)
    # posts and reviews (the Dec 3 filter, now through the shared gate)
    await pg.goto(U+'#pinball');await pg.wait_for_timeout(2000)
    href=await pg.evaluate("(document.querySelector('a[href^=\"#pm-\"]')||{}).getAttribute&&document.querySelector('a[href^=\"#pm-\"]').getAttribute('href')")
    await pg.goto(U+href);await pg.wait_for_timeout(2000)
    await pg.locator('[data-act="b"]:visible').first.click();await pg.wait_for_timeout(500)
    if await pg.locator('#pprice').count(): await pg.fill('#pprice','50');await pg.wait_for_timeout(200)
    await pg.fill('#intm [data-f="note"]','Works great, no bullshit');await tap('#intm [data-go]');await pg.wait_for_timeout(300)
    ok(f'{tag} post note blocked',any('b*' in x for x in await pg.evaluate(NOTE)) and await pg.evaluate("!document.querySelector('#intm').hidden"))
    await pg.goto(U+re.sub(r'-(market|reviews|ratings)$','',href)+'-reviews');await pg.wait_for_timeout(2000)
    await pg.locator('[data-act="a"]:visible').first.click();await pg.wait_for_timeout(500)
    if await pg.locator('#intm [data-f="text"]').count():
        await pg.fill('#intm [data-f="text"]','F U C K yes, best machine');await tap('#intm [data-go]');await pg.wait_for_timeout(300)
        ok(f'{tag} review blocked',any('*' in x for x in await pg.evaluate(NOTE)))
    else: ok(f'{tag} review sheet found',False)
    # 4. profile name
    await pg.goto(U+'#me');await pg.wait_for_timeout(1500)
    nm=pg.locator('[data-pk="name"]')
    if await nm.count():
        old=await nm.input_value()
        await nm.fill('Captain Asshole');await nm.dispatch_event('change');await pg.wait_for_timeout(300)
        saved=await pg.evaluate("JSON.parse(localStorage.getItem('ck-profile')||'{}').name||''")
        ok(f'{tag} profile name blocked','Asshole' not in saved and await pg.evaluate(NOTE),saved)
        await pg.screenshot(path=f'/tmp/lang_profile_{tag}.png')
    else: ok(f'{tag} profile field found',False)
    # 5. new member market (fills the minimum, puts a bad word in a rule)
    await pg.goto(U+'#new-market');await pg.wait_for_timeout(1800)
    if await pg.locator('#nmname').count():
        await pg.fill('#nmname','Lang Test Discs');await pg.fill('#nmdesc','Disc golf discs, new and used, all brands.')
        v=await pg.evaluate("(()=>{const s=document.querySelector('#nmwhere');const o=[...s.options].find(o=>o.value);return o.value})()")
        await pg.select_option('#nmwhere',v);await pg.wait_for_timeout(500)
        await pg.fill('[data-rule="2"]','No crappy fakes, no bitching');await pg.wait_for_timeout(100)
        if await pg.locator('#nmsub').is_disabled(): ok(f'{tag} new market eligible',False,'button off')
        else:
            await tap('#nmsub');await pg.wait_for_timeout(600)
            n=await pg.evaluate(NOTE);ok(f'{tag} market rule blocked','new-market' in pg.url and any('b*' in x for x in n),n)
            await pg.locator('[data-rule="2"]').scroll_into_view_if_needed()
            await pg.screenshot(path=f'/tmp/lang_market_{tag}.png')
    print(tag,'ERR',errs);await ctx.close();return errs
async def main():
    async with async_playwright() as p:
        br=await p.chromium.launch(executable_path='/usr/bin/google-chrome');E=[]
        for a in [(1280,860,False,'dark'),(390,844,True,'light')]:E+=await run(br,*a)
        await br.close()
    bad=[n for n,c in res if not c];print('RESULT',len(res)-len(bad),'of',len(res),'pass;',bad,'ERR',E)
asyncio.run(main())
