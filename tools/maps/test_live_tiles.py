import asyncio,json,sys
from playwright.async_api import async_playwright
TILE=open('/tmp/tile.png','rb').read()
async def run(br,name,cfg,zip_='53202',w=1280,h=800):
    ctx=await br.new_context(viewport={'width':w,'height':h})
    pg=await ctx.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)));reqs=[]
    async def tiles(route):
        reqs.append(route.request.url);await route.fulfill(status=200,content_type='image/png',body=TILE)
    async def geo(route):
        reqs.append(route.request.url);await route.fulfill(status=200,content_type='application/json',body=json.dumps({'features':[{'center':[-73.9965,40.7506],'text':'New York, 10001','geometry':{'coordinates':[-73.9965,40.7506]}}]}))
    if name=='live':
        await pg.route('https://api.maptiler.com/maps/**',tiles);await pg.route('https://api.maptiler.com/geocoding/**',geo)
    if cfg: await pg.add_init_script(f"window.CK_MAP={json.dumps(cfg)};")
    await pg.add_init_script(f"try{{const p=JSON.parse(localStorage.getItem('ck.prof')||'{{}}');p.zip='{zip_}';localStorage.setItem('ck.prof',JSON.stringify(p))}}catch(e){{}}")
    await pg.goto('http://localhost:8765/#g-snes-394');await pg.wait_for_timeout(2200)
    await pg.evaluate("document.querySelector('[data-mapit]').click()");await pg.wait_for_timeout(5000)
    info=await pg.evaluate("(()=>({tiles:document.querySelectorAll('#mpbox .cktiles img').length,vec:document.querySelectorAll('#mpbox path').length,rows:document.querySelectorAll('.maprow').length,you:(document.querySelector('.mapyou')||{}).textContent||'',first:(document.querySelector('.maprow small')||{}).textContent,attr:(document.querySelector('#mpbox .leaflet-control-attribution')||{}).textContent,note:document.querySelector('.mapnote').textContent.slice(0,90)}))()")
    await pg.screenshot(path=f'/tmp/mp_{name}.png')
    print(name,info,'reqs',len(reqs),[r[:70] for r in reqs if 'geocoding' in r],errs)
    await ctx.close()
async def main():
    async with async_playwright() as p:
        br=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        await run(br,'none',None)
        await run(br,'blocked',{'provider':'maptiler','key':'TESTKEY'})
        await run(br,'live',{'provider':'maptiler','key':'TESTKEY'},'10001')
        await br.close()
asyncio.run(main())
