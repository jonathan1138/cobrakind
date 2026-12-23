# (JD, Dec 22) Wire the Handheld electronic games market into index.html, beside Arcade.
# Run from the repo root on an up-to-date main:  python3 tools/handheld/wire.py
# Every anchor must appear exactly once; if the app changed one, this stops with ANCHOR xN and changes nothing.
# Safe to run twice: it refuses if the module is already in.
import sys, os, json
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
P = os.path.join(ROOT, 'index.html')
s = open(P, encoding='utf-8').read()
if 'async function hhData()' in s:
    sys.exit('already wired (hhData is in index.html)')
MOD = open(os.path.join(os.path.dirname(__file__), 'handheld.js'), encoding='utf-8').read()
assert '</script' not in MOD
done = []
def rep(a, b):
    global s
    n = s.count(a)
    if n != 1:
        sys.exit(f'ANCHOR x{n}: {a[:140]}')
    s = s.replace(a, b); done.append(a[:60])

# 1. the module, right after the Arcade module (before Phones)
rep("/* ---------- Phones (Dec 10): every phone, one market per model, in Electronics ----------", MOD + "/* ---------- Phones (Dec 10): every phone, one market per model, in Electronics ----------")
# 2. image policy: source, art file loads whole, real by default, small-copy folder check
rep(" arcade:[['libretro','libretro-thumbnails MAME: flyers and title screens']],",
    " arcade:[['libretro','libretro-thumbnails MAME: flyers and title screens']],\n handheld:[['libretro','libretro-thumbnails Handheld Electronic Game: front scans']],")
rep("else if(mk==='pinball'||mk==='cars'||mk==='arcade'||mk==='phones')IMGART[mk]=d;", "else if(mk==='pinball'||mk==='cars'||mk==='arcade'||mk==='phones'||mk==='handheld')IMGART[mk]=d;")
rep("const IMGREAL=new Set(['retro','modern','pinball','pokemon','magic',", "const IMGREAL=new Set(['handheld','retro','modern','pinball','pokemon','magic',")
# 3. admin: images report row, counts, route
rep(" {k:'arcade',n:'Arcade machines',page:'#admin-arcade',",
    " {k:'handheld',n:'Handheld electronic games',page:'#admin-handheld',kind:'Front scan',src:'libretro-thumbnails Handheld Electronic Game',next:'18 front scans; the rest use the drawn device. Member photos can fill them.'},\n {k:'arcade',n:'Arcade machines',page:'#admin-arcade',")
rep(" const [ARD0,AAR]=await Promise.all([load('data/arcade.json'),load('data/art/arcade.json').catch(()=>({}))]);",
    " const [ARD0,AAR]=await Promise.all([load('data/arcade.json'),load('data/art/arcade.json').catch(()=>({}))]);\n const [HHD0,HHA]=await Promise.all([load('data/handheld.json'),load('data/art/handheld.json').catch(()=>({}))]);")
rep("arcade:[ARD0.r.length,Object.keys(AAR).length],", "arcade:[ARD0.r.length,Object.keys(AAR).length],handheld:[HHD0.r.length,Object.keys(HHA).length],")
rep("  else if(h==='admin-arcade')await viewAdminArcade();", "  else if(h==='admin-arcade')await viewAdminArcade();\n  else if(h==='admin-handheld')await viewAdminHandheld();")
# 4. review chips
rep(" 'arcade-machines':{like:['Fun to play',",
    " 'handheld-electronic-games':{like:['Fun to play','Great sounds','Fits in a pocket','Nostalgic','Great box art','Holds its value'],dis:['Gets repetitive','Battery corrosion','Screen fading','Hard to find boxed','Sticky buttons','Overpriced'],pl:['I played this one to death as a kid','The battery contacts needed cleaning']},\n 'arcade-machines':{like:['Fun to play',")
# 5. AggreGator / Collectibles boards and Live markets
rep("p=await pinBand(),ab=await arcBand(),", "p=await pinBand(),ab=await arcBand(),hb=await hhBand(),")
rep("...tg(pick(ab.a,x=>x.price>1200,8),'arcade-machines'),", "...tg(pick(ab.a,x=>x.price>1200,8),'arcade-machines'),...tg(pick(hb.a,x=>x.price>60,6),'handheld-electronic-games'),")
rep("...tg(pick(ab.b,x=>x.price>1200,8),'arcade-machines')]};", "...tg(pick(ab.b,x=>x.price>1200,8),'arcade-machines'),...tg(pick(hb.b,x=>x.price>60,6),'handheld-electronic-games')]};")
rep("const [g,gm,p,fr,pr,mr,ar]=await Promise.all([gameRated(),gameRated('modern'),pinRated(),fkRated(),pkmnRated(),mtgRated(),arcRated()]);",
    "const [g,gm,p,fr,pr,mr,ar,hr]=await Promise.all([gameRated(),gameRated('modern'),pinRated(),fkRated(),pkmnRated(),mtgRated(),arcRated(),hhRated()]);")
