# Dec 19 simplify audit (no app changes): for each idea, open the page on a phone (light), shoot it as it is now,
# change the page in the browser only, shoot again. Writes /tmp/simp/m<k>.png (Now | Simpler) and /tmp/simp/sheet<n>.png
import sys,os;exec(open('/home/claude/cobrakind/tools/audit/buttons.py').read().split('out={}')[0])
from PIL import Image,ImageDraw,ImageFont
PRE=r"""const V=e=>e&&e.getBoundingClientRect().height>0;
const F=(t,sel='button,a',root=document.body)=>{const w=document.createTreeWalker(root,4);let n;while(n=w.nextNode()){if(n.textContent.trim()===t){const e=n.parentElement.closest(sel);if(e&&V(e))return e}}return null};
const H=e=>{if(e)e.style.setProperty('display','none','important')};
const HA=s=>document.querySelectorAll(s).forEach(H);
const S=css=>{const s=document.createElement('style');s.textContent=css;document.head.appendChild(s)};
const app=document.getElementById('app');"""
M=[
 ('1','market','Market page: one row of actions, no Join bar once joined',0,r"""
  H(app.querySelector('a.brbrowse'));H(app.querySelector('.heroart'));H(app.querySelector('.bdock.bjoin'));
  const j=app.querySelector('button.mjoin');H(j);
  S('#app .mjrow{display:flex!important;gap:8px}#app .mjrow>button{flex:1 1 0!important}#app .brbar.brtop{grid-template-columns:1fr!important}#app .mhero{min-height:0!important}#app .mhl{max-width:none!important;flex:1 1 auto!important;width:100%!important}#app .mhl h1{max-width:none!important;width:auto!important}#app .mhero{display:block!important;grid-template-columns:1fr!important}#app .mhero>.mhl{width:100%!important}');
  const h=app.querySelector('.mhl h1');const s=document.createElement('span');s.textContent='✓ Joined';s.style.cssText='display:inline-block;margin-left:8px;font:600 12px/1 Inter,sans-serif;color:#2f7d4f;border:1px solid #9cc8ab;border-radius:99px;padding:4px 8px;vertical-align:middle';h.appendChild(s);"""),
 ('2','item','Item page: drop the "Join this market" bar, the board already has I want this / Sell Mine',0,r"""
  H(app.querySelector('button.joinrow'));"""),
 ('3','listing','Someone\'s listing: one Message button; seller row opens the profile',330,r"""
  H(app.querySelector('.ppwhob'));const r=app.querySelector('.ppwhor');r.style.position='relative';
  const c=document.createElement('span');c.textContent='›';c.style.cssText='position:absolute;right:4px;top:6px;font:400 28px/1 Inter,sans-serif;color:#888';r.appendChild(c);"""),
 ('4','own-listing','Your listing: Edit post + a ⋯ menu; no Save on your own post',330,r"""
  const e=F('Edit this post');const row=e.parentElement;H(F('Cancel this post'));H(F('See all my posts'));
  e.querySelector('*')&&0;e.textContent='Edit post';
  const m=document.createElement('button');m.textContent='⋯';m.className=e.className;row.appendChild(m);
  row.style.cssText='display:grid!important;grid-template-columns:1fr 52px!important;gap:8px!important';
  H(app.querySelector('.ppmini'));H(app.querySelector('.ppwhob'));
  const mb=m.getBoundingClientRect();const p=document.createElement('div');
  p.innerHTML='<div>Cancel this post</div><div>See all my posts</div><div>Share</div>';
  p.style.cssText=`position:absolute;z-index:50;left:${mb.right-190}px;top:${mb.bottom+scrollY+6}px;width:190px;background:#151b28;border:1px solid #333a48;border-radius:12px;box-shadow:0 8px 24px rgba(0,0,0,.5);font:500 14px/1 Inter,sans-serif;color:#e6e8ee;overflow:hidden`;
  [...p.children].forEach((d,i)=>d.style.cssText='padding:13px 14px;'+(i?'border-top:1px solid #262d3c':'')+(i==0?';color:#f08aa0':''));document.body.appendChild(p);"""),
 ('5','sheet-post','Post a want sheet: price first, title and note tucked away',0,r"""
  const sh=document.querySelector('#intm .sheet.post');const sw=F('Place a sell','button',sh).parentElement;H(sw);
  H(sh.querySelector('.pexp>span'));
  const ls=[...sh.querySelectorAll('label.pblk')];ls.forEach(H);
  const pr=[...sh.querySelectorAll('div.pblk')].pop();const a=document.createElement('button');a.textContent='+ Add a title or note (optional)';
  a.style.cssText='display:block;margin:14px 0 6px;background:none;border:0;padding:0;font:600 14px/1.2 Inter,sans-serif;color:#8a5a12';pr.after(a);
  const s2=document.createElement('button');s2.textContent='Selling instead?';s2.style.cssText='background:none;border:0;padding:0;margin-left:8px;font:500 13px/1 Inter,sans-serif;color:#2b6f86;text-decoration:underline';sh.querySelector('.pexp>b').after(s2);"""),
 ('6','watchlist','Watchlist: one summary line instead of four tiles',0,r"""
  H(app.querySelector('.pusum'));app.querySelector('.wlhd p.small').textContent='4 items worth $5,170, up 0.9%. Contra rising most, Gorgar falling most.';"""),
 ('7','baskets','Baskets: drop the top tiles, the list right below shows the same',0,r"""
  HA('#app .pusum, #app .bkstat');app.querySelector('p.lede').textContent='Track what you own, build lots and want lists.';"""),
 ('8','basket-all','Inside a basket: one row of controls, no message board on a private basket',300,r"""
  const ch=app.querySelector('.pfchips');[...ch.children].filter(x=>x.tagName==='BUTTON').forEach(H);
  const hh=app.querySelector('.pfhh');const v=ch.querySelector('.pfview');hh.appendChild(v);H(ch);
  S('#app .pfhh{display:flex!important;align-items:center!important;gap:8px!important;flex-wrap:nowrap!important}#app .pfhh .pfsortl{display:none!important}#app .pfhh>.pfview{margin-left:0!important}#app .pfhh>h2{margin-right:auto!important;white-space:nowrap!important}#app .pfhh>.pfsort{flex:0 1 120px!important;min-width:0!important}#app .pfhh>.pfsort select{min-width:0!important;width:100%!important}');
  H(document.getElementById('cboard'));"""),
 ('9','blotter','Blotter: one line per post (no repeated item header)',380,r"""
  app.querySelectorAll('.mkg').forEach(g=>{if(g.querySelectorAll('.mypost').length===1){H(g.querySelector('a.mkgh'))}});"""),
 ('10','chat','Chat: drop the two big buttons, the names at the top already link there',0,r"""
  H(app.querySelector('.thout'));app.querySelectorAll('.roomhd h1 a, a.crwho, .rmline a').forEach(a=>{a.style.textDecoration='underline';a.style.textUnderlineOffset='3px'});"""),
 ('11','messages','Bigger idea: one Deals tab (Messages + My posts + Done), five tabs instead of six',0,r"""
  const tb=document.getElementById('tabbar');const t=[...tb.children];const bl=t.find(a=>a.textContent.trim()==='Blotter');H(bl);
  const ms=t.find(a=>a.textContent.includes('Messages'));ms.querySelector('span').textContent='Deals';
  const seg=app.querySelector('.seg.arcsw');const b=[...seg.children];
  b[0].innerHTML='Chats <small>3</small>';b[1].innerHTML='My posts <small>3</small>';const c=b[1].cloneNode(true);c.classList.remove('on');c.innerHTML='Done <small>0</small>';seg.appendChild(c);[...seg.children].forEach(x=>x.style.whiteSpace='nowrap');H(app.querySelector('button.xall'));tb.style.setProperty('grid-template-columns','repeat(5,1fr)','important');
  app.querySelector('h1').textContent='Deals';"""),
]
only=os.environ.get('ONLY','').split(',') if os.environ.get('ONLY') else None
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',17);fs=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',15)
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for k,name,title,y,js in M:
        if only and k not in only:continue
        route,act=[(r,a) for n,r,a in PAGES if n==name][0]
        ctx,pg,errs=page(b,True,True,INIT);gfonts.use(pg)
        pg.goto(BASE+'#home');pg.wait_for_timeout(900)
        if route!='#home':go(pg,route,3000)
        if act:pg.evaluate(act);pg.wait_for_timeout(3200)
        pg.evaluate(f"window.scrollTo(0,{y})");pg.wait_for_timeout(500)
        pg.screenshot(path=f'/tmp/simp/{k}a.png')
        try:pg.evaluate("(()=>{"+PRE+js+"})()")
        except Exception as e:print(k,'JSERR',str(e)[:200])
        pg.wait_for_timeout(700);pg.evaluate(f"window.scrollTo(0,{y})");pg.wait_for_timeout(300)
        pg.screenshot(path=f'/tmp/simp/{k}b.png')
        A=Image.open(f'/tmp/simp/{k}a.png').resize((390,844));B=Image.open(f'/tmp/simp/{k}b.png').resize((390,844))
        o=Image.new('RGB',(390*2+20,844+70),'white');d=ImageDraw.Draw(o)
        d.text((8,6),k+'. '+title if len(title)<78 else k+'. '+title[:78]+'…',fill='#c00',font=f)
        d.text((8,44),'Now',fill='#555',font=fs);d.text((410,44),'Simpler',fill='#1a7a3a',font=fs)
        o.paste(A,(0,70));o.paste(B,(410,70));d.line([(400,70),(400,914)],fill='#999',width=2);o.save(f'/tmp/simp/m{k}.png')
        print(k,name,[e for e in errs if 'ERR_FAILED' not in e][:2]);ctx.close()
    b.close()
