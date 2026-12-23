"""Computed-style diff between a reference build (CKROOT=REF) and the working copy, over many pages: catches rules whose effect changed.
python3 tools/style/cssdiff.py REFDIR [dark|light] [phone|desk]"""
import sys,os,json,subprocess
REF=sys.argv[1];mode=sys.argv[2] if len(sys.argv)>2 else 'dark';dev=sys.argv[3] if len(sys.argv)>3 else 'desk'
PAGES=[('#welcome',None),('#home',None),('#games',None),('#games','Recent'),('#games','Lots'),('#games','Reviews'),('#games','Top 100'),('#games','Stats'),('#g-snes-1674',None),('#post-16vl4ci',None),('#baskets',None),('#coll-mystuff',None),('#watchlist',None),('#messages',None),('#messages-105',None),('#me-posts',None),('#search',None),('#m-aggregator',None),('#pinball',None),('#pm-2684',None),('#pokemon',None),('#cars',None),('#new-market',None),('#deal-9001',None)]
DUMP=r'''
import sys,json
exec(open('/tmp/bk/bx.py').read().split('\nT=r"""')[0])
mode,dev,out,pages=sys.argv[1],sys.argv[2],sys.argv[3],json.loads(sys.argv[4])
P=['display','position','color','background-color','background-image','border-top-color','border-top-width','border-top-style','border-left-color','box-shadow','outline-color','outline-width','opacity','font-size','font-weight','font-family','line-height','letter-spacing','text-transform','padding-top','padding-left','margin-top','margin-left','width','height','border-radius','filter','backdrop-filter','transform','z-index','gap','visibility','overflow-x','overflow-y','text-decoration-line','fill','stroke','cursor','pointer-events','justify-content','align-items','flex-direction','grid-template-columns','content']
res={}
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(b,dev=='phone',mode=='light',SEED+';'+IMG+W);pg.goto(BASE+'#home');pg.wait_for_timeout(1200)
    for h,tab in pages:
        go(pg,'#welcome' if h=='#home' else '#home',300);go(pg,h,1800)
        if tab:pg.evaluate("t=>{const x=[...document.querySelectorAll('.mptabs button')].find(b=>b.textContent.trim()==t);x&&x.click()}",tab);pg.wait_for_timeout(1400)
        pg.add_style_tag(content='*,*::before,*::after{animation:none!important;transition:none!important}');pg.wait_for_timeout(200)
        res[h+'|'+str(tab)]=pg.evaluate("""P=>{const o=[];const path=e=>{let s=[];while(e&&e.nodeType==1&&s.length<6){s.unshift(e.tagName.toLowerCase()+(e.id?'#'+e.id:'')+(typeof e.className=='string'&&e.className?'.'+e.className.trim().split(/\\s+/).slice(0,3).join('.'):''));e=e.parentElement}return s.join('>')};
        document.querySelectorAll('body *').forEach((e,i)=>{if(i>6000)return;for(const pe of ['',':before',':after']){const s=getComputedStyle(e,pe||null);if(pe&&s.content==='none')continue;o.push([path(e)+pe,P.map(p=>s.getPropertyValue(p))])}});return o}""",P)
    ctx.close();b.close()
json.dump({'P':P,'res':res},open(out,'w'))
'''
open('/tmp/cssdump.py','w').write(DUMP)
outs=[]
for root,out in ((REF,'/tmp/css_ref.json'),('/home/claude/cobrakind','/tmp/css_new.json')):
    r=subprocess.run(['python3','/tmp/cssdump.py',mode,dev,out,json.dumps(PAGES)],env=dict(os.environ,CKROOT=root),capture_output=True,text=True)
    if r.returncode:print(r.stderr[-800:])
A=json.load(open('/tmp/css_ref.json'));B=json.load(open('/tmp/css_new.json'));P=A['P']
import collections
C=collections.Counter();ex={}
for k in A['res']:
    a=A['res'][k];b=B['res'].get(k,[])
    if len(a)!=len(b):print('LEN',k,len(a),len(b));continue
    for (pa,va),(pb,vb) in zip(a,b):
        for i,p in enumerate(P):
            if va[i]!=vb[i]:
                key=(pa.split('>')[-1][:70],p);C[key]+=1;ex.setdefault(key,(k,pa[-140:],va[i][:70],vb[i][:70]))
print('differences',sum(C.values()),'kinds',len(C))
for key,n in C.most_common(60):print(n,key,ex[key][0],'|',ex[key][2],'=>',ex[key][3])
