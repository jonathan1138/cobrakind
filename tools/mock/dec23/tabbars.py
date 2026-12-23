# (Dec 23) mock: every market tab's own bar in the Recent / Stats time-frame style (grey track, white chosen pill), light + dark
exec(open('/tmp/bk/bx.py').read().split('\ntag=')[0])
from PIL import Image,ImageDraw,ImageFont
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',26)
Z=':is(#a#a#a#a#a#a#a#a#a#a#a#a,b)'
def seg(track,btn,on):
    return f"""html body {track}{Z.replace('b)','div)')}{{display:flex!important;width:fit-content!important;max-width:100%;margin:0 auto 12px!important;padding:3px!important;gap:0!important;border-radius:11px!important;border:0!important;box-shadow:none!important;background:light-dark(rgba(0,0,0,.08),rgba(255,255,255,.08))!important}}
html body {track}{Z.replace('b)','div)')} {btn}{{flex:none!important;height:28px!important;min-height:0!important;padding:0 14px!important;border:0!important;border-radius:8px!important;background:transparent!important;box-shadow:none!important;font:400 13px Inter,sans-serif!important;color:light-dark(#262626,#d9d9d9)!important;display:inline-flex!important;align-items:center;gap:4px}}
html body {track}{Z.replace('b)','div)')} {btn} small{{font:500 11px Inter,sans-serif!important;color:light-dark(#6b6b6b,#a8a8a8)!important;margin:0!important}}
html body {track}{Z.replace('b)','div)')} {on}{{background:light-dark(#fff,rgba(255,255,255,.16))!important;color:light-dark(#000,#fff)!important;font-weight:700!important;box-shadow:light-dark(rgba(0,0,0,.22),rgba(0,0,0,.4)) 0 1px 3px,light-dark(rgba(0,0,0,.1),transparent) 0 0 0 .5px!important}}"""
CSS={'lots':seg('.mplseg','button','button.on'),
 'rv':seg('.mprvsw','button','button.on').replace('.mprvsw'+Z.replace('b)','div)'),'.mprvsw'+Z.replace('b)','div)'))+"html body .mprvsw button{width:auto!important;min-width:0!important}",
 'st':(lambda L,D:f"""html body .mpvw{Z.replace('b)','div)')}{{border-radius:11px!important;padding:3px 0!important;margin:0 4px 10px!important;min-height:0!important}}
html body .mpvw .mplens{{display:none!important}}
html body .mpvw .mpvt .pill{Z.replace('b)','button)')}{{height:28px!important;min-height:0!important;line-height:28px!important;padding:0 14px!important;border:0!important;border-radius:8px!important;background:transparent!important;box-shadow:none!important;font:400 13px Inter,sans-serif!important}}
html[data-theme=light] body .mpvw{Z.replace('b)','div)')}{{background:rgba(0,0,0,.08)!important}}html[data-theme=light] body .mpvw .mpvt .pill{Z.replace('b)','button)')}{{color:#262626!important}}html[data-theme=light] body .mpvw .mpvt .pill.cen{Z.replace('b)','button)')}{{background:#fff!important;color:#000!important;font-weight:700!important;box-shadow:rgba(0,0,0,.22) 0 1px 3px,rgba(0,0,0,.1) 0 0 0 .5px!important}}
html:not([data-theme=light]) body .mpvw{Z.replace('b)','div)')}{{background:rgba(255,255,255,.08)!important}}html:not([data-theme=light]) body .mpvw .mpvt .pill{Z.replace('b)','button)')}{{color:#d9d9d9!important}}html:not([data-theme=light]) body .mpvw .mpvt .pill.cen{Z.replace('b)','button)')}{{background:rgba(255,255,255,.16)!important;color:#fff!important;font-weight:700!important;box-shadow:rgba(0,0,0,.4) 0 1px 2px!important}}""")(0,0)}
TABS=[('rec','Recent (the model)'),('lots','Lots'),('rv','Reviews'),('st','Trends')]
shots=[]
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for th in ('light','dark'):
        for t,n in TABS:
            ctx=b.new_context(viewport={'width':420,'height':912},is_mobile=True,has_touch=True,device_scale_factor=2);ctx.route('**/*',serve)
            ctx.add_init_script("try{localStorage.setItem('ck.theme','%s');localStorage.setItem('ck-onb','skip')}catch(e){}"%th+SEED+';'+IMG+W)
            pg=ctx.new_page();pg.goto(BASE+'#games');pg.wait_for_timeout(2500)
            pg.evaluate("t=>document.querySelector('.mptabs [data-mpt=\"'+t+'\"]').click()",t);pg.wait_for_timeout(2000)
            if t in CSS:pg.add_style_tag(content=CSS[t])
            pg.evaluate("document.querySelector('.mptabs').scrollIntoView({block:'start'})");pg.wait_for_timeout(500)
            y=pg.evaluate("document.querySelector('.mptabs').getBoundingClientRect().top")
            pg.screenshot(path='/tmp/mx.png',clip={'x':0,'y':y-8,'width':420,'height':250});shots.append((n+(' · light' if th=='light' else ' · dark'),Image.open('/tmp/mx.png').copy()));ctx.close()
    b.close()
w,h=shots[0][1].size;pad=20;lh=44;cols=4
im=Image.new('RGB',(cols*(w+pad)+pad,2*(h+lh+pad)+pad),'#d9dce2');d=ImageDraw.Draw(im)
for i,(n,x) in enumerate(shots):
    X=pad+(i%cols)*(w+pad);Y=pad+(i//cols)*(h+lh+pad);d.text((X,Y+6),n,fill='#111',font=F);im.paste(x,(X,Y+lh))
im.save('tools/mock/dec23/tabbars-matched.png');print(im.size)
