# Dec 26 09:15: when the app shortens the page to end at the keyboard, Done sits between the dialog's own buttons and the keyboard; $ before the number
exec(open('/home/claude/cobrakind/tools/audit/buttons.py').read().split('out={}')[0])
src=open('/home/claude/cobrakind/tools/check/dec25/fields.py').read();exec(src[src.index('W0='):src.index('Q="""')])
D.append(('refprice',"openPaid({x:{t:'Varia Metal'},paid:55,ref:0,fair:1080,fairL:'Cobrakind market price',rp:1,save(){}})",['#pdin']))
F=0
def ok(n,v,x=''):
    global F
    if not v:F+=1;print('FAIL',n,x)
with sync_playwright() as pw:
    br=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);S=[]
    DBL="Object.defineProperty(visualViewport,'height',{get:()=>innerHeight<600?innerHeight-389:innerHeight})"
    dbl=len(sys.argv)>1  # 'dbl': the phone takes the keyboard off its measure twice (JD's iPhone Air, Dec 26 11:16)
    ctx,pg,errs=page(br,True,True,"Object.defineProperty(screen,'height',{get:()=>912});"+(DBL if dbl else ''));pg.set_viewport_size({'width':420,'height':844});pg.goto(BASE+'#g-n64-420');pg.wait_for_timeout(5000)
    for k,(n,js,L) in enumerate(D+[('post',"[...document.querySelectorAll('#app [data-act=b]')].find(e=>!e.closest('[inert]')).click()",['#pprice','[data-f=note]'])]):
        if n=='ask':continue
        pg.evaluate("()=>{for(const i of['intm','ckask'])document.getElementById(i).hidden=true;"+js+"}");pg.wait_for_timeout(900)
        for s in L:
            pg.evaluate("m=>{document.documentElement.dataset.theme=m;document.documentElement.style.colorScheme=m}",'light' if k%2 else 'dark')
            pg.locator(s).first.focus();pg.wait_for_timeout(150);pg.set_viewport_size({'width':420,'height':455});pg.wait_for_timeout(900)
            r=pg.evaluate("""()=>{const d=document.getElementById('kbdone').getBoundingClientRect(),B=[...document.querySelectorAll('#intm .sheetft button,#intm .sheetft a')].map(e=>e.getBoundingClientRect().bottom);return {top:d.top,bot:innerHeight-d.bottom,right:innerWidth-d.right,btn:B.length?Math.max(...B):null}}""")
            ok((n,s),r['bot']>=4 and r['right']==12 and (r['btn'] is None or r['top']-r['btn']>=4),r);f=f'/tmp/dn_{len(S)}.png';pg.screenshot(path=f);S.append(f)
            pg.evaluate("document.activeElement.blur()");pg.set_viewport_size({'width':420,'height':844});pg.wait_for_timeout(400);ok((n,s,'cleared'),pg.evaluate("!document.documentElement.classList.contains('kbfit')&&document.getElementById('kbdone').hidden"))
    ok(errs,not [e for e in errs if 'ERR_FAILED' not in e])
from PIL import Image
o=Image.new('RGB',(7*310,(len(S)+6)//7*345),'#888')
for k,f in enumerate(S):i=Image.open(f).convert('RGB');i.thumbnail((300,340));o.paste(i,(k%7*310,k//7*345))
o.save('/tmp/dn.png');print('FAILS',F)
