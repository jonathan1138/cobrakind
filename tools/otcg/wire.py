# (JD, Dec 23) Wire the Other TCGs market into index.html, beside Handheld electronic games.
# Run from the repo root on an up-to-date main:  python3 tools/otcg/wire.py
# Every anchor must appear exactly once; if the app changed one, this stops with ANCHOR xN and changes nothing.
# Safe to run twice: it refuses if the module is already in.
import sys, os, re
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
P = os.path.join(ROOT, 'index.html')
s = open(P, encoding='utf-8').read()
if 'async function otIdx()' in s:
    sys.exit('already wired (otIdx is in index.html)')
MOD = open(os.path.join(os.path.dirname(__file__), 'otcg.js'), encoding='utf-8').read()
assert '</script' not in MOD
done = []
def rep(a, b):
    global s
    n = s.count(a)
    if n != 1:
        sys.exit(f'ANCHOR x{n}: {a[:140]}')
    s = s.replace(a, b); done.append(a[:60])

# 1. the module, before the market chooser section
rep("/* ---------- markets: chooser, market pages, jobs, filters, tab settings ---------- */", MOD + "/* ---------- markets: chooser, market pages, jobs, filters, tab settings ---------- */")
# 2. image policy: source, real by default, small-copy folder check
rep(" handheld:[['libretro','libretro-thumbnails Handheld Electronic Game: front scans']],",
    " handheld:[['libretro','libretro-thumbnails Handheld Electronic Game: front scans']],\n otcg:[['tcgplayer','TCGplayer catalog: card and product scans']],")
rep("const IMGREAL=new Set(['handheld',", "const IMGREAL=new Set(['otcg','handheld',")
rep("['mtg','pokemon','pinball','games','arcade'].forEach", "['mtg','pokemon','pinball','games','arcade','tcg'].forEach")
# 3. admin: images report row, counts, route
rep(" {k:'handheld',n:'Handheld electronic games',page:'#admin-handheld',",
    " {k:'otcg',n:'Other TCGs',page:'#admin-otcg',kind:'Card scan',src:'TCGplayer catalog (tcgcsv.com)',next:'Cards and sealed of 18 games; the few without a scan use the drawn card.'},\n {k:'handheld',n:'Handheld electronic games',page:'#admin-handheld',")
rep(" const [HHD0,HHA]=await Promise.all([load('data/handheld.json'),load('data/art/handheld.json').catch(()=>({}))]);",
    " const [HHD0,HHA]=await Promise.all([load('data/handheld.json'),load('data/art/handheld.json').catch(()=>({}))]);\n const OTG0=await load('data/otcg/games.json').catch(()=>({g:[]}));")
rep("handheld:[HHD0.r.length,Object.keys(HHA).length],", "handheld:[HHD0.r.length,Object.keys(HHA).length],otcg:[OTG0.g.reduce((t,g)=>t+g.cards+g.sealed,0),OTG0.g.reduce((t,g)=>t+g.pics,0)],")
rep("  else if(h==='admin-handheld')await viewAdminHandheld();", "  else if(h==='admin-handheld')await viewAdminHandheld();\n  else if(h==='admin-otcg')await viewAdminOtcg();")
# 4. review chips
rep(" 'handheld-electronic-games':{like:[",
    " 'other-tcgs':{like:['Great artwork','Plays great','Holds its value','Gorgeous foil','Fun to collect','Pulled it myself'],dis:['Centering issues','Too many fakes','Reprinted a lot','Edges whiten','Overpriced graded','Hard to find'],pl:['A staple in every deck I build','The foil version is worth the hunt']},\n 'handheld-electronic-games':{like:[")
