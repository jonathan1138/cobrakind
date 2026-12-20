# Dec 20: Active chats only offer Archive; an archived chat offers Restore and Delete
import sys,os;exec(open('/home/claude/cobrakind/tools/audit/buttons.py').read().split('out={}')[0])
F=[]
with sync_playwright() as pw:
    br=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(br,True,True,INIT)
    pg.goto(BASE+'#home');pg.wait_for_timeout(900);go(pg,'#messages',2500)
    M=lambda: pg.evaluate("[...document.querySelectorAll('.thmenu [data-tha]')].map(b=>b.dataset.tha).join(',')")
    pg.evaluate("document.querySelector('.thr .thmore').click()");pg.wait_for_timeout(300);a=M();print('active menu',a)
    if a!='arc':F.append(('active',a))
    pg.evaluate("document.querySelector('.thmenu [data-tha=arc]').click()");pg.wait_for_timeout(900)
    pg.evaluate("[...document.querySelectorAll('.seg.arcsw button')][2].click()");pg.wait_for_timeout(900)
    pg.evaluate("document.querySelector('.thr .thmore').click()");pg.wait_for_timeout(300);b=M();print('archived menu',b)
    if b!='rest,del':F.append(('arch',b))
    pg.evaluate("document.querySelector('.thmenu [data-tha=rest]').click()");pg.wait_for_timeout(900)
    seg=pg.evaluate("(document.querySelector('.seg.arcsw button.on')||{}).textContent");print('after restore',seg)
    if 'Active' not in (seg or ''):F.append(('rest',seg))
    print('errs',[e for e in errs if 'ERR_FAILED' not in e][:3]);ctx.close();br.close()
print('FAILS',len(F),F)
