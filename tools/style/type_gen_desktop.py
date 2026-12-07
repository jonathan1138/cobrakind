import asyncio,sys,json,collections
from playwright.async_api import async_playwright
ROUTES=['home','games','modern','pinball','funko','cars','m-jobs','mall-games','all-games','pinball-all','pmakers','peras','pgenres','pdesigners','mgenres','mpublishers','mfranchises','mconsoles','franchises','consoles','makers','g-snes-394','pm-2684','baskets','basket-b1','basket-s2','sets','search','watchlist','messages','me','me-posts','me-deals','me-reputation','me-profile','me-favorites','u-sam-t','blotter','jobs','m-community','fr-mario','maker-nintendo','p-snes','job-electrician-apprentice']
TOK=[11.5,12.5,13.5,14.5,16,20,34]
EX='#band,.book,.lvls,.bframe,svg,.hubhd,.cats,.gpanel,.clart,.l2ph,.thumb,.cv,.obj,.carob,.carplate,.foot,.av,.pav,.stars,.srbtn,.ppprice,.rep>b,.bkhp,.welcome,.hm,.gi>h1,.mp,.modesw,.dock,.figs .v,.sr,textarea,select,option,input,.lede'
async def main():
    async with async_playwright() as p:
        br=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        pg=await (await br.new_context(viewport={'width':1280,'height':900})).new_page()
        agg=collections.defaultdict(collections.Counter)
        for h in ROUTES:
            await pg.goto('http://localhost:8765/#'+h);await pg.wait_for_timeout(1500)
            r=await pg.evaluate("""((EX)=>{const o=[];document.querySelectorAll('#app *').forEach(e=>{if(e.closest(EX)||e.matches('h1')||e.closest('[class^=hm],[class*=" hm"]'))return;let t='';for(const n of e.childNodes)if(n.nodeType===3)t+=n.textContent;if(!t.trim())return;const cs=getComputedStyle(e);if(cs.display==='none'||e.getClientRects().length===0)return;
               const fs=parseFloat(cs.fontSize);const part=x=>x.tagName.toLowerCase()+(typeof x.className==='string'&&x.className.trim()?'.'+x.className.trim().split(/\\s+/)[0]:'');
               let sel=part(e),x=e.parentElement,hops=0;if(!(typeof e.className==='string'&&e.className.trim())||true){while(x&&x.id!=='app'&&hops<3){const hc=typeof x.className==='string'&&x.className.trim();if(hc){sel='.'+x.className.trim().split(/\\s+/)[0]+(hops===0?' > ':' ')+sel;break}x=x.parentElement;hops++}}
               o.push([sel,fs])});return o})""",EX)
            for sel,fs in r: agg[sel][fs]+=1
        rules=collections.defaultdict(list)
        for sel,c in agg.items():
            fs,n=c.most_common(1)[0]
            if any(abs(fs-t)<.01 for t in TOK): continue
            if len(c)>1 and c.most_common(1)[0][1]<sum(c.values())*.8: continue
            if fs<11 or fs>22: continue
            tk=min(range(len(TOK)),key=lambda i:abs(TOK[i]-fs*1.0)+ (0 if TOK[i]>=fs else .3))
            name=['xs','sm','md','lg','xl','2xl','h1'][tk]
            rules[name].append(sel)
        for name,sels in rules.items():
            print(f"/* {name} */"); print(','.join('html body #app '+s for s in sorted(set(sels)))+'{font-size:var(--t-'+name+')!important}')
        await br.close()
asyncio.run(main())
