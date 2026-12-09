"""Logo concept (Dec 9, pass 5): solid cobra curled into a C behind our two-sided bar block, showing between the bars;
hood and head rise above the block, head pointing right and tipped slightly forward. Our own drawing."""
import sys, math, asyncio
sys.path.insert(0, '/home/claude/cobrakind/brand/cobra18')
import gen18 as G
from playwright.async_api import async_playwright

def cobra(T, v):
    # body: the C, from the tail at the bottom right, round the bottom and up the left side, ending under the hood
    S = G.cr(v['pts'], 30); n = len(S)
    W = [(.5 + (v['w'] - .5) * min(1, (i / (n - 1)) / .3) ** .75) * (1 - .49 * min(1, max(0, (i / (n - 1) - .72) / .28)) ** 1.2) for i in range(n)]
    body = f'<path d="{G.ribbon(S, W)}" fill="{T["sn"]}"/>'
    # hood and head as one drawn shape (upright hood, head bent over to the right), set on the end of the body
    hh = ('M-2.4 5 L-2.4 .6 C-5.8 -3.8 -6.6 -11.6 -5 -16.8 C-3.8 -20.8 -2.2 -24.2 1.2 -26.2 C5.2 -28.4 10.6 -26.8 12.9 -23.6 '
          'C14 -22 13.4 -20.2 11.6 -19.7 C8.8 -19.1 6.4 -19.5 4.4 -18.9 C6.2 -14.8 6.8 -9 5.2 -4.8 C4.3 -2.4 3.2 -.6 2.4 .6 L2.4 5 Z')
    (x1, y1), (x2, y2) = S[-3], S[-1]
    up = math.degrees(math.atan2(y2 - y1, x2 - x1)) + 90
    hood = (f'<g transform="translate({x2:.2f} {y2:.2f}) rotate({up + v["lean"]:.1f}) scale({v["hs"]})"><path d="{hh}" fill="{T["sn"]}"/>'
            f'<ellipse cx="6.6" cy="-24" rx="1.05" ry=".95" fill="{T["bg"]}"/></g>')
    return body + hood

V = dict(pts=[(59, 60.2), (49, 65.4), (34, 67), (21.4, 64.4), (13.4, 56), (10.4, 43), (10.6, 28), (11.8, 15), (13, 6)],
         w=5.4, lean=0, hs=1.14)

def svg(T, w=300, vb='-2 -30 70 106'):
    x, y, W_, H = map(float, vb.split())
    return f'<svg viewBox="{vb}" width="{w}" height="{w * H / W_:.0f}" xmlns="http://www.w3.org/2000/svg">{cobra(T, V)}{G.bars(T)}</svg>'

if __name__ == '__main__':
    row = ''.join(f'<div class="t" style="background:{G.TH[t]["bg"]}">{svg(G.TH[t])}<div class="sm" style="background:{G.TH[t]["bg"]}">{svg(G.TH[t], 44)}</div></div>' for t in ('dark', 'light'))
    html = f'''<!doctype html><meta charset="utf-8"><style>body{{margin:0;padding:22px;background:#1b1f27;color:#E8E6E1;font:600 15px Inter,system-ui,sans-serif}}h1{{font-size:22px;margin:0 0 12px}}
    .r{{display:flex;gap:16px}}.t{{border-radius:14px;padding:16px;position:relative;width:332px;height:430px;display:flex;align-items:center;justify-content:center}}.sm{{position:absolute;right:10px;bottom:10px;padding:6px;border-radius:8px;box-shadow:0 0 0 1px rgba(128,128,128,.4)}}</style>
    <h1>Cobra C behind the market block</h1><div class="r">{row}</div>'''
    open(sys.argv[1], 'w').write(html)
    async def shot():
        async with async_playwright() as p:
            b = await p.chromium.launch(); pg = await b.new_page(viewport={'width': 760, 'height': 500}, device_scale_factor=2)
            await pg.goto('file://' + sys.argv[1]); await pg.wait_for_timeout(300); await pg.screenshot(path=sys.argv[2], full_page=True); await b.close()
    asyncio.run(shot())
