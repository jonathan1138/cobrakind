"""Logo concepts (Dec 9, pass 2): bold flat style. One heavy filled body with a tapering outline, a belly band in an accent colour
along the inside of the curve, a hood flare under a big wedge head that hooks down over the bars. Our own drawing and pose."""
import math, sys, asyncio
from playwright.async_api import async_playwright

TH = {'dark':  dict(bg='#0E1524', a='#4ADE80', b='#FB7185', ad='#22573F', bd='#6B3A4A', sn='#C7D0DC', eye='#0E1524', tg='#F43F5E'),
      'light': dict(bg='#E9EEF8', a='#16A34A', b='#D04E39', ad='#8FCFAF', bd='#E2AAA5', sn='#1E2A44', eye='#E9EEF8', tg='#E11D48')}
BELLY = {'gold': {'dark': '#F5B82E', 'light': '#E8901E'}, 'cream': {'dark': '#F3ECDD', 'light': '#F3ECDD'}}

def bars(T):
    o = ['<g transform="translate(0 -1.6)">']
    for y in (9, 19, 29, 39, 49):
        c = y + 3.7
        o.append(f'<g transform="rotate(-8 30.7 {c})"><rect x="5.7" y="{y}" width="25" height="7.4" rx="1.6" fill="{T["ad"]}"/><rect x="25.2" y="{y}" width="5.5" height="7.4" rx="1.6" fill="{T["a"]}"/><rect x="25.2" y="{y}" width="1.6" height="7.4" fill="{T["a"]}"/></g>'
                 f'<g transform="rotate(8 33.3 {c})"><rect x="33.3" y="{y}" width="25" height="7.4" rx="1.6" fill="{T["bd"]}"/><rect x="33.3" y="{y}" width="5.5" height="7.4" rx="1.6" fill="{T["b"]}"/><rect x="37.2" y="{y}" width="1.6" height="7.4" fill="{T["b"]}"/></g>')
    return ''.join(o) + '</g>'

def cr(pts, n=24):
    P = [pts[0]] + pts + [pts[-1]]; out = []
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = P[i - 1], P[i], P[i + 1], P[i + 2]
        for k in range(n):
            t = k / n
            out.append(tuple(.5 * (2 * p1[j] + (-p0[j] + p2[j]) * t + (2 * p0[j] - 5 * p1[j] + 4 * p2[j] - p3[j]) * t * t + (-p0[j] + 3 * p1[j] - 3 * p2[j] + p3[j]) * t ** 3) for j in (0, 1)))
    out.append(pts[-1]); return out

def ribbon(S, W, side=0, frac=(0, 1)):
    """filled outline around the centreline S with half-widths W; side=+1/-1 gives a band on one side only"""
    L, R = [], []
    for i, (x, y) in enumerate(S):
        a = S[max(0, i - 1)]; b = S[min(len(S) - 1, i + 1)]
        dx, dy = b[0] - a[0], b[1] - a[1]; d = math.hypot(dx, dy) or 1; nx, ny = -dy / d, dx / d
        w = W[i]
        if side == 0: L.append((x + nx * w, y + ny * w)); R.append((x - nx * w, y - ny * w))
        else:
            o1, o2 = side * w * frac[0], side * w * frac[1]
            L.append((x + nx * o1, y + ny * o1)); R.append((x + nx * o2, y + ny * o2))
    P = L + R[::-1]
    return 'M' + ' L'.join(f'{x:.2f} {y:.2f}' for x, y in P) + 'Z'

