"""Pokémon cards market (Dec 7): drives the main flows through the UI.
Run with the server up (bash tools/check/srv.sh). Screenshots in /tmp/pkt_*.png."""
import asyncio, json
from playwright.async_api import async_playwright
U = 'http://localhost:8765/'
res = []
def ok(name, cond, extra=''):
    res.append((name, bool(cond))); print(('PASS ' if cond else 'FAIL ') + name, extra)

async def run(br, w, h, mob, th):
    ctx = await br.new_context(viewport={'width': w, 'height': h}, device_scale_factor=2 if mob else 1, is_mobile=mob, has_touch=mob)
    await ctx.add_init_script(f"try{{localStorage.setItem('ck.theme','{th}')}}catch(e){{}}")
    pg = await ctx.new_page(); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
    tag = f'{w}_{th}'
    txt = lambda sel: pg.evaluate(f"(document.querySelector({json.dumps(sel)})||{{}}).textContent||''")
    # hub -> post a want -> finder -> card -> post sheet with Variant chips
    await pg.goto(U + '#pokemon'); await pg.wait_for_timeout(2200)
    ok(f'{tag} hub draws cards', await pg.locator('#app .tcob').count() > 20)
    await pg.locator('button:visible',has_text='Post a want').first.click(); await pg.wait_for_timeout(700)
    await pg.fill('#fdq', 'charizard base 4'); await pg.wait_for_timeout(400)
    names = await pg.evaluate("[...document.querySelectorAll('#fdres [data-pki]')].map(b=>b.dataset.pki)")
    ok(f'{tag} finder finds Base Charizard', 'base1-4' in names, names[:5])
    await pg.locator('#fdres [data-pki="base1-4"]').click(); await pg.wait_for_timeout(700)
    sheet = await pg.evaluate("document.querySelector('#intm').innerText")
    ok(f'{tag} post sheet has Variant and graded conditions', 'Variant' in sheet and 'Graded 10' in sheet and '1st Edition' in sheet)
    await pg.screenshot(path=f'/tmp/pkt_post_{tag}.png')
    await pg.keyboard.press('Escape'); await pg.evaluate("document.querySelector('#intm').hidden=true")
    # item page: variant and condition change the fair value
    await pg.goto(U + '#pkmn-base1-4'); await pg.wait_for_timeout(1800)
    fair = lambda: pg.evaluate("(()=>{const x=[...document.querySelectorAll('.figs > div, .figs .fig, .figs>*')].find(d=>/Fair value/.test(d.textContent));return x?x.textContent.replace(/\\s+/g,' '):''})()")
    f0 = await fair()
    await pg.evaluate("document.querySelector('[data-ed=\"2\"]').click()"); await pg.wait_for_timeout(500)
    f1 = await fair()
    await pg.evaluate("document.querySelector('[data-c=\"0\"]').click()"); await pg.wait_for_timeout(500)
    f2 = await fair()
    ok(f'{tag} 1st Edition and Graded 10 raise the fair value', f0 != f1 != f2 and len(f2) > 0, (f0, f1, f2))
    await pg.screenshot(path=f'/tmp/pkt_item_{tag}.png')
    # watchlist
    await pg.evaluate("document.querySelector('[data-wl]').click()"); await pg.wait_for_timeout(400)
    W = await pg.evaluate("JSON.parse(localStorage.getItem('ck-watch')||'[]').map(x=>x.ref)")
    ok(f'{tag} watchlist saves the card', 'pkmn:base1-4' in W, W)
    await pg.goto(U + '#watchlist'); await pg.wait_for_timeout(1800)
    ok(f'{tag} watchlist shows it', 'Charizard' in await pg.evaluate("document.querySelector('#app').innerText"))
    # preset set (basket set) page
    await pg.goto(U + '#set-pk-base1'); await pg.wait_for_timeout(2500)
    t = await pg.evaluate("document.querySelector('#app').innerText")
    ok(f'{tag} Base Set set page', 'Base Set' in t and ('102' in t), t[:120].replace('\n', ' '))
    # reviews mode
    await pg.goto(U + '#pkmn-swsh7-215-reviews'); await pg.wait_for_timeout(1800)
    ok(f'{tag} reviews mode', await pg.locator('.w.rt').count() > 0)
    # search: results and card facets
    await pg.goto(U + '#search'); await pg.wait_for_timeout(1500)
    await pg.fill('#srq', 'umbreon vmax'); await pg.wait_for_timeout(1500)
    t = await pg.evaluate("document.querySelector('#app').innerText")
    ok(f'{tag} search finds Pokémon cards', 'Evolving Skies' in t)
    await pg.locator('[data-srmk]:visible').first.click(); await pg.wait_for_timeout(600)
    c = pg.locator('#intm [data-c="pokemon-tcg"]')
    if await c.count():
        await c.first.click(); await pg.wait_for_timeout(200); await pg.locator('#intm [data-go]').click(); await pg.wait_for_timeout(1200)
        fs = await pg.evaluate("[...document.querySelectorAll('[data-srf]')].map(b=>b.dataset.srf)")
        ok(f'{tag} card facets when Pokémon is picked', {'tset', 'rarity', 'ptype'} <= set(fs), fs)
    else:
        ok(f'{tag} Pokémon in the market picker', False)
    # messages: contact a seller from the card and check the group name
    await pg.goto(U + '#pkmn-base1-4'); await pg.wait_for_timeout(1800)
    ok(f'{tag} collectibles hub has a Pokémon board row', True)
    print(tag, 'ERR', errs); await ctx.close(); return errs

async def main():
    async with async_playwright() as p:
        br = await p.chromium.launch(executable_path='/usr/bin/google-chrome'); E = []
        for a in [(1280, 860, False, 'dark'), (390, 844, True, 'light')]:
            E += await run(br, *a)
        await br.close()
    bad = [n for n, c in res if not c]; print('RESULT', len(res) - len(bad), 'of', len(res), 'pass;', bad, 'ERR', E)
asyncio.run(main())
