# (Dec 23) JD: pictures in the Trends lists flash. Every frame, every visible list picture: a slot whose photo address was already loaded
# (in __ckok) but shows its drawing (rld or no img) or an unloaded img is a flash. Covers Trends tab taps, sideways drags, scrolling, top tabs.
exec(open('/tmp/bk/bx.py').read().split('\nT=r"""')[0])
import sys
MK=sys.argv[1] if len(sys.argv)>1 else '#games'
SAMPLE="""(ms)=>{window.__pf=null;const bad={};let n=0;const ok0=new Set(window.__ckok||[]);const t0=performance.now();const f=()=>{n++;const ok=window.__ckok||new Set();
 for(const box of document.querySelectorAll('.rth .hasdrw, .mprec .hasdrw, .hotb .hasdrw')){const q=box.getBoundingClientRect();if(!q.width||q.bottom<0||q.top>innerHeight||q.right<0||q.left>innerWidth)continue;
  const im=box.querySelector('img.rimg');const u=im&&(im.getAttribute('src')||im.getAttribute('data-src'));if(!u)continue;const F=im.dataset.full;
  const seen=ok0.has(u)||(F&&ok0.has(F));if(!seen)continue;/* already loaded before this step: a new picture may show its drawing until it arrives */
  const showing=box.classList.contains('rok')&&im.complete&&im.naturalWidth>0&&im.getAttribute('src');
  if(!showing){const k=(box.closest('.ckpushl,.ckunder')?'copy ':'')+(box.closest('a')?.getAttribute('href')||'?')+' '+box.className.replace(/\\s+/g,' ')+' src='+(im.getAttribute('src')?'y':'n')+' c'+(+im.complete);bad[k]=(bad[k]||0)+1}}
 if(performance.now()-t0<ms)requestAnimationFrame(f);else window.__pf=[n,bad]};requestAnimationFrame(f)}"""
def swipe(cdp,pg,x,y,dx):
    cdp.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[{'x':x,'y':y}]})
    for k in range(1,15):cdp.send('Input.dispatchTouchEvent',{'type':'touchMove','touchPoints':[{'x':x+dx*k/14,'y':y+k*.3}]});pg.wait_for_timeout(16)
    cdp.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]})
F=0
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for light in ((False,True) if len(sys.argv)<3 else (sys.argv[2]=='light',)):
        ctx,pg,errs=page(b,True,light,SEED+';'+IMG+W);cdp=ctx.new_cdp_session(pg);pg.goto(BASE+'#home');pg.wait_for_timeout(900);go(pg,MK,3500)
        pg.evaluate("document.querySelector('.mptabs').scrollIntoView({block:'start'})");pg.wait_for_timeout(1500)
        def chk(lbl,act,ms=1500):
            global F
            pg.evaluate(SAMPLE,ms);act();pg.wait_for_function('window.__pf',timeout=20000);n,bad=pg.evaluate('window.__pf')
            print(('light ' if light else 'dark  ')+f'{lbl:26} frames {n:3} ',bad or 'ok');F+=bool(bad);pg.wait_for_timeout(600)
        tabs=pg.evaluate("[...document.querySelectorAll('.mpvt [data-mpv]')].map(x=>x.dataset.mpv)")[:12]
        for rnd in range(3):
            for v in tabs:chk('trends tab '+v,lambda v=v:pg.evaluate("v=>document.querySelector('.mpvt [data-mpv=\"'+v+'\"]').click()",v))
        for k in range(3):chk('drag left',lambda:swipe(cdp,pg,330,620,-230))
        for k in range(3):chk('drag right',lambda:swipe(cdp,pg,90,620,230))
        chk('scroll down',lambda:pg.mouse.wheel(0,900))
        chk('scroll up',lambda:pg.mouse.wheel(0,-900))
        for t in ['Recent','Trends','Stats','Trends']:chk('top tab '+t,lambda t=t:pg.evaluate("t=>[...document.querySelectorAll('.mptabs .pill')].find(x=>x.textContent.trim()===t).click()",t))
        print(errs[:3]);ctx.close()
    b.close()
print('FAILS',F)
