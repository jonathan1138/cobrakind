# (JD, Dec 23) Wire the US coins and Bullion markets into index.html, beside LEGO.
# Run from the repo root AFTER tools/lego/wire.py (it anchors on the LEGO hooks):  python3 tools/coins/wire.py
# Every anchor must appear exactly once; if the app changed one, this stops with ANCHOR xN and changes nothing.
import sys, os, re
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
P = os.path.join(ROOT, 'index.html')
s = open(P, encoding='utf-8').read()
if 'async function cnData()' in s: sys.exit('already wired (cnData is in index.html)')
if 'async function lgData()' not in s: sys.exit('wire LEGO first: python3 tools/lego/wire.py')
MOD = open(os.path.join(os.path.dirname(__file__), 'coins.js'), encoding='utf-8').read()
assert '</script' not in MOD
done = []
def rep(a, b):
    global s
    n = s.count(a)
    if n != 1: sys.exit(f'ANCHOR x{n}: {a[:140]}')
    s = s.replace(a, b); done.append(a[:60])

rep("/* ---------- markets: chooser, market pages, jobs, filters, tab settings ---------- */", MOD + "/* ---------- markets: chooser, market pages, jobs, filters, tab settings ---------- */")
# admin (drawn pictures only for now)
rep(" {k:'lego',n:'LEGO sets and minifigures',page:'#admin-lego',", " {k:'coins',n:'Coins and bullion',page:'#admin-coins',kind:'Series photos',src:'Wikimedia Commons (public domain and CC, credited)',next:'Photos for the 6 series with no free one; per-coin photos for Presidential dollars and American Women quarters.'},\n {k:'lego',n:'LEGO sets and minifigures',page:'#admin-lego',")
import json as _j
_sl = lambda x: re.sub(r'[^a-z0-9]+', '-', x.lower()).strip('-')
_C = _j.load(open(os.path.join(ROOT, 'data', 'coins.json'))); _B = _j.load(open(os.path.join(ROOT, 'data', 'bullion.json'))); _A = _j.load(open(os.path.join(ROOT, 'data', 'art', 'coins.json')))
_tot = len(_C['c']) + len(_B['b'])
_pic = sum(1 for c in _C['c'] if _sl(_C['s'][c[0]][0]) + '--' + _sl(_C['s'][c[0]][3]) in _A) + sum(1 for b in _B['b'] if 'bullion--' + _sl(_B['p'][b[0]][0]) in _A)
rep("lego:[LGD0.s.length+LGF0.f.length,", f"coins:[{_tot},{_pic}],lego:[LGD0.s.length+LGF0.f.length,")
# photos: coins take real pictures from the CDN, credited to Wikimedia Commons
rep("const IMGREAL=new Set(['funko',", "const IMGREAL=new Set(['coins','funko',")
rep(" funko:[['fandom','Funko fandom wiki: box and figure photos']],", " funko:[['fandom','Funko fandom wiki: box and figure photos']],\n coins:[['wikimedia','Wikimedia Commons: public-domain and CC coin photos']],")
rep("  else if(h==='admin-lego')await viewAdminLego();", "  else if(h==='admin-lego')await viewAdminLego();\n  else if(h==='admin-coins')await viewAdminCoins();")
# review chips
rep(" 'lego-sets-and-minifigures':{like:[", """ 'coins':{like:['Key date','Original toning','Sharp strike','Great eye appeal','Fills a hole in my set','Fair price for the grade'],dis:['Cleaned','Weak strike','Overgraded','Counterfeits around','Pricey for the grade','Rim dings'],pl:['Finally filled the hole in my album','Bought raw and it came back MS-64']},
 'bullion':{like:['Low premium','Easy to sell','Beautiful design','Trusted mint','Good for stacking','Fast to ship'],dis:['Milk spots','Premium crept up','Scratches easily','Fakes around','Tube shortages','Hard to sell fractions'],pl:['Stacking one a month','The design gets better every year']},
 'lego-sets-and-minifigures':{like:[""")
