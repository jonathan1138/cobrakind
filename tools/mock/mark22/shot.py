import re
from playwright.sync_api import sync_playwright
from PIL import Image
m=open('/tmp/ckmark.svg').read()
body=re.search(r'<path d="[^"]{10000,}" fill="var\(--lgsn\)"/>',m).group(0)
B=m.replace(body,'')
C=m.replace('</defs>','<clipPath id="cklout"><path clip-rule="evenodd" d="M-50 -50H150V150H-50Z M5.2 6.6H58.8V56.4H5.2Z"/></clipPath></defs>').replace(body,'<g clip-path="url(#cklout)">'+body+'</g>')
V=[('As now',m),('No hidden body (head + tail only)',B),('Body only outside the board',C)]
def sz(svg,n):return svg.replace('width="30" height="30"',f'width="{n}" height="{n}"')
DARK=':root{--lgln:#AEB6BF;--lga:#F5B82E;--lgad:#665328;--lgb:#67E8F9;--lgbd:#306575;--lgsn:#14897A;--lgeye:#06262E;--lggl:#4F5A66;--bg:#0e1524;--fg:#e8edf7;--c:rgba(255,255,255,.07)}'
LIGHT=':root{--lgln:#000000;--lga:#EE8D43;--lgad:#60391C;--lgb:#4CB2CE;--lgbd:#1F4753;--lgsn:#79BBE7;--lgeye:#C5E5ED;--lggl:#9DA8B4;--bg:#0a0a0c;--fg:#e8edf7;--c:rgba(255,255,255,.07)}html{filter:invert(1) hue-rotate(180deg)}'
out=[]
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for k,vars_ in enumerate((DARK,LIGHT)):
        cells=''.join(f'<div class="c">{sz(s,180)}<div class="sm"><span class="ci">{sz(s,38)}</span><span class="ci big">{sz(s,48)}</span></div><p>{n}</p></div>' for n,s in V)
        html=f'<html><head><style>{vars_} body{{margin:0;background:var(--bg);color:var(--fg);font:15px Inter,sans-serif;display:flex;gap:40px;padding:30px}} .c{{text-align:center}} .sm{{display:flex;gap:16px;justify-content:center;margin-top:10px}} .ci{{display:grid;place-items:center;width:56px;height:56px;border-radius:50%;background:var(--c)}} .ci.big{{width:72px;height:72px}}</style></head><body>{cells}</body></html>'
        pg=b.new_page(viewport={'width':900,'height':380},device_scale_factor=2);pg.set_content(html);pg.wait_for_timeout(300)
        p=f'/tmp/ks/mk22_{k}.png';pg.screenshot(path=p);out.append(p);pg.close()
    b.close()
I=[Image.open(p) for p in out];w,h=I[0].size;S=Image.new('RGB',(w,h*2+10),'white')
for i,im in enumerate(I):S.paste(im,(0,i*(h+10)))
S.resize((w//2,(h*2+10)//2)).save('tools/mock/mark22/mock.png');print(S.size)
