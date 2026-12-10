# Wire the Arcade market into index.html. Every anchor must appear exactly once.
import sys
P='/home/claude/site/index.html'
s=open(P,encoding='utf-8').read()
def rep(a,b,cnt=1):
    global s
    n=s.count(a)
    if n==0 and a.startswith(' '):
        core=a.lstrip(' ');lead=len(a)-len(core)
        for k in range(0,4):
            if s.count('\n'+' '*k+core)==1:
                a2=' '*k+core;b2=' '*k+b[lead:].replace('\n'+' '*lead,'\n'+' '*k)
                a,b,n=a2,b2,1;break
    if n!=cnt: sys.exit(f'ANCHOR x{n}: {a[:120]}')
    s=s.replace(a,b)
MOD=open('/home/claude/work/arcade/arcade.js',encoding='utf-8').read()
assert '</script' not in MOD
# 1. the module, before the Pokémon module
rep("/* ---------- Pokémon cards (Dec 7)",MOD+"/* ---------- Pokémon cards (Dec 7)")
# 2. image policy: market key, source, art file, whole-file load
rep("const IMK=['retro','modern','hw','pinball',","const IMK=['retro','modern','hw','pinball','arcade',")
rep(" pokemon:[['tcgdex','TCGdex card scans']],"," arcade:[['libretro','libretro-thumbnails MAME: flyers and title screens']],\n pokemon:[['tcgdex','TCGdex card scans']],")
rep("pinball:'data/art/pinball.json',pokemon:'data/art/pokemon.json'","pinball:'data/art/pinball.json',arcade:'data/art/arcade.json',pokemon:'data/art/pokemon.json'")
rep("else if(mk==='pinball'||mk==='cars')IMGART[mk]=d;","else if(mk==='pinball'||mk==='cars'||mk==='arcade')IMGART[mk]=d;")
# 3. images report row and counts
rep(" {k:'funko',n:'Funko Pop! Vinyl',page:'#admin-funko',"," {k:'arcade',n:'Arcade machines',page:'#admin-arcade',kind:'Flyer or title screen',src:'libretro-thumbnails MAME',next:'Stored, not hosted yet. Mostly obscure Japanese games are missing; member photos can fill them.'},\n {k:'funko',n:'Funko Pop! Vinyl',page:'#admin-funko',")
rep(" const T={retro:[n('retro'),c(R)],"," const [ARD0,AAR]=await Promise.all([load('data/arcade.json'),load('data/art/arcade.json').catch(()=>({}))]);\n const T={arcade:[ARD0.r.length,Object.keys(AAR).length],retro:[n('retro'),c(R)],")
rep("  else if(h==='admin-pinball')await viewAdminPinball();","  else if(h==='admin-pinball')await viewAdminPinball();\n  else if(h==='admin-arcade')await viewAdminArcade();")
# 4. review chips
rep(" 'pokemon-tcg':{like:['Beautiful art',"," 'arcade-machines':{like:['Fun to play','Classic cabinet','Great art','Great with friends','Easy to keep running','Holds its value'],dis:['Gets repetitive','Monitor trouble','Hard to find parts','Converted cabinets everywhere','Too heavy to move','Overpriced'],pl:['Still the best two-player game I own','The monitor needed a rebuild']},\n 'pokemon-tcg':{like:['Beautiful art',")
# 5. AggreGator / Collectibles boards
rep("p=await pinBand(),fb=await fkBand(),","p=await pinBand(),ab=await arcBand(),fb=await fkBand(),")
rep("...tg(pick(p.a,pf,8),'pinball-machines'),...tg(pick(fb.a,ff,8),'funko-pop'),","...tg(pick(p.a,pf,8),'pinball-machines'),...tg(pick(ab.a,pf,8),'arcade-machines'),...tg(pick(fb.a,ff,8),'funko-pop'),")
rep("...tg(pick(p.b,pf,8),'pinball-machines')]};","...tg(pick(p.b,pf,8),'pinball-machines'),...tg(pick(ab.b,pf,8),'arcade-machines')]};")
rep("const [g,gm,p,fr,pr,mr]=await Promise.all([gameRated(),gameRated('modern'),pinRated(),fkRated(),pkmnRated(),mtgRated()]);","const [g,gm,p,fr,pr,mr,ar]=await Promise.all([gameRated(),gameRated('modern'),pinRated(),fkRated(),pkmnRated(),mtgRated(),arcRated()]);")
rep("...pick(p.a,30,'pinball-machines'),...pick(fr.a,20,'funko-pop'),","...pick(p.a,30,'pinball-machines'),...pick(ar.a,24,'arcade-machines'),...pick(fr.a,20,'funko-pop'),")
rep("const LIVE_TOP=['pinball-machines',","const LIVE_TOP=['pinball-machines','arcade-machines',")
# 6. site search
rep("const [S,F,PB,CA,FK,FXM,PKD,MTN]=await Promise.all([","const [S,F,PB,CA,FK,FXM,PKD,MTN,ARD]=await Promise.all([")
rep("pkmnData().catch(()=>null),mtgNames().catch(()=>null)]);\n","pkmnData().catch(()=>null),mtgNames().catch(()=>null),arcData().catch(()=>null)]);\n")
rep("  out.forEach(it=>{it.a=X0(it.t);","  if(ARD)ARD.R.forEach(m=>out.push({t:m.t,k:'a',mks:['arcade-machines'],href:'#arc-'+m.k,sub:'Arcade, '+arcSub(m),y:m.y||0,pop:(m.b||0)/10+(AFAME[m.k]?20:0),mc:arcColor(m),f:{genre:m.g,maker:m.mf,decade:dec(m.y)},s:ARSRCH(m,DA)}));\n  out.forEach(it=>{it.a=X0(it.t);")
rep("const liveOf=k=>k==='g'?'video-games':k==='p'?'pinball-machines':","const liveOf=k=>k==='g'?'video-games':k==='p'?'pinball-machines':k==='a'?'arcade-machines':")
rep("const g=has('video-games')||has('modern-video-games'),p=has('pinball-machines'),","const g=has('video-games')||has('modern-video-games'),ar=has('arcade-machines'),p=has('pinball-machines'),")
rep("k==='genre'||k==='platform'?g:k==='era'?p:k==='body'?c:k==='series'?fk:k==='maker'?(g||p||c):","k==='genre'?(g||ar):k==='platform'?g:k==='era'?p:k==='body'?c:k==='series'?fk:k==='maker'?(g||p||c||ar):")
# 7. listing page, finders, photo labels
rep("itemLink=/^#(g-|pm-|car-|fk-|pkmn-|mtgc-)/.test(x.href)","itemLink=/^#(g-|pm-|arc-|car-|fk-|pkmn-|mtgc-)/.test(x.href)")
rep("/^#pkmn-/.test(x.href)?'Variant':","/^#pkmn-/.test(x.href)?'Variant':/^#arc-/.test(x.href)?'Format':")
rep("if(c==='pinball-machines')return 'pinball';if(c==='funko-pop')","if(c==='pinball-machines')return 'pinball';if(c==='arcade-machines')return 'arcade';if(c==='funko-pop')")
rep("  if(kind==='pokemon')return openPkmnFinder(side,then,opts);","  if(kind==='pokemon')return openPkmnFinder(side,then,opts);\n  if(kind==='arcade')return openArcFinder(side,then,opts);")
rep("let photo='',label=it.kind==='pokemon'||it.kind==='mtg'?'Card front':it.kind==='pinball'?'Whole machine':","let photo='',label=it.kind==='pokemon'||it.kind==='mtg'?'Card front':it.kind==='pinball'?'Whole machine':it.kind==='arcade'?'Whole cabinet':")
rep("it.kind==='pinball'?['Whole machine','Backglass','Playfield','Cabinet art','Other']:","it.kind==='pinball'?['Whole machine','Backglass','Playfield','Cabinet art','Other']:it.kind==='arcade'?['Whole cabinet','Marquee','Control panel','Board','Other']:")
# 8. market of a link (Messages grouping)
rep("  if(/^#pm-/.test(s)||/^#pinball/.test(s))return {k:'pinball',n:'Pinball',href:'#pinball'};","  if(/^#pm-/.test(s)||/^#pinball/.test(s))return {k:'pinball',n:'Pinball',href:'#pinball'};\n  if(/^#arc-/.test(s)||/^#arcade/.test(s)||/^#ar(mk-|makers|genres|eras|series)/.test(s))return {k:'arcade',n:'Arcade machines',href:'#arcade'};")
# 9. refs: baskets, watchlist, reviews
rep("const refHref=r=>{const a=r.split(':');return a[0]==='pkmn'?'#pkmn-'+a[1]:","const refHref=r=>{const a=r.split(':');return a[0]==='arc'?'#arc-'+a[1]:a[0]==='pkmn'?'#pkmn-'+a[1]:")
rep("const hrefRef=h=>{let m;","const hrefRef=h=>{let m;if((m=h.match(/^#?arc-([a-z0-9_]+?)(?:-(?:reviews|ratings|market))?$/)))return 'arc:'+m[1];")
rep("const PKD=refs.some(r=>r.startsWith('pkmn:'))?await pkmnData():null;const MTD=await mtgCardsFor(refs);","const PKD=refs.some(r=>r.startsWith('pkmn:'))?await pkmnData():null;const MTD=await mtgCardsFor(refs);const ARD=refs.some(r=>r.startsWith('arc:'))?await arcData():null;")
rep("   if(a[0]==='pkmn'){const c=PKD&&PKD.byId.get(a[1]);if(!c)return;out[r]=","   if(a[0]==='arc'){const m=ARD&&ARD.byK.get(a[1]);if(!m)return;out[r]={t:m.t,sub:arcSub(m),grp:m.mf,href:'#arc-'+m.k,kind:'Arcade machines',art:`<div class=\"clfk\">${arcObj(m)}</div>`,fair:arcMarket(m,ACW,0).fair};return}\n   if(a[0]==='pkmn'){const c=PKD&&PKD.byId.get(a[1]);if(!c)return;out[r]=")
rep("const WLORDER=['video-games','modern-video-games','pinball-machines',","const WLORDER=['video-games','modern-video-games','pinball-machines','arcade-machines',")
rep("'pinball-machines':['#pinball','pinball machine'],","'pinball-machines':['#pinball','pinball machine'],'arcade-machines':['#arcade','arcade game'],")
rep("const PKD=W.some(x=>x.ref.startsWith('pkmn:'))?await pkmnData():null;const MTD=await mtgCardsFor(W.map(x=>x.ref));","const PKD=W.some(x=>x.ref.startsWith('pkmn:'))?await pkmnData():null;const MTD=await mtgCardsFor(W.map(x=>x.ref));const ARD=W.some(x=>x.ref.startsWith('arc:'))?await arcData():null;")
rep("return W.map((x,idx)=>{try{return wlCalc(x,idx,{PB,CA,G,FK,FXD,PKD,MTD})}","return W.map((x,idx)=>{try{return wlCalc(x,idx,{PB,CA,G,FK,FXD,PKD,MTD,ARD})}")
rep("  else if(a[0]==='pkmn'){const cc=D.PKD&&D.PKD.byId.get(a[1]);","  else if(a[0]==='arc'){const m=D.ARD&&D.ARD.byK.get(a[1]);if(!m)return null;CL=ACL;c=Math.min(x.c,CL.length-1);eds=arcEds(m);e=x.e<eds.length?x.e:0;M0=arcMarket(m,c,e);edl=eds[e];id='arc'+m.k;cat='arcade-machines';t=m.t;sub=arcSub(m);href='#arc-'+m.k}\n  else if(a[0]==='pkmn'){const cc=D.PKD&&D.PKD.byId.get(a[1]);")
rep("function rateHref(x){if(x.href)return x.href;const it=String(x.item||'');if(!it)return '';let m;","function rateHref(x){if(x.href)return x.href;const it=String(x.item||'');if(!it)return '';let m;if((m=it.match(/^arc([a-z0-9_]+)$/)))return '#arc-'+m[1];")
# 10. routing, back, header section, market picker
rep("|c-|new-market|fx-|fxi-|pokemon|pkmn-|mtg)/.test(h)?'home':'';","|c-|new-market|fx-|fxi-|pokemon|pkmn-|mtg|arcade|arc-|armk-|armakers|argenres|areras|arseries)/.test(h)?'home':'';")
rep("   else if(h==='pokemon')await viewPokemon();","""   else if(h==='arcade')await viewArcade();
   else if(h==='arcade-all')await viewArcAll(last!==h&&!/^arc-/.test(last.replace(/^#/,''))?{}:null);
   else if(h==='armakers')await viewArcMakers();
   else if(h==='argenres')await viewArcGenres();
   else if(h==='areras')await viewArcEras();
   else if(h==='arseries')await viewArcSeries();
   else if((m=h.match(/^armk-([a-z0-9-]+)$/)))await viewArcMaker(m[1]);
   else if((m=h.match(/^arc-([a-z0-9_]+?)(?:-(reviews|ratings|market))?$/))){if(last!==h){st.cond=ACW;st.ed=0}if(m[2])st.mode=m[2]==='market'?'market':'ratings';wlApply(h);await viewArc(m[1])}
   else if(h==='pokemon')await viewPokemon();""")
