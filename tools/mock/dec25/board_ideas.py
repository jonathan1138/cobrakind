# Dec 25: ideas for the sliding board card (JD: too much bold, doesn't feel connected to Trends). Draws them over the real item page. Nothing in the app changes.
import base64,io,sys
from PIL import Image
exec(open('/home/claude/cobrakind/tools/audit/buttons.py').read().split('out={}')[0])
im=Image.open('/mnt/user-data/uploads/ccef16f3-image.png').convert('RGB').crop((136,589,541,885));b=io.BytesIO();im.save(b,'JPEG',quality=92);PIC='data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode()
HREF=sys.argv[1]
W=[(13,'Noah P.',40,23,'NP','#8C5B5B'),(12,'Dana K.',42,40,'DK','#7A749C'),(12,'Tom W.',11,40,'TW','#7A6A45'),(10,'Mike R.',15,60,'MR','#A06A6A'),(10,'Luis G.',9,60,'LG','#A06A6A'),(10,'Jess M.',34,60,'JM','#4B7378'),(9,'Raj D.',81,78,'RD','#7A749C'),(9,'Kim L.',45,78,'KL','#7A749C'),(9,'Jess M.',23,78,'JM','#4B7378')]
S=[(15,'Jess M.',24,23,'JM','#8C5B5B',4.9),(16,'Pixel Pawn',20,31,'PP','#77726A',4.8),(18,'Raj D.',61,40,'RD','#A06A6A',5.0),(19,'Andre B.',21,54,'AB','#4F7A5C',4.7),(19,'Tom W.',74,54,'TW','#7A6A45',4.9),(20,'Kim L.',49,62,'KL','#4B7378',4.6),(21,'Rosa V.',23,68,'RV','#A06A6A',4.9),(22,'Raj D.',79,74,'RD','#4F7A5C',4.8),(24,'Kim L.',13,80,'KL','#7A749C',5.0)]
CSS="""*{box-sizing:border-box}:host{display:block;font-family:Inter,sans-serif;color:var(--n-t1);font-variant-numeric:tabular-nums;letter-spacing:-.005em}
.g{width:36px;height:4px;border-radius:9px;background:var(--n-s3);margin:6px auto 12px}
.hd{display:flex;align-items:center;justify-content:space-between;height:32px;margin:0 14px 10px;font-size:14px;font-weight:600}.hd i{font-style:normal;font-weight:400;font-size:12px;color:var(--n-t2)}.w{color:var(--x-want)}.s{color:var(--x-sell)}
.map{display:inline-flex;gap:6px;align-items:center;font-size:13px;font-weight:500;color:var(--n-t1);border:1px solid var(--n-line);border-radius:99px;padding:6px 13px}
.r{display:grid;grid-template-columns:1fr 1fr;gap:4px;border-top:1px solid var(--n-line);padding:4px 14px}
.c{position:relative;display:flex;align-items:center;gap:10px;padding:8px 10px;min-width:0}.c.a{justify-content:flex-end;text-align:right}.c.a .o{margin-right:auto}.c.b .o{margin-left:auto}
.bar{position:absolute;top:0;bottom:0;border-radius:9px;width:var(--p)}.a>.bar{right:0;background:light-dark(color-mix(in srgb,var(--x-want) 10%,transparent),color-mix(in srgb,var(--x-want) 12%,transparent))}.b>.bar{left:0;background:light-dark(color-mix(in srgb,var(--x-sell) 10%,transparent),color-mix(in srgb,var(--x-sell) 11%,transparent))}
.c>*:not(.bar){position:relative}.t{min-width:0}.p{font-size:16px;font-weight:600;line-height:20px;white-space:nowrap}.m{font-size:12px;font-weight:400;line-height:17px;color:var(--n-t2);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.av{width:26px;height:26px;border-radius:50%;display:grid;place-items:center;font-size:10px;font-weight:500;flex:none;color:var(--n-t2);background:var(--n-s2)}
.d{display:inline-block;width:7px;height:7px;border-radius:50%;margin-right:6px;vertical-align:1px}.d.a{background:var(--x-want)}.d.b{background:var(--x-sell)}
.pic{background:var(--n-s2);border-radius:8px;display:grid;place-items:center;flex:none;overflow:hidden}.pic img{width:100%;height:auto;min-width:0;display:block}.pic{padding:2px;grid-template-columns:100%}
.ft{border-top:1px solid var(--n-line);text-align:center;font-size:13px;color:var(--n-t2);padding:13px}"""
MAP='<span class="map"><svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"><path d="M3 6l6-2 6 2 6-2v14l-6 2-6-2-6 2zM9 4v14M15 6v14"/></svg>Map</span>'
HD=f'<div class="g"></div><div class="hd"><span class="w">Wants <i>9</i></span>{MAP}<span class="s"><i>10</i> Sellers</span></div>'
av=lambda x:f'<span class="av o">{x[4]}</span>'
pic=lambda n,o='o':f'<span class="pic {o}" style="width:{n}px;height:{n}px"><img src="{PIC}"></span>'
def rows(f,n=9,k=0,st=''):return ''.join(f'<div class="r" style="{st}"><div class="c a" style="--p:{w[3]}%"><i class="bar"></i>{f(w,"a")}</div><div class="c b" style="--p:{s[3]}%"><i class="bar"></i>{f(s,"b")}</div></div>' for w,s in list(zip(W,S))[k:n])
def side(o,t,z):return o+t if z=='a' else t+o
I={}
I[1]=('Same board, lighter','Only the price is bold. Condition and name go grey.','',HD+rows(lambda x,z:side(av(x),f'<div class="t"><div class="p">{"$%d"%x[0]}</div><div class="m">Complete in box</div><div class="m">{x[1]} · {x[2]} mi</div></div>',z),8))
I[2]=('Say it once','The condition is already picked above, so rows drop it. More fit.','',HD+rows(lambda x,z:side(av(x),f'<div class="t"><div class="p">${x[0]}</div><div class="m">{x[1]} · {x[2]} mi</div></div>',z)))
I[3]=('Same as Trends','Copies the price column from Trends: dot, grey label, bold price.','',HD+rows(lambda x,z:side(f'<span class="m o">{x[2]} mi</span>',f'<div class="t"><div class="m"><i class="d {z}"></i>{x[1]}</div><div class="p">${x[0]}</div></div>',z)))
I[4]=('Pictures come along','Each seller shows a photo in the same tile as Trends.','',HD+rows(lambda x,z:side(av(x) if z=='a' else pic(48),f'<div class="t"><div class="p">${x[0]}</div><div class="m">{x[1]}</div><div class="m">{x[2]} mi</div></div>',z),8))
I[5]=('One line each','Trading app style. Every price lines up in the middle.','.c{padding:11px 9px}.p{font-size:15px}.c .m{flex:1}.b .m{text-align:right}.a .m{text-align:left}',HD+rows(lambda x,z:side(f'<span class="m">{x[1]} · {x[2]} mi</span>',f'<span class="p">${x[0]}</span>',z)))
best=lambda x,z,l:f'<div class="bx {z}"><div class="m">{l}</div><div class="bp">${x[0]}</div><div class="m">{x[1]} · {x[2]} mi</div></div>'
I[6]=('Best pair first','Top want and lowest sell up front, the rest quiet below.','.bh{display:grid;grid-template-columns:1fr auto 1fr;align-items:center;padding:4px 18px 16px}.bp{font-size:28px;font-weight:600;line-height:36px}.bx.b{text-align:right}.gap{font-size:12px;color:var(--n-t2);border:1px solid var(--n-line);border-radius:99px;padding:5px 11px}.c{padding:10px 9px}.p{font-size:15px;font-weight:500}.c .m{flex:1}.b .m{text-align:right}.a .m{text-align:left}',HD+f'<div class="bh">{best(W[0],"a","<i class=\'d a\'></i>Top want")}<span class="gap">$2 apart</span>{best(S[0],"b","<i class=\'d b\'></i>Lowest sell")}</div>'+rows(lambda x,z:side(f'<span class="m">{x[1]} · {x[2]} mi</span>',f'<span class="p">${x[0]}</span>',z),9,1))
full=lambda x,z,n:f'<div class="f {z}" style="--p:{x[3]}%"><i class="bar"></i>{pic(56,"") if z=="b" else ""}<div class="ft1"><div class="ti">{x[1]}</div><div class="m">{x[6]} ★ · {x[2]} mi</div></div><div class="rt"><div class="m"><i class="d b"></i>For sale</div><div class="p">${x[0]}</div></div></div>'
F='.f{position:relative;display:flex;align-items:center;gap:12px;border-top:1px solid var(--n-line);padding:10px 16px}.f>*:not(.bar){position:relative}.f .bar{top:4px;bottom:4px}.ft1{flex:1;min-width:0}.ti{font-size:15px;font-weight:600;line-height:21px}.rt{text-align:right}'
I[7]=('One side at a time','Rows built just like Trends, with a Sellers and Wants switch.',F+'.sw{display:flex;gap:4px;margin:0 14px 12px;background:var(--n-s2);border-radius:12px;padding:4px;font-size:14px;color:var(--n-t2)}.sw span{flex:1;text-align:center;padding:8px;border-radius:9px}.sw .on{background:var(--n-s3);color:var(--n-t1);font-weight:600}',f'<div class="g"></div><div class="sw"><span class="on">Sellers 10</span><span>Wants 9</span><span>Map</span></div>'+''.join(full(x,'b',i) for i,x in enumerate(S[:7])))
def grp(L):
    o=[]
    for x in L:
        if o and o[-1][0]==x[0]:o[-1][1].append(x)
        else:o.append([x[0],[x]])
    return o
