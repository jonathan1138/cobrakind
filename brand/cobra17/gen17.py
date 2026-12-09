"""Logo concepts (Dec 9): the existing bar mark, a thicker snake and a cobra head in profile with a hood.
Original drawing; the reference JD shared was only for the general kind of head (side profile, flared hood, pointed snout)."""
import math, sys, asyncio
from playwright.async_api import async_playwright

THEMES = {
  'dark':  dict(bg='#0E1524', a='#4ADE80', b='#FB7185', ad='#22573F', bd='#6B3A4A', sn='#C7D0DC', sn2='#8994A6', eye='#0E1524', tg='#F43F5E'),
  'light': dict(bg='#E9EEF8', a='#16A34A', b='#D04E39', ad='#8FCFAF', bd='#E2AAA5', sn='#1E2A44', sn2='#5A6B8C', eye='#E9EEF8', tg='#E11D48'),
}

def bars(T):
    out = ['<g transform="translate(0 -1.6)">']
    for y in (9, 19, 29, 39, 49):
        cy = y + 3.7
        out.append(f'<g transform="rotate(-8 30.7 {cy})"><rect x="5.7" y="{y}" width="25" height="7.4" rx="1.6" fill="{T["ad"]}"/><rect x="25.2" y="{y}" width="5.5" height="7.4" rx="1.6" fill="{T["a"]}"/><rect x="25.2" y="{y}" width="1.6" height="7.4" fill="{T["a"]}"/></g>')
        out.append(f'<g transform="rotate(8 33.3 {cy})"><rect x="33.3" y="{y}" width="25" height="7.4" rx="1.6" fill="{T["bd"]}"/><rect x="33.3" y="{y}" width="5.5" height="7.4" rx="1.6" fill="{T["b"]}"/><rect x="37.2" y="{y}" width="1.6" height="7.4" fill="{T["b"]}"/></g>')
    out.append('</g>'); return ''.join(out)

def cr(pts, n=14):  # Catmull-Rom through points
    P = [pts[0]] + pts + [pts[-1]]; out = []
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = P[i - 1], P[i], P[i + 1], P[i + 2]
        for k in range(n):
            t = k / n; t2, t3 = t * t, t * t * t
            out.append(tuple(.5 * ((2 * p1[j]) + (-p0[j] + p2[j]) * t + (2 * p0[j] - 5 * p1[j] + 4 * p2[j] - p3[j]) * t2 + (-p0[j] + 3 * p1[j] - 3 * p2[j] + p3[j]) * t3) for j in (0, 1)))
    out.append(pts[-1]); return out

def wprof(t, w0, w1, hood):
    w = w0 + (w1 - w0) * min(1, t * 1.6)
    if t > .74: w *= 1 + hood * math.sin(math.pi * min(1, (t - .74) / .30)) ** 1.4
    return w

def body(T, pts, w0, w1, belly=False, hood=.95):
    S = cr(pts); n = len(S); s = []
    for i in range(n - 1):
        t = i / (n - 2); w = wprof(t, w0, w1, hood)
        (x1, y1), (x2, y2) = S[i], S[i + 1]
        s.append(f'<path d="M{x1:.2f} {y1:.2f}L{x2:.2f} {y2:.2f}" stroke="{T["sn"]}" stroke-width="{w:.2f}" stroke-linecap="round"/>')
    if belly:  # lighter belly scales along the last stretch of the neck
        m = int(n * .72)
        for i in range(m, n - 1):
            t = (i - m) / max(1, n - 2 - m); (x1, y1), (x2, y2) = S[i], S[i + 1]
            dx, dy = x2 - x1, y2 - y1; L = math.hypot(dx, dy) or 1; ox, oy = -dy / L, dx / L
            w = wprof((i) / (n - 2), *(0, w1), hood); off = w * .2
            s.append(f'<path d="M{x1 + ox * off:.2f} {y1 + oy * off:.2f}L{x2 + ox * off:.2f} {y2 + oy * off:.2f}" stroke="{T["sn2"]}" stroke-width="{w * .36:.2f}" stroke-linecap="round"/>')
    return ''.join(s), S

