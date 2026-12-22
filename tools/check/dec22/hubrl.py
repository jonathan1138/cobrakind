# Markets page ruler + card (JD, Dec 22): screenshots, ruler swipe switches group in place, pinned ruler, desktop clicks
exec(open('/tmp/bk/bx.py').read().split('\nwith sync_playwright()')[0])
import sys
F=[]
def ok(c,m):print(('ok   ' if c else 'FAIL ')+m);(None if c else F.append(m))
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for light in (False,True):
        L='light' if light else 'dark'
        ctx,pg,errs=page(b,True,light,SEED+';'+IMG+W);pg.goto(BASE+'#home');pg.wait_for_timeout(2200)
        pg.screenshot(path=f'/tmp/ks/hr_{L}_0.png')
        info=pg.evaluate("""()=>({bg:getComputedStyle(document.body).backgroundColor,rw:!!document.querySelector('#app .hubrw'),tabs:!!document.querySelector('#app .ptabs'),btns:!!document.querySelector('#app .hubbtns'),sechd:document.querySelectorAll('#app .sechd').length,crt:document.querySelectorAll('#app .gnew').length,cen:(document.querySelector('.hubvt .pill.cen')||{}).textContent})""")
        print(L,info)
        ok(info['rw'] and not info['tabs'] and not info['btns'],L+' ruler in, tabs and buttons out');ok(info['sechd']==0,L+' no group header');ok(info['crt']>3,L+' create market in group headers')
        # pull the card up: scroll the page
        pg.evaluate("scrollTo(0,document.documentElement.scrollHeight)");pg.wait_for_timeout(300)
        r=pg.evaluate("()=>{const r=document.querySelector('#app .hubrw').getBoundingClientRect(),h=document.querySelector('body>header').getBoundingClientRect();return [Math.round(r.top),Math.round(h.bottom),Math.round(r.bottom)]}")
        ok(abs(r[0]-r[1])<=1,f'{L} ruler pinned under the bar {r}');pg.screenshot(path=f'/tmp/ks/hr_{L}_1.png')
        # swipe the ruler: scroll it by one name, let it settle
        y0=pg.evaluate("scrollY");h0=pg.evaluate("location.hash")
        pg.evaluate("()=>{const v=document.querySelector('.hubvt');const on=v.querySelector('.pill.on');const nx=on.nextElementSibling;v.scrollLeft+=nx.offsetLeft-on.offsetLeft}");pg.wait_for_timeout(900)
        h1=pg.evaluate("location.hash");y1=pg.evaluate("scrollY")
        r2=pg.evaluate("()=>{const r=document.querySelector('#app .hubrw').getBoundingClientRect(),c=(document.querySelector('#app .puhub>.pfh')||document.querySelector('#app .hubcard')).getBoundingClientRect();return [Math.round(r.top),Math.round(r.bottom),Math.round(c.top)]}")
        ok(h1!=h0,f'{L} swipe opened the next group {h0}->{h1}');ok(r2[0]==r[0],f'{L} ruler did not move {r2}');ok(abs(r2[2]-r2[1])<=8,f'{L} card top right under the ruler {r2}')
        cen=pg.evaluate("()=>{const v=document.querySelector('.hubvt'),c=v.querySelector('.pill.cen'),vr=v.getBoundingClientRect(),cr=c.getBoundingClientRect();return [c.textContent,Math.round(cr.left+cr.width/2-(vr.left+vr.width/2))]}")
        ok(abs(cen[1])<=2,f'{L} chosen centred {cen}');pg.screenshot(path=f'/tmp/ks/hr_{L}_2.png')
        # at rest (top), switch: page stays at top
        pg.evaluate("scrollTo(0,0)");pg.wait_for_timeout(200)
        pg.evaluate("()=>{const v=document.querySelector('.hubvt');const on=v.querySelector('.pill.on');const nx=on.nextElementSibling;v.scrollLeft+=nx.offsetLeft-on.offsetLeft}");pg.wait_for_timeout(900)
        ok(pg.evaluate("scrollY")==0,L+' at rest the page stays put');print('   now',pg.evaluate("location.hash"))
        # tap a market then swipe back: still on that group
        hh=pg.evaluate("location.hash");go(pg,'#games',1500);pg.evaluate("history.back()");pg.wait_for_timeout(1500)
        ok(pg.evaluate("location.hash")==hh and pg.evaluate("(document.querySelector('.hubvt .pill.cen')||{}).dataset.mpv")==hh[3:],L+' back to the same group')
        print('  errs',[e for e in errs if 'ERR_FAILED' not in e][:3]);ctx.close()
    for light in (False,True):
        ctx,pg,errs=page(b,False,light,SEED+';'+IMG+W);pg.goto(BASE+'#home');pg.wait_for_timeout(2200)
        pg.screenshot(path=f'/tmp/ks/hr_desk_{int(light)}.png')
        pg.evaluate("[...document.querySelectorAll('.hubvt .pill:not(.cp)')].find(b=>b.dataset.mpv==='vehicles').click()");pg.wait_for_timeout(900)
        ok(pg.evaluate("location.hash")=='#m-vehicles','desk click opens Vehicles')
        lz=pg.evaluate("()=>{const l=document.querySelector('.hubvw .mplens').getBoundingClientRect(),b=document.querySelector('.hubvt .pill.on:not(.cp)').getBoundingClientRect();return Math.round((l.left+l.width/2)-(b.left+b.width/2))}")
        ok(abs(lz)<=2,f'desk lens on chosen {lz}');pg.screenshot(path=f'/tmp/ks/hr_desk_{int(light)}b.png')
        print('  errs',[e for e in errs if 'ERR_FAILED' not in e][:3]);ctx.close()
    b.close()
print('FAILS',len(F),F)
