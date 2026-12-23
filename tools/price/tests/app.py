# The wired app: same price as the stored files in every market, the label, and the blend with finished deals.
# CKROOT=<repo> python3 tools/price/tests/app.py [shots folder]      (index.html must be wired)
import os,sys,json,subprocess
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),'..','..','..'));os.environ['CKROOT']=ROOT
sys.path.insert(0,ROOT+'/tools/check/l2sheet')
from harness import *
from playwright.sync_api import sync_playwright
SH=sys.argv[1] if len(sys.argv)>1 else ''
F=[]
def ok(c,m):
    if not c:F.append(m);print('FAIL',m)
Z=ROOT+'/zz_price.html'
open(Z,'w').write(open(ROOT+'/index.html').read().replace('<script>\n{','<script>\n{window.__ckEval=s=>eval(s);',1))
S=json.loads(subprocess.run(['node','-e','''const C=require("./tools/price/catalog"),B=require("./tools/price/build"),o={};
const tcg=/CARDREF='market'/.test(require("fs").readFileSync("index.html","utf8"));
C.markets.forEach(m=>{let I=C.items(m);if(m==="magic")I=I.filter(x=>x.where==="ktk");if(m==="tcg")I=I.filter(x=>/^lorcana/.test(x.id));if(tcg)I=I.filter(x=>!x.raw);const k=Math.max(1,Math.floor(I.length/60)),H=(C.anchors().A).filter(a=>a.m===m).map(a=>a.id),W=I.filter((x,i)=>i%k===0||H.includes(x.id));o[m]=W.map(x=>[x.id,B.price(m,x)])});
process.stdout.write(JSON.stringify(o))'''],cwd=ROOT,capture_output=True,text=True,check=True).stdout)
JS='''async S=>{const E=window.__ckEval,bad=[];let n=0;const load=E('load'),near=(a,b)=>Math.abs(a-b)<=Math.max(.011,b*.0051);
 const chk=(m,id,v,w,min)=>{n++;if(!near(v,Math.max(min||0,w)))bad.push([m,id,v,w])};
 const GM={};for(const [id,w] of S.games){const k=id.lastIndexOf('-'),key=id.slice(0,k),i=+id.slice(k+1);const D=GM[key]||(GM[key]=await load('data/p/'+key+'.json'));const g=D.games[i];E('market')(E('PK')[key],i,g,0);chk('games',id,g._f,w)}
 for(const [id,w] of S.hw){const k=id.lastIndexOf('-');chk('hw',id,E('hwFair')(E('PK')[id.slice(0,k)],+id.slice(k+1)),w)}
 const PB=await load('data/pinball.json');for(const [id,w] of S.pinball){const m=PB.find(x=>x.i===id);E('pinMarket')(m,2,0);chk('pinball',id,m._f,w)}
 const A=await E('arcData')();for(const [id,w] of S.arcade)chk('arcade',id,E('arcFair')(A.byK.get(id),0),w);
 const H=await E('hhData')();for(const [id,w] of S.handheld)chk('handheld',id,E('hhFair')(H.byK.get(id)),w);
 const P=await E('pnData')();for(const [id,w] of S.phones)chk('phones',id,E('pnFair')(P.byId.get(id),0),w);
 const FK=await load('data/funko.json');for(const [id,w] of S.funko)chk('funko',id,E('fkFair')(FK.find(x=>x.i===id)),w);
 const FX=await E('fxData')();for(const [id,w] of S.funko_more)chk('funko_more',id,E('fxFair')(FX.find(x=>x.i===id)),w);
 const K=await E('pkmnData')();for(const [id,w] of S.pokemon)chk('pokemon',id,E('pkmnFair')(K.byId.get(id),0),w,1);
 for(const [id,w] of S.sealed){const [m,i]=id.split(':');const D=await E('tcSealed')(m);chk('sealed',id,E('tcseFair')(D.byId.get(i)),w,3)}
 for(const [id,w] of S.magic){const [c,k,f]=id.split(':');const x=await E('mtgCard')(c,k);if(f||(window.__ckEval("CARDREF")==='market'&&(x.u||x.uf||x.ue||x.e.p.some(q=>q.u))))continue;chk('magic',id,E('mtgFair')(x,0),w,1)}
 for(const [id,w] of S.tcg){const k=id.indexOf('-'),[i,j]=id.slice(k+1).split(':');chk('tcg',id,E('otFair')(await E('otItem')(id.slice(0,k),i),+(j||0)),w,0)}
 const L=await E('lgData')(),X=await E('lgFigs')();for(const [id,w] of S.lego)chk('lego',id,E('lgFair')(L.byK.get(id)),w);for(const [id,w] of S.lego_figs)chk('lego_figs',id,E('lgFair')(X.byK.get(id)),w);
 const CA=await load('data/cars.json');let cn=0;for(const [id,w] of S.cars){const [s,d]=id.split(':'),e=CA.find(x=>x.s===s),M=E('carMarket')(e,+d,1),mult=+d<1990?1.15:1;cn++;n++;if(Math.abs(M.fair-w*mult)>Math.max(60,w*.02))bad.push(['cars',id,M.fair,w*mult])}
 return {n,bad:bad.slice(0,12),k:bad.length}}'''
