# Put the heart logo (Step 1: soft V, B tail, right side in one step) into the app: ckmark (vars) + favicon (dark literals)
import sys, re, copy, urllib.parse; sys.path.insert(0,'/home/claude/work/logo'); import vheart as V
V.SHIFT=1.3
SENT={'sn':'#000101','a':'#000102','ad':'#000103','b':'#000104','bd':'#000105'}
V.SHIP['dark']=dict(V.SHIP['dark'],**SENT)
svg=V.logo('dark',bg=False,v=2.6,hw=2.5)
inner=svg[svg.index('>')+1:svg.rindex('</svg>')]
vb=re.search(r'viewBox="([^"]+)"',svg).group(1)
VARS={'#000101':'var(--lgsn)','#000102':'var(--lga)','#000103':'var(--lgad)','#000104':'var(--lgb)','#000105':'var(--lgbd)','#06262E':'var(--lgeye)','#4F5A66':'var(--lggl)'}
DARK={'#000101':'#14897A','#000102':'#F5B82E','#000103':'#665328','#000104':'#67E8F9','#000105':'#306575','#06262E':'#06262E','#4F5A66':'#4F5A66'}
def ids(s,p):
    for i in ('top','tl','fr'): s=s.replace(f'id="{i}"',f'id="{p}{i}"').replace(f'url(#{i})',f'url(#{p}{i})')
    return s
app=inner
for k,v in VARS.items(): app=app.replace(k,v)
app=ids(app,'ckl')
assert not re.search(r'#0001',app)
fav=inner
for k,v in DARK.items(): fav=fav.replace(k,v)
fav=ids(fav,'f')
favsvg=(f"<svg xmlns='http://www.w3.org/2000/svg' width='64' height='64' viewBox='0 0 64 64'><rect width='64' height='64' rx='12' fill='#0F1626'/>"
        f"<svg x='2' y='2' width='60' height='60' viewBox='{vb}'>{fav.replace(chr(34),chr(39))}</svg></svg>")
favuri='data:image/svg+xml,'+favsvg.replace('%','%25').replace('#','%23').replace('<','%3C').replace('>','%3E')
p='/home/claude/cobrakind/index.html'; s=open(p).read()
i=s.index('<svg class="ckmark"'); j=s.index('</svg>',i)+6
head=s[i:s.index('>',i)+1]; head=re.sub(r'viewBox="[^"]+"',f'viewBox="{vb}"',head)
s=s[:i]+head+app+'</svg>'+s[j:]
k=s.index('rel="icon"'); h0=s.index('href="',k)+6; h1=s.index('"',h0)
s=s[:h0]+favuri+s[h1:]
n=s.count('--lgsn:#1A7F96'); m=s.count('--lgsn:#74BDD4'); print('root vars',n,m)
s=s.replace('--lgsn:#1A7F96','--lgsn:#14897A').replace('--lgsn:#74BDD4','--lgsn:#79BBE7')
open(p,'w').write(s); print('ok',vb,len(app),len(favuri))