rep("...pick(ar.a,24,'arcade-machines'),", "...pick(ar.a,24,'arcade-machines'),...pick(hr.a,16,'handheld-electronic-games'),")
rep("const LIVE_TOP=['pinball-machines','arcade-machines',", "const LIVE_TOP=['pinball-machines','arcade-machines','handheld-electronic-games',")
# 6. site search
rep("mtgNames().catch(()=>null),arcData().catch(()=>null),pnData().catch(()=>null)]);", "mtgNames().catch(()=>null),arcData().catch(()=>null),pnData().catch(()=>null),hhData().catch(()=>null)]);")
rep("const [S,F,PB,CA,FK,FXM,PKD,MTN,ARD,PND]=await Promise.all([", "const [S,F,PB,CA,FK,FXM,PKD,MTN,ARD,PND,HHD]=await Promise.all([")
rep("MK_arcade_machines=Object.freeze(['arcade-machines']);", "MK_arcade_machines=Object.freeze(['arcade-machines']),MK_handheld=Object.freeze(['handheld-electronic-games']);")
rep(" if(ARD)ARD.R.forEach(m=>out.push({t:m.t,k:'a',mks:MK_arcade_machines,",
    " if(HHD)HHD.R.forEach(m=>out.push({t:m.t,k:'a',mks:MK_handheld,href:'#hh-'+m.k,sub:I_('Handheld, '+hhSub(m)),y:m.y||0,pop:HFAME[m.k]?14:0,mc:hhColor(m),f:{genre:m.g,maker:m.mf,decade:dec(m.y)},s:HHSRCH(m,DA)}));\n if(ARD)ARD.R.forEach(m=>out.push({t:m.t,k:'a',mks:MK_arcade_machines,")
rep("ar=has('arcade-machines'),", "ar=has('arcade-machines')||has('handheld-electronic-games'),")
# 7. links to categories, listing facts, finders, photo labels
rep("[/^#arc-/,'arcade-machines'],", "[/^#arc-/,'arcade-machines'],[/^#hh-/,'handheld-electronic-games'],")
rep(" if((m=h.match(/^arc-(.+)$/))){const D=await arcData(),x=D.byK.get(m[1]);return x?arcCtx(x):null}",
    " if((m=h.match(/^arc-(.+)$/))){const D=await arcData(),x=D.byK.get(m[1]);return x?arcCtx(x):null}\n if((m=h.match(/^hh-(.+)$/))){const D=await hhData(),x=D.byK.get(m[1]);return x?hhCtx(x):null}")
rep("if(c==='arcade-machines')return 'arcade';", "if(c==='arcade-machines')return 'arcade';if(c==='handheld-electronic-games')return 'handheld';")
rep(" if(kind==='arcade')return openArcFinder(side,then,opts);", " if(kind==='arcade')return openArcFinder(side,then,opts);\n if(kind==='handheld')return openHhFinder(side,then,opts);")
rep("it.kind==='arcade'?'Whole cabinet':", "it.kind==='arcade'?'Whole cabinet':it.kind==='handheld'?'Front':")
rep("it.kind==='arcade'?['Whole cabinet','Marquee','Control panel','Board','Other']:", "it.kind==='arcade'?['Whole cabinet','Marquee','Control panel','Board','Other']:it.kind==='handheld'?['Front','Back','Box','Instructions','Other']:")
rep("'arcade-all':'arcade',", "'arcade-all':'arcade','handheld-all':'handheld',")
rep("arcade:'arcade-machines',cars:", "arcade:'arcade-machines',handheld:'handheld-electronic-games',cars:")
# 8. market of a link (Messages grouping)
rep(" if(/^#arc-/.test(s)||/^#arcade/.test(s)||/^#ar(mk-|makers|genres|eras|series)/.test(s))return {k:'arcade',n:'Arcade machines',href:'#arcade'};",
    " if(/^#arc-/.test(s)||/^#arcade/.test(s)||/^#ar(mk-|makers|genres|eras|series)/.test(s))return {k:'arcade',n:'Arcade machines',href:'#arcade'};\n if(/^#hh-/.test(s)||/^#handheld/.test(s)||/^#hh(mk-|makers|genres|eras|series)/.test(s))return {k:'handheld',n:'Handheld games',href:'#handheld'};")