# boards
rep("lb=await lgBand(),", "lb=await lgBand(),cb=await cnBand(),bb=await buBand(),")
rep("...tg(pick(lb.a,x=>x.price>80,8),'lego-sets-and-minifigures'),", "...tg(pick(lb.a,x=>x.price>80,8),'lego-sets-and-minifigures'),...tg(pick(cb.a,x=>x.price>40,8),'coins'),...tg(pick(bb.a,x=>x.price>40,6),'bullion'),")
rep("...tg(pick(lb.b,x=>x.price>80,8),'lego-sets-and-minifigures')]};", "...tg(pick(lb.b,x=>x.price>80,8),'lego-sets-and-minifigures'),...tg(pick(cb.b,x=>x.price>40,8),'coins'),...tg(pick(bb.b,x=>x.price>40,6),'bullion')]};")
rep("otRated(),lgRated()]);", "otRated(),lgRated(),cnRated()]);")
rep(",hr,orr,lr]=", ",hr,orr,lr,cr]=")
rep("...pick(lr.a,20,'lego-sets-and-minifigures'),", "...pick(lr.a,20,'lego-sets-and-minifigures'),...pick(cr.a.filter(x=>/^#cn/.test(x.href)),16,'coins'),...pick(cr.a.filter(x=>/^#bu/.test(x.href)),10,'bullion'),")
rep("const LIVE_TOP=['pinball-machines','arcade-machines','handheld-electronic-games','other-tcgs','lego-sets-and-minifigures',", "const LIVE_TOP=['pinball-machines','arcade-machines','handheld-electronic-games','other-tcgs','lego-sets-and-minifigures','coins','bullion',")
# search: every coin, every bullion coin-year
rep("lgFigs().catch(()=>null)]);", "lgFigs().catch(()=>null),cnData().catch(()=>null),buData().catch(()=>null)]);")
rep("PND,HHD,OTI,LGX]=await Promise.all([", "PND,HHD,OTI,LGX,CNX,BUX]=await Promise.all([")
rep("MK_lego=Object.freeze(['lego-sets-and-minifigures']);", "MK_lego=Object.freeze(['lego-sets-and-minifigures']),MK_coins=Object.freeze(['coins']),MK_bullion=Object.freeze(['bullion']);")
rep(" if(OTI)OTI.G.forEach(g=>{", """ if(CNX)CNX.C.forEach(x=>out.push({t:cnTitle(x),k:'c',mks:MK_coins,href:cnHref(x),sub:I_('US coin, '+x.s.den),y:x.y,pop:CNFAME[x.k]?14:0,mc:cnCol(x),f:{what:x.s.fam,decade:dec(x.y)},s:DA(cnTitle(x)+' '+x.y+x.m+' '+x.y+'-'+x.m+' '+x.s.den)}));
 if(BUX)BUX.B.forEach(x=>out.push({t:buTitle(x),k:'c',mks:MK_bullion,href:cnHref(x),sub:I_(x.p.metal+' bullion'),y:x.y,pop:x.y===2026?6:0,mc:cnCol(x),f:{what:'Bullion',decade:dec(x.y)},s:DA(buTitle(x)+' '+x.p.metal+' bullion')}));
 if(OTI)OTI.G.forEach(g=>{""")
rep("o:'Card games',l:'LEGO'};", "o:'Card games',l:'LEGO',c:'Coins'};")
# links, finders, photo labels
rep("[/^#lg[sf]-/,'lego-sets-and-minifigures'],", "[/^#lg[sf]-/,'lego-sets-and-minifigures'],[/^#cn-/,'coins'],[/^#bu-/,'bullion'],")
rep(" if((m=h.match(/^lgs-(.+)$/))){", " if((m=h.match(/^cn-(.+)$/))){const D=await cnData(),x=D.byK.get(m[1]);return x?cnCtx(x):null}\n if((m=h.match(/^bu-(.+)$/))){const D=await buData(),x=D.byK.get(m[1]);return x?cnCtx(x):null}\n if((m=h.match(/^lgs-(.+)$/))){")
rep("if(c==='lego-sets-and-minifigures')return 'lego';", "if(c==='lego-sets-and-minifigures')return 'lego';if(c==='coins')return 'coins';if(c==='bullion')return 'bullion';")
rep(" if(kind==='lego')return openLgFinder(side,then,opts);", " if(kind==='lego')return openLgFinder(side,then,opts);\n if(kind==='coins')return openCnFinder(side,then,opts,0);\n if(kind==='bullion')return openCnFinder(side,then,opts,1);")
rep("it.kind==='lego'?'Box front':", "it.kind==='lego'?'Box front':it.kind==='coins'||it.kind==='bullion'?'Obverse':")
rep("it.kind==='lego'?['Box front','Built model','Minifigures','Instructions','Other']:", "it.kind==='lego'?['Box front','Built model','Minifigures','Instructions','Other']:it.kind==='coins'||it.kind==='bullion'?['Obverse','Reverse','Edge','Slab or holder','Other']:")
rep("lego:'lego-sets-and-minifigures',cars:", "lego:'lego-sets-and-minifigures',coins:'coins',bullion:'bullion',cars:")
rep(" if(/^#lg[sf]-/.test(s)||/^#lego/.test(s))return {k:'lego',n:'LEGO',href:'#lego'};",
    " if(/^#lg[sf]-/.test(s)||/^#lego/.test(s))return {k:'lego',n:'LEGO',href:'#lego'};\n if(/^#cn-/.test(s)||/^#coin/.test(s))return {k:'coins',n:'Coins',href:'#coins'};\n if(/^#bu-/.test(s)||/^#bul/.test(s))return {k:'bullion',n:'Bullion',href:'#bullion'};")
