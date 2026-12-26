# Dec 24: card grading. Boards show company + exact grade; the ticket asks for them and won't post without; each company offers only its own grades;
# old saves move over; a collection card is worth its own condition; crossing needs the same grade
import json,re,time;NOW=int(time.time()*1000)
exec(open('/home/claude/cobrakind/tools/audit/buttons.py').read().split('out={}')[0])
F=[];C='pkmn-base1-4'
OLD="if(!localStorage.getItem('seeded')){localStorage.setItem('seeded','1');"+"localStorage.setItem('ck-posts',%s);localStorage.setItem('ck-colls',%s);localStorage.setItem('ck-watch',%s)}"%tuple(json.dumps(json.dumps(x)) for x in (
 [{'id':1,'side':'sell','title':'Charizard','price':777,'cat':'pokemon-tcg','href':'#'+C,'item':'pkmnbase1-4','condName':'Played','cond':5,'ed':0,'days':'30 days','ts':NOW},{'id':2,'side':'bid','title':'F-Zero','price':3,'cat':'retro-video-games','href':'#g-snes-431','item':'snes431','condName':'Complete in box','cond':1,'days':'30 days','ts':NOW}],
 [{'id':'mystuff','name':'All my stuff','side':'have','vis':'private','created':1,'all':1,'items':[{'ref':'pkmn:base1-4','cond':'Graded 9','added':1},{'ref':'pkmn:base1-2','cond':'Played','added':2},{'ref':'pkmn:base1-15','cond':'','added':3}]}],
 [{'ref':'pkmn:base1-4','c':3,'e':0,'at':1},{'ref':'pm:1062','c':1,'e':0,'at':1}]))