rep("'pinball-machines','arcade-machines','pokemon-tcg',", "'pinball-machines','arcade-machines','handheld-electronic-games','pokemon-tcg',")
# 9. refs: baskets, watchlist, reviews
rep("[/^#arc-(.+)$/,'arc'],", "[/^#arc-(.+)$/,'arc'],[/^#hh-(.+)$/,'hh'],")
rep("if((m=h.match(/^#?arc-([a-z0-9_]+?)(?:-(?:reviews|ratings|market))?$/)))return 'arc:'+m[1];",
    "if((m=h.match(/^#?arc-([a-z0-9_]+?)(?:-(?:reviews|ratings|market))?$/)))return 'arc:'+m[1];if((m=h.match(/^#?hh-([a-z0-9_]+?)(?:-(?:reviews|ratings|market))?$/)))return 'hh:'+m[1];")
rep("const ARD=refs.some(r=>r.startsWith('arc:'))?await arcData():null;", "const ARD=refs.some(r=>r.startsWith('arc:'))?await arcData():null;const HHD=refs.some(r=>r.startsWith('hh:'))?await hhData():null;")
rep("  if(a[0]==='arc'){const m=ARD&&ARD.byK.get(a[1]);if(!m)return;out[r]=",
    "  if(a[0]==='hh'){const m=HHD&&HHD.byK.get(a[1]);if(!m)return;out[r]={t:m.t,sub:hhSub(m),grp:m.mf,href:'#hh-'+m.k,kind:'Handheld games',art:`<div class=\"clfk\">${hhObj(m)}</div>`,fair:(M=hhMarket(m,HCW)).fair,mkt:M};return}\n  if(a[0]==='arc'){const m=ARD&&ARD.byK.get(a[1]);if(!m)return;out[r]=")
rep("phn:'cell-phones',arc:'arcade-machines',", "phn:'cell-phones',arc:'arcade-machines',hh:'handheld-electronic-games',")
rep("'Arcade machines':'arcade machines',", "'Arcade machines':'arcade machines','Handheld games':'handheld games',")
rep("arcade:r=>r.startsWith('arc:'),", "arcade:r=>r.startsWith('arc:'),handheld:r=>r.startsWith('hh:'),")
rep("arcade:'Every maker',phones:", "arcade:'Every maker',handheld:'Every maker',phones:")
rep("const WLORDER=['video-games','modern-video-games','pinball-machines','arcade-machines',", "const WLORDER=['video-games','modern-video-games','pinball-machines','arcade-machines','handheld-electronic-games',")
rep("'arcade-machines':['#arcade','arcade game'],", "'arcade-machines':['#arcade','arcade game'],'handheld-electronic-games':['#handheld','handheld game'],")
rep("const ARD=W.some(x=>x.ref.startsWith('arc:'))?await arcData():null;", "const ARD=W.some(x=>x.ref.startsWith('arc:'))?await arcData():null;const HHD=W.some(x=>x.ref.startsWith('hh:'))?await hhData():null;")
rep("wlCalc(x,idx,{PB,CA,G,FK,FXD,PKD,PSD,MSD,MTD,ARD,PND})", "wlCalc(x,idx,{PB,CA,G,FK,FXD,PKD,PSD,MSD,MTD,ARD,PND,HHD})")
rep(" else if(a[0]==='arc'){const m=D.ARD&&D.ARD.byK.get(a[1]);if(!m)return null;",
    " else if(a[0]==='hh'){const m=D.HHD&&D.HHD.byK.get(a[1]);if(!m)return null;CL=HCL;c=Math.min(x.c,CL.length-1);M0=hhMarket(m,c);id='hh'+m.k;cat='handheld-electronic-games';t=m.t;sub=hhSub(m);href='#hh-'+m.k}\n else if(a[0]==='arc'){const m=D.ARD&&D.ARD.byK.get(a[1]);if(!m)return null;")
rep("if((m=it.match(/^arc([a-z0-9_]+)$/)))return '#arc-'+m[1];", "if((m=it.match(/^arc([a-z0-9_]+)$/)))return '#arc-'+m[1];if((m=it.match(/^hh([a-z0-9_]+)$/)))return '#hh-'+m[1];")
# 10. basket market picker (makers), kinds, hints, labels
rep(" {const AD=await arcData().catch(()=>null);if(AD)",
    " {const HD=await hhData().catch(()=>null);if(HD)HD.makers.filter(x=>x.n!=='Unknown').forEach(x=>L.push({k:'handheld',id:'h:'+x.n,n:x.n+' handheld games',sub:`${fmt(x.c)} game${x.c===1?'':'s'}`,q:x.n,grp:'Handheld game makers',pop:x.c,words:mkToks(x.n+' handheld lcd')}))}\n {const AD=await arcData().catch(()=>null);if(AD)")