# refs
rep("[/^#lgf-(.+)$/,'lgf'],", "[/^#lgf-(.+)$/,'lgf'],[/^#cn-(.+)$/,'cn'],[/^#bu-(.+)$/,'bu'],")
rep("return 'lg'+m[1]+':'+m[2];", "return 'lg'+m[1]+':'+m[2];if((m=h.match(/^#?(cn|bu)-([0-9a-z-]+?)(?:-(?:reviews|ratings|market))?$/)))return m[1]+':'+m[2];")
rep("await otLoadRefs(refs);await lgLoadRefs(refs);", "await otLoadRefs(refs);await lgLoadRefs(refs);await cnLoadRefs(refs);")
rep("  if(a[0]==='lgs'||a[0]==='lgf'){const x=lgSync(r);",
    "  if(a[0]==='cn'||a[0]==='bu'){const x=cnSync(r);if(!x)return;const bu=x.kd==='b';out[r]={t:bu?buTitle(x):cnTitle(x),sub:bu?buSub(x):cnSub(x),grp:bu?x.p.metal:x.s.fam,href:cnHref(x),kind:bu?'Bullion':'Coins',art:`<div class=\"clfk\">${cnObj(x)}</div>`,fair:(M=cnMarket(x,bu?0:x.pf?1:CNNM,0)).fair,mkt:M};return}\n  if(a[0]==='lgs'||a[0]==='lgf'){const x=lgSync(r);")
rep("lgs:'lego-sets-and-minifigures',lgf:'lego-sets-and-minifigures',", "lgs:'lego-sets-and-minifigures',lgf:'lego-sets-and-minifigures',cn:'coins',bu:'bullion',")
rep("'LEGO':'sets',", "'LEGO':'sets','Coins':'coins','Bullion':'coins',")
rep("lego:r=>/^lg[sf]:/.test(r),", "lego:r=>/^lg[sf]:/.test(r),coins:r=>r.startsWith('cn:'),bullion:r=>r.startsWith('bu:'),")
rep("lego:'Every theme',", "lego:'Every theme',coins:'Every series',bullion:'Every program',")
rep("'other-tcgs','lego-sets-and-minifigures','cell-phones','funko-pop'", "'other-tcgs','lego-sets-and-minifigures','coins','bullion','cell-phones','funko-pop'")
rep("'lego-sets-and-minifigures':['#lego','set'],", "'lego-sets-and-minifigures':['#lego','set'],'coins':['#coins','coin'],'bullion':['#bullion','coin'],")
rep("await lgLoadRefs(W.map(x=>x.ref));", "await lgLoadRefs(W.map(x=>x.ref));await cnLoadRefs(W.map(x=>x.ref));")
rep(" else if(a[0]==='lgs'||a[0]==='lgf'){const xx=lgSync(x.ref);",
    " else if(a[0]==='cn'||a[0]==='bu'){const xx=cnSync(x.ref);if(!xx)return null;const bu=xx.kd==='b';CL=bu?BUCL:xx.pf?CNPCL:CNCL;c=Math.min(x.c,CL.length-1);M0=cnMarket(xx,c,0);id=cnIid(xx);cat=bu?'bullion':'coins';t=bu?buTitle(xx):cnTitle(xx);sub=bu?buSub(xx):cnSub(xx);href=cnHref(xx)}\n else if(a[0]==='lgs'||a[0]==='lgf'){const xx=lgSync(x.ref);")
