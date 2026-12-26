# Dec 24: a condition can be set from the item's pop-up (any basket of yours) and from your own listing
exec(open('/home/claude/cobrakind/tools/audit/buttons.py').read().split('out={}')[0])
F=[];LOT="if(!localStorage.getItem('sd')){localStorage.setItem('sd','1');localStorage.setItem('ck-colls',JSON.stringify([{id:'mystuff',name:'All my stuff',side:'have',vis:'private',created:1,all:1,items:[{ref:'pkmn:base1-4',cond:'',added:1},{ref:'g:snes:431',cond:'',added:2}]},{id:'lot9',name:'Lot nine',side:'have',vis:'sale',sale:{pieces:1,at:Date.now(),ask:900},created:2,items:[{ref:'pkmn:base1-2',cond:'',ask:900,added:1}]},{id:'want9',name:'Want nine',side:'want',vis:'private',created:3,items:[{ref:'pkmn:base1-15',cond:'',added:1}]}]))}"
with sync_playwright() as pw:
    br=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for ph in (True,False):
        ctx,pg,errs=page(br,ph,ph,LOT);W=pg.wait_for_timeout;pg.goto(BASE+'#basket-mystuff');W(4000)
        items=lambda i:pg.evaluate("i=>JSON.parse(localStorage.getItem('ck-colls'))[i].items",i)
        ck=lambda s:(pg.evaluate("s=>document.querySelector('#intm '+s).click()",s),W(300))
        popn=lambda n:(pg.evaluate("n=>[...document.querySelectorAll('#app [data-itd]')].filter(e=>(e.textContent+(e.getAttribute('aria-label')||'')+((e.closest('.pfr,.pftrow,tr,.bxr,.clit')||{}).textContent||'')).includes(n))[0].click()",n),W(900))
        tag=lambda:pg.evaluate("[(document.querySelector('#intm .dtt')||{}).textContent,[...document.querySelectorAll('#intm .dtfacts>div')].find(d=>/^Condition/.test(d.textContent)).textContent]")
        popn('Charizard')
        if tag()!=['Set condition','ConditionCondition not set']:F.append(('unset',ph,tag()))
        if ph:pg.screenshot(path='/tmp/s1.png')
        b=pg.evaluate("(r=>[r.x+r.width/2,r.y+r.height/2])(document.querySelector('#intm .dtt button').getBoundingClientRect())");pg.touchscreen.tap(*b) if ph else pg.mouse.click(*b);W(900)
        if pg.evaluate("(b=>[b.textContent,b.disabled])(document.querySelector('[data-cdgo]'))")!=['Pick a condition',True]:F.append(('needs',ph))
        ck('[data-grk=gr]');ck('[data-gro=PSA]');pg.select_option('#intm [data-grg]','9',force=True);W(300);pg.fill('#intm [data-grx]','4455');ph and pg.screenshot(path='/tmp/s2.png');ck('[data-cdgo]');W(2500)
        i=items(0)[0]
        if (i['cond'],i.get('cert'))!=('PSA 9','4455') or tag()!=['PSA 9','ConditionPSA 9']:F.append(('set',ph,i,tag()))
        ph and pg.screenshot(path='/tmp/s3.png')
        pg.evaluate("document.getElementById('intm').hidden=true");popn('F-Zero');ck('.dtt button');W(700);ck('[data-cdv]:nth-child(2)');ck('[data-cdgo]');W(2000)
        if not items(0)[1]['cond']:F.append(('game',ph,items(0)[1]))
        go(pg,'#basket-want9',2500);popn('Venusaur');t=tag();ck('.dtt button');W(700);ck('[data-grk=gr]');pg.select_option('#intm [data-grg]','9',force=True);W(300);ck('[data-cdgo]');W(2000)
        if t[0]!='Any condition' or items(2)[0]['cond']!='Graded 9':F.append(('want',ph,t,items(2)))
        # your listing: a piece for sale from a lot, then a post of your own
        go(pg,'#pkmn-base1-2',2800);pg.evaluate("document.querySelector('.dpc.dpme').click()");W(2500);a=pg.evaluate("(document.querySelector('.ppfacts .cdset')||{}).textContent");ph and pg.screenshot(path='/tmp/s4.png');pg.evaluate("document.querySelector('.ppfacts .cdset').click()");W(900);ck('[data-grk=raw]');ck('[data-grc="6"]');ck('[data-cdgo]');W(3000)
        b=pg.evaluate("(document.querySelector('.ppfacts .cdset')||{}).textContent")
        if a!='Set condition' or b!='Lightly played Change' or items(1)[0]['cond']!='Lightly played':F.append(('lot listing',ph,a,b,items(1),pg.evaluate("location.hash")))
        go(pg,'#pkmn-base1-4',2800);pg.evaluate("document.querySelector('#app [data-act=b]').click()");W(900);pg.fill('#pprice','90000');pg.fill('[data-f=note]','Clean copy');ck('[data-go]');W(900);pg.evaluate("[...document.querySelectorAll('button,a')].filter(b=>/See your listing/.test(b.textContent)).pop().click()");W(3000)
        pg.evaluate("document.querySelector('.ppfacts .cdset').click()");W(1500);ck('[data-grk=raw]');ck('[data-grc="8"]');ck('[data-go]');W(1500);p=pg.evaluate("JSON.parse(localStorage.getItem('ck-posts'))")
        if [q['condName'] for q in p]!=['Heavily played']:F.append(('post',ph,p))
        go(pg,'#home',1500);print(ph);F+=[e for e in errs if 'PAGEERR' in e];ctx.close()
print('FAILS',len(F),F)
