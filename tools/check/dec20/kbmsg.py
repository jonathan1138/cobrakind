# Dec 20: the keyboard Done button stays hidden in Messages (chat box #cmsg) and still shows for other fields
import sys,os;exec(open('/home/claude/cobrakind/tools/audit/buttons.py').read().split('out={}')[0])
SEED=open('/home/claude/cobrakind/tools/check/chat/flow_shots.py').read().split('SEED=r"""')[1].split('"""')[0]
F=[]
with sync_playwright() as pw:
    br=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(br,True,False,INIT+SEED)
    pg.goto(BASE+'#home');pg.wait_for_timeout(900);go(pg,'#messages-105',2000)
    has=pg.locator('#cmsg').count()>0
    if has:pg.locator('#cmsg').tap();pg.wait_for_timeout(400)
    print('cmsg',has)
    if not has:F.append('no chat box')
    h=pg.evaluate("document.getElementById('kbdone').hidden");print('done hidden in chat',h)
    if not h:F.append('shown in chat')
    go(pg,'#search',1800)
    pg.evaluate("(()=>{const i=[...document.querySelectorAll('#app input[type=search],#app input[type=text]')].find(x=>x.offsetParent);i&&i.focus()})()");pg.wait_for_timeout(400)
    h2=pg.evaluate("document.getElementById('kbdone').hidden");print('done hidden on search',h2)
    if h2:F.append('missing on search')
    print('errs',[e for e in errs if 'ERR_FAILED' not in e][:3]);ctx.close();br.close()
print('FAILS',len(F),F)