with sync_playwright() as pw:
    br=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for ph in (False,True):
        ctx,pg,errs=page(br,ph,ph,OLD);pg.goto(BASE+'#'+C);pg.wait_for_timeout(4000)
        L=pg.evaluate("['ck-posts','ck-colls','ck-watch'].map(k=>JSON.parse(localStorage.getItem(k)))")
        g=[[p['cond'],p['condName']] for p in L[0]]+[i['cond'] for i in L[1][0]['items']]+[w['c'] for w in L[2]]
        if g!=[[7,'Moderately played'],[1,'Complete in box'],'Graded 9','Moderately played','',5,1]:F.append(('move',g))
        chips=pg.evaluate("[...document.querySelectorAll('.ghead [data-c]')].map(b=>b.textContent)")
        if len(chips)!=11 or 'Near mint' not in pg.evaluate("document.querySelector('.ghead [data-c].on').textContent"):F.append(('chips',chips))
        rows=lambda:pg.evaluate("[...document.querySelectorAll('.dpb:not(.rvb) .dpc[data-dpk]')].map(r=>[r.classList.contains('a')?'w':'o',(r.querySelector('.dpcd')||{}).textContent])")
        for c,rx in (('0',r'^(PSA 10|BGS 10 (Pristine|Black Label)|(CGC|SGC|TAG) 10( Pristine)?)$'),('1',r'^(BGS|CGC|SGC) 9\.5$'),('2',r'^(PSA|BGS|CGC|SGC|TAG) 9$'),('3',r'^(PSA|BGS|CGC|SGC|TAG) 8(\.5)?$'),('4',r'^(PSA|BGS|CGC|SGC|TAG) [1-7](\.5)?$'),('5','^Near mint$')):
            pg.evaluate("c=>document.querySelector(`.ghead [data-c=\"${c}\"]`).click()",c);pg.wait_for_timeout(900);R=rows()
            if c=='5':R=[[s,t or 'Near mint'] if not t else [s,'repeated'] for s,t in R]# Dec 25: the picked ungraded condition isn't said again on its rows
            if not R or any(not re.match(rx,t or '') for s,t in R if s=='o') or any(not re.match(rx,(t or '').replace('Graded','PSA')) and not(c=='1' and t=='Graded 9.5') for s,t in R if s=='w'):F.append(('rows',ph,c,R[:8]))
            if c=='2':pg.evaluate("document.querySelector('.dpb .dph').scrollIntoView();scrollBy(0,-170)");pg.wait_for_timeout(400);pg.screenshot(path=f'/tmp/gr{int(ph)}_board.png');best=pg.evaluate("[...document.querySelectorAll('.dpb:not(.rvb) .dpc.b[data-dpk]')].map(r=>[+r.querySelector('.dppx').textContent.replace(/[^\\d]/g,''),r.querySelector('.dpcd').textContent])")
        # sell ticket from the Graded 9 board
        pg.evaluate("document.querySelector('.ghead [data-c=\"2\"]').click()");pg.wait_for_timeout(900);pg.evaluate("document.querySelector('#app [data-act=b]').click()");pg.wait_for_timeout(900)
        go_=lambda:pg.evaluate("(b=>[b.textContent.trim(),b.disabled])(document.querySelector('#intm [data-go]'))")
        click=lambda s:(pg.evaluate("s=>document.querySelector('#intm '+s).click()",s),pg.wait_for_timeout(250))
        pg.fill('#pprice','90000');pg.fill('[data-f=note]','Clean copy');pg.wait_for_timeout(200)
        if go_()!=['Pick the grading company',True]:F.append(('needs company',go_()))
        opts=lambda:pg.evaluate("[...document.querySelectorAll('#intm [data-grg] option')].map(o=>o.textContent)")
        click('[data-gro=PSA]');o1=opts()
        if go_()[1] or any('9.5' in x for x in o1) or '10 Gem Mint' not in o1 or '9 Mint' not in o1:F.append(('PSA',go_(),o1[:4]))
        click('[data-gro=BGS]');o2=opts()
        if o2[1:4]!=['10 Black Label','10 Pristine','9.5 Gem Mint']:F.append(('BGS',o2[:5]))
        click('[data-gro=Other]')
        if go_()!=['Name the grading company',True]:F.append(('other',go_()))
        click('[data-gro=PSA]');pg.fill('#intm [data-grx]','8123 4567!');pg.evaluate("document.querySelector('#intm .grp').scrollIntoView({block:'center'})");pg.wait_for_timeout(300);pg.screenshot(path=f'/tmp/gr{int(ph)}_ticket.png')
        click('[data-go]');pg.wait_for_timeout(1200);P=pg.evaluate("JSON.parse(localStorage.getItem('ck-posts'))[0]")
        if (P['condName'],P['cond'],P.get('grade',{}).get('cert'))!=('PSA 9',2,'81234567'):F.append(('saved',P))
        pg.evaluate("(()=>{const m=document.getElementById('intm');m.hidden=true})()");go(pg,'#home',800);go(pg,'#'+C,2500);pg.evaluate("document.querySelector('.ghead [data-c=\"2\"]').click()");pg.wait_for_timeout(1200)
        me=pg.evaluate("[...document.querySelectorAll('.dpc.dpme')].map(r=>r.querySelector('.dpcd').textContent)")
        if me!=['PSA 9']:F.append(('my row',me))
        pg.evaluate("document.querySelector('.dpc.dpme').click()");pg.wait_for_timeout(2500);t=pg.evaluate("document.querySelector('.ppfacts').innerText.replace(/\\s+/g,' ')")
        if 'PSA 9' not in t or '81234567' not in t:F.append(('listing',t[:200]))
        # want: any company crosses every 9, a company only its own
        go(pg,'#'+C,2500);pg.evaluate("document.querySelector('.ghead [data-c=\"2\"]').click()");pg.wait_for_timeout(900);n=[]
        for co in ('""','TAG'):
            pg.evaluate("document.querySelector('#app [data-act=a]').click()");pg.wait_for_timeout(800);pg.fill('#pprice','60000');click(f'[data-gro={co}]');click('[data-go]');pg.wait_for_timeout(900)
            n.append(pg.evaluate("[!!document.querySelector('#intm .xsheet:not([hidden])')&&!document.getElementById('intm').hidden,[...document.querySelectorAll('#intm .xsl3')].map(e=>e.textContent.split(' · ')[0])]"));pg.evaluate("document.getElementById('intm').hidden=true")
            if co=='""':pg.screenshot(path=f'/tmp/gr{int(ph)}_x.png')
        if not n[0][0] or not all(x.endswith(' 9') for x in n[0][1]) or any(x!='TAG 9' for x in n[1][1]):F.append(('cross',n))
        # collection values follow the condition
        go(pg,'#basket-mystuff',2800);v=pg.evaluate("[...document.querySelectorAll('.pfr,.pftrow')].map(r=>[(r.querySelector('.pft2,.pftn')||r).innerText.replace(/\\n/g,' '),(r.querySelector('.pfrvv>b,.pftv>b')||{}).textContent])");print(ph,v,n,best[:3])
        F+=[e for e in errs if 'PAGEERR' in e];ctx.close()
print('FAILS',len(F),F)
