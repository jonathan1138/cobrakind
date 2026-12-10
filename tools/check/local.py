# Run a repo check script with http://localhost:8765 answered from the repo folder inside the browser (no server process).
# usage (from the repo root): python3 tools/check/local.py tools/check/err.py   (same for err_light.py, jump.py)
import sys,os,mimetypes,runpy
from urllib.parse import urlparse,unquote
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),'..','..'))
import playwright.async_api as pa
from playwright._impl._browser import Browser as _B
async def serve(route,request=None):
    u=urlparse(route.request.url)
    if u.hostname not in('localhost','127.0.0.1') or u.port!=8765:
        return await route.abort()
    p=os.path.join(ROOT,unquote(u.path.lstrip('/')) or 'index.html')
    if os.path.isdir(p):p=os.path.join(p,'index.html')
    if os.path.isfile(p):
        ct='application/json' if p.endswith('.json') else (mimetypes.guess_type(p)[0] or 'application/octet-stream')
        await route.fulfill(status=200,body=open(p,'rb').read(),headers={'content-type':ct})
    else: await route.fulfill(status=404,body=b'not found')
orig=_B.new_context
async def new_context(self,*a,**k):
    c=await orig(self,*a,**k);await c.route('**/*',serve);return c
_B.new_context=new_context
sys.argv=sys.argv[1:]
runpy.run_path(sys.argv[0],run_name='__main__')