# 5. AggreGator / Collectibles boards and Live markets
rep("hb=await hhBand(),", "hb=await hhBand(),ob=await otBand(),")
rep("...tg(pick(hb.a,x=>x.price>60,6),'handheld-electronic-games'),", "...tg(pick(hb.a,x=>x.price>60,6),'handheld-electronic-games'),...tg(pick(ob.a,x=>x.price>40,8),'other-tcgs'),")
rep("...tg(pick(hb.b,x=>x.price>60,6),'handheld-electronic-games')]};", "...tg(pick(hb.b,x=>x.price>60,6),'handheld-electronic-games'),...tg(pick(ob.b,x=>x.price>40,8),'other-tcgs')]};")
rep("arcRated(),hhRated()]);", "arcRated(),hhRated(),otRated()]);")
rep("const [g,gm,p,fr,pr,mr,ar,hr]=", "const [g,gm,p,fr,pr,mr,ar,hr,orr]=")
rep("...pick(hr.a,16,'handheld-electronic-games'),", "...pick(hr.a,16,'handheld-electronic-games'),...pick(orr.a,20,'other-tcgs'),")
rep("const LIVE_TOP=['pinball-machines','arcade-machines','handheld-electronic-games',", "const LIVE_TOP=['pinball-machines','arcade-machines','handheld-electronic-games','other-tcgs',")
# 6. site search (the full build of data/search_idx.json): sets, sealed, and each card name worth $1 or more (its dearest printing)
rep("pnData().catch(()=>null),hhData().catch(()=>null)]);", "pnData().catch(()=>null),hhData().catch(()=>null),otAll().catch(()=>null)]);")
rep("const [S,F,PB,CA,FK,FXM,PKD,MTN,ARD,PND,HHD]=await Promise.all([", "const [S,F,PB,CA,FK,FXM,PKD,MTN,ARD,PND,HHD,OTI]=await Promise.all([")
rep("MK_handheld=Object.freeze(['handheld-electronic-games']);", "MK_handheld=Object.freeze(['handheld-electronic-games']),MK_otcg=Object.freeze(['other-tcgs']);")
rep(" if(HHD)HHD.R.forEach(m=>out.push(",
    """ if(OTI)OTI.G.forEach(g=>{const D=g.D;if(!D)return;
  g.sets.forEach(s=>out.push({t:s.n,k:'o',mks:MK_otcg,href:`#tcgset-${g.s}-${s.id}`,sub:I_(`${g.n} set, ${fmt(s.nc)} cards${s.ns?', '+fmt(s.ns)+' sealed':''}`),y:s.y,pop:6,mc:g.col,f:{what:'Sets',decade:dec(s.y)},s:DA(s.n+' '+s.code+' '+g.n)}));
  D.P.forEach(x=>out.push({t:x.t,k:'o',mks:MK_otcg,href:otHref(x),sub:I_(g.n+' sealed, '+x.s.n),y:x.s.y,pop:/Booster box/.test(x.k)?5:0,mc:'#3FC3E0',f:{what:'Sealed',decade:dec(x.s.y)},s:DA(x.t+' '+g.n+' sealed')}));
  const N=new Map(),pv=c=>Math.max(0,...c.pr.map(p=>p.p||0));D.C.forEach(c=>{const v=pv(c);if(v<1)return;const o=N.get(c.t);if(!o||v>pv(o))N.set(c.t,c)});
  N.forEach(c=>out.push({t:c.t,k:'o',mks:MK_otcg,href:otHref(c),sub:I_(g.n+', '+c.s.n),y:c.s.y,pop:pv(c)>=25?12:0,mc:otTint(c),f:{what:'Cards',decade:dec(c.s.y)},s:DA(c.t+' '+g.n)}))});
 if(HHD)HHD.R.forEach(m=>out.push(""")
rep("const IK={g:'Video games',p:'Pinball',f:'Funko',x:'Funko',k:'Pokémon',j:'Magic',h:'Phones',a:'Arcade'};", "const IK={g:'Video games',p:'Pinball',f:'Funko',x:'Funko',k:'Pokémon',j:'Magic',h:'Phones',a:'Arcade',o:'Card games'};")
# 7. links to categories, listing facts, finders, photo labels
rep("[/^#hh-/,'handheld-electronic-games'],", "[/^#hh-/,'handheld-electronic-games'],[/^#ot-/,'other-tcgs'],")
rep(" if((m=h.match(/^hh-(.+)$/))){const D=await hhData(),x=D.byK.get(m[1]);return x?hhCtx(x):null}",
    " if((m=h.match(/^hh-(.+)$/))){const D=await hhData(),x=D.byK.get(m[1]);return x?hhCtx(x):null}\n if((m=h.match(/^ot-([a-z]+)-(\\d+)$/))){const x=await otItem(m[1],m[2]);return x?otCtx(x):null}")
