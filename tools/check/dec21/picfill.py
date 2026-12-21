# Dec 21 (JD: "go through all image boxes and make sure we are using them correctly"): crawl the app with real-looking stand-in
# pictures (every missing testimg/ picture is answered with a plain picture of that market's usual shape) and, for every picture
# drawn on screen, find the box it sits in (up to the first parent that also holds words) and report pictures that fill neither
# the box's width nor its height (a small picture floating in a big box). Usage: python3 picfill.py [routes]  env PH=0 for desktop
import sys,os,json,time,io
sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet')
import harness
from harness import *
from playwright.sync_api import sync_playwright
from PIL import Image,ImageDraw
from urllib.parse import urlparse,unquote
SEED=open('/home/claude/cobrakind/tools/check/chat/flow_shots.py').read().split('SEED=r"""')[1].split('"""')[0]
now=int(time.time()*1000)
it=lambda ref,t,sub,v:{'ref':ref,'t':t,'sub':sub,'cond':'Excellent','v':v}
trades=[{'id':501,'dir':'in','status':'pending','with':{'n':'Jess K.'},'give':[it('pm:20','The Addams Family','Bally 1992',55)],'get':[it('pm:829','Fathom','Bally 1981',1670),it('g:snes:1674','Super Mario World','SNES 1991',60)],'cash':0,'ts':now,'post':{'side':'sell','href':'#pm-20'},'thread':[],'hist':[]},{'id':502,'dir':'out','status':'pending','with':{'n':'Sam P.'},'give':[it('pkmn:ex10-102','Card','EX',20),it('g:atari2600:60','Atari game','2600',15)],'get':[it('g:snes:431','SNES game','SNES',40)],'cash':0,'ts':now,'post':{'side':'sell','href':'#g-snes-431'},'thread':[],'hist':[]}]
posts=[{'id':now-1,'side':'bid','title':'Twilight Zone','price':9000,'cat':'pinball','href':'#pm-2684','days':'30 days','ts':now}]
watch=[{'ref':r,'c':1,'e':0,'at':now-k*1000,'t':''} for k,r in enumerate(['pm:1062','pm:829','g:snes:1674','g:nes:334','pkmn:ex10-102'])]
INIT="Object.defineProperty(window,'CK_IMG',{value:{base:'http://ck.test/testimg'},writable:false,configurable:false});try{localStorage.removeItem('ck-imgp');localStorage.setItem('ck-trades',%s);localStorage.setItem('ck-posts',%s);localStorage.setItem('ck-watch',%s)}catch(e){}"%tuple(json.dumps(json.dumps(x)) for x in (trades,posts,watch))
SH={'pinball':(560,640),'games':(500,700),'pokemon':(600,837),'mtg':(600,837),'magic':(600,837),'arcade':(420,720),'cars':(800,500),'atari2600':(500,700),'funko':(500,600)}
CACHE={}
def pic(path):
    parts=path.split('/');fold=parts[2] if parts[1]=='thumbs' else parts[1]
    w,h=(380,760) if path.endswith('-cab.webp') else SH.get(fold,(600,600))
    if (w,h) not in CACHE:
        im=Image.new('RGB',(w,h),(200,60,40));d=ImageDraw.Draw(im);d.rectangle([8,8,w-9,h-9],outline=(250,220,90),width=10);d.line([0,0,w,h],fill=(40,90,200),width=12)
        b=io.BytesIO();im.save(b,'WEBP',quality=60);CACHE[(w,h)]=b.getvalue()
    return CACHE[(w,h)]
def serve(route):
    u=urlparse(route.request.url);p=unquote(u.path)
    if u.hostname=='ck.test' and p.startswith('/testimg/') and p.endswith('.webp'):
        return route.fulfill(status=200,body=pic(p),headers={'content-type':'image/webp'})
    return harness.serve(route)
