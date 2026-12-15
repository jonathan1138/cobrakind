# JD Dec 15: In this basket = list left, scrolling previews right (50/50), a button to each item's listing;
# an item that sells only inside a lot shows no price of its own on its listing.
import sys,json;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet')
from harness import *
from playwright.sync_api import sync_playwright
ok=True
def chk(c,m):
    global ok
    print(('PASS ' if c else 'FAIL ')+m);ok=ok and c
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for phone in [True,False]:
        ctx,pg,errs=page(b,phone,False,'');tag='phone' if phone else 'desktop'
        pg.goto(BASE+'#basket-l2');pg.wait_for_timeout(3500)
        G=pg.evaluate("(()=>{const l=document.querySelector('.bxsl').getBoundingClientRect(),v=document.querySelector('.bxsv').getBoundingClientRect();return [Math.round(l.width),Math.round(v.width),Math.round(l.top),Math.round(v.top),document.querySelectorAll('.bxli').length,document.querySelectorAll('.bxpv').length]})()")
        chk(abs(G[0]-G[1])<=12 and G[2]==G[3] and G[4]==G[5]>1,f'{tag}: list and previews side by side, 50/50 {G}')
        pg.locator('.bxli').nth(3).click();pg.wait_for_timeout(1400)
        R=pg.evaluate("(()=>{const V=document.querySelector('.bxsv'),p=document.querySelectorAll('.bxpv')[3];return [Math.round((p.offsetTop-V.offsetTop+p.offsetHeight/2)-(V.scrollTop+V.clientHeight/2)),[...document.querySelectorAll('.bxli')].findIndex(b=>b.classList.contains('on')),document.querySelector('.bxnav.up').hidden,document.querySelector('.bxnav.dn').hidden]})()")
        chk(abs(R[0])<=6 and R[1]==3 and R[2]==False and R[3]==False,f'{tag}: tapping the 4th row centres its preview, lights it, both arrows show {R}')
        pg.locator('.bxnav.dn').click();pg.wait_for_timeout(1400)
        N=pg.evaluate("[[...document.querySelectorAll('.bxli')].findIndex(b=>b.classList.contains('on')),document.querySelector('.bxnav.dn').hidden]")
        chk(N==[4,True],f'{tag}: the down arrow steps to the last item and hides {N}')
        F=pg.evaluate("[...document.querySelectorAll('.bxpv')].map(p=>[p.classList.contains('cur'),+getComputedStyle(p).opacity,p.getBoundingClientRect().width])")
        chk(F[4][0] and F[4][1]>.9 and all(o<=.31 for c,o,w in F[:4]) and abs(F[3][2]/F[4][2]-.60)<.04,f'{tag}: only the chosen preview is full strength, the rest step back {F}')
        GP=pg.evaluate("(()=>{const P=[...document.querySelectorAll('.bxpv')],c=P.findIndex(p=>p.classList.contains('cur'));const a=P[c].getBoundingClientRect(),u=P[c-1].getBoundingClientRect();return Math.round(a.top-u.bottom)})()")
        chk(GP<=16,f'{tag}: the card above sits close to the one in focus (gap {GP}px)')
        D=pg.evaluate("(()=>{const w=document.querySelector('.bxsvw');return getComputedStyle(w).borderLeftWidth+' '+getComputedStyle(w).borderLeftStyle})()")
        chk(D.startswith('1px solid'),f'{tag}: thin line between list and previews ({D})')
        pg.evaluate("(()=>{const v=document.querySelector('.bxsv'),p=document.querySelectorAll('.bxpv')[1];v.scrollTop=p.offsetTop-v.offsetTop-(v.clientHeight-p.offsetHeight)/2})()");pg.wait_for_timeout(900)
        on=pg.evaluate("[...document.querySelectorAll('.bxli')].findIndex(b=>b.classList.contains('on'))")
        chk(on==1,f'{tag}: scrolling the previews moves the highlight ({on})')
        h=pg.evaluate("document.querySelectorAll('.bxpvgo')[0].getAttribute('href')")
        chk(h.startswith('#post-'),f'{tag}: each preview has a button to its listing {h}')
        if phone:
            pg.goto(BASE+h);pg.wait_for_timeout(3000)
            P=pg.evaluate("[!!document.querySelector('.pphead .ppprice'),(document.querySelector('.pphead .pplotp')||{}).textContent]")
            chk(not P[0] and P[1] and 'Part of a lot' in P[1],f'listing in a lot: no price of its own, says {P[1]!r}')
            pg.goto(BASE+'#basket-b1');pg.wait_for_timeout(3000)
            Lh=pg.evaluate("(document.querySelector('.bxpvgo')||{getAttribute:()=>''}).getAttribute('href')")
            if Lh.startswith('#post-'):
                pg.goto(BASE+Lh);pg.wait_for_timeout(3000)
                print('  b1 listing:',pg.evaluate("[!!document.querySelector('.pphead .ppprice'),!!document.querySelector('.pphead .pplotp'),(document.querySelector('.pphead .ppprice')||{}).innerText]"))
        print('  errs',[e for e in errs if 'ERR_FAILED' not in e]);ctx.close()
    b.close()
print('ALL PASS' if ok else 'SOME FAIL')