rep("if(c==='handheld-electronic-games')return 'handheld';", "if(c==='handheld-electronic-games')return 'handheld';if(c==='other-tcgs')return 'otcg';")
rep(" if(kind==='handheld')return openHhFinder(side,then,opts);", " if(kind==='handheld')return openHhFinder(side,then,opts);\n if(kind==='otcg')return openOtFinder(side,then,opts);")
rep("it.kind==='handheld'?'Front':", "it.kind==='handheld'?'Front':it.kind==='otcg'?'Card front':")
rep("it.kind==='handheld'?['Front','Back','Box','Instructions','Other']:", "it.kind==='handheld'?['Front','Back','Box','Instructions','Other']:it.kind==='otcg'?['Card front','Card back','Graded slab','Sealed box','Other']:")
rep("handheld:'handheld-electronic-games',cars:", "handheld:'handheld-electronic-games',otcg:'other-tcgs',cars:")
# 8. market of a link (Messages grouping), first-run interests
rep(" if(/^#hh-/.test(s)||/^#handheld/.test(s)||/^#hh(mk-|makers|genres|eras|series)/.test(s))return {k:'handheld',n:'Handheld games',href:'#handheld'};",
    " if(/^#hh-/.test(s)||/^#handheld/.test(s)||/^#hh(mk-|makers|genres|eras|series)/.test(s))return {k:'handheld',n:'Handheld games',href:'#handheld'};\n if(/^#ot-/.test(s)||/^#tcg/.test(s)||s==='#otcg')return {k:'otcg',n:'Other TCGs',href:'#otcg'};")
rep("'pinball-machines','arcade-machines','handheld-electronic-games','pokemon-tcg',", "'pinball-machines','arcade-machines','handheld-electronic-games','pokemon-tcg','other-tcgs',")
# 9. refs: baskets, watchlist, reviews
rep("[/^#hh-(.+)$/,'hh'],", "[/^#hh-(.+)$/,'hh'],[/^#ot-([a-z]+-\\d+)$/,'ot'],")
rep("if((m=h.match(/^#?hh-([a-z0-9_]+?)(?:-(?:reviews|ratings|market))?$/)))return 'hh:'+m[1];",
    "if((m=h.match(/^#?hh-([a-z0-9_]+?)(?:-(?:reviews|ratings|market))?$/)))return 'hh:'+m[1];if((m=h.match(/^#?ot-([a-z]+-\\d+)(?:-(?:reviews|ratings|market))?$/)))return 'ot:'+m[1];")
rep("const HHD=refs.some(r=>r.startsWith('hh:'))?await hhData():null;", "const HHD=refs.some(r=>r.startsWith('hh:'))?await hhData():null;await otLoadRefs(refs);")
rep("  if(a[0]==='hh'){const m=HHD&&HHD.byK.get(a[1]);if(!m)return;out[r]=",
    "  if(a[0]==='ot'){const x=otSync(a[1]);if(!x)return;out[r]={t:x.t,sub:otSub(x),grp:x.g.n,href:otHref(x),kind:'Card games',art:`<div class=\"clfk\">${otPic(x)}</div>`,fair:(M=x.kd==='p'?otsMarket(x,0):otMarket(x,TCNM,0)).fair,mkt:M};return}\n  if(a[0]==='hh'){const m=HHD&&HHD.byK.get(a[1]);if(!m)return;out[r]=")
