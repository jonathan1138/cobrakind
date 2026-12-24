# (JD, Dec 23) Wire the LEGO sets and minifigures market into index.html, beside Other TCGs.
# Run from the repo root AFTER tools/otcg/wire.py (it anchors on the Other TCGs hooks):  python3 tools/lego/wire.py
# Every anchor must appear exactly once; if the app changed one, this stops with ANCHOR xN and changes nothing.
import sys, os, re
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
P = os.path.join(ROOT, 'index.html')
s = open(P, encoding='utf-8').read()
if 'async function lgData()' in s: sys.exit('already wired (lgData is in index.html)')
if 'async function otIdx()' not in s: sys.exit('wire Other TCGs first: python3 tools/otcg/wire.py')
MOD = open(os.path.join(os.path.dirname(__file__), 'lego.js'), encoding='utf-8').read()
assert '</script' not in MOD
done = []
def rep(a, b):
    global s
    n = s.count(a)
    if n != 1: sys.exit(f'ANCHOR x{n}: {a[:140]}')
    s = s.replace(a, b); done.append(a[:60])

rep("/* ---------- markets: chooser, market pages, jobs, filters, tab settings ---------- */", MOD + "/* ---------- markets: chooser, market pages, jobs, filters, tab settings ---------- */")
# image policy
rep(" otcg:[['tcgplayer','TCGplayer catalog: card and product scans']],", " otcg:[['tcgplayer','TCGplayer catalog: card and product scans']],\n lego:[['rebrickable','Rebrickable catalog: set and minifigure photos']],")
rep("'otcg','handheld','retro'", "'lego','otcg','handheld','retro'")
rep("'games','arcade','tcg'].forEach", "'games','arcade','tcg','lego'].forEach")
# admin
rep(" {k:'otcg',n:'Other TCGs',page:'#admin-otcg',", " {k:'lego',n:'LEGO sets and minifigures',page:'#admin-lego',kind:'Set and figure photos',src:'Rebrickable catalog',next:'Sets and minifigures without a photo use the drawn box.'},\n {k:'otcg',n:'Other TCGs',page:'#admin-otcg',")
rep(" const OTG0=await load('data/otcg/games.json').catch(()=>({g:[]}));", " const OTG0=await load('data/otcg/games.json').catch(()=>({g:[]}));\n const [LGD0,LGF0]=await Promise.all([load('data/lego.json').catch(()=>({s:[]})),load('data/lego_figs.json').catch(()=>({f:[]}))]);")
rep("otcg:[OTG0.g.reduce(", "lego:[LGD0.s.length+LGF0.f.length,LGD0.s.filter(r=>r[5]).length+LGF0.f.filter(r=>r[3]).length],otcg:[OTG0.g.reduce(")
rep("  else if(h==='admin-otcg')await viewAdminOtcg();", "  else if(h==='admin-otcg')await viewAdminOtcg();\n  else if(h==='admin-lego')await viewAdminLego();")
# review chips
rep(" 'other-tcgs':{like:[", " 'lego-sets-and-minifigures':{like:['Fun to build','Great display piece','Great minifigures','Holds its value','Clever techniques','Kids love it'],dis:['Too many stickers','Pricey per piece','Hard to find boxed','Repetitive build','Fakes around','Missing pieces'],pl:['Built it with my kids over a weekend','The minifigures alone are worth it']},\n 'other-tcgs':{like:[")
# boards
rep("ob=await otBand(),", "ob=await otBand(),lb=await lgBand(),")
rep("...tg(pick(ob.a,x=>x.price>40,8),'other-tcgs'),", "...tg(pick(ob.a,x=>x.price>40,8),'other-tcgs'),...tg(pick(lb.a,x=>x.price>80,8),'lego-sets-and-minifigures'),")
rep("...tg(pick(ob.b,x=>x.price>40,8),'other-tcgs')]};", "...tg(pick(ob.b,x=>x.price>40,8),'other-tcgs'),...tg(pick(lb.b,x=>x.price>80,8),'lego-sets-and-minifigures')]};")
rep("hhRated(),otRated()]);", "hhRated(),otRated(),lgRated()]);")
rep(",hr,orr]=", ",hr,orr,lr]=")
rep("...pick(orr.a,20,'other-tcgs'),", "...pick(orr.a,20,'other-tcgs'),...pick(lr.a,20,'lego-sets-and-minifigures'),")
rep("const LIVE_TOP=['pinball-machines','arcade-machines','handheld-electronic-games','other-tcgs',", "const LIVE_TOP=['pinball-machines','arcade-machines','handheld-electronic-games','other-tcgs','lego-sets-and-minifigures',")
# search: every set, every minifigure
rep("otAll().catch(()=>null)]);", "otAll().catch(()=>null),lgFigs().catch(()=>null)]);")
rep("PND,HHD,OTI]=await Promise.all([", "PND,HHD,OTI,LGX]=await Promise.all([")
rep("MK_otcg=Object.freeze(['other-tcgs']);", "MK_otcg=Object.freeze(['other-tcgs']),MK_lego=Object.freeze(['lego-sets-and-minifigures']);")
rep(" if(OTI)OTI.G.forEach(g=>{", """ if(LGX&&lgData.c){lgData.c.S.forEach(x=>out.push({t:x.t,k:'l',mks:MK_lego,href:lgHref(x),sub:I_('LEGO, '+x.th.root.n),y:x.y,pop:LGFAME[x.k]?14:x.parts>=1000?4:0,mc:x.th.col,f:{what:'Sets',decade:dec(x.y)},s:DA(x.t+' '+lgNum(x)+' '+x.th.n+' lego')}));
  LGX.F.forEach(x=>out.push({t:x.t,k:'l',mks:MK_lego,href:lgHref(x),sub:I_('LEGO minifigure'),y:x.sets[0]?x.sets[0].y:0,pop:0,mc:lgCol(x),f:{what:'Minifigures'},s:DA(x.t+' minifigure')}))}
 if(OTI)OTI.G.forEach(g=>{""")