gw,gs=grp(W),grp(S)
gc=lambda g,z:'<div class="c"></div>' if not g else f'<div class="c {z}" style="--p:{g[1][0][3]}%"><i class="bar"></i>'+side('<span class="st o">'+''.join(f'<span class="av">{x[4]}</span>' for x in g[1][:3])+'</span>',f'<div class="t"><div class="p">${g[0]}</div><div class="m">{str(len(g[1]))+" people" if len(g[1])>1 else g[1][0][1]}</div></div>',z)+'</div>'
I[8]=('Grouped by price','One row per price. Three people at $10 is one row, tap to open.','.st{display:flex}.st .av{margin-left:-8px;border:2px solid var(--n-s1)}.st .av:first-child{margin-left:0}',HD+''.join(f'<div class="r">{gc(gw[i] if i<len(gw) else None,"a")}{gc(gs[i],"b")}</div>' for i in range(len(gs))))
I[9]=('Listings with wants on top','Wants become a strip you swipe. Sellers get full rows.',F+'.ws{display:flex;gap:8px;padding:0 14px 14px;overflow:hidden}.wc{flex:none;border:1px solid var(--n-line);border-radius:12px;padding:8px 13px}.lb{font-size:14px;font-weight:600;padding:0 16px 9px;display:flex;justify-content:space-between;align-items:center}.lb i{font-style:normal;font-weight:400;font-size:12px;color:var(--n-t2)}',f'<div class="g"></div><div class="lb"><span class="w">Wants <i>9</i></span>{MAP}</div><div class="ws">'+''.join(f'<div class="wc"><div class="p">${g[0]}</div><div class="m">{str(len(g[1]))+" people" if len(g[1])>1 else g[1][0][1]}</div></div>' for g in gw)+'<div class="wc"><div class="p">$8</div><div class="m">1 person</div></div></div><div class="lb"><span class="s">Sellers <i>10</i></span></div>'+''.join(full(x,'b',i) for i,x in enumerate(S[:6])))
lad=lambda x,z:f'<div class="l {z}" style="--p:{x[3]}%"><i class="bar"></i><span class="av">{x[4]}</span><span class="n">{x[1]}<span class="m"> · {x[2]} mi</span></span><span class="p">${x[0]}</span></div>'
I[10]=('Price ladder','One list. Sellers above, wants below, meeting in the middle.','.l{position:relative;display:flex;align-items:center;gap:10px;border-top:1px solid var(--n-line);padding:8px 16px}.l>*:not(.bar){position:relative}.l .bar{left:auto!important;right:0;top:3px;bottom:3px;border-radius:9px 0 0 9px}.n{flex:1;font-size:14px}.n .m{display:inline}.mid{display:flex;justify-content:space-between;padding:11px 16px;background:var(--n-s2);border-top:1px solid var(--n-line);font-size:13px}.mid span:last-child{color:var(--n-t2)}',HD+''.join(lad(x,'b') for x in S[:5][::-1])+'<div class="mid"><span>Last sold $16</span><span>$2 apart</span></div>'+''.join(lad(x,'a') for x in W[:6]))
def tr(x,z):
    m=f'<span class="m">{x[2]} mi</span>';q=f'<span class="p">${x[0]}</span>'
    return f'<div class="t"><div class="m"><i class="d {z}"></i>{x[1]}</div><div class="pl">{m+q if z=="a" else q+m}</div></div>'
