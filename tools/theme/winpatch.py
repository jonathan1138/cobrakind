"""Edit the CSS rule that actually wins, instead of adding overrides.
For each fix (route, setup, element selector, declarations), Chrome is asked (DevTools CSS domain) which declaration of the page's
<style> currently decides each property for that element; that declaration's text is rewritten in place in index.html.
If no rule sets the property yet, it is added to the strongest rule that matches the element.
    python3 tools/theme/winpatch.py FIXFILE [--dry] [--mode dd|dl|pd|pl]
FIXFILE is a python file defining FIXES=[(route, setup_js_or_None, selector, 'prop:value;prop:value', modes), ...]
(modes: which viewport it is measured in, 'd' desktop / 'p' phone; default 'd')."""
import sys,re,json,os
sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet');sys.path.insert(0,'/home/claude/cobrakind/tools/theme')
from harness import page,BASE,go
from playwright.sync_api import sync_playwright
import csstree as CT
SEEDF='/tmp/bk/bx.py'
LONG={'background':['background-color','background-image'],'border-color':['border-top-color','border-right-color','border-bottom-color','border-left-color'],
 'border':['border-top-color','border-right-color','border-bottom-color','border-left-color','border-top-width','border-right-width','border-bottom-width','border-left-width','border-top-style','border-right-style','border-bottom-style','border-left-style']}
SETS={'background-color':{'background','background-color'},'background-image':{'background','background-image'},
 **{f'border-{s}-{k}':{'border',f'border-{s}',f'border-{k}',f'border-{s}-{k}'} for s in('top','right','bottom','left') for k in('color','width','style')}}
def setters(longhand):return SETS.get(longhand,{longhand})
def off(text,line,col,starts):return starts[line]+col
def winners(rules,longhand):
    """rules: matchedCSSRules (ascending). -> (rule, prop) that wins for longhand, among explicit author decls of our sheet"""
    best=None;bimp=False
    for m in rules:
        r=m['rule']
        if r.get('origin')!='regular':continue
        for p in r['style'].get('cssProperties',[]):
            if 'range' not in p or p.get('disabled') or p.get('parsedOk') is False:continue
            if p['name'].lower() not in setters(longhand):continue
            imp=bool(p.get('important'))
            if best is None or imp or not bimp:best=(r,p);bimp=imp
    return best