MEAS=r"""()=>{const out=[];const vh=innerHeight;
 const words=(e,skip)=>{for(const n of e.childNodes){if(n===skip)continue;if(n.nodeType===3){if(n.textContent.trim())return true}else if(n.nodeType===1){const c=n;if(c.matches('[role=img],.hasdrw,img,svg,.drwov,.rimg')||c.closest('[role=img]'))continue;if(!c.getClientRects().length)continue;const cs=getComputedStyle(c);if(cs.visibility==='hidden'||+cs.opacity===0)continue;if(words(c,null))return true}}return false};
 for(const im of document.querySelectorAll('#app img, .modal img, .dsbg img')){if(!im.complete||!im.naturalWidth||!im.getClientRects().length)continue;if(im.closest('.ckunder,.ckpushl,.ulapp,header,.tabbar,#tabbar'))continue;
  const cs=getComputedStyle(im);if(cs.visibility==='hidden'||+cs.opacity===0)continue;const r=im.getBoundingClientRect();if(r.bottom<0||r.top>vh*3||r.width<8)continue;
  let pw=r.width,ph=r.height;const nr=im.naturalWidth/im.naturalHeight;if(cs.objectFit==='contain'){if(r.width/r.height>nr)pw=r.height*nr;else ph=r.width/nr}
  /* the box: climb while the parent has no words of its own */
  let f=im,up=im.parentElement,k=0;while(up&&k<8&&up.id!=='app'&&!words(up,f)){f=up;up=up.parentElement;k++}
  const fr=f.getBoundingClientRect();if(fr.width*fr.height<2500)continue;
  const fw=pw/fr.width,fh=ph/fr.height;
  out.push({h:location.hash,box:(f.className&&f.className.baseVal===undefined?String(f.className):f.tagName).split(' ').slice(0,3).join('.'),path:[...(function*(){let e=im;for(let i=0;i<4&&e;i++){yield (e.className&&typeof e.className==='string'?e.tagName.toLowerCase()+'.'+e.className.split(' ')[0]:e.tagName.toLowerCase());e=e.parentElement}})()].join('<'),
   pic:[Math.round(pw),Math.round(ph)],fr:[Math.round(fr.width),Math.round(fr.height)],fill:[+(fw).toFixed(2),+(fh).toFixed(2)],src:(im.getAttribute('src')||'').replace('http://ck.test/','').slice(0,50)})}
 return out}"""
ROUTES=sys.argv[1:] or ['#home','#markets','#aggregator','#m-aggregator','#games','#p-snes','#g-snes-1674','#g-snes-431','#pinball','#pm-829','#pm-2684','#pokemon','#pkmn-ex10-102','#mtg','#arcade','#funko','#cars','#trade-501','#trade-502',
 '#watchlist','#baskets','#basket-mystuff','#basket-b1','#collections','#messages','#messages-105','#me-posts','#me-deals','#m-items','#search']
PH=os.environ.get('PH','1')=='1'
res=[]
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(b,PH,False,SEED+';'+INIT);ctx.unroute('**/*');ctx.route('**/*',serve)
    pg.goto(BASE+'#home');pg.wait_for_timeout(1500)
    for r in ROUTES:
        go(pg,r,2200);pg.evaluate("()=>document.querySelectorAll('img[loading=lazy]').forEach(i=>i.loading='eager')");pg.wait_for_timeout(700)
        for y in (0,1):
            if y:pg.evaluate("()=>{const s=document.querySelector('#app .pfh .pfscroll');scrollTo(0,innerHeight*.9);if(s)s.scrollTop+=innerHeight*.8}");pg.wait_for_timeout(900)
            for m in pg.evaluate(MEAS):
                m['route']=r;res.append(m)
    ctx.close();b.close()
seen={};bad=[]
for m in res:
    k=(m['route'].split('-')[0],m['path'],m['box'])
    if k in seen:continue
    seen[k]=m
    small=m['fill'][0]<0.85 and m['fill'][1]<0.85
    print(('SMALL ' if small else 'ok    ')+f"{m['route']:<18} {m['path']:<55} box={m['box']:<28} pic={m['pic']} box={m['fr']} fill={m['fill']} {m['src']}")
    if small:bad.append(m)
print('SMALL',len(bad),'of',len(seen))
json.dump(res,open('/tmp/bk/picfill.json','w'))