rep("hh:'handheld-electronic-games',", "hh:'handheld-electronic-games',ot:'other-tcgs',")
rep("'Handheld games':'handheld games',", "'Handheld games':'handheld games','Card games':'cards',")
rep("handheld:r=>r.startsWith('hh:'),", "handheld:r=>r.startsWith('hh:'),otcg:r=>r.startsWith('ot:'),")
rep("handheld:'Every maker',phones:", "handheld:'Every maker',otcg:'Every game',phones:")
rep("const WLORDER=['video-games','modern-video-games','pinball-machines','arcade-machines','handheld-electronic-games',", "const WLORDER=['video-games','modern-video-games','pinball-machines','arcade-machines','handheld-electronic-games','other-tcgs',")
rep("'handheld-electronic-games':['#handheld','handheld game'],", "'handheld-electronic-games':['#handheld','handheld game'],'other-tcgs':['#otcg','card'],")
rep("const HHD=W.some(x=>x.ref.startsWith('hh:'))?await hhData():null;", "const HHD=W.some(x=>x.ref.startsWith('hh:'))?await hhData():null;await otLoadRefs(W.map(x=>x.ref));")
rep(" else if(a[0]==='hh'){const m=D.HHD&&D.HHD.byK.get(a[1]);if(!m)return null;",
    " else if(a[0]==='ot'){const xx=otSync(a[1]);if(!xx)return null;const sp=xx.kd==='p';CL=sp?PKSCL:TCL;c=Math.min(x.c,CL.length-1);eds=otEds(xx);const ne=eds?eds.length:0;e=x.e<Math.max(1,ne)?x.e:0;M0=sp?otsMarket(xx,c):otMarket(xx,c,e);if(ne>1)edl=eds[e];id=otIid(xx);cat='other-tcgs';t=xx.t;sub=otSub(xx);href=otHref(xx)}\n else if(a[0]==='hh'){const m=D.HHD&&D.HHD.byK.get(a[1]);if(!m)return null;")
rep("if((m=it.match(/^hh([a-z0-9_]+)$/)))return '#hh-'+m[1];", "if((m=it.match(/^hh([a-z0-9_]+)$/)))return '#hh-'+m[1];if((m=it.match(/^ot([a-z]+-\\d+)$/)))return '#ot-'+m[1];")
# 10. basket market picker (games), kinds, hints, labels
rep(" {const HD=await hhData().catch(()=>null);if(HD)",
    " {const OI=await otIdx().catch(()=>null);if(OI)OI.G.forEach(g=>L.push({k:'otcg',id:'o:'+g.s,n:g.n+' cards',sub:`${fmt(g.cards)} cards, ${fmt(g.sets.length)} sets`,q:g.n,grp:'Card games',pop:g.cards,words:mkToks(g.n+' tcg cards')}))}\n {const HD=await hhData().catch(()=>null);if(HD)")
rep("['handheld','Handheld games','Game & Watch, Tiger LCDs, LED sports and tabletops'],", "['handheld','Handheld games','Game & Watch, Tiger LCDs, LED sports and tabletops'],['otcg','Other TCGs','Yu-Gi-Oh!, Lorcana, One Piece and 15 more card games'],")
rep("handheld:t.some(w=>/^(lcd|led|vfd|tabletops?|tiger|watch)$/.test(w))||/game ?& ?watch|handheld game/.test(t.join(' ')),",
    "handheld:t.some(w=>/^(lcd|led|vfd|tabletops?|tiger|watch)$/.test(w))||/game ?& ?watch|handheld game/.test(t.join(' ')),otcg:t.some(w=>/^(yugioh|yu-gi-oh|lorcana|riftbound|digimon|vanguard|weiss|sorcery|metazoo|tcg|ccg)$/.test(w))||/one piece|flesh and blood|star wars unlimited|dragon ball|union arena|grand archive/.test(t.join(' ')),")