def main():
    fixfile=sys.argv[1];dry='--dry' in sys.argv
    ns={};exec(open(fixfile).read(),ns);FIXES=ns['FIXES']
    s,a,b=CT.load('/home/claude/cobrakind/index.html');css=s[a:b]
    starts=[0]
    for i,ch in enumerate(css):
        if ch=='\n':starts.append(i+1)
    patches={}   # (start,end) -> text
    appends={}   # rule body end offset -> list of decls
    exec(open(SEEDF).read().split('\ntag=')[0],globals())
    groups={}
    for f in FIXES:
        route,setup,sel,decls=f[:4];modes=f[4] if len(f)>4 else 'd'
        for md in modes:groups.setdefault((md,route,setup),[]).append((sel,decls))
    log=[]
    with sync_playwright() as pw:
        br=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        for (md,route,setup),items in groups.items():
            ctx,pg,errs=page(br,False,False,SEED+';'+IMG+W)
            if md=='p':pg.set_viewport_size({'width':390,'height':844})   # phone width without touch (touch rewrites the CSSOM)
            cdp=ctx.new_cdp_session(pg);sheets=[]
            cdp.on('CSS.styleSheetAdded',lambda e:sheets.append(e['header']))
            pg.goto(BASE+'#home');pg.wait_for_timeout(1200)
            go(pg,route,2400)
            if setup:pg.evaluate(setup);pg.wait_for_timeout(1500)
            cdp.send('DOM.enable');cdp.send('CSS.enable')
            pg.wait_for_timeout(300)
            sid=None
            for h in sheets:
                if h.get('isInline') and h.get('length',0)>1000000:sid=h['styleSheetId']
            txt=cdp.send('CSS.getStyleSheetText',{'styleSheetId':sid})['text']
            if txt!=css:
                k=next((i for i in range(min(len(txt),len(css))) if txt[i]!=css[i]),None);print('DIFF',route,md,len(txt),len(css),k,repr(css[k-80:k+80]) if k else '',repr(txt[k-80:k+80]) if k else '');raise SystemExit(1)
            root=cdp.send('DOM.getDocument',{'depth':0})['root']['nodeId']
            for sel,decls in items:
                pseudo=None
                m=re.search(r'::?(before|after)$',sel)
                if m:pseudo=m.group(1);sel=sel[:m.start()]
                ids=cdp.send('DOM.querySelectorAll',{'nodeId':root,'selector':sel})['nodeIds']
                if not ids:log.append(f'MISSING {md} {route} {sel}');continue
                ms=cdp.send('CSS.getMatchedStylesForNode',{'nodeId':ids[0]})
                rules=ms.get('matchedCSSRules',[])
                if pseudo:
                    rules=next((p['matches'] for p in ms.get('pseudoElements',[]) if p['pseudoType']==pseudo),[])
                for d in CT.split_decls(decls):
                    if ':' not in d:continue
                    prop,val=d.split(':',1);prop=prop.strip().lower();val=val.strip()
                    longs=LONG.get(prop,[prop])
                    done=set()
                    for lh in longs:
                        w=winners(rules,lh)
                        if not w:continue
                        r,p=w
                        if r['styleSheetId']!=sid:continue
                        rg=p['range'];st=off(txt,rg['startLine'],rg['startColumn'],starts);en=off(txt,rg['endLine'],rg['endColumn'],starts)
                        if (st,en) in done:continue
                        done.add((st,en))
                        old=css[st:en];imp='!important' if p.get('important') else ''
                        name=p['name']
                        COL=r'(var\(--[\w-]+\)|light-dark\((?:[^()]|\([^()]*\))*\)|#[0-9a-fA-F]{3,8}|rgba?\([^)]*\)|transparent|currentcolor)'
                        if prop=='background' and name=='background-image':newd=f'background-image:{val if re.search(r"gradient|url",val) else "none"}{imp}'
                        elif prop=='background' and name=='background-color':newd=f'background-color:{val}{imp}'
                        elif prop=='border-color' and not name.endswith('color'):
                            body=old.split(':',1)[1].rstrip(';').replace('!important','')
                            nb,k=re.subn(COL,val,body,count=1,flags=re.I)
                            if not k:nb=body.strip()+' '+val
                            newd=f'{name}:{nb.strip()}{imp}'
                        elif prop=='border-color':newd=f'{name}:{val}{imp}'
                        else:newd=f'{prop}:{val}{imp}'
                        if old.rstrip().endswith(';'):newd+=';'
                        patches[(st,en)]=newd;log.append(f'{md} {sel} [{r["selectorList"]["text"][:60]}] {old[:70]!r} -> {newd[:70]!r}')
                    if not done:
                        # add to the strongest matching rule of our sheet
                        for mm in reversed(rules):
                            r=mm['rule']
                            if r.get('origin')=='regular' and r.get('styleSheetId')==sid and r['style'].get('range'):
                                rg=r['style']['range'];en=off(txt,rg['endLine'],rg['endColumn'],starts)
                                appends.setdefault(en,[]).append(f'{prop}:{val}');log.append(f'{md} {sel} ADD to [{r["selectorList"]["text"][:60]}] {prop}:{val}');break
            ctx.close()
        br.close()
    ed=[(k[0],k[1],v) for k,v in patches.items()]+[(e,e,';'+';'.join(v)) for e,v in appends.items()]
    ed.sort(key=lambda x:(x[0],x[1]),reverse=True)
    out=css
    for st,en,t in ed:out=out[:st]+t+out[en:]
    print('\n'.join(log));print('patches',len(patches),'adds',sum(len(v) for v in appends.values()))
    if not dry:open('/home/claude/cobrakind/index.html','w').write(s[:a]+out+s[b:])
if __name__=='__main__':main()