def snake(T, belly, v):
    S = cr(v['pts']); n = len(S)
    W = []
    for i in range(n):
        t = i / (n - 1)
        w = .6 + (v['w'] - .6) * min(1, t / .35) ** .8                       # tail to full girth
        if t > v['h0']: w *= 1 + v['hood'] * math.sin(math.pi * min(1, (t - v['h0']) / (1 - v['h0'] + .06))) ** 1.3   # hood flare
        if t > .97: w *= 1 - (t - .97) * 6                                    # into the head
        W.append(w)
    m0 = int(n * .30)
    body = f'<path d="{ribbon(S, W)}" fill="{T["sn"]}"/>'
    band = f'<path d="{ribbon(S[m0:], W[m0:], side=v["inner"], frac=(.18, .78))}" fill="{belly}"/>'
    # head at the end of the neck
    (x1, y1), (x2, y2) = S[-6], S[-1]
    ang = math.degrees(math.atan2(y2 - y1, x2 - x1)) + v['hturn']
    sc = v['hs']; f = v['flip']
    hd = (f'<path d="M-4 -5.2 C1.4 -7.6 8.4 -6.2 13.2 -2.4 C15 -1 15.5 .3 14.9 1.1 C13 2.6 8.2 3.4 4.2 4.1 C1.2 4.7 -1.8 5.5 -4 5.8 Z" fill="{T["sn"]}"/>'
          f'<path d="M2 1.3 C6 1.1 10.4 .9 14.6 .9" stroke="{belly}" stroke-width=".7" fill="none" stroke-linecap="round"/>'
          f'<path d="M3.6 -3.4 C5 -4.6 7.4 -4.6 8.6 -3.2 C7.2 -2.4 5.1 -2.3 3.6 -3.4 Z" fill="{T["eye"]}"/><circle cx="6.6" cy="-3.4" r=".55" fill="{T["sn"]}"/>'
          f'<path d="M3 -4.3 C5 -5.7 7.8 -5.7 9.6 -4" stroke="{T["eye"]}" stroke-width=".55" fill="none" stroke-linecap="round" opacity=".55"/>'
          f'<circle cx="12.6" cy="-1.6" r=".45" fill="{T["eye"]}"/>'
          f'<path d="M14.9 1 H17.8 M17.8 1 L19.2 -.2 M17.8 1 L19.2 2.2" stroke="{T["tg"]}" stroke-width=".7" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')
    head = f'<g transform="translate({x2 + v["hx"]:.2f} {y2 + v["hy"]:.2f}) rotate({ang:.1f}) scale({sc} {sc * f})">{hd}</g>'
    return body + band + head

V = {
 'D': dict(title='Bold: rears up behind the right side, hooks over the top', vb='-1 -12 72 77', pts=[(40, 63.5), (52, 62.5), (60.5, 56), (63.5, 44), (63.5, 28), (62.5, 14), (58.5, 4.5), (51.5, -2.5), (44.5, -4.2)],
           w=4.2, hood=.75, h0=.62, inner=-1, hturn=-40, hs=1.25, flip=-1, hx=0, hy=0),
 'E': dict(title='Bold: wraps under the bars, rears up the right, hooks over', vb='-1 -12 72 79', pts=[(3, 66), (16, 65.5), (34, 64), (52, 62.5), (60.5, 56), (63.5, 44), (63.5, 28), (62.5, 14), (58.5, 4.5), (51.5, -2.5), (44.5, -4.2)],
           w=4.4, hood=.7, h0=.7, inner=-1, hturn=-40, hs=1.25, flip=-1, hx=0, hy=0),
}

def svg(T, belly, v, w=300):
    x, y, W_, H = map(float, v['vb'].split())
    return f'<svg viewBox="{v["vb"]}" width="{w}" height="{w * H / W_:.0f}" xmlns="http://www.w3.org/2000/svg">{bars(T)}{snake(T, belly, v)}</svg>'

if __name__ == '__main__':
    secs = []
    for k, v in V.items():
        for bn, bc in BELLY.items():
            row = ''.join(f'<div class="t" style="background:{TH[t]["bg"]}">{svg(TH[t], bc[t], v)}<div class="sm" style="background:{TH[t]["bg"]}">{svg(TH[t], bc[t], v, 44)}</div></div>' for t in ('dark', 'light'))
            secs.append(f'<section><h2>{k}{"1" if bn=="gold" else "2"}. {v["title"]}, {bn} belly</h2><div class="r">{row}</div></section>')
    html = f'''<!doctype html><meta charset="utf-8"><style>body{{margin:0;padding:22px;background:#1b1f27;color:#E8E6E1;font:600 15px Inter,system-ui,sans-serif}}h1{{font-size:22px;margin:0 0 6px}}h2{{font-size:15px;margin:18px 0 8px}}
    .r{{display:flex;gap:16px}}.t{{border-radius:14px;padding:16px;position:relative;width:332px;height:372px;display:flex;align-items:center;justify-content:center}}.sm{{position:absolute;right:10px;bottom:10px;padding:6px;border-radius:8px;box-shadow:0 0 0 1px rgba(128,128,128,.4)}}</style>
    <h1>Logo pass 2: bold, heavy cobra</h1>{"".join(secs)}'''
    open(sys.argv[1], 'w').write(html)
    async def shot():
        async with async_playwright() as p:
            b = await p.chromium.launch(); pg = await b.new_page(viewport={'width': 760, 'height': 900}, device_scale_factor=2)
            await pg.goto('file://' + sys.argv[1]); await pg.wait_for_timeout(300); await pg.screenshot(path=sys.argv[2], full_page=True); await b.close()
    asyncio.run(shot())
