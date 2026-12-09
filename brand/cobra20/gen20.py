"""Logo concept (Dec 9, pass 4): minimal line cobra shaped like a C. Our own drawing: one line for the body,
a second line inside it for the hood, a small head with an eye dot. Nothing else."""
import sys, asyncio
from playwright.async_api import async_playwright
TH = {'dark': ('#0E1524', '#C7D0DC'), 'light': ('#F4F4F2', '#1E2A44')}

def cobra(ink, bg, sw):
    # outer line: snout, over the head, along the top of the hood, down the back, round the bottom to the tail
    # head: a small blunt oval looking down-right; a narrow neck; then the hood flares along the top of the C
    outer = ('M52.2 18.2 C53 14.4 50.8 10.6 46.8 9.8 C44.6 9.4 42.6 10 41.2 11.2 C40.4 12 39.4 12.4 38.4 12 '
             'C33.6 9.4 27 9.2 21.4 12.6 C14.8 16.6 11 24.6 11 34 C11 46.8 20 57.8 32.6 57.8 C40.6 57.8 46.8 54.6 50.6 49.2')
    inner = 'M49.4 19.8 C46.8 19.2 44.2 17.8 41.4 16.4 C38.6 16.6 35.4 18 31.6 20.2 C25.4 24 17.6 32.4 13.8 39.6 C13 41.2 12.8 43 13.2 44.6'
    chin = 'M52.2 18.2 C52 19.6 50.8 20.2 49.4 19.8'
    return (f'<path d="{outer}" stroke="{ink}" stroke-width="{sw}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="{inner}" stroke="{ink}" stroke-width="{sw}" fill="none" stroke-linecap="round"/>'
            f'<path d="{chin}" stroke="{ink}" stroke-width="{sw}" fill="none" stroke-linecap="round"/>'
            f'<circle cx="47.6" cy="13.3" r="{sw * .4:.2f}" fill="{ink}"/>')

def svg(t, sw, w=280):
    bg, ink = TH[t]
    return f'<svg viewBox="4 2 56 60" width="{w}" height="{w * 60 / 56:.0f}" xmlns="http://www.w3.org/2000/svg">{cobra(ink, bg, sw)}</svg>'

if __name__ == '__main__':
    secs = []
    for name, sw in (('Medium line', 3.0), ('Heavy line', 4.4)):
        row = ''.join(f'<div class="t" style="background:{TH[t][0]}">{svg(t, sw)}<div class="sm" style="background:{TH[t][0]}">{svg(t, sw, 40)}</div></div>' for t in ('dark', 'light'))
        secs.append(f'<h2>{name}</h2><div class="r">{row}</div>')
    html = f'''<!doctype html><meta charset="utf-8"><style>body{{margin:0;padding:22px;background:#1b1f27;color:#E8E6E1;font:600 15px Inter,system-ui,sans-serif}}h1{{font-size:22px;margin:0 0 6px}}h2{{font-size:15px;margin:18px 0 8px}}
    .r{{display:flex;gap:16px}}.t{{border-radius:14px;padding:16px;position:relative;width:332px;height:340px;display:flex;align-items:center;justify-content:center}}.sm{{position:absolute;right:10px;bottom:10px;padding:6px;border-radius:8px;box-shadow:0 0 0 1px rgba(128,128,128,.4)}}</style>
    <h1>Minimal cobra C</h1>{"".join(secs)}'''
    open(sys.argv[1], 'w').write(html)
    async def shot():
        async with async_playwright() as p:
            b = await p.chromium.launch(); pg = await b.new_page(viewport={'width': 760, 'height': 900}, device_scale_factor=2)
            await pg.goto('file://' + sys.argv[1]); await pg.wait_for_timeout(300); await pg.screenshot(path=sys.argv[2], full_page=True); await b.close()
    asyncio.run(shot())
