import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        br=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        for name,h,w,hh,mob in [('item_m','g-wii-14',390,844,True),('item_d','g-wii-14',1280,800,False),('job_m','job-electrician-apprentice',390,844,True)]:
            ctx=await br.new_context(viewport={'width':w,'height':hh},device_scale_factor=2,is_mobile=mob,has_touch=mob)
            pg=await ctx.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
            await pg.goto('http://localhost:8765/#'+h);await pg.wait_for_timeout(2500)
            await pg.evaluate("document.querySelector('[data-mapit]').click()");await pg.wait_for_timeout(2500)
            # where is the 3rd row's dot? open via row, read popup latlng, close, then tap the dot itself
            await pg.evaluate("document.querySelectorAll('.maprow')[2].click()");await pg.wait_for_timeout(1500)
            await pg.evaluate("document.querySelector('.ckrecenter a').click()");await pg.wait_for_timeout(1300)
            z0=await pg.evaluate("document.querySelector('#mpbox')._ckmap.getZoom()")
            pt=await pg.evaluate("(()=>{const m=document.querySelector('#mpbox')._ckmap;const ll=window.__ll;return null})()")
            pt=await pg.evaluate("""(()=>{const m=document.querySelector('#mpbox')._ckmap;let ll=null;m.eachLayer(l=>{if(l instanceof L.CircleMarker&&!(l instanceof L.Circle)&&l.options.radius===7&&!ll){const r=document.querySelectorAll('.maprow')[2];ll=null}});
              const ms=[];m.eachLayer(l=>{if(l.options&&l.options.radius===7)ms.push(l)});const tgt=ms[2];const c=m.latLngToContainerPoint(tgt.getLatLng());const b=document.querySelector('#mpbox').getBoundingClientRect();return [b.left+c.x,b.top+c.y]})()""")
            if mob: await pg.touchscreen.tap(pt[0],pt[1])
            else: await pg.mouse.click(pt[0],pt[1])
            await pg.wait_for_timeout(1500)
            info=await pg.evaluate("(()=>{const p=document.querySelector('.leaflet-popup .mpd');return p?p.innerText.replace(/\\n+/g,' | '):null})()")
            z1=await pg.evaluate("document.querySelector('#mpbox')._ckmap.getZoom()")
            on=await pg.evaluate("(document.querySelector('.maprow.on .mrt span')||{}).textContent")
            print(name,'zoom',z0,'->',z1,'row on:',on,'|',info,errs)
            await pg.screenshot(path=f'/tmp/dot_{name}.png')
            if name=='item_m':
                await pg.tap('.leaflet-popup .mpview');await pg.wait_for_timeout(1500);print('  view ->',await pg.evaluate('[location.hash,document.getElementById("intm").hidden]'))
            await ctx.close()
        await br.close()
asyncio.run(main())