rep("a:'Arcade',o:'Card games'};", "a:'Arcade',o:'Card games',l:'LEGO'};")
# links, finders, photo labels
rep("[/^#ot-/,'other-tcgs'],", "[/^#ot-/,'other-tcgs'],[/^#lg[sf]-/,'lego-sets-and-minifigures'],")
rep(" if((m=h.match(/^ot-([a-z]+)-(\\d+)$/))){const x=await otItem(m[1],m[2]);return x?otCtx(x):null}",
    " if((m=h.match(/^ot-([a-z]+)-(\\d+)$/))){const x=await otItem(m[1],m[2]);return x?otCtx(x):null}\n if((m=h.match(/^lgs-(.+)$/))){const D=await lgData(),x=D.byK.get(m[1]);return x?lgCtx(x):null}\n if((m=h.match(/^lgf-(.+)$/))){const X=await lgFigs(),x=X.byK.get(m[1]);return x?lgCtx(x):null}")
rep("if(c==='other-tcgs')return 'otcg';", "if(c==='other-tcgs')return 'otcg';if(c==='lego-sets-and-minifigures')return 'lego';")
rep(" if(kind==='otcg')return openOtFinder(side,then,opts);", " if(kind==='otcg')return openOtFinder(side,then,opts);\n if(kind==='lego')return openLgFinder(side,then,opts);")
rep("it.kind==='otcg'?'Card front':", "it.kind==='otcg'?'Card front':it.kind==='lego'?'Box front':")
rep("it.kind==='otcg'?['Card front','Card back','Graded slab','Sealed box','Other']:", "it.kind==='otcg'?['Card front','Card back','Graded slab','Sealed box','Other']:it.kind==='lego'?['Box front','Built model','Minifigures','Instructions','Other']:")
rep("otcg:'other-tcgs',cars:", "otcg:'other-tcgs',lego:'lego-sets-and-minifigures',cars:")
rep(" if(/^#ot-/.test(s)||/^#tcg/.test(s)||s==='#otcg')return {k:'otcg',n:'Other TCGs',href:'#otcg'};",
    " if(/^#ot-/.test(s)||/^#tcg/.test(s)||s==='#otcg')return {k:'otcg',n:'Other TCGs',href:'#otcg'};\n if(/^#lg[sf]-/.test(s)||/^#lego/.test(s))return {k:'lego',n:'LEGO',href:'#lego'};")