rep("if((m=it.match(/^lg([sf])(.+)$/)))return '#lg'+m[1]+'-'+m[2];", "if((m=it.match(/^lg([sf])(.+)$/)))return '#lg'+m[1]+'-'+m[2];if((m=it.match(/^(cn|bu)(.+)$/)))return '#'+m[1]+'-'+m[2];")
# basket picker, kinds, hints, labels
rep(" {const LD=await lgData().catch(()=>null);", " {const CD=await cnData().catch(()=>null);if(CD)CD.S.forEach(s=>L.push({k:'coins',id:'c:'+s.i,n:s.n,sub:`${fmt(s.c.length)} coins`,q:s.n,grp:'US coin series',pop:s.c.length,words:mkToks(s.n+' coin '+s.den)}))}\n {const BD=await buData().catch(()=>null);if(BD)BD.P.forEach(p=>L.push({k:'bullion',id:'b:'+p.i,n:p.n,sub:`${p.metal}, ${fmt(p.b.length)} years`,q:p.n,grp:'Bullion programs',pop:p.b.length,words:mkToks(p.n+' '+p.metal+' bullion')}))}\n {const LD=await lgData().catch(()=>null);")
rep("['lego','LEGO','Every set and minifigure'],", "['lego','LEGO','Every set and minifigure'],['coins','Coins','Every US coin by year and mint'],['bullion','Bullion','Gold, silver, platinum coins'],")
rep("lego:t.some(w=>/^(lego|", "coins:t.some(w=>/^(coins?|cents?|pennies|penny|nickels?|dimes?|quarters?|morgan|numismatics?|mint(mark)?)$/.test(w)),bullion:t.some(w=>/^(bullion|stack(ing|er)?|eagles?|maples?|krugerrands?|britannias?|philharmonic|spot)$/.test(w)),lego:t.some(w=>/^(lego|")
rep("lego:'LEGO',", "lego:'LEGO',coins:'Coins',bullion:'Bullion',")
rep("lego:'Themes',", "lego:'Themes',coins:'Series',bullion:'Programs',")
# market panel
rep(" lego:{mk:'lego-sets-and-minifigures',finder:'lego',",
    """ coins:{mk:'coins',finder:'coins',n1:'coin',n2:'coins',pool:false,band:()=>cnBand(),
  items:async()=>{const D=await cnData();return D.C.filter((c,k)=>CNFAME[c.k]||(!c.pf&&k%9===0)).map(x=>mpI(cnHref(x).slice(1),cnTitle(x),cnSub(x),{fam:x.s.fam,dec:mpDec(x.y)},cnRatings(x),()=>cnMarket(x,x.pf?1:CNNM,0),()=>cnObj(x),[x.s.n,x.q?fmt(x.q)+' minted':'']))},
  fil:[['fam','All denominations',null],['dec','All decades',null]]},
 bullion:{mk:'bullion',finder:'bullion',n1:'coin',n2:'coins',pool:false,band:()=>buBand(),
  items:async()=>{const D=await buData();return D.B.map(x=>mpI(cnHref(x).slice(1),buTitle(x),buSub(x),{met:x.p.metal,dec:mpDec(x.y)},cnRatings(x),()=>cnMarket(x,0,0),()=>cnObj(x),[x.p.mint,x.sz.map(buOz).join(', ')]))},
  fil:[['met','All metals',null],['dec','All decades',null]]},
 lego:{mk:'lego-sets-and-minifigures',finder:'lego',""")
# routes, back, header section
rep("   else if(h==='lego')await viewLego();",
    """   else if(h==='coins')await viewCoins();
   else if(h==='coins-all')await viewCoinsAll(last!==h&&!/^cn-/.test(last.replace(/^#/,''))?{}:null);
   else if((m=h.match(/^coinser-(\\d+)$/)))await viewCoinSeries(m[1]);
   else if((m=h.match(/^cn-([0-9a-z-]+?)(?:-(reviews|ratings|market))?$/))){if(last!==h){st.cond=CNNM;st.ed=0}if(m[2])st.mode=m[2]==='market'?'market':'ratings';wlApply(h);await viewCn(m[1])}
   else if(h==='bullion')await viewBullion();
   else if(h==='bullion-all')await viewBullionAll();
   else if((m=h.match(/^bulp-(\\d+)$/)))await viewBullionProgram(m[1]);
   else if((m=h.match(/^bu-([0-9a-z-]+?)(?:-(reviews|ratings|market))?$/))){if(last!==h){st.cond=0;st.ed=0}if(m[2])st.mode=m[2]==='market'?'market':'ratings';wlApply(h);await viewBu(m[1])}
   else if(h==='lego')await viewLego();""")
rep("if(h==='lego')return 'm-items';", "if(h==='coins'||h==='bullion')return 'm-items';if(/^(coins-|coinser-|cn-)/.test(h))return 'coins';if(/^(bullion-|bulp-|bu-)/.test(h))return 'bullion';if(h==='lego')return 'm-items';")
rep("[/^(lego|lgs-|lgf-)/,'lego'],", "[/^(lego|lgs-|lgf-)/,'lego'],[/^(coins|coinser-|cn-)/,'coins'],[/^(bullion|bulp-|bu-)/,'bullion'],")
mm = re.search(r"const CKDV='ck-data-(\d+)'", s)
if not mm: sys.exit('ANCHOR CKDV not found')
s = s.replace(mm.group(0), "const CKDV='ck-data-%d'" % (int(mm.group(1)) + 1)); done.append('CKDV')
open(P, 'w', encoding='utf-8').write(s)
MP = os.path.join(ROOT, 'data', 'markets.json'); mj = open(MP, encoding='utf-8').read()
old = '"src":"Numista (check terms)"'
if mj.count(old) == 1: open(MP, 'w', encoding='utf-8').write(mj.replace(old, '"src":"Wikipedia US mintage tables (CC BY-SA)"'))
print('wired', len(done), 'hooks')