rep("const KL={games:'Video games',hw:'Hardware',pinball:'Pinball',arcade:'Arcade',handheld:'Handheld',", "const KL={games:'Video games',hw:'Hardware',pinball:'Pinball',arcade:'Arcade',handheld:'Handheld',otcg:'Card games',")
rep("groups=[[{pinball:'Makers',arcade:'Makers',handheld:'Makers',", "groups=[[{pinball:'Makers',arcade:'Makers',handheld:'Makers',otcg:'Games',")
# 11. market panel (MPCFG): the dearest cards and boxes of every game
rep(" handheld:{mk:'handheld-electronic-games',finder:'handheld',n1:'game',n2:'games',band:()=>hhBand(),",
    " otcg:{mk:'other-tcgs',finder:'otcg',n1:'card',n2:'cards',pool:false,band:()=>otBand(),\n  items:async()=>{const L=await otTopAll();return L.map(x=>mpI(otHref(x).slice(1),x.t,otSub(x),{gm:x.g.n,dec:mpDec(x.s.y)},otRatings(x),()=>x.kd==='p'?otsMarket(x,0):otMarket(x,TCNM,0),()=>otPic(x),[x.g.n,x.r||x.k]))},\n  fil:[['gm','All games',null],['dec','All decades',null]]},\n handheld:{mk:'handheld-electronic-games',finder:'handheld',n1:'game',n2:'games',band:()=>hhBand(),")
# 12. routing, back, header section
rep("   else if(h==='handheld')await viewHandheld();",
    """   else if(h==='otcg')await viewTcgs();
   else if((m=h.match(/^tcg-([a-z]+)$/)))await viewTcg(m[1]);
   else if((m=h.match(/^tcg-([a-z]+)-all$/)))await viewTcgAll(m[1],last!==h&&!/^ot-/.test(last.replace(/^#/,''))?{}:null);
   else if((m=h.match(/^tcg-([a-z]+)-sets$/)))await viewTcgSets(m[1]);
   else if((m=h.match(/^tcg-([a-z]+)-sealed$/)))await viewTcgSealed(m[1]);
   else if((m=h.match(/^tcgset-([a-z]+)-(\\d+)$/)))await viewTcgSet(m[1],m[2]);
   else if((m=h.match(/^ot-([a-z]+)-(\\d+)(?:-(reviews|ratings|market))?$/))){if(last!==h){const x=await otItem(m[1],m[2]).catch(()=>null);st.cond=x&&x.kd==='p'?0:TCNM;st.ed=0}if(m[3])st.mode=m[3]==='market'?'market':'ratings';wlApply(h);await viewOt(m[1],m[2])}
   else if(h==='handheld')await viewHandheld();""")
rep("if(h==='handheld')return 'm-items';", "if(h==='otcg')return 'm-items';if(/^tcg-[a-z]+$/.test(h))return 'otcg';if((m=h.match(/^tcg-([a-z]+)-(all|sets|sealed)$/)))return 'tcg-'+m[1];if((m=h.match(/^tcgset-([a-z]+)-/)))return 'tcg-'+m[1]+'-sets';if((m=h.match(/^ot-([a-z]+)-/)))return 'tcg-'+m[1];if(h==='handheld')return 'm-items';")
rep("[/^(handheld|hh-|hhmk-|hhmakers|hhgenres|hheras|hhseries)/,'handheld'],", "[/^(handheld|hh-|hhmk-|hhmakers|hhgenres|hheras|hhseries)/,'handheld'],[/^(otcg|tcg-|tcgset-|ot-)/,'otcg'],")

# phones keep data files in Cache Storage under CKDV: bump it so they fetch the new and changed ones
mm = re.search(r"const CKDV='ck-data-(\d+)'", s)
if not mm: sys.exit('ANCHOR CKDV not found')
s = s.replace(mm.group(0), "const CKDV='ck-data-%d'" % (int(mm.group(1)) + 1)); done.append('CKDV')
open(P, 'w', encoding='utf-8').write(s)
# the category: name its source (string edit, so the rest of markets.json is untouched)
MP = os.path.join(ROOT, 'data', 'markets.json'); mj = open(MP, encoding='utf-8').read()
old = '"src":"YGOPRODeck API (Yu-Gi-Oh!)"'
if mj.count(old) == 1:
    open(MP, 'w', encoding='utf-8').write(mj.replace(old, '"src":"TCGplayer catalog via tcgcsv.com (18 card games)"'))
print('wired', len(done), 'hooks')