MIX=lambda x,z:side(av(x) if z=='a' else pic(42),tr(x,z),z)
I[11]=('My pick: 2, 3 and 4 together','Trends lettering, no repeats, and a photo for each seller.','.c.b{padding-right:0;gap:8px}.c.a{padding-left:0}.pl{display:flex;gap:7px;align-items:baseline}.a .pl{justify-content:flex-end}',HD+rows(MIX))
I[12]=('My pick with the best pair on top','The same, opening with top want and lowest sell.',I[6][2].split('.c{padding')[0]+'.c.b{padding-right:0;gap:8px}.c.a{padding-left:0}.pl{display:flex;gap:7px;align-items:baseline}.a .pl{justify-content:flex-end}',HD+f'<div class="bh">{best(W[0],"a","<i class=\'d a\'></i>Top want")}<span class="gap">$2 apart</span>{best(S[0],"b","<i class=\'d b\'></i>Lowest sell")}</div>'+rows(MIX,8,1))
if __name__=='__main__':
    H=1150
    with sync_playwright() as pw:
        br=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        ctx,pg,errs=page(br,True,True,'');T=pg.wait_for_timeout;pg.goto(BASE+HREF);T(4500);pg.set_viewport_size({'width':390,'height':H+60});T(900)
        pg.evaluate("""p=>{let e=document.elementFromPoint(108,245),n=e;while(n&&n.getBoundingClientRect().width<130)n=n.parentElement;for(let q=e;q&&q.getBoundingClientRect().width<130;q=q.parentElement)n=q;const r=n.getBoundingClientRect(),d=document.createElement('div');d.style.cssText=`position:absolute;z-index:99;left:${r.left-8}px;top:${r.top+scrollY-8}px;width:${r.width+16}px;height:${r.height+18}px;pointer-events:none;display:grid;place-items:center`;n.style.setProperty('opacity','0','important');n.style.setProperty('box-shadow','none','important');d.innerHTML=`<img src="${p}" style="width:108px">`;document.body.append(d)}""",PIC)
        pg.evaluate("""()=>{const b=document.querySelector('.hmbook.dpb:not(.rvb)');b.style.cssText+=';padding:0!important;overflow:hidden!important;min-height:900px!important';[...b.children].forEach(e=>e.style.setProperty('display','none','important'));const h=document.createElement('div');h.id='mk';b.appendChild(h);h.attachShadow({mode:'open'});const s=document.createElement('style');s.textContent='nav.tb,.tabbar,#tabbar{display:none!important}';document.head.append(s);scrollTo(0,0)}""");T(700)
        for m in('light','dark'):
            pg.evaluate("m=>{document.documentElement.dataset.theme=m;document.documentElement.style.colorScheme=m}",m)
            for k,(t,d,c,h) in I.items():
                pg.evaluate("a=>{document.getElementById('mk').shadowRoot.innerHTML='<style>'+a[0]+'</style>'+a[1]}",[CSS+c,h]);T(350);pg.screenshot(path=f'/tmp/bi_{m}_{k}.png',clip={'x':0,'y':56,'width':390,'height':H-56})
        b6=lambda f:base64.b64encode(open(f,'rb').read()).decode()
        p2=br.new_page(viewport={'width':828,'height':H+44},device_scale_factor=2)
        for m in('light','dark'):
            bg,t1,t2=('#E3E8EF','#0E1524','#4E576B') if m=='light' else ('#0E1524','#E7E9EE','#9199AC')
            for a in(1,3,5,7,9,11):
                p2.set_content(f"<body style='margin:0;padding:18px 16px;background:{bg};color:{t1};font-family:Inter,Arial;display:flex;gap:16px'>"+''.join(f"<div style='width:390px'><div style='font-size:21px;font-weight:600'>{k}. {I[k][0]}</div><div style='font-size:14px;line-height:20px;color:{t2};margin:3px 0 11px;height:40px'>{I[k][1]}</div><img src='data:image/png;base64,{b6(f'/tmp/bi_{m}_{k}.png')}' style='width:390px;border-radius:18px;display:block'></div>" for k in(a,a+1))+"</body>");p2.wait_for_timeout(500);p2.screenshot(path=f'/tmp/Board ideas {a} and {a+1} {m}.png')
