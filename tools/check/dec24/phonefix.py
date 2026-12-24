# Dec 24 (phone): a listing opened from the map scrolls; a chat slides in at its own height even when Safari still measures from the old
# scroll (played here by shifting every measurement while the slide is made); Sellers sits at the board's right edge
exec(open('/home/claude/cobrakind/tools/audit/buttons.py').read().split('out={}')[0])
F=[]
SH="""(()=>{const g=Element.prototype.getBoundingClientRect;Element.prototype.getBoundingClientRect=function(){const r=g.call(this);if(!window.__sh||!document.body.classList.contains('ckpushing'))return r;return new DOMRect(r.x,r.y-157,r.width,r.height)};
new MutationObserver(R=>R.forEach(r=>r.addedNodes.forEach(n=>{if(n.id==='ckpushn')setTimeout(()=>{const a=n.querySelector('.ulapp');window.__pic=[parseFloat(a.style.top),n.style.clipPath]},0)}))).observe(document,{childList:true,subtree:true})})();"""
def swipe(c,pg,y0,y1,x=195):
    T=lambda t,y:c.send('Input.dispatchTouchEvent',{'type':t,'touchPoints':[] if t=='touchEnd' else [{'x':x,'y':y}]})
    T('touchStart',y0)
    for i in range(1,13):T('touchMove',y0+(y1-y0)*i/12);pg.wait_for_timeout(16)
    T('touchEnd',0);pg.wait_for_timeout(900)
with sync_playwright() as pw:
    br=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(br,True,True,SH+INIT);c=ctx.new_cdp_session(pg);pg.goto(BASE+'#home');pg.wait_for_timeout(1000);go(pg,'#g-snes-431',2500)
    h=pg.evaluate("(()=>{const q=s=>document.querySelector('.dpb:not(.rvb) '+s).getBoundingClientRect(),d=q('.dph'),m=q('.dph .mapcta');return [q('.dph>.b').right-d.right,m.left+m.width/2-d.left-d.width/2]})()")
    if abs(h[0])>16 or abs(h[1])>14:F.append(('header',h))
    pg.tap('.mapcta');pg.wait_for_timeout(2500);swipe(c,pg,520,150);pg.tap('[data-mv="2"]');pg.wait_for_timeout(2600)
    if not pg.evaluate("location.hash").startswith('#post-'):F.append('no listing')
    swipe(c,pg,600,250);y=pg.evaluate("scrollY")
    if y<150:F.append(('listing stuck',y))
    P=[]
    for sh in (0,1):
        ctx.close();ctx,pg,errs=page(br,True,True,SH+INIT);pg.goto(BASE+'#messages');pg.wait_for_timeout(2500);pg.evaluate("window.__sh=%d;document.querySelector('#app a.thr').click()"%sh);pg.wait_for_timeout(1600);P.append(pg.evaluate("window.__pic"))
    print('header',h,'scrolled',y,'chat picture',P)
    if not P[0] or P[0]!=P[1]:F.append(('chat picture',P))
    F+=[e for e in errs if 'PAGEERR' in e]
print('FAILS',len(F),F)
