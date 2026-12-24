# Dec 24: how much a chosen control differs from its unchosen neighbour, every page and sheet, both modes. python3 picked.py [min ratio]
exec(open('/home/claude/cobrakind/tools/audit/buttons.py').read().split('out={}')[0])
import sys,json
MIN=float(sys.argv[1]) if len(sys.argv)>1 else 3
JS=r"""()=>{const cv=document.createElement('canvas').getContext('2d',{willReadFrequently:true});
const px=c=>{cv.clearRect(0,0,1,1);cv.fillStyle='#000';cv.fillStyle=c;cv.fillRect(0,0,1,1);const d=cv.getImageData(0,0,1,1).data;return [d[0],d[1],d[2],d[3]/255]};
const bg=e=>{const L=[];for(let n=e;n;n=n.parentElement){const c=px(getComputedStyle(n).backgroundColor);if(c[3]>0){L.push(c);if(c[3]>.99)break}}let o=[255,255,255];L.reverse().forEach(c=>{o=o.map((v,i)=>v*(1-c[3])+c[i]*c[3])});return o};
const lum=c=>{const f=c.map(v=>{v/=255;return v<=.03928?v/12.92:((v+.055)/1.055)**2.4});return .2126*f[0]+.7152*f[1]+.0722*f[2]},ct=(a,b)=>{const x=lum(a),y=lum(b);return (Math.max(x,y)+.05)/(Math.min(x,y)+.05)};
const vis=e=>{const r=e.getBoundingClientRect();return r.width>4&&r.height>4&&getComputedStyle(e).visibility!=='hidden'};
const isOn=e=>e.classList.contains('on')||['aria-pressed','aria-checked','aria-selected'].some(a=>e.getAttribute(a)==='true');const out=[];
document.querySelectorAll('button,[role=tab],[role=radio],a').forEach(e=>{if(!isOn(e)||!vis(e))return;const sib=[...e.parentElement.children].find(s=>s!==e&&s.tagName===e.tagName&&!isOn(s)&&vis(s));
 const base=sib?bg(sib):bg(e.parentElement);const txt=px(getComputedStyle(e).color).slice(0,3);
 let p=e.parentElement;const path=(p.className&&p.className.baseVal===undefined?'.'+String(p.className).trim().split(/\s+/).slice(0,3).join('.'):p.tagName)+'>'+e.tagName.toLowerCase()+'.'+String(e.className).trim().split(/\s+/).join('.');
 out.push([path,+ct(bg(e),base).toFixed(2),e.textContent.trim().slice(0,22),+ct(txt,bg(e)).toFixed(1)])});return out}"""
SH=[('want ticket','#g-snes-431',"document.querySelector('#app [data-act=a]').click()"),('sell ticket','#g-snes-431',"document.querySelector('#app [data-act=b]').click()"),
 ('good stuff','#g-snes-431',"document.querySelector('#app .msr').click();setTimeout(()=>{const b=[...document.querySelectorAll('.gpost button,.gpost a')][0];b&&b.click()},700)"),
 ('map','#g-snes-431',"document.querySelector('.mapcta').click()"),('filters','#basket-mystuff',"document.querySelector('[data-pftdd]')&&document.querySelector('[data-pftdd]').click()"),
 ('new market','#new-market',None),('settings','#settings',None),('car','#cars',None),('phones','#phones',None),('coins','#coins',None),('lego','#lego',None),('otcg','#otcg',None),('hh all','#handheld',None),('funko','#funko',None),('job ticket','#jobs',"(()=>{const b=[...document.querySelectorAll('button')].find(b=>/Post/.test(b.textContent));b&&b.click()})()"),
 ('add','#baskets',"document.querySelector('[data-stadd]').click()"),('newlot','#baskets',"(()=>{const b=document.querySelector('[data-newcoll]');b&&b.click()})()")]
if __name__=='__main__':
    R={}
    with sync_playwright() as pw:
        br=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        for ph in (True,False):
            for lt in (True,False):
                ctx,pg,errs=page(br,ph,lt,INIT);pg.goto(BASE+'#home');pg.wait_for_timeout(1200)
                for n,h,js in PAGES+SH:
                    try:
                        go(pg,h,1500)
                        if js:pg.evaluate(js);pg.wait_for_timeout(1300)
                        for p,c,t,tx in pg.evaluate(JS):R.setdefault(p,{}).setdefault(('p' if ph else 'd')+('l' if lt else 'd'),(c,t,tx,n))
                    except Exception as e:print('NOPE',n,str(e)[:70])
                    pg.evaluate("(()=>{const m=document.getElementById('intm');if(m)m.hidden=true;document.querySelectorAll('.modal:not([hidden])').forEach(m=>m.hidden=true)})()")
                ctx.close()
    bad=0
    for p,v in sorted(R.items(),key=lambda x:min(c[0] for c in x[1].values())):
        if min(c[0] for c in v.values())<MIN or min(c[2] for c in v.values())<4.4:bad+=1;print(p,{k:(c[0],c[2]) for k,c in v.items()},[*v.values()][0][1],'|',[*v.values()][0][3])
    print('below',MIN,':',bad,'of',len(R))
