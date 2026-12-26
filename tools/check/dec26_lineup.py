# Dec 26 11:24, 11:27: This market and Reviews line up: figures, tabs, chips, board heading, its words' edges and its first row; a board with no posts has the same heading (phone)
exec(open('/home/claude/cobrakind/tools/audit/buttons.py').read().split('out={}')[0])
F=0
Q="""()=>{const o={};const g=(k,q,f)=>{const e=[...document.querySelectorAll(q)].find(e=>e.offsetWidth&&!e.closest('[inert]'));if(e)o[k]=f(e.getBoundingClientRect()).map(v=>Math.round(v*2)/2)};
 const T=r=>[r.top,r.height];g('figs','#app .figs',T);g('label','#app .figs p',T);g('figure','#app .figs .d',T);g('tabs','#app .modesw',T);g('chip','#app .gpb .pill,#app .ghead .pill',T);g('board','#app .book',r=>[r.top]);
 g('head','#app .hmobh .a,#app .bkh .ka',r=>[(r.top+r.bottom)/2,r.left]);g('headR','#app .hmobh .b,#app .bkh .kb',r=>[r.right]);g('list','#app .hmob',r=>[r.top,r.left,r.right]);g('first','#app .hmob .hmc',r=>[r.top]);return o}"""
with sync_playwright() as pw:
    br=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for ph in(True,False):
        ctx,pg,errs=page(br,ph,True,INIT)
        for h in('#g-snes-431','#pm-1062','#pm-20'):
            pg.goto(BASE+h);pg.wait_for_timeout(3500);R=[]
            for q in('#app .msm','#app .msr'):
                pg.evaluate("q=>[...document.querySelectorAll(q)].find(e=>e.offsetWidth&&!e.closest('[inert]')).click()",q);pg.wait_for_timeout(1800);R.append(pg.evaluate(Q))
            for k in R[0]:
                if h=='#pm-20' and not ph and k in('head','headR'):continue   # with a mouse the empty board has its big buttons there
                if k in R[1] and any(abs(a-b)>1 for a,b in zip(R[0][k],R[1][k])):F+=1;print('FAIL',ph,h,k,R[0][k],R[1][k])
        F+=len([e for e in errs if 'ERR_' not in e]);ctx.close()
print('FAILS',F)