rep("if(h==='cars')return 'm-vehicles';return 'home'}","if(h==='cars')return 'm-vehicles';if(h==='arcade')return 'm-items';if(/^armk-/.test(h))return 'armakers';if(/^(arc-|arcade-all|armakers|argenres|areras|arseries)/.test(h))return 'arcade';return 'home'}")
rep("[/^(pinball|pm-|pmk-|pmakers|peras|pgenres|pdesigners)/,'pinball'],[/^(funko|","[/^(pinball|pm-|pmk-|pmakers|peras|pgenres|pdesigners)/,'pinball'],[/^(arcade|arc-|armk-|armakers|argenres|areras|arseries)/,'arcade'],[/^(funko|")
rep("{'all-games':'games','mall-games':'modern','pinball-all':'pinball','cars-all':'cars'}","{'all-games':'games','mall-games':'modern','pinball-all':'pinball','arcade-all':'arcade','cars-all':'cars'}")
# 11. basket market picker
rep("  const cm=new Map();CA.forEach(c=>cm.set(c.mk,","  {const AD=await arcData().catch(()=>null);if(AD)AD.makers.filter(x=>x.n!=='Unknown').forEach(x=>L.push({k:'arcade',id:'a:'+x.n,n:x.n+' arcade games',sub:`${fmt(x.c)} game${x.c===1?'':'s'}`,q:x.n,grp:'Arcade makers',pop:x.c,words:mkToks(x.n+' arcade')}))}\n  const cm=new Map();CA.forEach(c=>cm.set(c.mk,")
rep("['pinball','Pinball machines','Machines from every maker and era'],","['pinball','Pinball machines','Machines from every maker and era'],['arcade','Arcade machines','Every arcade game: cabinets, conversions and boards'],")
rep("pinball:t.includes('pinball')||t.includes('machines'),","pinball:t.includes('pinball')||t.includes('machines'),arcade:t.some(w=>/^(arcade|arcades|cabinets?|jamma|pcbs?|coin-?op|cocktail)$/.test(w)),")
rep("const KL={games:'Video games',hw:'Hardware',pinball:'Pinball',","const KL={games:'Video games',hw:'Hardware',pinball:'Pinball',arcade:'Arcade',")
rep("groups=[[f.view==='pinball'?'Biggest makers':","groups=[[f.view==='pinball'||f.view==='arcade'?'Biggest makers':")
open(P,'w',encoding='utf-8').write(s)
print('wired')
