# Dec 26 10:51 "Soft sweep": while a photo loads it has a grey tile with a passing light in the box the photo will have; nothing moves when the
# photo lands; a photo that fails shows its drawing; with Reduce Motion the light glows in place
exec(open('/home/claude/cobrakind/tools/audit/buttons.py').read().split('out={}')[0])
import io,re
from PIL import Image
F=0;HOLD=[]
def jpg(w,h):
    o=io.BytesIO();Image.linear_gradient('L').resize((w,h)).convert('RGB').save(o,'JPEG');return o.getvalue()
J=[jpg(300,420),jpg(420,300),jpg(320,320)]
Q="""()=>{const vis=e=>{const r=e.getBoundingClientRect();return e.offsetWidth&&r.bottom>0&&r.top<innerHeight&&r.right>0&&r.left<innerWidth&&!e.closest('[inert]')};
 const o=[...document.querySelectorAll('.hasdrw')].filter(e=>vis(e)&&e.querySelector(':scope>img.rimg')).map(e=>{const r=e.getBoundingClientRect(),b=getComputedStyle(e,'::before'),a=getComputedStyle(e,'::after');
  return {c:(e.className+' < '+e.parentElement.className).slice(0,90),rld:e.classList.contains('rld'),rok:e.classList.contains('rok'),box:[r.x,r.y,r.width,r.height].map(v=>+v.toFixed(1)),tile:b.display+' '+b.backgroundColor+' '+b.width+' '+b.height,sweep:a.display=='none'?'':a.animationName,src:!!e.querySelector('img').getAttribute('src')}});
 const tx=[...document.querySelectorAll('#app h1,#app .ghead *,#app .hmt,#app .mpr,#app section')].filter(vis).filter(e=>!e.closest('.hasdrw')).slice(0,60).map(e=>{const r=e.getBoundingClientRect();return [r.x,r.y,r.width,r.height].map(v=>+v.toFixed(1))});
 return {o,tx}}"""
P=['#home','#games','#g-snes-431','#pm-1062','#pinball','#pokemon','#mtg','#funko','#basket-mystuff','#baskets','#pokemon-sealed','#mtg-sealed','#handhelds','#phones']
import sys as _s
if len(_s.argv)>1:P=_s.argv[1:]
with sync_playwright() as pw:
    br=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for ph in(True,False):
        for h in P:
            ctx,pg,errs=page(br,ph,ph,INIT);held=[];st={'go':0}
            def hd(r):
                if st['go']==1:r.fulfill(status=200,content_type='image/jpeg',body=J[len(r.request.url)%3])
                elif st['go']==2:r.abort()
                else:held.append(r)
            ctx.route(re.compile(r'https://(img\.cobrakind|cobraki|cards\.scryfall|assets\.tcgdex|images\.)'),hd)
            pg.goto(BASE+h,wait_until='commit');pg.wait_for_timeout(4500);a=pg.evaluate(Q)
            t=f"/tmp/ld_{int(ph)}_{h.strip('#')}"
            pg.screenshot(path=t+'_a.png')
            st['go']=1
            for r in held:
                try:r.fulfill(status=200,content_type='image/jpeg',body=J[len(r.request.url)%3])
                except Exception:pass
            pg.wait_for_timeout(1800);b=pg.evaluate(Q);pg.screenshot(path=t+'_b.png')
            bad=[]
            for x,y in zip(a['o'],b['o']):
                if x['rld'] and ('none' in x['tile'] or ('rgb(227, 232, 239)' if ph else 'rgb(42, 53, 75)') not in x['tile'] or (x['src'] and x['sweep']!='ldsweep')):bad.append(['tile',x])
                if any(abs(m-n)>.6 for m,n in zip(x['box'],y['box'])):bad.append(['box',x['c'],x['box'],y['box']])
                if y['rok'] and y['sweep']:bad.append(['still',y])
            mv=[(m,n) for m,n in zip(a['tx'],b['tx']) if any(abs(i-j)>.6 for i,j in zip(m,n))]
            if len(a['o'])!=len(b['o']):bad.append(['count',len(a['o']),len(b['o'])])
            n=sum(x['rld'] for x in a['o']);k=sum(x['rok'] for x in b['o'])
            er=[e for e in errs if 'ERR_FAILED' not in e]
            print(ph,h,'loading',n,'sweeping',sum(bool(x['sweep']) for x in a['o']),'in',k,'moved text',len(mv),mv[:2],er[:1])
            F+=len(bad)+bool(mv)+len(er)
            for z in bad[:3]:print('  FAIL',z)
            ctx.close()
    # a photo that fails shows its drawing; Reduce Motion
    ctx,pg,errs=page(br,True,True,INIT);pg.goto(BASE+'#g-snes-431');pg.wait_for_timeout(3500)
    d=pg.evaluate("()=>{const e=document.querySelector('.ghead>.hasdrw');return [e.className,!!e.querySelector('img'),getComputedStyle(e.querySelector('.drwov')).visibility]}")
    if 'rld' in d[0] or d[1] or d[2]!='visible':F+=1;print('FAIL drawing',d)
    ctx.close()
    ctx,pg,errs=page(br,True,True,INIT);ctx.route(re.compile(r'https://(img\.cobrakind|cobraki)'),lambda r:HOLD.append(r));pg.emulate_media(reduced_motion='reduce');pg.goto(BASE+'#g-snes-431',wait_until='commit');pg.wait_for_timeout(4000)
    d=pg.evaluate("()=>getComputedStyle(document.querySelector('.ghead>.hasdrw'),'::after').animationName")
    if d!='ldglow':F+=1;print('FAIL reduce',d)
    ctx.close()
print('FAILS',F)
