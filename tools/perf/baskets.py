# The Baskets page with a collection that touches every market, on a slow phone (4x slower CPU, ordinary mobile connection):
# python3 tools/perf/baskets.py [index.html to test]. Times are from the tap: header seen, own baskets filled in, first and last shelf of Explore
exec(open('/home/claude/cobrakind/tools/audit/buttons.py').read().split('out={}')[0])
import sys,json,threading,http.server,functools,io
from PIL import Image
_o=io.BytesIO();Image.new('RGB',(180,240),(120,130,150)).save(_o,'JPEG');JP=_o.getvalue()
FILE=sys.argv[1] if len(sys.argv)>1 else ''
REFS=['g:snes:431','g:nes:264','g:ps5:3','pm:4445','car:acura-integra','fk:1306','fx:1','pkmn:base1-4','pkse:739092','mtse:723300','mtg:lea:1','phn:acer-iconia-talk-s','lgs:700.1-1','lgf:fig-000001','cn:liberty-cap-large-cent-1793','bu:american-silver-eagle-1986','ot:yugioh-57145','hh:tgoldeye','arc:88games']
SEED="localStorage.setItem('ck-colls',JSON.stringify("+json.dumps([{'id':'mystuff','all':True,'name':'All my stuff','side':'have','vis':'private','created':1,'items':[{'k':'k%d'%i,'ref':r,'cond':1,'ed':0,'ts':1} for i,r in enumerate(REFS)]},
 {'id':'b1','name':'Mixed lot','side':'have','vis':'sale','created':2,'sale':{'pieces':False,'price':500},'items':[{'k':'q%d'%i,'ref':r,'cond':1,'ed':0,'ts':1} for i,r in enumerate(REFS[:6])]}])+"));"
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
    def do_GET(s):
        if FILE and s.path.startswith('/index.html'):
            b=open(FILE,'rb').read();s.send_response(200);s.send_header('Content-Type','text/html');s.send_header('Content-Length',str(len(b)));s.end_headers();s.wfile.write(b);return
        super().do_GET()
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory='/home/claude/cobrakind'));threading.Thread(target=srv.serve_forever,daemon=True).start();U=f'http://127.0.0.1:{srv.server_port}/index.html'
JS="""()=>new Promise(d=>{const L=[],R={};new PerformanceObserver(l=>l.getEntries().forEach(e=>L.push(Math.round(e.duration)))).observe({type:'longtask'});const t=performance.now(),q=(k,s)=>{if(!(k in R)&&document.querySelector(s))R[k]=Math.round(performance.now()-t)};
 let n=0,last=0,sh=0;const f=()=>{q('header','#app .bkhero');q('own',"#app .bkw2:not(.bkwait) .bka2n");q('explore','#bkex .bkexm');const c=document.querySelectorAll('#app *').length;if(c!==n){n=c;last=performance.now()}
 if((R.explore&&R.own&&performance.now()-last>1500)||performance.now()-t>40000){R.nodes=n;R.freeze=L.sort((a,b)=>b-a).slice(0,5);R.settled=Math.round(last-t);d(R)}else setTimeout(f,30)};location.hash='baskets';f()})"""
with sync_playwright() as pw:
    br=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx=br.new_context(viewport={'width':390,'height':844},is_mobile=True,has_touch=True);ctx.add_init_script("localStorage.setItem('ck-onb','1');"+INIT+";if(!sessionStorage.s){"+SEED+"sessionStorage.s=1}")
    for name in('first time','after a restart'):
        pg=ctx.new_page();E=[];pg.on('pageerror',lambda e:E.append(str(e)[:200]))
        pg.route('**/*',lambda r:r.continue_() if '127.0.0.1' in r.request.url else r.fulfill(status=200,content_type='image/jpeg',body=JP) if r.request.resource_type=='image' else r.abort())
        c=ctx.new_cdp_session(pg);c.send('Network.enable');c.send('Network.emulateNetworkConditions',{'offline':False,'latency':60,'downloadThroughput':2.5e6,'uploadThroughput':1e6})
        pg.goto(U+'#home');pg.wait_for_timeout(9000);c.send('Emulation.setCPUThrottlingRate',{'rate':4});print(name.ljust(16),pg.evaluate(JS),E or '',flush=True)
        pass
        pg.close()
