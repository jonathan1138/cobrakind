# (Dec 23) JD: pictures flash going from Trends to an item page, and a few Trends thumbnails flash on swipe back.
# Every frame for 1.6 s, each visible picture slot (Trends rows, the item page picture; live page and page copies) is read as
# Run with some items missing their small copy (testimg/thumbs) too: that was the cause.
# 'pic' (its photo showing) or 'draw' (drawing showing). A slot that shows a photo and then a drawing, or a drawing then a photo
# while its photo was already seen, is a flash.
exec(open('/tmp/bk/bx.py').read().split('\nT=r"""')[0])
import json,sys
SAMPLE="""(ms)=>{window.__pf=null;new Promise(r=>{const seq={};const t0=performance.now();let n=0;const f=()=>{n++;
 const slots=[...document.querySelectorAll('.rth,.ghead>.hasdrw')];
 for(const s of slots){const q=s.getBoundingClientRect();if(q.bottom<0||q.top>innerHeight||q.right<0||q.left>innerWidth||!q.width)continue;
  const row=s.closest('a.hrow');const cp=s.closest('.ckpushl,.ckunder,.ulapp')?'copy:':'';const k=cp+(row?row.getAttribute('href'):'hero');
  const box=s.matches('.hasdrw')?s:s.querySelector('.hasdrw');if(!box)continue;const im=box.querySelector('img.rimg');
  const st=box.classList.contains('rok')&&im&&im.complete&&im.naturalWidth?'pic':'draw';
  const L=seq[k]||(seq[k]=[]);if(L[L.length-1]!==st)L.push(st)}
 if(performance.now()-t0<ms)requestAnimationFrame(f);else r([n,seq])};requestAnimationFrame(f)}).then(v=>window.__pf=v)}"""
def swipe(cdp,pg,x,y,dx):
    cdp.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[{'x':x,'y':y}]})
    for k in range(1,15):cdp.send('Input.dispatchTouchEvent',{'type':'touchMove','touchPoints':[{'x':x+dx*k/14,'y':y+k*.3}]});pg.wait_for_timeout(16)
    cdp.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]})
def flashes(seq,known=()):
    bad=[]
    for k,L in seq.items():
        s=''.join('p' if x=='pic' else 'd' for x in L)
        if 'pd' in s or (k.split(':')[-1] in known and 'd' in s and 'p' in s):bad.append((k,L))
    return bad
F=0
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for light in (False,True):
        ctx,pg,errs=page(b,True,light,SEED+';'+IMG+W);cdp=ctx.new_cdp_session(pg);pg.goto(BASE+'#home');pg.wait_for_timeout(900)
        go(pg,'#games',3500)
        pg.evaluate("()=>{const r=document.querySelector('a.hrow[href=\"#g-genesis-1169\"]');r.scrollIntoView({block:'center'})}");pg.wait_for_timeout(2500)
        known=pg.evaluate("[...document.querySelectorAll('a.hrow')].filter(r=>{const b=r.querySelector('.hasdrw.rok');return b&&b.getBoundingClientRect().top<innerHeight&&b.getBoundingClientRect().bottom>0}).map(r=>r.getAttribute('href'))")
        for tries in range(2):
            pg.evaluate(SAMPLE,1600)
            box=pg.evaluate("()=>{const r=document.querySelector('a.hrow[href=\"#g-genesis-1169\"]').getBoundingClientRect();return [r.left+r.width/2,r.top+r.height/2]}")
            pg.touchscreen.tap(box[0],box[1]);pg.wait_for_function('window.__pf');n,seq=pg.evaluate('window.__pf');print('   hash',pg.evaluate('location.hash'),'keys',list(seq)[:12])
            bad=[(k,v) for k,v in seq.items() if 'hero' in k and 'draw' in v]  # the row showed its photo, so the item page must never show the drawing
            print('light' if light else 'dark','open item (try',tries+1,') frames',n,'hero',{k:v for k,v in seq.items() if 'hero' in k},'FLASH' if bad else 'ok');F+=bool(bad)
            pg.wait_for_timeout(1500)
            pg.evaluate(SAMPLE,1600);swipe(cdp,pg,4,500,330);pg.wait_for_function('window.__pf');n,seq=pg.evaluate('window.__pf')
            bad=flashes({k:v for k,v in seq.items() if 'hero' not in k},known)
            print('   swipe back frames',n,'rows seen',len(seq),'flashes',bad);F+=bool(bad)
            pg.wait_for_timeout(1500)
            if not pg.evaluate("location.hash").startswith('#games'):print('   not back on #games',pg.evaluate("location.hash"))
        ctx.close()
    b.close()
print('FAILS',F)
