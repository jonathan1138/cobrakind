import asyncio,sys,json,collections
from playwright.async_api import async_playwright
ROUTES=['home','games','modern','pinball','funko','cars','m-jobs','mall-games','all-games','pinball-all','pmakers','peras','pgenres','pdesigners','mgenres','mpublishers','mfranchises','mconsoles','franchises','consoles','makers','g-snes-394','pm-2684','baskets','basket-b1','basket-s2','sets','search','watchlist','messages','me','me-posts','me-deals','me-reputation','u-sam-t','blotter','welcome','jobs','m-community','fr-mario']
TOK={'11px','12px','13px','14px','15px','18px','26px'} if len(sys.argv)<2 or sys.argv[1]=='390' else {'11.5px','12.5px','13.5px','14.5px','16px','20px','34px'}
async def main():
    W=int(sys.argv[1]) if len(sys.argv)>1 else 390
    async with async_playwright() as p:
        br=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        kw=dict(viewport={'width':W,'height':900})
        if W<500: kw.update(is_mobile=True,has_touch=True,device_scale_factor=2)
        pg=await (await br.new_context(**kw)).new_page()
        out=collections.Counter();where=collections.defaultdict(set)
        for h in ROUTES:
            await pg.goto('http://localhost:8765/#'+h);await pg.wait_for_timeout(1400)
            r=await pg.evaluate("""(()=>{const o=[];document.querySelectorAll('#app *').forEach(e=>{if(e.closest('#band,.book,.lvls,.bframe,svg,.hubhd,.cats,.gpanel,.clart,.l2ph,.thumb,.cv,.art,[class*=art]'))return;let t='';for(const n of e.childNodes)if(n.nodeType===3)t+=n.textContent;t=t.trim();if(!t)return;const cs=getComputedStyle(e);if(cs.display==='none'||cs.visibility==='hidden'||e.getClientRects().length===0)return;
              const cls=(typeof e.className==='string'?e.className.trim().split(/\\s+/)[0]:'');const p=e.parentElement;const pc=(p&&typeof p.className==='string'?p.className.trim().split(/\\s+/)[0]:'');
              o.push([cs.fontSize,cs.fontWeight,cs.fontFamily.split(',')[0].replace(/"/g,'').slice(0,5),e.tagName.toLowerCase()+(cls?'.'+cls:'')+'<'+(p?p.tagName.toLowerCase():'')+(pc?'.'+pc:'')])});return o})()""")
            for fs,fw,ff,sig in r:
                k=(fs,fw,ff,sig);out[k]+=1;where[k].add(h)
        rows=sorted(out.items(),key=lambda x:(float(x[0][0][:-2]),x[0][1]))
        for (fs,fw,ff,sig),c in rows:
            flag='OFF ' if fs not in TOK else '    '
            print(flag,fs,fw,ff,sig,c,','.join(sorted(where[(fs,fw,ff,sig)]))[:90])
        await br.close()
asyncio.run(main())
