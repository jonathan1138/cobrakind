# Dec 19 (JD): Messages is its own tab again. The tab reads Messages (phone bar and desktop header), the page is "Messages" with no
# Chats / My posts / Deals strip; My posts and Deals are profile pages again (sidebar on desktop, header on phones) and still reachable
# from the drawer. Desktop 1227 and phone, light and dark. Pictures /tmp/simp/msg/*.png
import sys,os;exec(open('/home/claude/cobrakind/tools/audit/buttons.py').read().split('out={}')[0])
os.makedirs('/tmp/simp/msg',exist_ok=True);F=0
def chk(c,m):
    global F
    if not c:F+=1;print('  FAIL',m)
with sync_playwright() as pw:
    br=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for ph in (False,True):
     for light in (True,False):
        tag=('p' if ph else 'd')+('l' if light else 'k');ctx,pg,errs=page(br,ph,light,INIT);gfonts.use(pg)
        if not ph:pg.set_viewport_size({'width':1227,'height':900})
        pg.goto(BASE+'#home');pg.wait_for_timeout(900)
        sel='#tabbar' if ph else '#dtabs'
        lab=pg.evaluate(f"document.querySelector('{sel} [data-tab=messages] span').textContent");chk(lab=='Messages',f'{tag} tab {lab}')
        go(pg,'#messages',2500)
        r=pg.evaluate(f"(()=>({{h1:(document.querySelector('#app h1')||{{}}).textContent,hub:!!document.querySelector('#app .dlhub'),cur:!!document.querySelector('{sel} [data-tab=messages].cur'),rows:document.querySelectorAll('#app .thl a.thr').length}}))()")
        print(tag,'messages',r);chk(r['h1']=='Messages' and not r['hub'] and r['cur'] and r['rows']>0,f'{tag} messages {r}')
        pg.screenshot(path=f'/tmp/simp/msg/{tag}_messages.png')
        for h in ('#me-posts','#me-deals'):
            go(pg,h,2500)
            q=pg.evaluate(f"(()=>({{hub:!!document.querySelector('#app .dlhub'),phd:!!(document.querySelector('#app .phd')&&document.querySelector('#app .phd').offsetParent),nav:!!(document.querySelector('#app .pnav')&&document.querySelector('#app .pnav').offsetParent),cur:!!document.querySelector('{sel} [data-tab=messages].cur')}}))()")
            print(tag,h,q);chk(not q['hub'] and q['phd'] and not q['cur'] and (ph or q['nav']),f'{tag} {h} {q}')
            pg.screenshot(path=f'/tmp/simp/msg/{tag}_{h[1:]}.png')
        e=[x for x in errs if 'ERR_FAILED' not in x];chk(not e,f'{tag} errors {e[:2]}');ctx.close()
    br.close()
print('FAILS',F)
