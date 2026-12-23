# Trends slide ruler: lens centred, chosen gold, scroll/tap/list-drag pick the name under the lens
import sys;sys.path.insert(0,'tools/check/l2sheet')
exec(open('/tmp/bk/bx.py').read().split('\nwith sync_playwright()')[0])
F=[]
def chk(n,c):print(('ok  ' if c else 'FAIL'),n);c or F.append(n)
ST="""()=>{const v=document.querySelector('body>#app .mppanel.mp-st .mpvt'),L=document.querySelector('body>#app .mppanel.mp-st .mplens');if(!v)return null;const a=v.getBoundingClientRect(),c=v.querySelector('.cen'),o=v.querySelector('.on'),cr=c.getBoundingClientRect(),lr=L.getBoundingClientRect();
 return {on:o.textContent,cen:c.textContent,off:Math.round(cr.left+cr.width/2-(a.left+a.width/2)),lensOff:Math.round(lr.left+lr.width/2-(a.left+a.width/2)),lensW:Math.round(lr.width),cenW:Math.round(cr.width),lensDy:Math.round(lr.top+lr.height/2-(cr.top+cr.height/2)),col:getComputedStyle(c).color,meta:document.querySelector('body>#app .mppanel.mp-st .mpmeta').textContent}}"""
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for light in (False,True):
        ctx,pg,errs=page(b,True,light,SEED+';'+IMG+W);pg.goto(BASE+'#home');pg.wait_for_timeout(900);go(pg,'#games',4000)
        pg.evaluate("document.querySelector('.mptabs').scrollIntoView({block:'start'})");pg.wait_for_timeout(400)
        pg.evaluate("[...document.querySelectorAll('.mptabs .pill')].find(x=>x.textContent.trim()==='Trends').click()");pg.wait_for_timeout(1500)
        L='light' if light else 'dark';s=pg.evaluate(ST);print(L,s)
        chk(L+' start centred',abs(s['off'])<=2 and abs(s['lensOff'])<=2 and s['on']==s['cen'] and s['col']==('rgb(163, 90, 0)' if light else 'rgb(45, 212, 191)'))  # (Dec 23 15:20) market page ruler: light darker marigold #A35A00, dark the Markets page teal #2DD4BF
        chk(L+' lens hugs name',0<s['lensW']-s['cenW']<=12 and abs(s['lensDy'])<=3)
        pg.screenshot(path=f'/tmp/ks/rl_{L}0.png')
        # scroll the bar by hand to the next name
        pg.evaluate("()=>{const v=document.querySelector('body>#app .mppanel.mp-st .mpvt'),B=v.querySelectorAll('[data-mpv]');const n=B.length/3;v.scrollLeft=B[n+1].offsetLeft+B[n+1].offsetWidth/2-v.clientWidth/2+9}");pg.wait_for_timeout(900)
        s=pg.evaluate(ST);print(s);chk(L+' scroll picks next',s['on']=='Hottest' and abs(s['off'])<=2)
        # tap a name two along
        pg.evaluate("(B=>B[B.length/3+3])([...document.querySelectorAll('body>#app .mppanel.mp-st .mpvt [data-mpv]')]).click()");pg.wait_for_timeout(150)
        mid=pg.evaluate(ST);pg.screenshot(path=f'/tmp/ks/rl_{L}1.png');pg.wait_for_timeout(700)
        s=pg.evaluate(ST);print(s);chk(L+' tap glides and picks',s['on']==s['cen']and s['on']!='Hottest' and abs(s['off'])<=2)
        # drag the list to the left (finger right to left) -> next name to the right
        before=s['on'];box=pg.evaluate("()=>{const r=document.querySelector('body>#app .mppanel.mp-st .hrow, body>#app .mppanel.mp-st .mprtr, body>#app .mppanel.mp-st a').getBoundingClientRect();return [r.left+r.width/2,r.top+r.height/2]}")
        cdp=ctx.new_cdp_session(pg);x,y=box
        cdp.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[{'x':x+60,'y':y}]})
        for k in range(1,13):cdp.send('Input.dispatchTouchEvent',{'type':'touchMove','touchPoints':[{'x':x+60-k*9,'y':y}]});pg.wait_for_timeout(16)
        pg.wait_for_timeout(60);s2=pg.evaluate(ST);pg.screenshot(path=f'/tmp/ks/rl_{L}2.png')
        cdp.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]});pg.wait_for_timeout(900)
        s=pg.evaluate(ST);print('drag mid',s2['cen'],'after',s);chk(L+' list drag moves ruler to next',s['on']!=before and abs(s['off'])<=2)
        # wrap: back to the first name, then swipe right -> the last name comes in from the left
        pg.evaluate("(B=>B[B.length/3].click())([...document.querySelectorAll('body>#app .mppanel.mp-st .mpvt [data-mpv]')])");pg.wait_for_timeout(1000)
        s=pg.evaluate(ST);lv=pg.evaluate("()=>{const v=document.querySelector('body>#app .mppanel.mp-st .mpvt'),a=v.getBoundingClientRect();return [...v.querySelectorAll('[data-mpv]')].filter(b=>{const r=b.getBoundingClientRect();return r.right>a.left+4&&r.right<a.left+a.width/2-40}).map(b=>b.textContent)}")
        print('first',s['on'],'left of it',lv);chk(L+' names on both sides of the first',s['on']=='Most wanted' and len(lv)>0)
        cdp.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[{'x':x-60,'y':y}]})
        for k in range(1,13):cdp.send('Input.dispatchTouchEvent',{'type':'touchMove','touchPoints':[{'x':x-60+k*9,'y':y}]});pg.wait_for_timeout(16)
        cdp.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]});pg.wait_for_timeout(1000)
        s=pg.evaluate(ST);last=pg.evaluate("(()=>{const B=document.querySelectorAll('body>#app .mppanel.mp-st .mpvt [data-mpv]');return B[B.length-1].textContent})()");print('wrapped to',s['on'],'last is',last)
        chk(L+' wraps round to the last',s['on']==last and abs(s['off'])<=2)
        pg.screenshot(path=f'/tmp/ks/rl_{L}3.png')
        chk(L+' no errors',not [e for e in errs if 'ERR_FAILED' not in e])
        ctx.close()
    b.close()
print('FAILS',len(F),F)
