# Dec 19 (JD): the Blotter tab is back (phone bar sixth tab, desktop header), lights on #me-posts, the page and sheet say Blotter;
# the Market button on a market page has no backdrop blur. Desktop 1227 and phone 390, light and dark. Pictures /tmp/simp/blot
import sys,os;exec(open('/home/claude/cobrakind/tools/audit/buttons.py').read().split('out={}')[0])
os.makedirs('/tmp/simp/blot',exist_ok=True);F=0
def chk(c,m):
    global F
    if not c:F+=1;print('  FAIL',m)
with sync_playwright() as pw:
    br=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for ph in (False,True):
     for light in (True,False):
        tag=('p' if ph else 'd')+('l' if light else 'k');ctx,pg,errs=page(br,ph,light,INIT);gfonts.use(pg)
        if not ph:pg.set_viewport_size({'width':1227,'height':900})
        pg.goto(BASE+'#home');pg.wait_for_timeout(900);sel='#tabbar' if ph else '#dtabs'
        go(pg,'#games',2500)
        bf=pg.evaluate("getComputedStyle(document.querySelector('#app .brbrowse')).backdropFilter");chk(bf=='none',f'{tag} tile blur {bf}')
        pg.evaluate(f"document.querySelector('{sel} [data-tab=me-posts]').click()");pg.wait_for_timeout(2500)
        r=pg.evaluate(f"(()=>({{h:location.hash,tabs:[...document.querySelectorAll('{sel} a')].map(a=>a.querySelector('span').textContent+(a.classList.contains('cur')?'*':'')),fits:[...document.querySelectorAll('{sel} a span')].every(s=>s.scrollWidth<=s.clientWidth+1),title:[...document.querySelectorAll('#app h2, #app .pusheet h2, #app .pubar h2, #app [class*=pu] h2')].map(e=>e.textContent.trim()).filter(Boolean).slice(0,3)}}))()")
        print(tag,r);chk(r['h']=='#me-posts' and 'Blotter*' in r['tabs'] and r['fits'] and any('Blotter' in t for t in r['title']),f'{tag} {r}')
        pg.screenshot(path=f'/tmp/simp/blot/{tag}.png')
        e=[x for x in errs if 'ERR_FAILED' not in x];chk(not e,f'{tag} errors {e[:2]}');ctx.close()
    br.close()
print('FAILS',F)
