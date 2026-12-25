# Dec 25: idea 11 on the board. Condition not repeated for the picked one, shown for Any and for exact grades; photos are listing photos only (own post and basket piece), never the item's picture
import json
exec(open('/home/claude/cobrakind/tools/audit/buttons.py').read().split('out={}')[0])
F=[]
PH="data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='80' height='80'><rect width='80' height='80' fill='%23999'/></svg>"
SEED="if(!localStorage.getItem('sd')){localStorage.setItem('sd','1');localStorage.setItem('ck-posts',JSON.stringify([{id:7,side:'sell',title:'Superman',price:17,cat:'retro-video-games',href:'#g-n64-420',item:'n64420',condName:'Complete in box',cond:1,ed:0,days:'30 days',ts:Date.now(),photos:["+json.dumps(PH)+"]}]));localStorage.setItem('ck-colls',JSON.stringify([{id:'lot9',name:'Lot nine',side:'have',vis:'sale',sale:{pieces:1,at:Date.now(),ask:21},created:1,items:[{ref:'g:n64:420',cond:'Complete in box',ask:21,photos:["+json.dumps(PH)+"],added:1}]}]))}"
with sync_playwright() as pw:
    br=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for ph in(True,False):
        ctx,pg,errs=page(br,ph,ph,SEED if ph else SEED.replace("'#g-n64-420'","'#g-n64-1'").replace("'n64420'","'n641'"));W=pg.wait_for_timeout;pg.goto(BASE+'#g-n64-420');W(4500)
        rd=lambda:pg.evaluate("[...document.querySelectorAll('.dpb:not(.rvb) .dpc[data-dpk]')].map(r=>[(r.querySelector('.dpcd')||{}).textContent||'',(r.querySelector('.dpart img')||{getAttribute:()=>''}).getAttribute('src').slice(0,20),r.classList.contains('dpme'),r.classList.contains('b')])")
        shot=lambda n:[(pg.evaluate("m=>{document.documentElement.dataset.theme=m;document.documentElement.style.colorScheme=m}",m),pg.evaluate("document.querySelector('.dpb .dph').scrollIntoView();scrollBy(0,-90)"),W(350),pg.screenshot(path=f'/tmp/b11_{int(ph)}_{n}_{m}.png')) for m in('light','dark')]
        print(pg.evaluate("document.querySelector('.ghead [data-c].on').textContent"));R=rd()
        if any(x[0] for x in R):F.append(('repeat',ph,R[:4]))
        if any(x[1] and not x[2] for x in R):F.append(('stock',ph))
        if sum(1 for x in R if x[1].startswith('data:image'))!=1:F.append(('photos',ph,[x for x in R if x[2]]))
        shot('one')
        if ph:pg.evaluate("scrollTo(0,0)");W(300);pg.screenshot(path='/tmp/b11_top.png')
        h0=pg.evaluate("document.querySelector('.ghead').getBoundingClientRect().height");pg.evaluate("document.querySelector('.ghead [data-c=\"-1\"]').click()");W(2500);R=rd()
        if not R or not all(x[0] for x in R) or len({x[0] for x in R})<3:F.append(('any',ph,R[:5]))
        shot('any')
        cut=pg.evaluate("[...document.querySelectorAll('.dpb:not(.rvb) .dpm *')].filter(e=>e.scrollWidth>e.clientWidth+1&&e.clientWidth&&getComputedStyle(e).display!='inline').map(e=>e.className+':'+e.textContent.slice(0,30)).slice(0,6)");print('cut',cut)
        pg.evaluate("document.querySelectorAll('.dpb:not(.rvb) .dpc[data-dpk]')[1].click()");W(2000)
        if '#post' not in pg.evaluate("location.hash") and pg.evaluate("document.getElementById('intm').hidden"):F.append(('tap',ph,pg.evaluate("location.hash")))
        go(pg,'#pkmn-base1-4',3000);pg.evaluate("document.querySelector('.ghead [data-c=\"2\"]').click()");W(900)
        if not all(x[0].endswith(' 9') for x in rd()):F.append(('grade',ph,rd()[:4]))
        shot('gr');F+=[e for e in errs if 'PAGEERR' in e];ctx.close()
print('FAILS',len(F),F)
