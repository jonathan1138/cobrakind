# Dec 25 23:12: every price box ($ beside the number, frame, steps on their own sides) and the dialogs' text fields (frame); on phones the rest fades and comes back
import json
exec(open('/home/claude/cobrakind/tools/audit/buttons.py').read().split('out={}')[0])
F=0
def ok(n,v,x=''):
    global F
    if not v:F+=1;print('FAIL',n,x)
W0="{n:'Dana Reyes',ini:'DR',ac:'#77726A',st:3}";X="{t:'Superman',side:'offer',price:55,fair:50,href:'#g-n64-420',itemHref:'#g-n64-420',cond:'Complete in box',cat:'games'}"
D=[('offer',f"openContact({X},{W0},'buy')",['#ctp','#ctm']),('counter',f"trCounter({{id:1,with:{W0},give:[],get:[],cash:0}})",['#trca','#trcm']),
('paid',"openPaid({x:{t:'Superman',title:'Superman'},paid:0,ref:50,refL:'Fair value',fair:50,save(){}})",['#pdin']),('newcoll',"openNewColl(()=>{})",['#ncn','#ncd']),
('tag',"bkAskTag()",['#tnv']),('ask',"ckAsk({title:'Rename this basket',input:'My basket'})",['#cka-i']),('job',"openJobPost({side:'hire',role:'plumber'})",['#jphead','#jppay']),
('addcoll',"openAddColl({ref:'g:n64:420',title:'Superman',sub:'N64',conds:null,kind:'Game'})",['#acnote'])]
Q="""s=>{const i=document.querySelector(s),b=i.closest('.pprice,.jobpayin')||i,S=i.closest('.sheet'),c=getComputedStyle(i),pc=(()=>{const p=document.createElement('i');p.style.color='var(--pc)';S.append(p);const v=getComputedStyle(p).color;p.remove();return v})();
const r={foc:document.activeElement===i,frame:b.matches('.pprice')?getComputedStyle(b).boxShadow.includes(pc):(e=>!!e&&getComputedStyle(e).outlineColor===pc)(i.closest('.ffr')),fade:S.querySelectorAll('.ffade').length,dim:!!S.querySelector('.ffade')&&getComputedStyle(S.querySelector('.ffade')).opacity,self:(()=>{let e=i,o=1;while(e&&e!==S){o*=+getComputedStyle(e).opacity;e=e.parentElement}return o})()};
if(b.matches('.pprice')){const d=b.querySelector('span').getBoundingClientRect(),B=b.getBoundingClientRect(),k=document.createElement('canvas').getContext('2d');k.font=c.font;const w=i.value.length*k.measureText('0').width;r.gap=i.value&&c.textAlign!=='center'?-99:i.value?B.left+(B.width+12)/2-w/2-d.right:2;r.st=[...b.parentElement.querySelectorAll('.pstep')].map(e=>Math.sign(e.getBoundingClientRect().left-B.left))}return r}"""
def test(pg,ph,n,sel):
    q=pg.locator(sel).first
    if not q.count():return ok((ph,n,sel),0,'missing')
    q.focus();pg.wait_for_timeout(150);r=pg.evaluate(Q,sel);ok((ph,n,sel),r['foc'] and r['frame'] and r['self']==1 and ('gap' not in r or (1<=r['gap']<=4.5 and r['st']==[-1,1])) and bool(r['fade'])==(ph and n!='ask') and (not r['fade'] or r['dim']=='0.3'),r)
    if 'gap' in r:
        q.fill('');q.press_sequentially('1234',delay=50);pg.wait_for_timeout(150);r=pg.evaluate(Q,sel);ok((ph,n,sel,'typed'),r['foc'] and 1<=r['gap']<=4.5 and bool(r['fade'])==ph,r)
        up=q.locator('xpath=../following-sibling::button[contains(@class,"pstep")]').first;up.click();pg.wait_for_timeout(150);r=pg.evaluate(Q,sel);ok((ph,n,sel,'step'),1<=r['gap']<=4.5 and r['fade']==0,r)
    pg.evaluate("document.activeElement.blur()");ok((ph,n,sel,'back'),pg.evaluate("document.querySelectorAll('.ffade').length")==0)
colls=[{'id':'at','name':'Atari carts','desc':'','side':'have','vis':'private','created':1,'items':[{'ref':'g:atari2600:%d'%k,'cond':'','note':'','photos':[],'added':1} for k in (7,25,62)]}]
with sync_playwright() as pw:
    br=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for ph in(True,False):
        ctx,pg,errs=page(br,ph,ph,"localStorage.setItem('ck-colls',%s)"%json.dumps(json.dumps(colls)));pg.goto(BASE+'#g-n64-420');pg.wait_for_timeout(5000)
        for n,js,L in D:
            pg.evaluate("()=>{for(const i of['intm','ckask'])document.getElementById(i).hidden=true;"+js+"}");pg.wait_for_timeout(900)
            for s in L:test(pg,ph,n,s)
        pg.evaluate("()=>{for(const i of['intm','ckask'])document.getElementById(i).hidden=true}")
        go(pg,'#basket-at',3000);pg.reload();pg.wait_for_timeout(5000);g=pg.locator('[data-bkgo]').first
        if g.count():
            g.click();pg.wait_for_timeout(1000)
            pg.locator('[data-glm=lot]').first.click();pg.wait_for_timeout(600)
            if pg.locator('#glname').count():test(pg,ph,'golive','#glname');pg.locator('#glname').focus()
            pg.screenshot(path=f'/tmp/gl_{int(ph)}_0.png')
            if not pg.locator('#gllp').count():pg.locator('[data-gllot]').first.click();pg.wait_for_timeout(600)
            test(pg,ph,'golive','#gllp');pg.evaluate("document.getElementById('intm').hidden=true");g.click();pg.wait_for_timeout(900)
            pg.locator('[data-glm]:not([data-glm=lot])').first.click();pg.wait_for_timeout(600);i=pg.locator('.glpin input').first
            if i.count():i.focus();pg.wait_for_timeout(200);ok((ph,'piece price'),pg.evaluate("document.querySelector('.glpin:focus-within').matches('.ffr')&&getComputedStyle(document.activeElement).boxShadow==='none'&&!document.activeElement.closest('.ffade')&&!document.activeElement.closest('.glr').querySelector('.ffade')"))
            else:ok((ph,'piece price'),0,'missing')
            pg.screenshot(path=f'/tmp/gl_{int(ph)}_1.png')
        else:ok((ph,'go live sheet'),0)
        ok((ph,errs),not [e for e in errs if 'ERR_FAILED' not in e]);ctx.close()
print('FAILS',F)
