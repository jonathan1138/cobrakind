"""Compare light mode (or dark) between the old build (CKROOT=/tmp/old) and the working copy, page by page.
python3 tools/theme/lddiff.py light|dark [phone|desk|both] [filter]  -> per-page mean diff and % of pixels off by >24; diff pictures in /tmp/ldd"""
import os,sys,subprocess,json
SC=[('welcome','#welcome',None),('home','#home',None),('games','#games',None),('recent','#games','Recent'),('trends','#games','Trends'),('stats','#games','Stats'),
    ('lots','#games','Lots'),('reviews','#games','Reviews'),('top','#games','Top 100'),('item','#g-snes-1674',None),('item2','#g-snes-431',None),('post','#post-16vl4ci',None),
    ('baskets','#baskets',None),('coll','#coll-mystuff',None),('basket','#basket-mystuff',None),('watch','#watchlist',None),('msgs','#messages',None),('room','#messages-105',None),
    ('blotter','#me-posts',None),('search','#search',None),('agg','#m-aggregator',None),('pinball','#pinball',None),('pm','#pm-2684',None),('pokemon','#pokemon',None),
    ('mtg','#mtg',None),('cars','#cars',None),('funko','#funko',None),('consoles','#consoles',None),('newmk','#new-market',None),('start','#start',None),('deal','#deal-9001',None)]
mode=sys.argv[1];dev=sys.argv[2] if len(sys.argv)>2 else 'both';flt=sys.argv[3] if len(sys.argv)>3 else ''
SHOT=r'''
import sys,json
exec(open('/tmp/bk/bx.py').read().split('\nT=r"""')[0])
mode,dev,out,sc=sys.argv[1],sys.argv[2],sys.argv[3],json.loads(sys.argv[4])
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--force-color-profile=srgb'])
    for ph in ([False,True] if dev=='both' else [dev=='phone']):
        ctx,pg,errs=page(b,ph,mode=='light',SEED+';'+IMG+W)
        pg.goto(BASE+'#home');pg.wait_for_timeout(1200)
        for nm,h,tab in sc:
            try:
                go(pg,'#welcome' if h=='#home' else '#home',300);go(pg,h,1800)
                if tab:
                    pg.evaluate("t=>{const x=[...document.querySelectorAll('.mptabs button')].find(b=>b.textContent.trim()==t);x&&x.click()}",tab);pg.wait_for_timeout(1500)
                pg.add_style_tag(content='*,*::before,*::after{animation:none!important;transition:none!important;caret-color:transparent!important}')
                pg.evaluate("()=>scrollTo(0,0)");pg.wait_for_timeout(400)
                pg.screenshot(path=f"{out}/{nm}_{'p' if ph else 'd'}.png")
            except Exception as e:print('ERR',nm,str(e)[:120])
        print('errs',[e for e in errs if 'ck.test/testimg' not in e and 'ERR_FAILED' not in e][:5]);ctx.close()
    b.close()
'''
open('/tmp/ldshot.py','w').write(SHOT)
sc=[x for x in SC if flt in x[0]]
REF=os.environ.get('REF','/tmp/old')
for root,out in ((REF,'/tmp/ldd/old'),('/home/claude/cobrakind','/tmp/ldd/new')):
    os.makedirs(out,exist_ok=True)
    env=dict(os.environ,CKROOT=root)
    r=subprocess.run(['python3','/tmp/ldshot.py',mode,dev,out,json.dumps(sc)],env=env,capture_output=True,text=True)
    print(root,[l for l in r.stdout.splitlines()+r.stderr.splitlines()[-3:] if 'proxy' not in l and l.strip()][:8])
import numpy as np
from PIL import Image
res=[]
for nm,_,_ in sc:
    for d in ('d','p'):
        a,b=f'/tmp/ldd/old/{nm}_{d}.png',f'/tmp/ldd/new/{nm}_{d}.png'
        if not(os.path.exists(a) and os.path.exists(b)):continue
        A=np.asarray(Image.open(a).convert('RGB'),dtype=np.int16);B=np.asarray(Image.open(b).convert('RGB'),dtype=np.int16)
        if A.shape!=B.shape:res.append((nm+'_'+d,999,999));continue
        D=np.abs(A-B).max(axis=2);res.append((nm+'_'+d,round(float(D.mean()),2),round(float((D>24).mean()*100),2)))
        m=(D>24)
        if m.any():
            v=B.copy().astype(np.uint8);v[m]=[255,0,255];Image.fromarray(v).save(f'/tmp/ldd/diff_{nm}_{d}.png')
for r in sorted(res,key=lambda x:-x[2]):print(r)
