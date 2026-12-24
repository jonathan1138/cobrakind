"""Dec 24 revamp: the hand edits after tokens.py (run once, in order: tokens.py, winpatch fixes/t1.py, this, apply_standard.py).
- dialogs: the page behind dims (scrim), the sheet is solid (light white / dark one step above the page), no blur
- item page, desktop >=1024: Post a want / Post a sell sit to the right of the price bar (JD option A), not over the title
- listing page, phones: title and price above the photo (JD option A)"""
import re,sys
sys.path.insert(0,'tools/theme');import csstree as T
s,a,b=T.load();t=T.parse(s[a:b]);n=0
Z='#zz'*16
def walkfix(nodes,ctx=()):
    global n
    out=[]
    for x in nodes:
        if x['t']=='at':x['kids']=walkfix(x['kids'],ctx+(x['pre'].strip(),));out.append(x);continue
        if x['t']=='rule':
            sl=x['sel'].strip()
            if sl=='.modal':x['body']=re.sub(r'background:[^;]*','background:var(--n-scrim)',x['body'],count=1);n+=1
            if sl=='.sheet' and 'var(--n-bg)!important' in x['body']:x['body']=x['body'].replace('background:var(--n-bg)!important','background:var(--n-dlg)!important');n+=1
            if sl=='html body .sheet.gosheet':x['body']=re.sub(r'background:var\(--n-s1\)!important','background:var(--n-dlg)!important',x['body']);n+=1
            if ctx==('@media(min-width:1024px)',):
                if sl=='html body #app .ghead>.gpost':
                    x['body']='grid-area:post;justify-self:end;align-self:center;position:relative;z-index:2;flex-wrap:nowrap';n+=1
                elif sl.startswith('html body #app .ghead:has(>.gpost)>.gi>'):n+=1;continue
        out.append(x)
    return out
t=walkfix(t);css=T.ser(t)
k=css.index('@media(min-width:1024px){html body #app .ghead>.gpost{grid-area:post')
css=css[:k]+'@media(min-width:1024px){html body #app .ghead:has(>.gpost):is('+Z+',div){grid-template-columns:300px minmax(0,1fr) auto;grid-template-areas:"art info info" "figs figs post" "ctl ctl ctl"!important}}\n'+css[k:]
s=s[:a]+css+s[b:]
# listing: one title+price block used twice (phone copy first in the grid, card copy hidden on phones)
if '${PTTL}' not in s:
    k=s.index('<div class="ppg ${want?')
    st=s.index('<h1 class="clip" title="${esc(x.t)}">${esc(x.t)}</h1>',k)
    e=s.index('</div>`}',st)+len('</div>`}');seg=s[st:e]
    assert seg.count('<h1')==1 and 'ppprice' in seg
    a2=s.rindex(' app.innerHTML=`<div class="w ppw">',0,k)
    s=s[:st]+'${PTTL}'+s[e:]
    s=s[:a2]+' /* (JD, Dec 24) phones: the title and price come first, above the photo; elsewhere they stay in the card */ const PTTL=`'+seg+'`;\n'+s[a2:]
    old="""<div class="ppg ${want?'want':'offer'}${me?' minep':''}${gs?' gone':''}">\n  <div class="ppL">"""
    assert s.count(old)==1
    s=s.replace(old,"""<div class="ppg ${want?'want':'offer'}${me?' minep':''}${gs?' gone':''}">\n  <div class="ppttl">${PTTL}</div>\n  <div class="ppL">""")
# the two colours scripts write into the page (market lists' side rule, MTG type tab)
s=s.replace('box-shadow:inset 2px 0 0 light-dark(rgb(0 0 0/.22),rgba(255,255,255,.22))','box-shadow:inset 2px 0 0 var(--n-line)')
s=s.replace('style="background:light-dark(rgb(0 0 0/.1),rgba(255,255,255,.1))"','style="background:var(--n-s2)"')
# map dots: the want/sell colours of the list
s=s.replace("isLight()?(x.s==='a'?'#EE8D43':'#4CB2CE'):(x.s==='a'?'#F5B82E':'#67E8F9')","isLight()?(x.s==='a'?'#8A5A00':'#0D6E89'):(x.s==='a'?'#F5B82E':'#67E8F9')")
# browser bar colour follows the page colour
s=s.replace("m.content=L?'#EBECEF':'#0E1524'","m.content=L?'#F4F6F9':'#0E1524'").replace('content="#E4EBFA"','content="#F4F6F9"')
open('index.html','w').write(s);print('edits',n)
