# Serve Google Fonts locally in tests (the sandbox can't reach fonts.googleapis.com), honouring the families and weights asked for,
# so screenshots show the fonts a real phone gets. Needs: cd /tmp/fonts && npm i @fontsource/inter @fontsource/space-grotesk
import base64,os,re,urllib.parse
FD='/tmp/fonts/node_modules/@fontsource'
def _css(url):
    q=urllib.parse.urlparse(url).query;out=[]
    for fam in urllib.parse.parse_qs(q).get('family',[]):
        name,_,ws=fam.partition(':');ws=ws.split('@')[-1].split(';') if ws else ['400']
        slug=name.strip().lower().replace('+','-').replace(' ','-')
        for w in ws:
            f=f'{FD}/{slug}/files/{slug}-latin-{w}-normal.woff2'
            if os.path.exists(f):
                b=base64.b64encode(open(f,'rb').read()).decode()
                out.append("@font-face{font-family:'%s';font-style:normal;font-weight:%s;font-display:swap;src:url(data:font/woff2;base64,%s) format('woff2')}"%(name.replace('+',' '),w,b))
    return '\n'.join(out)
def use(ctx_or_page):
    ctx_or_page.route('https://fonts.googleapis.com/**',lambda r:r.fulfill(status=200,content_type='text/css',body=_css(r.request.url)))
    ctx_or_page.route('https://fonts.gstatic.com/**',lambda r:r.fulfill(status=404,body=''))
