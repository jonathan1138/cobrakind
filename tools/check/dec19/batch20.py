# Dec 19 (JD, 3:17–3:30 pm notes): reviews name bold; "Collections performance"; Posted in market chip in your basket (list and
# preview); your basket Preview keeps the row list and the cards together; market picker Markets | Listings with Clear history;
# desktop sell side name closer to the price; someone else's basket Preview | List styled. Desktop 1227 and phone, light and dark.
# Pictures in /tmp/simp/b20. FAILS counts broken expectations.
import sys,os;exec(open('/home/claude/cobrakind/tools/audit/buttons.py').read().split('out={}')[0])
OUT='/tmp/simp/b20';F=0
def chk(c,msg):
    global F
    if not c:F+=1;print('  FAIL',msg)
with sync_playwright() as pw:
    br=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for dev in ('d','p'):
     for light in (True,False):
        tag=dev+('l' if light else 'k');ctx,pg,errs=page(br,dev=='p',light,INIT+";try{localStorage.setItem('ck-pfview2','list')}catch(e){}");gfonts.use(pg)
        if dev=='d':pg.set_viewport_size({'width':1227,'height':900})
        pg.goto(BASE+'#home');pg.wait_for_timeout(900)
        # reviews
        go(pg,'#g-snes-431',3000);pg.evaluate("document.querySelector('#app .msr').click()");pg.wait_for_timeout(2200)
        fw=pg.evaluate("(()=>{const b=[...document.querySelectorAll('#app .rvtop b.rvnm')].find(x=>x.offsetParent);return b?getComputedStyle(b).fontWeight:null})()")
        chk(fw and int(fw)>=600,f'{tag} review name weight {fw}')
        pg.evaluate("(()=>{const e=document.querySelector('#app .hmbook');e&&e.scrollIntoView({block:'start'})})()");pg.wait_for_timeout(300);pg.screenshot(path=f'{OUT}/{tag}_reviews.png')
        # sell side gap (desktop)
        pg.evaluate("document.querySelector('#app .msr')&&[...document.querySelectorAll('#app .msr, #app [data-mode]')].find(b=>/market/i.test(b.textContent))?.click()");go(pg,'#g-snes-431',2600)
        if dev=='d':
            g=pg.evaluate("(()=>[...document.querySelectorAll('#app .hmbook .hmob .hmc.b.dpc')].slice(0,6).map(c=>{const p=c.querySelector('b.dppx'),r=document.createRange();r.selectNodeContents(p);return [Math.round(c.querySelector('.dpn').getBoundingClientRect().left-r.getBoundingClientRect().right),Math.round(c.querySelector('.dpn').getBoundingClientRect().left)]}))()")
            print(tag,'sell gap text->name',g);chk(g and all(15<=x[0]<=40 for x in g) and len(set(x[1] for x in g))==1,f'{tag} sell gap {g}')
            pg.evaluate("(()=>{const e=document.querySelector('#app .hmbook');e&&e.scrollIntoView({block:'start'})})()");pg.wait_for_timeout(300);pg.screenshot(path=f'{OUT}/{tag}_board.png')
        # picker: markets then listings
        pg.evaluate("document.querySelector('#mkp').click()");pg.wait_for_timeout(700);pg.screenshot(path=f'{OUT}/{tag}_pick_m.png')
        sw=pg.evaluate("[...document.querySelectorAll('#mkpm [data-mkpt]')].map(b=>b.textContent+(b.classList.contains('on')?'*':''))")
        chk(sw==['Markets*','Listings'],f'{tag} switch {sw}')
        pg.evaluate("document.querySelector('#mkpm [data-mkpt=l]').click()");pg.wait_for_timeout(700)
        L=pg.evaluate("(()=>({open:!document.querySelector('#mkpm').hidden,rows:[...document.querySelectorAll('#mkpm .mkpbd a')].map(a=>a.getAttribute('href')+' '+a.querySelector('b').textContent),clr:document.querySelector('#mkpm [data-mkpclr]').textContent}))()")
        print(tag,'listings',L);chk(L['open'] and any('#g-snes-431' in r for r in L['rows']),f'{tag} listings {L}')
        pg.screenshot(path=f'{OUT}/{tag}_pick_l.png')
        pg.evaluate("document.querySelector('#mkpm [data-mkpclr]').click()");pg.wait_for_timeout(700)
        L2=pg.evaluate("(()=>({open:!document.querySelector('#mkpm').hidden,rows:document.querySelectorAll('#mkpm .mkpbd a').length,dis:document.querySelector('#mkpm [data-mkpclr]').disabled}))()")
        chk(L2['open'] and L2['rows']==0 and L2['dis'],f'{tag} clear {L2}')
        pg.evaluate("document.querySelector('#mkpm [data-mkpt=m]').click()");pg.wait_for_timeout(500)
        pg.evaluate("document.querySelector('#mkpm [data-mkpclr]').click()");pg.wait_for_timeout(500)
        M2=pg.evaluate("[...document.querySelectorAll('#mkpm h4')].map(h=>h.textContent)");chk('Recently visited' not in M2,f'{tag} market clear {M2}')
        pg.keyboard.press('Escape');pg.wait_for_timeout(300)
        # own basket list: posted chip + rename
        go(pg,'#basket-mystuff',3200)
        ps=pg.evaluate("[...document.querySelectorAll('#app .pfr')].filter(r=>r.querySelector('i.pfposted')).map(r=>r.querySelector('.pft2 b').textContent)")
        print(tag,'posted rows',ps);chk(ps==['F-Zero'],f'{tag} posted {ps}')
        lk=pg.evaluate("(()=>{const b=document.querySelector('#app [data-pfperf]');return b?b.textContent.trim():null})()");chk(lk and lk.startswith('Collections performance'),f'{tag} link {lk}')
        pg.screenshot(path=f'{OUT}/{tag}_basket_top.png')
        pg.evaluate("(()=>{const e=[...document.querySelectorAll('#app .pfr')].find(r=>r.querySelector('i.pfposted'));e&&e.scrollIntoView({block:'center'})})()");pg.wait_for_timeout(300);pg.screenshot(path=f'{OUT}/{tag}_basket_list.png')
        # own basket preview sync
        pg.evaluate("[...document.querySelectorAll('#app [data-pfview=preview]')].find(x=>x.offsetParent).click()");pg.wait_for_timeout(1800)
        n=pg.evaluate("document.querySelectorAll('#app .bxsp .bxli').length")
        if n>=3:
            pg.evaluate("document.querySelectorAll('#app .bxsp .bxli')[2].click()");pg.wait_for_timeout(1500)
            s1=pg.evaluate("(()=>{const V=document.querySelector('#app .bxsv'),P=[...V.querySelectorAll('.bxpv')],c=P.findIndex(p=>p.classList.contains('cur')),r=V.getBoundingClientRect(),p=P[2].getBoundingClientRect();return {cur:c,on:[...document.querySelectorAll('#app .bxli')].findIndex(b=>b.classList.contains('on')),mid:Math.round(p.top+p.height/2-(r.top+r.height/2))}})()")
            pg.evaluate("(()=>{const V=document.querySelector('#app .bxsv'),P=V.querySelectorAll('.bxpv');V.scrollTo({top:P[0].offsetTop-V.offsetTop})})()");pg.wait_for_timeout(1500)
            s2=pg.evaluate("[...document.querySelectorAll('#app .bxli')].findIndex(b=>b.classList.contains('on'))")
            print(tag,'preview tap row 3',s1,'scrolled to first ->',s2);chk(s1['cur']==2 and s1['on']==2 and abs(s1['mid'])<40 and s2==0,f'{tag} preview {s1} {s2}')
            pg.evaluate("document.querySelectorAll('#app .bxsp .bxli')[3].click()");pg.wait_for_timeout(1300)
            pg.evaluate("(()=>{const e=document.querySelector('#app .bxsp');e&&e.scrollIntoView({block:'start'})})()");pg.wait_for_timeout(400);pg.screenshot(path=f'{OUT}/{tag}_basket_prev.png')
        else:chk(False,f'{tag} preview rows {n}')
        # someone else's basket switch
        go(pg,'#basket-b1',3000)
        sw=pg.evaluate("(()=>{const b=[...document.querySelectorAll('#app .bxvw>button')].find(x=>x.offsetParent);if(!b)return null;const c=getComputedStyle(b),w=getComputedStyle(b.parentElement);return {r:c.borderTopLeftRadius,pr:w.borderTopLeftRadius,bg:c.backgroundColor}})()")
        print(tag,'visitor switch',sw);chk(sw and sw['pr']!='0px',f'{tag} visitor switch {sw}')
        pg.evaluate("(()=>{const e=document.querySelector('#app .bxvw');e&&e.scrollIntoView({block:'center'})})()");pg.wait_for_timeout(300);pg.screenshot(path=f'{OUT}/{tag}_visitor.png')
        e=[x for x in errs if 'ERR_FAILED' not in x];chk(not e,f'{tag} errors {e[:3]}');ctx.close()
    br.close()
print('FAILS',F)