def head(T, x, y, ang, sc, hood=1.0, face='r'):
    """Cobra head in profile, snout along +x: a flat-topped wedge with a pointed snout, a flared hood behind it, slit eye, forked tongue."""
    f = -1 if face == 'l' else 1
    hd = (f'<path d="M-3 -3.9 C.6 -5.2 5.2 -4.3 8.2 -2 C9.6 -1 10.2 -.1 9.9 .6 C8.9 1.6 6.2 2.2 3.8 2.7 C1.4 3.3 -1 3.9 -3 4 Z" fill="{T["sn"]}"/>'
          f'<path d="M.8 .9 C3.6 .8 6.6 .7 9.6 .6" stroke="{T["bg"]}" stroke-width=".36" stroke-linecap="round" fill="none" opacity=".65"/>'
          f'<path d="M2.6 -2.5 C3.6 -3.3 5.2 -3.3 6.1 -2.4 C5.1 -1.8 3.7 -1.7 2.6 -2.5 Z" fill="{T["eye"]}"/>'
          f'<path d="M2.2 -3.1 C3.6 -3.9 5.4 -3.9 6.6 -2.9" stroke="{T["sn2"]}" stroke-width=".45" fill="none" stroke-linecap="round"/>'
          f'<path d="M9.9 .6 H12.4 M12.4 .6 L13.6 -.4 M12.4 .6 L13.6 1.6" stroke="{T["tg"]}" stroke-width=".55" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')
    return f'<g transform="translate({x} {y}) rotate({ang}) scale({sc * f} {sc})">{hd}</g>'

V = {
 'A': dict(title='Thicker body, head over the top bars facing in', vb='-2 -9 68 74',
           pts=[(3.5, 60.5), (4.2, 57), (7, 52), (12, 47), (28, 39.6), (44, 30), (54, 28), (60.4, 22), (61.2, 12), (58.5, 3.2), (54.6, -1.4)],
           w=(2.8, 6.6), head=(52.2, -3.2, 198, 1.3, 1.0, 'r'), belly=False),
 'B': dict(title='Same, lighter belly scales up the neck', vb='-2 -9 68 74',
           pts=[(3.5, 60.5), (4.2, 57), (7, 52), (12, 47), (28, 39.6), (44, 30), (54, 28), (60.4, 22), (61.2, 12), (58.5, 3.2), (54.6, -1.4)],
           w=(2.8, 6.6), head=(52.2, -3.2, 198, 1.3, 1.15, 'r'), belly=True),
 'C': dict(title='Rearing up the right side, head facing out', vb='-2 -9 72 74',
           pts=[(3.5, 60.5), (4.2, 57), (7, 52), (12, 47), (28, 39.6), (44, 30), (54, 28), (61, 23), (62.6, 13), (62, 4.6)],
           w=(2.8, 6.4), head=(62.6, 2.0, -58, 1.3, 1.1, 'r'), belly=True),
}

def svg(T, v):
    b, S = body(T, v['pts'], *v['w'], belly=v['belly'])
    return f'<svg viewBox="{v["vb"]}" width="300" height="{300 * float(v["vb"].split()[3]) / float(v["vb"].split()[2]):.0f}" xmlns="http://www.w3.org/2000/svg">{b}{bars(T)}{head(T, *v["head"])}</svg>'

if __name__ == '__main__':
    cells = []
    for k, v in V.items():
        row = ''.join(f'<div class="t" style="background:{THEMES[t]["bg"]}">{svg(THEMES[t], v)}<div class="sm" style="background:{THEMES[t]["bg"]}">{svg(THEMES[t], v).replace("width=\"300\"", "width=\"44\"", 1).replace(" height=", " data-h=", 1)}</div></div>' for t in ('dark', 'light'))
        cells.append(f'<section><h2>{k}. {v["title"]}</h2><div class="r">{row}</div></section>')
    html = f'''<!doctype html><meta charset="utf-8"><style>body{{margin:0;padding:22px;background:#1b1f27;color:#E8E6E1;font:600 15px Inter,system-ui,sans-serif}}h1{{font-size:22px;margin:0 0 14px}}h2{{font-size:15px;margin:18px 0 8px}}
    .r{{display:flex;gap:16px}}.t{{border-radius:14px;padding:16px;position:relative;width:332px;height:360px;display:flex;align-items:center;justify-content:center}}.sm{{position:absolute;right:10px;bottom:10px;padding:6px;border-radius:8px;box-shadow:0 0 0 1px rgba(128,128,128,.4)}}.sm svg{{height:44px;width:auto}}</style>
    <h1>Logo: bigger cobra, cobra head (dark and light; small size in the corner)</h1>{"".join(cells)}'''
    open(sys.argv[1], 'w').write(html)
    async def shot():
        async with async_playwright() as p:
            b = await p.chromium.launch(); pg = await b.new_page(viewport={'width': 760, 'height': 900}, device_scale_factor=2)
            await pg.goto('file://' + sys.argv[1]); await pg.wait_for_timeout(400); await pg.screenshot(path=sys.argv[2], full_page=True); await b.close()
    asyncio.run(shot())
