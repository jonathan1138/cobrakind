# (JD, Dec 23 15:07) All my stuff: card (no "on your profile", ⋯ by the gear, Stats / Manage / Add) and rows (no ⋯, tags + Public line,
# swipe tip with ✕). Shoots phone dark/light and desktop, opens the ⋯ menu and Stats, closes the tip.
exec(open('/tmp/bk/bx.py').read().split('\ntag=')[0])
from PIL import Image
F=[];S=[]
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for phone,light in [(True,False),(True,True),(False,False)]:
        ctx,pg,errs=page(b,phone,light,SEED+';'+IMG+W);pg.goto(BASE+'#coll-mystuff');pg.wait_for_timeout(3200)
        i=pg.evaluate("""()=>({pfk:(document.querySelector('.pfk')||{}).textContent,top:!!document.querySelector('.pftr>.pfmore'),btm:[...document.querySelectorAll('.pfacts>*')].filter(e=>e.offsetParent).map(e=>e.textContent.trim()),
          rowdots:document.querySelectorAll('.pfr.pfr3 .pfm').length,rows:document.querySelectorAll('.pfr.pfr3').length,tip:!!(document.querySelector('.pfswtip')&&document.querySelector('.pfswtip').offsetParent),
          wants:[...document.querySelectorAll('.pfmx')].some(e=>/want/.test(e.textContent)),
          tg:(()=>{const r=document.querySelector('.pfr.pfr3');if(!r)return null;const a=r.querySelector('.pfpdq,.pfpdv').getBoundingClientRect(),p=r.querySelector('.pfpub').getBoundingClientRect();return [Math.round(a.top+a.height/2),Math.round(p.top+p.height/2),Math.round(a.width)]})()})""")
        print('phone' if phone else 'desk','light' if light else 'dark',i,errs[:1])
        if 'on your profile' in (i['pfk'] or ''):F.append('pfk')
        if i['wants']:F.append('wants')
        if phone:
            if not i['top']:F.append('no top dots')
            if i['rowdots']:F.append('row dots')
            if not i['tip']:F.append('no tip')
            if i['tg'] and abs(i['tg'][0]-i['tg'][1])>3:F.append(('paid not centred with Public',i['tg']))
        pg.screenshot(path='/tmp/cn.png');S.append(Image.open('/tmp/cn.png').copy())
        if phone and not light:
            pg.evaluate("document.querySelector('.pftr>.pfmore>summary').click()");pg.wait_for_timeout(300)
            m=pg.evaluate("()=>{const m=document.querySelector('.pftr>.pfmore>.pfmenu').getBoundingClientRect();return [m.top,m.right,m.height,innerWidth]}");print(' menu',m)
            if m[2]<40 or m[0]<0:F.append('menu')
            pg.screenshot(path='/tmp/cnm.png');S.append(Image.open('/tmp/cnm.png').copy())
            pg.mouse.click(5,300);pg.wait_for_timeout(200)
            pg.evaluate("[...document.querySelectorAll('.pfacts>.pfob')].find(b=>/Stats/.test(b.textContent)).click()");pg.wait_for_timeout(900)
            st=pg.evaluate("()=>{const d=document.querySelector('#intm .sheet, .sheet');return d?d.textContent.slice(0,60):''}");print(' stats:',st)
            if not st:F.append('stats')
            pg.goto(BASE+'#coll-mystuff');pg.wait_for_timeout(2500)
            pg.evaluate("document.querySelector('[data-swtipx]').click()");pg.wait_for_timeout(200)
            pg.reload();pg.wait_for_timeout(2800)
            if pg.evaluate("!!document.querySelector('.pfswtip')"):F.append('tip came back')
        ctx.close()
W0=sum(i.width*900//i.height for i in S);im=Image.new('RGB',(W0+10*len(S),900),'red');x=0
for i in S:j=i.resize((i.width*900//i.height,900));im.paste(j,(x,0));x+=j.width+10
im.save('/tmp/collnew.png')
print('FAILS',len(F),F)