rep("['arcade','Arcade machines','Every arcade game: cabinets, conversions and boards'],", "['arcade','Arcade machines','Every arcade game: cabinets, conversions and boards'],['handheld','Handheld games','Game & Watch, Tiger LCDs, LED sports and tabletops'],")
rep("arcade:t.some(w=>/^(arcade|arcades|cabinets?|jamma|pcbs?|coin-?op|cocktail)$/.test(w)),", "arcade:t.some(w=>/^(arcade|arcades|cabinets?|jamma|pcbs?|coin-?op|cocktail)$/.test(w)),handheld:t.some(w=>/^(lcd|led|vfd|tabletops?|tiger|watch)$/.test(w))||/game ?& ?watch|handheld game/.test(t.join(' ')),")
rep("const KL={games:'Video games',hw:'Hardware',pinball:'Pinball',arcade:'Arcade',", "const KL={games:'Video games',hw:'Hardware',pinball:'Pinball',arcade:'Arcade',handheld:'Handheld',")
rep("groups=[[{pinball:'Makers',arcade:'Makers',", "groups=[[{pinball:'Makers',arcade:'Makers',handheld:'Makers',")
# 11. market panel (MPCFG)
rep(" arcade:{mk:'arcade-machines',finder:'arcade',n1:'game',n2:'games',band:()=>arcBand(),",
    " handheld:{mk:'handheld-electronic-games',finder:'handheld',n1:'game',n2:'games',band:()=>hhBand(),\n  items:async()=>{const D=await hhData();return D.R.map(m=>mpI('hh-'+m.k,m.t,hhSub(m),{g:m.g||'',dec:mpDec(m.y),mf:m.mf||''},hhRatings(m),()=>hhMarket(m,HCW),()=>hhObj(m),[m.g,m.disp,m.se]))},\n  fil:[['g','All genres',null],['dec','All decades',null],['mf','All makers',null]]},\n arcade:{mk:'arcade-machines',finder:'arcade',n1:'game',n2:'games',band:()=>arcBand(),")
# 12. routing, back, header section
rep("   else if(h==='arcade')await viewArcade();",
    """   else if(h==='handheld')await viewHandheld();
   else if(h==='handheld-all')await viewHhAll(last!==h&&!/^hh-/.test(last.replace(/^#/,''))?{}:null);
   else if(h==='hhmakers')await viewHhMakers();
   else if(h==='hhgenres')await viewHhGroups('g');
   else if(h==='hheras')await viewHhGroups('e');
   else if(h==='hhseries')await viewHhSeries();
   else if((m=h.match(/^hhmk-([a-z0-9-]+)$/)))await viewHhMaker(m[1]);
   else if((m=h.match(/^hh-([a-z0-9_]+?)(?:-(reviews|ratings|market))?$/))){if(last!==h){st.cond=HCW;st.ed=0}if(m[2])st.mode=m[2]==='market'?'market':'ratings';wlApply(h);await viewHh(m[1])}
   else if(h==='arcade')await viewArcade();""")
rep("if(h==='arcade')return 'm-items';", "if(h==='handheld')return 'm-items';if(/^hhmk-/.test(h))return 'hhmakers';if(/^(hh-|handheld-all|hhmakers|hhgenres|hheras|hhseries)/.test(h))return 'handheld';if(h==='arcade')return 'm-items';")
rep("[/^(arcade|arc-|armk-|armakers|argenres|areras|arseries)/,'arcade'],", "[/^(arcade|arc-|armk-|armakers|argenres|areras|arseries)/,'arcade'],[/^(handheld|hh-|hhmk-|hhmakers|hhgenres|hheras|hhseries)/,'handheld'],")

# phones keep data files in Cache Storage under CKDV: bump it so they fetch the new and changed ones
import re as _re
mm = _re.search(r"const CKDV='ck-data-(\d+)'", s)
if not mm: sys.exit('ANCHOR CKDV not found')
s = s.replace(mm.group(0), "const CKDV='ck-data-%d'" % (int(mm.group(1)) + 1)); done.append('CKDV')
open(P, 'w', encoding='utf-8').write(s)
# the category: name its source (string edit, so the rest of markets.json is untouched)
MP = os.path.join(ROOT, 'data', 'markets.json'); mj = open(MP, encoding='utf-8').read()
old = '"s":"handheld-electronic-games","mm":"catalog","ka":"Manufacturer, year, screen type","cs":"working; completeness","src":""'
if mj.count(old) == 1:
    open(MP, 'w', encoding='utf-8').write(mj.replace(old, old[:-2] + '"MAME handheld drivers (mamedev/mame)"'))
print('wired', len(done), 'hooks')
