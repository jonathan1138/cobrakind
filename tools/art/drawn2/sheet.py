import json, base64, asyncio, sys
from PIL import Image
from playwright.async_api import async_playwright
D = '/home/claude/work/drawn2/'
F = '/home/claude/work/fonts/'
items = json.load(open(D + 'items.json')); lay = json.load(open(D + 'lay.json'))
which = sys.argv[1] if len(sys.argv) > 1 else 'all'
if which == 'games': items = [i for i in items if i['kind'] == 'game']
if which == 'pin': items = [i for i in items if i['kind'] == 'pin']
def b64(p, mime): return f'data:{mime};base64,' + base64.b64encode(open(p, 'rb').read()).decode()
def thumb(p):
    im = Image.open(p).convert('RGB'); im.thumbnail((480, 480)); import io; b = io.BytesIO(); im.save(b, 'JPEG', quality=86)
    return 'data:image/jpeg;base64,' + base64.b64encode(b.getvalue()).decode()
fonts = ''.join(f"@font-face{{font-family:'{n}';font-weight:{w};src:url({b64(F + p, 'font/woff2')})}}" for n, w, p in [
    ('Space Grotesk', 700, 'fontsource-space-grotesk-5.3.1/package/files/space-grotesk-latin-700-normal.woff2'),
    ('Inter', 700, 'fontsource-inter-5.3.1/package/files/inter-latin-700-normal.woff2'),
    ('Inter', 800, 'fontsource-inter-5.3.1/package/files/inter-latin-800-normal.woff2')])
cards = []
for it in items:
    name = it['t'] + ' · ' + (it.get('pname') or it.get('mf')) + (f" · {it['y']}" if it.get('y') else '')
    cards.append(f'''<div class="card"><h3>{name}</h3><div class="row">
      <figure><img src="{thumb(D + it['src'])}"><figcaption>Real</figcaption></figure>
      <figure><img src="{thumb(D + 'cur/' + it['id'] + '.png')}"><figcaption>Drawn now</figcaption></figure>
      <figure class="new" data-id="{it['id']}"></figure></div></div>''')
html = f'''<!doctype html><meta charset="utf-8"><style>{fonts}
body{{margin:0;background:#0F1420;color:#E8E6E1;font-family:Inter,sans-serif;padding:24px}}
h1{{font:700 26px 'Space Grotesk';margin:0 0 4px}} p.l{{margin:0 0 18px;color:#9AA0AC;font-size:14px}}
.grid{{display:grid;grid-template-columns:1fr 1fr;gap:16px}}
.card{{background:#161D2C;border:1px solid #263047;border-radius:12px;padding:12px 14px}}
.card h3{{margin:0 0 10px;font:700 14px Inter}}
.row{{display:grid;grid-template-columns:1fr 1fr 1fr;gap:10px;align-items:end}}
figure{{margin:0;display:flex;flex-direction:column;align-items:center;gap:6px}}
figure img,figure svg{{max-width:100%;height:auto;max-height:230px;width:auto;display:block;border-radius:4px}}
figcaption{{font-size:12px;color:#9AA0AC}} figure.new figcaption{{color:#4ADE80;font-weight:700}}
</style><h1>Drawn: real vs now vs new</h1><p class="l">New = the item's own box or backglass form, real title, publisher and year, and the real picture's colours placed where they sit. No artwork is copied.</p>
<div class="grid">{''.join(cards)}</div>
<script>{open(D + 'draw2.js').read()}
const I={json.dumps({i['id']: i for i in items})},L={json.dumps(lay)};
document.querySelectorAll('figure.new').forEach(f=>{{const it=I[f.dataset.id];f.innerHTML=(it.kind==='game'?DRAWN2.box(it,L[it.id]):DRAWN2.pin(it,L[it.id]))+'<figcaption>New drawn</figcaption>'}});</script>'''
open(D + f'sheet-{which}.html', 'w').write(html)
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={'width': 1280, 'height': 900}, device_scale_factor=1.5)
        errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto('file://' + D + f'sheet-{which}.html'); await pg.wait_for_timeout(1200)
        await pg.screenshot(path=D + f'sheet-{which}.png', full_page=True); print('errs', errs); await b.close()
asyncio.run(main())