def deal(i,href,cond,price,**k): return dict(id=i,role=k.get('role','buyer'),**{'with':dict(n='Dana K.',ini='DK',ac='#5B7A8C',st=4)},item=dict(t='x',href=href,cond=cond),price=price,step=k.get('step',4),thread=None,ts=1766000000000,doneTs=1766000000000,meet=None,rated=0)
SRC="()=>{const e=document.querySelector('.figs.f4 .rfsrc');return e?[e.textContent.trim(),e.parentElement.querySelector('.d').textContent.replace(/[^0-9]/g,'')|0,e.getClientRects().length]:null}"
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    ctx,pg,errs=page(b);pg.goto('http://ck.test/zz_price.html#home');pg.wait_for_timeout(1500)
    r=pg.evaluate(JS,S);print('app against stored files:',r['n'],'prices');ok(r['k']==0,f"app and file differ {r['k']}: {r['bad']}")
    ctx.close()
    PAGES=[('lgs-10179-1','Estimate'),('g-nes-46','Estimate'),('pm-20','Estimate'),('pkmn-base1-4','Estimate'),('hw-nes-0','Estimate'),('arc-pacman','Estimate'),('hh-simon','Estimate'),('phone-apple-iphone-x','Estimate'),('fk-20','Estimate'),('fxi-20','Estimate'),('car-ford-mustang','Estimate'),('lgf-fig-000001','Estimate'),('pkse-set-base1','Estimate'),('mtse-541235',None),('mtgc-m10-155',None)]
    base={}
    for phone,light in [(0,0),(1,0),(0,1),(1,1)]:
        ctx,pg,errs=page(b,bool(phone),bool(light));pg.goto(BASE+'#home');pg.wait_for_timeout(700)
        for h,want in (PAGES if (phone,light) in [(0,0),(1,0)] else PAGES[:2]):
            go(pg,'#'+h,1500);v=pg.evaluate(SRC);ok(v and v[2],f'{h}: no visible label phone={phone}: {v}')
            if v:
                if want:ok(v[0]==want,f'{h}: {v}')
                else:ok(v[0] in('Estimate','TCGplayer price'),f'{h}: {v}');print(' ',h,v)
                base[h]=v[1]
                o=pg.evaluate("()=>{const f=document.querySelector('.figs.f4'),r=f.getBoundingClientRect(),e=document.querySelector('.rfsrc').getBoundingClientRect();return [e.bottom<=r.bottom+1,document.documentElement.scrollWidth<=innerWidth+1]}");ok(all(o),f'{h} layout phone={phone} {o}')
            if SH and h in('lgs-10179-1','pkmn-base1-4'):pg.screenshot(path=f'{SH}/{h}-{"p" if phone else "d"}{"l" if light else "k"}.png')
        errs=[e for e in errs if 'ERR_FAILED' not in e];ok(not errs,f'errors {errs[:3]}');ctx.close()
    for ph in (False,True):
        ctx,pg,errs=page(b,ph,False);pg.goto(BASE+'#home');pg.wait_for_timeout(700);go(pg,'#lgs-10179-1',1500);H="()=>document.querySelector('.figs.f4').getBoundingClientRect().height"
        h1=pg.evaluate(H);pg.evaluate("()=>[...document.querySelectorAll('[data-mode=ratings]')].find(e=>e.getClientRects().length).click()");pg.wait_for_timeout(1200);h2=pg.evaluate(H);print('  info bar, market and reviews:',h1,h2);ok(abs(h1-h2)<=3,f'info bar height changes {h1} {h2} phone={ph}');ctx.close()
    # sales: 20 finished deals pull the price; other conditions, open deals and trades do not count
    D=[deal(i,'#lgs-10179-1','New, sealed',4000) for i in range(20)]+[deal(50,'#pkmn-base1-4','Unlimited, Near mint',1000),deal(60,'#hh-simon','Sealed',500),deal(61,'#hh-simon','Loose, working',900,step=2),deal(62,'#hh-simon','Loose, working',900,role='trade')]
    ctx,pg,errs=page(b,False,False,'try{localStorage.setItem("ck-deals",%s)}catch(e){}'%json.dumps(json.dumps(D)));pg.goto(BASE+'#home');pg.wait_for_timeout(700)
    go(pg,'#lgs-10179-1',1500);v=pg.evaluate(SRC);ok(v[0]=='Based on 20 Cobra Kind sales',str(v));ok(abs(v[1]-(4000*.8+base['lgs-10179-1']*.2))<=10,f'blend {v} from {base["lgs-10179-1"]}')
    if SH:pg.screenshot(path=SH+'/sales.png')
    go(pg,'#pkmn-base1-4',1500);v=pg.evaluate(SRC);ok(v[0]=='Based on 1 Cobra Kind sale' and abs(v[1]-(1000/6+base['pkmn-base1-4']*5/6))<=6,f'one sale {v} from {base["pkmn-base1-4"]}')
    go(pg,'#hh-simon',1500);v=pg.evaluate(SRC);ok(v[0]=='Estimate' and v[1]==base['hh-simon'],f'other condition, open deal, trade {v}')
    errs=[e for e in errs if 'ERR_FAILED' not in e];ok(not errs,f'errors {errs[:3]}');ctx.close()
    ctx,pg,errs=page(b,True,False,'try{localStorage.setItem("ck-deals",%s)}catch(e){}'%json.dumps(json.dumps(D)));pg.goto(BASE+'#home');pg.wait_for_timeout(700);go(pg,'#lgs-10179-1',1500)
    if SH:pg.screenshot(path=SH+'/sales-p.png')
    ok(pg.evaluate("()=>{const c=document.querySelector('.rfsrc'),r=c.getBoundingClientRect(),d=c.closest('.figs>div').getBoundingClientRect();return r.left>=d.left-6&&r.right<=d.right+6&&r.height<=24}"),'phone sales label: two lines in its column');ctx.close();b.close()
os.remove(Z)
print('FAILS',len(F))
