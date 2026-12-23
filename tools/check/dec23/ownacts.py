# (JD, Dec 23 16:55) your own listing's buttons: Edit / Cancel (red) / Manage on one row on phones, dark and light.
exec(open('/tmp/bk/bx.py').read().split('\ntag=')[0])
import json
colls=[{'id':'mpriv','name':'Garage shelf','desc':'','side':'have','vis':'private','created':1,'items':[{'ref':r,'cond':'Complete in box','note':'','photos':[],'added':1} for r in ['g:snes:1674','g:snes:340']]}]
INIT="try{localStorage.setItem('ck-colls',%s);localStorage.removeItem('ck-posts')}catch(e){}"%json.dumps(json.dumps(colls))
from PIL import Image
F=[];S=[]
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for light in (False,True):
        ctx,pg,errs=page(b,True,light,SEED+';'+IMG+W+';'+INIT);pg.goto(BASE+'#home');pg.wait_for_timeout(2000)
        h='#post-bkmprivx0';pg.goto(BASE+h);pg.wait_for_timeout(2500)
        print(' draft',pg.evaluate("[...document.querySelectorAll('.ppacts .pa')].map(a=>a.textContent)"))
        pg.evaluate("document.querySelector('.ppacts [data-pubkey]').click()");pg.wait_for_timeout(900)
        pg.evaluate("document.querySelector('#intm [data-go]').click()");pg.wait_for_timeout(1800)
        i=pg.evaluate("()=>{const a=document.querySelector('.ppacts');if(!a)return null;const B=[...a.children];return {t:B.map(x=>x.textContent.trim()),tops:B.map(x=>Math.round(x.getBoundingClientRect().top)),h:B.map(x=>Math.round(x.getBoundingClientRect().height)),cx:B.filter(x=>x.classList.contains('pacx')).map(x=>getComputedStyle(x).color)}}")
        print('light' if light else 'dark',h,i,errs[:1])
        if not i or len(set(i['tops']))!=1 or i['t'][:3]!=['Edit','Cancel','Manage']:F.append(i)
        y=pg.evaluate("document.querySelector('.ppacts').getBoundingClientRect().top")
        pg.screenshot(path='/tmp/o.png',clip={'x':0,'y':max(0,y-200),'width':390,'height':320});S.append(Image.open('/tmp/o.png').copy());ctx.close()
if S:
    im=Image.new('RGB',(S[0].width*len(S)+10,S[0].height),'red');x=0
    for s_ in S:im.paste(s_,(x,0));x+=s_.width+10
    im.save('/tmp/ownacts.png')
print('FAILS',len(F),F)
