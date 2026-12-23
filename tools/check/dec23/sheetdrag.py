exec(open('/tmp/bk/bx.py').read().split('\nT=r"""')[0])
import sys
def drag(cdp,pg,x,y,dy,steps=14,ms=16):
    cdp.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[{'x':x,'y':y}]})
    for k in range(1,steps+1):cdp.send('Input.dispatchTouchEvent',{'type':'touchMove','touchPoints':[{'x':x+k*.2,'y':y+dy*k/steps}]});pg.wait_for_timeout(ms)
    cdp.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]})
ST="""()=>{const m=[...document.querySelectorAll('#app .mppanel,#app .pfscroll')].find(e=>e.clientHeight>100);return [Math.round(scrollY),document.documentElement.scrollHeight-innerHeight,m?Math.round(m.scrollTop):-1,document.body.classList.contains('ckshdock'),(()=>{const b=document.getElementById('ckshdn');return b?getComputedStyle(b).display:'none'})()]}"""
F=0
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for h in sys.argv[1:]:
        for th in ('light','dark'):
            ctx=b.new_context(viewport={'width':420,'height':912},is_mobile=True,has_touch=True,device_scale_factor=2);ctx.route('**/*',serve)
            ctx.add_init_script("try{localStorage.setItem('ck.theme','%s');localStorage.setItem('ck-onb','skip')}catch(e){}"%th+SEED+';'+IMG+W)
            pg=ctx.new_page();cdp=ctx.new_cdp_session(pg);errs=[];pg.on('pageerror',lambda e:errs.append(str(e)));pg.goto(BASE+h);pg.wait_for_timeout(3000)
            for k in range(3):drag(cdp,pg,210,700,-450);pg.wait_for_timeout(900)
            a=pg.evaluate(ST);drag(cdp,pg,210,500,150,ms=30);pg.wait_for_timeout(900);b2=pg.evaluate(ST)
            ok1=b2[0]==a[0] and b2[2]<a[2];print(h,th,'docked mid',a,'-> drag down',b2,'OK' if ok1 else 'BAD');F+=not ok1
            if th=='light':pg.screenshot(path='/tmp/shdn_'+h.strip('#')+'.png')
            # scroll list to its top, then drag down: the card should come down
            pg.evaluate("()=>{const m=[...document.querySelectorAll('#app .mppanel,#app .pfscroll')].find(e=>e.clientHeight>100);if(m)m.scrollTop=0}");pg.wait_for_timeout(400)
            drag(cdp,pg,210,500,250,ms=20);pg.wait_for_timeout(1200);c=pg.evaluate(ST);ok2=c[0]<a[0]-50;print('   at top, drag down',c,'OK' if ok2 else 'BAD');F+=not ok2
            # dock again, tap the arrow
            for k in range(2):drag(cdp,pg,210,700,-450);pg.wait_for_timeout(900)
            d=pg.evaluate(ST);bb=pg.evaluate("()=>{const r=document.getElementById('ckshdn').getBoundingClientRect();return [r.left+r.width/2,r.top+r.height/2,r.width]}")
            pg.touchscreen.tap(bb[0],bb[1]);pg.wait_for_timeout(1500);e2=pg.evaluate(ST);ok3=d[3] and e2[0]<5 and not e2[3];print('   arrow',d,bb,'->',e2,'OK' if ok3 else 'BAD');F+=not ok3
            if errs:print(errs);F+=1
            ctx.close()
    b.close()
print('FAILS',F)
