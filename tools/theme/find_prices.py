import asyncio,collections
from playwright.async_api import async_playwright
R=['home','games','modern','pinball','funko','cars','jobs','m-items','all-games','g-snes-394','pm-2684','baskets','basket-b1','basket-s2','watchlist','me','me-deals','me-posts','me-saved','u-sam-t','blotter','search','job-electrician-apprentice','m-aggregator','m-community','messages','sets','p-snes']
async def main():
    async with async_playwright() as p:
        br=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        c=collections.Counter()
        for vp in [dict(viewport={'width':1280,'height':900}),dict(viewport={'width':390,'height':844},is_mobile=True,has_touch=True)]:
            pg=await (await br.new_context(**vp)).new_page()
            for h in R:
                await pg.goto('http://localhost:8765/#'+h);await pg.wait_for_timeout(1300)
                r=await pg.evaluate("""(()=>{const o=[];document.querySelectorAll('#app *,#intm *').forEach(e=>{let t='';for(const n of e.childNodes)if(n.nodeType===3)t+=n.textContent;t=t.trim();if(!/^(\\$|Up to \\$|from \\$)[\\d,.]+/.test(t)&&!/^\\$[\\d,.]+(\\/hr|k)?$/.test(t))return;if(e.getClientRects().length===0)return;
                  const cs=getComputedStyle(e);const p=e.parentElement;const pc=p&&typeof p.className==='string'?p.className.trim().split(/\\s+/)[0]:'';const cl=typeof e.className==='string'?e.className.trim().split(/\\s+/)[0]:'';if(e.classList.contains('px'))return;const ch=[];let x=e;for(let i=0;i<4&&x;i++){ch.push(x.tagName.toLowerCase()+(typeof x.className==='string'&&x.className.trim()?'.'+x.className.trim().split(/\\s+/)[0]:''));x=x.parentElement}o.push(ch.reverse().join('>')+' '+cs.fontWeight+' '+t.slice(0,12))});return o})()""")
                for k in r: c[k]+=1
        for k,v in c.most_common(200): print(v,k)
        await br.close()
asyncio.run(main())
