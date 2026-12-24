# Every Arcade1Up page and the hooks into the rest of the app, desktop and phone, dark and light.
# CKROOT=<folder with a wired index.html> python3 tools/arcade1up/tests/smoke.py [shots folder]
import sys, os
sys.path += ['/home/claude/cobrakind/tools/check/l2sheet', '/home/claude/cobrakind/tools/check']
os.environ.setdefault('CKROOT', '/home/claude/cobrakind')
from harness import *
from playwright.sync_api import sync_playwright
SH = sys.argv[1] if len(sys.argv) > 1 else ''
if SH: os.makedirs(SH, exist_ok=True)
R = ['#arcade1up', '#arcade1up-all', '#auptypes', '#aupfams', '#aup-marvel_super_heroes_2019', '#aup-marvel_super_heroes_2019-reviews', '#aup-galaga_countercade_2019-market', '#aup-star_wars_pinball_2020', '#aup-pac_man_head_to_head_2019', '#aup-nope', '#arcade', '#handheld', '#home']
F = []
def ok(c, m):
    if not c: F.append(m); print('FAIL', m)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
    for phone in (False, True):
        for light in (False, True):
            tag = ('phone' if phone else 'desk') + (' light' if light else ' dark')
            ctx, pg, errs = page(b, phone, light); pg.goto(BASE + '#home'); pg.wait_for_timeout(2500)
            for h in R:
                n = len(errs); go(pg, h, 1700); t = pg.inner_text('#app')
                ok(len(t) > (20 if h == '#aup-nope' else 60) and not [e for e in errs[n:] if 'PAGEERR' in e], f'{tag} {h} {errs[n:][:2]}')
                ok(pg.evaluate('document.documentElement.scrollWidth<=innerWidth+1'), f'{tag} {h} wider than the screen')
                if SH and not (light and not phone): pg.screenshot(path=f"{SH}/{tag.replace(' ', '_')}_{h[1:]}.png")
            if not light:
                go(pg, '#arcade1up', 2200); ok('Arcade1Up, every machine' in pg.inner_text('#app'), tag + ' home')
                pg.evaluate("()=>document.querySelector('#app [data-deal=a]').click()"); pg.wait_for_timeout(1200)
                ok('Find the Arcade1Up machine' in pg.inner_text('body'), tag + ' finder opens'); pg.keyboard.press('Escape'); pg.wait_for_timeout(300)
                pg.evaluate("()=>{const x=document.getElementById('intm');if(x)x.hidden=true}")
                go(pg, '#arcade1up-all', 1500); pg.fill('#auaq', 'BBH-A-304029'); pg.wait_for_timeout(500); ok('Big Buck World' in pg.inner_text('#auares'), tag + ' model number search')
                go(pg, '#search', 1500); pg.locator('#app input[type=search], #app input').first.fill('arcade1up simpsons'); pg.wait_for_timeout(2500); ok('The Simpsons' in pg.inner_text('#app'), tag + ' site search')
                go(pg, '#arcade1up', 2500); ok(pg.evaluate("()=>{const L=[...document.querySelectorAll('#band .drw')].filter(x=>x.getBoundingClientRect().width>10);return L.length}") > 3, tag + ' pictures show in the market panel')
                go(pg, '#aup-tron_2022', 2200); pg.locator('#app [data-wl]:visible').first.click(); pg.wait_for_timeout(1000); go(pg, '#watchlist', 2200); ok('Tron' in pg.inner_text('#app'), tag + ' watchlist')
                go(pg, '#m-items', 1800); ok('Arcade1Up' in pg.inner_text('#app'), tag + ' listed under Collectibles')
                ok(pg.evaluate("parent('aup-tron_2022')==='arcade1up'&&parent('arcade1up')==='m-items'&&parent('arcade')==='m-items'"), tag + ' back')
            ctx.close()
    b.close()
print('FAILS', len(F))
