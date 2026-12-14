# Serve /home/claude/site to Playwright from disk (no web server): every request to http://ck.test/ is answered from the folder.
import mimetypes,os
from urllib.parse import urlparse,unquote
import os
ROOT=os.environ.get('CKROOT','/home/claude/cobrakind')
BASE='http://ck.test/index.html'
import json
LIVEF={f['path'] for f in json.load(open('/home/claude/files.json'))}
MISS=[]
def serve(route):
    u=urlparse(route.request.url)
    if u.hostname!='ck.test':
        return route.abort()
    p=os.path.join(ROOT,unquote(u.path.lstrip('/')) or 'index.html')
    if os.path.isfile(p):
        ct=mimetypes.guess_type(p)[0] or 'application/octet-stream'
        if p.endswith('.json'):ct='application/json'
        route.fulfill(status=200,body=open(p,'rb').read(),headers={'content-type':ct})
    else:
        rel=unquote(u.path.lstrip('/'))
        if rel not in LIVEF:MISS.append(rel)
        route.fulfill(status=404,body=b'not found')
def page(browser,phone=False,light=False,extra_init=''):
    ctx=browser.new_context(viewport={'width':390,'height':844} if phone else {'width':1280,'height':900},is_mobile=phone,has_touch=phone,device_scale_factor=2 if phone else 1)
    ctx.route('**/*',serve)
    init=("try{localStorage.setItem('ck.theme','light')}catch(e){}" if light else "try{localStorage.setItem('ck.theme','dark')}catch(e){}")+("" if "ck-onb" in extra_init else "try{localStorage.setItem('ck-onb','skip')}catch(e){}")+extra_init
    ctx.add_init_script(init)
    pg=ctx.new_page()
    errs=[]
    pg.on('pageerror',lambda e:errs.append('PAGEERR '+str(e)[:300]))
    pg.on('console',lambda m:errs.append('CONSOLE '+m.text[:300]) if m.type=='error' and 'status of 404' not in m.text else None)
    return ctx,pg,errs
def go(pg,h,wait=900):
    pg.evaluate("h=>{location.hash=h}",h)
    pg.wait_for_timeout(wait)
