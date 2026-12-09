"""Logo concept (Dec 9, pass 3): our own cobra curled into a C. Bold flat style, belly band on the inside of the curve,
hood flaring behind a big wedge head that faces right. Drawn from scratch with the pass-2 parts (gen18)."""
import sys, math, asyncio
sys.path.insert(0, '/home/claude/cobrakind/brand/cobra18')
import gen18 as G
from playwright.async_api import async_playwright

C = dict(pts=[(50.5, 49.5), (45, 55.5), (35, 59), (23.5, 56.5), (14.5, 48.5), (10.5, 36.5), (12.5, 24), (19.5, 14.5), (29.5, 9), (39.5, 9.5)],
         w=5.2, hood=.9, h0=.7, inner=+1, hturn=8, hs=1.45, flip=1, hx=0, hy=0)

def snake(T, belly, v):
    S = G.cr(v['pts']); n = len(S); W = []
    for i in range(n):
        t = i / (n - 1); w = .6 + (v['w'] - .6) * min(1, t / .35) ** .8
        if t > v['h0']: w *= 1 + v['hood'] * math.sin(math.pi * min(1, (t - v['h0']) / (1 - v['h0'] + .06))) ** 1.3
        if t > .97: w *= 1 - (t - .97) * 6
        W.append(w)
    out = G.snake(T, belly, v)
    i0 = out.index('<path', out.index('</path>') if '</path>' in out else out.index('/>') + 2)
    body_end = out.index('/>') + 2; band_end = out.index('/>', body_end) + 2
    a, b = int(n * .26), int(n * .9)
    seg = S[a:b]; m = len(seg); WB = [W[a + k] * math.sin(math.pi * k / (m - 1)) ** .5 for k in range(m)]
    band = f'<path d="{G.ribbon(seg, WB, side=v["inner"], frac=(.12, .74))}" fill="{belly}"/>'
    return out[:body_end] + band + out[band_end:]

def svg(T, belly, v, w=300):
    return f'<svg viewBox="2 -2 68 66" width="{w}" height="{w * 66 / 68:.0f}" xmlns="http://www.w3.org/2000/svg">{snake(T, belly, v)}</svg>'

if __name__ == '__main__':
    secs = []
    for bn, bc in G.BELLY.items():
        row = ''.join(f'<div class="t" style="background:{G.TH[t]["bg"]}">{svg(G.TH[t], bc[t], C)}<div class="sm" style="background:{G.TH[t]["bg"]}">{svg(G.TH[t], bc[t], C, 44)}</div></div>' for t in ('dark', 'light'))
        secs.append(f'<section><h2>Cobra C, {bn} belly</h2><div class="r">{row}</div></section>')
    html = f'''<!doctype html><meta charset="utf-8"><style>body{{margin:0;padding:22px;background:#1b1f27;color:#E8E6E1;font:600 15px Inter,system-ui,sans-serif}}h1{{font-size:22px;margin:0 0 6px}}h2{{font-size:15px;margin:18px 0 8px}}
    .r{{display:flex;gap:16px}}.t{{border-radius:14px;padding:16px;position:relative;width:332px;height:340px;display:flex;align-items:center;justify-content:center}}.sm{{position:absolute;right:10px;bottom:10px;padding:6px;border-radius:8px;box-shadow:0 0 0 1px rgba(128,128,128,.4)}}</style>
    <h1>Logo pass 3: our cobra C</h1>{"".join(secs)}'''
    open(sys.argv[1], 'w').write(html)
    async def shot():
        async with async_playwright() as p:
            b = await p.chromium.launch(); pg = await b.new_page(viewport={'width': 760, 'height': 900}, device_scale_factor=2)
            await pg.goto('file://' + sys.argv[1]); await pg.wait_for_timeout(300); await pg.screenshot(path=sys.argv[2], full_page=True); await b.close()
    asyncio.run(shot())