# refs
rep("[/^#ot-([a-z]+-\\d+)$/,'ot'],", "[/^#ot-([a-z]+-\\d+)$/,'ot'],[/^#lgs-(.+)$/,'lgs'],[/^#lgf-(.+)$/,'lgf'],")
rep("return 'ot:'+m[1];", "return 'ot:'+m[1];if((m=h.match(/^#?lg([sf])-([0-9A-Za-z.-]+?)(?:-(?:reviews|ratings|market))?$/)))return 'lg'+m[1]+':'+m[2];")
rep("await otLoadRefs(refs);", "await otLoadRefs(refs);await lgLoadRefs(refs);")
rep("  if(a[0]==='ot'){const x=otSync(a[1]);if(!x)return;",
    "  if(a[0]==='lgs'||a[0]==='lgf'){const x=lgSync(r);if(!x)return;out[r]={t:x.t,sub:lgSub(x),grp:x.kd==='f'?'Minifigures':x.th.root.n,href:lgHref(x),kind:'LEGO',art:`<div class=\"clfk\">${lgObj(x)}</div>`,fair:(M=lgMarket(x,0)).fair,mkt:M};return}\n  if(a[0]==='ot'){const x=otSync(a[1]);if(!x)return;")
rep("ot:'other-tcgs',", "ot:'other-tcgs',lgs:'lego-sets-and-minifigures',lgf:'lego-sets-and-minifigures',")
rep("'Card games':'cards',", "'Card games':'cards','LEGO':'sets',")
rep("otcg:r=>r.startsWith('ot:'),", "otcg:r=>r.startsWith('ot:'),lego:r=>/^lg[sf]:/.test(r),")
rep("otcg:'Every game',", "otcg:'Every game',lego:'Every theme',")
rep("'handheld-electronic-games','other-tcgs','cell-phones'", "'handheld-electronic-games','other-tcgs','lego-sets-and-minifigures','cell-phones'")
rep("'other-tcgs':['#otcg','card'],", "'other-tcgs':['#otcg','card'],'lego-sets-and-minifigures':['#lego','set'],")
rep("await otLoadRefs(W.map(x=>x.ref));", "await otLoadRefs(W.map(x=>x.ref));await lgLoadRefs(W.map(x=>x.ref));")
rep(" else if(a[0]==='ot'){const xx=otSync(a[1]);",
    " else if(a[0]==='lgs'||a[0]==='lgf'){const xx=lgSync(x.ref);if(!xx)return null;CL=xx.kd==='f'?LFCL:LGCL;c=Math.min(x.c,CL.length-1);M0=lgMarket(xx,c);id=lgIid(xx);cat='lego-sets-and-minifigures';t=xx.t;sub=lgSub(xx);href=lgHref(xx)}\n else if(a[0]==='ot'){const xx=otSync(a[1]);")
