# Dec 16: trade offer rows show where each offer stands; trade page boxes on white
import sys,json,time;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet');sys.path.insert(0,'/home/claude/cobrakind/tools/check')
from harness import *
import gfonts
from playwright.sync_api import sync_playwright
now=int(time.time()*1000)
it=lambda t,v:{'ref':'g:snes:1887','t':t,'v':v,'c':1}
def T(i,d,st,nm,side='sell'):
    return {'id':now-i,'dir':d,'with':{'n':nm,'ini':nm[:2].upper(),'ac':'#888','st':4},'post':{'key':'x%d'%i,'t':'Game %d'%i,'href':'#post-x%d'%i,'itemHref':'#g-snes-1887','side':side,'price':100},'give':[dict(it('EarthBound',100),lock=1)],'get':[it('Zelda',90)],'cash':0,'msg':'Happy to meet Saturday.','status':st,'ts':now-i*1000,'hist':[{'ts':now-i,'by':'them','what':'Sent the offer'}]}
TR=[T(0,'in','pending','Mike R.'),T(1,'out','pending','Priya S.','want'),T(2,'in','counter','Gwen A.'),T(3,'out','counter','Noah P.'),T(4,'in','accepted','Rosa V.'),T(5,'out','declined','Sam K.'),T(6,'in','declined','Lee T.'),T(7,'out','withdrawn','Ana B.')]
WANT=[('Your turn','Offer received'),('Waiting','Offer sent'),('Waiting','You countered'),('Your turn','Noah countered'),('Confirm','Rosa agreed'),('Declined','By Sam'),('Declined','By you'),('Withdrawn','By you')]
INIT="try{localStorage.setItem('ck-trades',%s)}catch(e){}"%json.dumps(json.dumps(TR))
F=0
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for phone in [True,False]:
      for light in [True,False]:
        ctx,pg,errs=page(b,phone,light,INIT);gfonts.use(pg)
        pg.goto(BASE+'#me-deals');pg.wait_for_timeout(2500)
        r=pg.evaluate("[...document.querySelectorAll('.trrowd .mpk.trk')].map(k=>[k.querySelector('b').textContent,k.querySelector('i').textContent,k.closest('a').querySelector('.mpt b').textContent,k.getBoundingClientRect().width|0])")
        got={x[2]:(x[0],x[1]) for x in r};
        for i,w in enumerate(WANT):
            if got.get('Game %d'%i)!=w:print('BAD',i,got.get('Game %d'%i),w);F+=1
        if any(x[3]<70 for x in r):print('narrow',r);F+=1
        tag=('p' if phone else 'd')+('l' if light else 'k')
        pg.evaluate("document.querySelector('.trrowd').scrollIntoView({block:'start'});scrollBy(0,-90)");pg.wait_for_timeout(400)
        pg.screenshot(path=f'/tmp/ks/trs_{tag}.png')
        pg.goto(BASE+'#trade-%d'%now);pg.wait_for_timeout(2500)
        bg=pg.evaluate("['.trtot','.trcar','.trmsg','.trhist'].map(s=>{const e=document.querySelector('.trpage '+s);return e?getComputedStyle(e).backgroundColor:null})")
        print(tag,'bg',bg)
        if len(set(bg))!=1 or None in bg:F+=1
        pg.evaluate("scrollTo(0,280)");pg.wait_for_timeout(300);pg.screenshot(path=f'/tmp/ks/trp_{tag}.png')
        e=[x for x in errs if 'ERR_FAILED' not in x];F+=len(e);e and print(e);ctx.close()
    b.close()
print('FAILS',F)
