import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        br=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        ctx=await br.new_context(viewport={'width':390,'height':844},device_scale_factor=2,is_mobile=True,has_touch=True)
        pg=await ctx.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto('http://localhost:8765/#g-wii-14');await pg.wait_for_timeout(2300)
        await pg.evaluate("document.querySelector('[data-mapit]').click()");await pg.wait_for_timeout(2500)
        await pg.screenshot(path='/tmp/t5_open.png')
        hits=0
        for k in range(6):
            pt=await pg.evaluate(f"""(()=>{{const m=document.querySelector('#mpbox')._ckmap;m.closePopup();const ms=[];m.eachLayer(l=>{{if(l.options&&l.options.radius===7)ms.push(l)}});const b=document.querySelector('#mpbox').getBoundingClientRect();
              for(let j={k};j<ms.length;j++){{const c=m.latLngToContainerPoint(ms[j].getLatLng());if(c.x>60&&c.x<b.width-20&&c.y>20&&c.y<b.height-30)return [b.left+c.x,b.top+c.y]}}return null}})()""")
            if not pt: continue
            await pg.touchscreen.tap(pt[0]+9,pt[1]+9);await pg.wait_for_timeout(1400)  # ~12.7px off centre
            ok=await pg.evaluate("!!document.querySelector('.leaflet-popup .mpd')");hits+=ok
            await pg.tap('.mapft .maprec');await pg.wait_for_timeout(1000)
        print('off-centre taps that opened details:',hits,'of 6')
        print('back to me closes card:',await pg.evaluate("!document.querySelector('.leaflet-popup')"))
        await pg.screenshot(path='/tmp/t5_bar.png')
        print(errs);await br.close()
asyncio.run(main())