rep("if((m=it.match(/^ot([a-z]+-\\d+)$/)))return '#ot-'+m[1];", "if((m=it.match(/^ot([a-z]+-\\d+)$/)))return '#ot-'+m[1];if((m=it.match(/^lg([sf])(.+)$/)))return '#lg'+m[1]+'-'+m[2];")
# basket picker, kinds, hints, labels
rep(" {const OI=await otIdx().catch(()=>null);", " {const LD=await lgData().catch(()=>null);if(LD)LD.roots.forEach(t=>L.push({k:'lego',id:'l:'+t.i,n:'LEGO '+t.n,sub:`${fmt(t.sets.length)} sets`,q:t.n,grp:'LEGO themes',pop:t.sets.length,words:mkToks(t.n+' lego')}))}\n {const OI=await otIdx().catch(()=>null);")
rep("['otcg','Other TCGs','Yu-Gi-Oh!, Lorcana, One Piece and 15 more card games'],", "['otcg','Other TCGs','Yu-Gi-Oh!, Lorcana, One Piece and 15 more card games'],['lego','LEGO','Every set and minifigure'],")
rep("otcg:t.some(w=>/^(yugioh|", "lego:t.some(w=>/^(lego|minifigs?|minifigures?|bricks?|afol)$/.test(w)),otcg:t.some(w=>/^(yugioh|")
rep("otcg:'Card games',", "otcg:'Card games',lego:'LEGO',")
rep("otcg:'Games',", "otcg:'Games',lego:'Themes',")
# market panel
rep(" otcg:{mk:'other-tcgs',finder:'otcg',",
    " lego:{mk:'lego-sets-and-minifigures',finder:'lego',n1:'set',n2:'sets',pool:false,band:()=>lgBand(),\n  items:async()=>{const D=await lgData();return D.S.filter((s,k)=>LGFAME[s.k]||(s.parts>=300&&k%5===0)).map(x=>mpI(lgHref(x).slice(1),x.t,lgSub(x),{th:x.th.root.n,dec:mpDec(x.y)},lgRatings(x),()=>lgMarket(x,0),()=>lgObj(x),[x.th.n,fmt(x.parts)+' pieces']))},\n  fil:[['th','All themes',null],['dec','All decades',null]]},\n otcg:{mk:'other-tcgs',finder:'otcg',")
# routes, back, header section
rep("   else if(h==='otcg')await viewTcgs();",
    """   else if(h==='lego')await viewLego();
   else if(h==='lego-all')await viewLegoAll(last!==h&&!/^lgs-/.test(last.replace(/^#/,''))?{}:null);
   else if(h==='lego-themes')await viewLegoThemes();
   else if(h==='lego-figs')await viewLegoFigs();
   else if((m=h.match(/^legoth-(\\d+)$/)))await viewLegoTheme(m[1]);
   else if((m=h.match(/^lgs-([0-9A-Za-z.-]+?)(?:-(reviews|ratings|market))?$/))){if(last!==h){st.cond=0;st.ed=0}if(m[2])st.mode=m[2]==='market'?'market':'ratings';wlApply(h);await viewLgs(m[1])}
   else if((m=h.match(/^lgf-(fig-\\d+)(?:-(reviews|ratings|market))?$/))){if(last!==h){st.cond=0;st.ed=0}if(m[2])st.mode=m[2]==='market'?'market':'ratings';wlApply(h);await viewLgf(m[1])}
   else if(h==='otcg')await viewTcgs();""")
rep("if(h==='otcg')return 'm-items';", "if(h==='lego')return 'm-items';if(/^legoth-/.test(h))return 'lego-themes';if(/^(lego-|lgs-)/.test(h))return 'lego';if(/^lgf-/.test(h))return 'lego-figs';if(h==='otcg')return 'm-items';")
rep("[/^(otcg|tcg-|tcgset-|ot-)/,'otcg'],", "[/^(otcg|tcg-|tcgset-|ot-)/,'otcg'],[/^(lego|lgs-|lgf-)/,'lego'],")
mm = re.search(r"const CKDV='ck-data-(\d+)'", s)
if not mm: sys.exit('ANCHOR CKDV not found')
s = s.replace(mm.group(0), "const CKDV='ck-data-%d'" % (int(mm.group(1)) + 1)); done.append('CKDV')
open(P, 'w', encoding='utf-8').write(s)
MP = os.path.join(ROOT, 'data', 'markets.json'); mj = open(MP, encoding='utf-8').read()
old = '"src":"Rebrickable (CSV downloads), BrickLink catalog"'
if mj.count(old) == 1: open(MP, 'w', encoding='utf-8').write(mj.replace(old, '"src":"Rebrickable LEGO catalog database"'))
print('wired', len(done), 'hooks')
