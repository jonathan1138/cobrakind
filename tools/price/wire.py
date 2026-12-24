# (JD, Dec 23) Wire the reference prices into index.html: the formula module, every market's fair value, the blend with real sales, the label.
# Run from the repo root AFTER tools/otcg/wire.py, tools/funko/wire_pics.py and tools/lego/wire.py:  python3 tools/price/wire.py
# Every anchor must appear exactly once; if the app changed one, this stops with ANCHOR xN and changes nothing.
import sys, os, re, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
P = os.path.join(ROOT, 'index.html'); s = open(P, encoding='utf-8').read()
if 'const REFP=' in s: sys.exit('already wired (REFP is in index.html)')
if 'async function lgData()' not in s: sys.exit('wire Other TCGs, Funko pictures and LEGO first')
MOD = open(os.path.join(HERE, 'ref.js'), encoding='utf-8').read()
HAND = subprocess.run(['node', '-e', 'const C=require("./catalog");const {miss}=C.anchors();if(miss.length){console.error(miss.join("\\n"));process.exit(1)}process.stdout.write(JSON.stringify(C.hand()))'], cwd=HERE, capture_output=True, text=True)
if HAND.returncode: sys.exit('anchors.txt has lines that match no item:\n' + HAND.stderr)
assert MOD.count('/*HAND*/{}/*END*/') == 1; MOD = MOD.replace('/*HAND*/{}/*END*/', HAND.stdout); assert '</script' not in MOD
done = []
def rep(a, b):
    global s
    n = s.count(a)
    if n != 1: sys.exit(f'ANCHOR x{n}: {a[:160]}')
    s = s.replace(a, b); done.append(a[:60])
def cut(a, b, new):
    """replace from a (kept out) up to b (kept)"""
    global s
    n = s.count(a)
    if n != 1: sys.exit(f'ANCHOR x{n}: {a[:160]}')
    i = s.index(a); j = s.index(b, i)
    if j - i > 2500: sys.exit(f'ANCHOR end too far: {a[:120]}')
    s = s[:i] + new + s[j:]; done.append(a[:60])

BLEND = '''
/* the blend with real sales: refB(page, condition label, estimate) → what every market shows as Fair value.
   refTrades() is the one place that knows about sales: today the finished deals on this device; with a server, the site's own feed
   ({href, cond, price} per sale). Sales count for the exact item, edition and condition. Trades of goods for goods are not prices. */
let REFT=null;const refTrades=()=>REFT||(REFT=(()=>{const M=new Map();(st.deals||[]).forEach(d=>{if(d.step!==4||d.canceled||d.role==='trade'||!d.item||!d.item.cond||!(d.price>0))return;const k=dealKey(d.item.href)+'|'+d.item.cond;if(!M.has(k))M.set(k,[]);M.get(k).push(d.price)});return M})());
const refB=(page,cond,est)=>{const T=refTrades();if(!T.size)return est;const L=T.get(page+'|'+cond);return L?REFP.blend(est,L).v:est};
/* CARDREF 'market': cards and sealed products still carry TCGplayer's price in the data files; 'estimate': tools/price/build.js --cards has put ours in */
const CARDREF='market';
/* the listing average behind an item page, if the monthly update has one: page → market and item key */
const REFPG=[[/^g-(.+)$/,'games'],[/^hw-(.+)$/,'hw'],[/^pm-(\\d+)$/,'pinball'],[/^arc-(.+)$/,'arcade'],[/^hh-(.+)$/,'handheld'],[/^aup-(.+)$/,'a1up'],[/^phone-(.+)$/,'phones'],[/^fk-(\\d+)$/,'funko'],[/^fxi-(\\d+)$/,'funko_more'],[/^pkmn-(.+)$/,'pokemon'],[/^lgs-(.+)$/,'lego'],[/^lgf-(.+)$/,'lego_figs'],[/^car-(.+)$/,'cars']];
/* these two change monthly, so they skip the phone's saved copy of the catalog (CKDV) */
const refFile=n=>fetch('data/ref/'+n+'.json',{cache:'no-cache'}).then(r=>r.ok?r.json():null).catch(()=>null);
const refLive=o=>{const h=dealKey(location.hash);for(const [re,m] of REFPG){const x=re.exec(h);if(x){const e=o.eds&&o.eds.length?o.eds[st.ed]:'';return m==='pinball'&&e&&REFP.live(m,x[1]+'~'+e)||REFP.live(m,m==='cars'?x[1]+':'+parseInt(e):x[1])}}return null};
const refLabel=(o)=>{const L=refTrades().get(dealKey(location.hash)+'|'+(o.condLabel||'')),W=refLive(o);return L||W?REFP.label(L?L.length:0,W):o.tcgp&&CARDREF==='market'?'TCGplayer price':'Estimate'};
'''
rep("/* sample market and ratings, seeded by game id so they stay put */", MOD + BLEND + "/* sample market and ratings, seeded by game id so they stay put */")
rep("function saveDeals(){", "function saveDeals(){REFT=null;")
rep("function loadDeals(){", "function loadDeals(){REFT=null;")
# item page: where the number comes from, under Fair value
rep("['Fair value',money(M.fair),'',''],['Volume',", "['Fair value',money(M.fair),`<small class=\"rfsrc\">${refLabel(o)}</small>`,''],['Volume',")
rep("<div><p>${f[0]}</p><div class=\"v\"><span class=\"d ${f[3]}\">", "<div><p>${f[0]}</p><div class=\"v${!rt&&f[2]?' rfv':''}\"><span class=\"d ${f[3]}\">")
rep("/* ===== FONT GUARD (JD, Dec 20)", """/* (JD, Dec 23) where the reference price comes from, small under Fair value: Estimate / Based on N Cobra Kind sales */
html body #app .w .figs.f4 .v.rfv:is(#zz#zz#zz,div){display:flex!important;flex-direction:column!important;align-items:center!important;justify-content:flex-start!important;gap:0!important;height:auto!important}
html body #app .w .figs.f4 .rfsrc:is(#zz#zz#zz,small){display:block!important;margin:1px 0 0!important;font-size:10.5px!important;line-height:12px!important;font-weight:400!important;letter-spacing:0;color:var(--smoke);text-align:center;white-space:nowrap}
@media(max-width:760px){html body #app .w .figs.f4 .rfsrc:is(#zz#zz#zz,small){font-size:9.5px!important;letter-spacing:-.01em;line-height:11px!important;white-space:normal;margin:1px -5px 0!important}}
/* (JD, Dec 23) Admin: ref price update. True lists, hairlines, small type */
html body .rfa .rfrow{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:2px 12px;align-items:baseline;padding:10px 0;border-top:1px solid color-mix(in srgb,var(--smoke) 28%,transparent);font-size:13px;color:inherit}
html body .rfa .rfrow small{font-size:11.5px;color:var(--smoke);line-height:1.4}
html body .rfa .rfrow>small{grid-column:1/-1}
html body .rfa .rfrow>i{font-style:normal;font-size:12px;color:var(--smoke);text-align:right}
html body .rfa .pchips{margin:14px 0 6px;flex-wrap:wrap}
/* ===== FONT GUARD (JD, Dec 20)""")

# games
rep("const MULT=[6,2.2,1.6,1],MULTM=[1.45,1.12,1.04,1];\n", "")
cut("fm=FAME[p.key+'|'+g.t],mod=p.mk==='modern',loose=", "\n const tags=['collector','new member','collector','honors 9 of 10','collector'];",
    "mod=p.mk==='modern';if(g._f==null)g._f=REFP.est('games',{key:p.key,mk:p.mk,t:g.t,y:g.y,p:g.p,g:g.g,fr:g.fr,rc:g.rel.map(r=>r.rc),unl:g.rel.every(r=>r.unl)?1:0,cl:(mod?MCLASSICS:CLASSICS).has(g.t)?1:0},FAME[p.key+'|'+g.t],p.key+'-'+i);R();\n"
    " const kind=p.key==='odyssey'?'card':DISC.has(p.key)?'disc':'cart',fair=refB('g-'+p.key+'-'+i,CONDS[kind][cond],g._f*(REFP.gameCM(kind,mod)[cond]||1));")
rep(" const R=rng(p.key+'-'+i),old=p.gen<=2?1.6:1,mod=", " const R=rng(p.key+'-'+i),mod=")
# hardware
cut("function hwFair(p,j){", "function hwMarket(", "const hwFair=(p,j)=>{const h=p.hw[j];return h._f||(h._f=REFP.est('hw',{key:p.key,mk:p.mk,k:h.k,n:h.n},0,p.key+'-'+j))};\n")
rep("fair=hwFair(p,j)*HWMULT[ci];", "fair=refB('hw-'+p.key+'-'+j,HWCL[ci],hwFair(p,j)*HWMULT[ci]);")
# pinball
cut("const ERAB={'Mechanical':450", "const PCL=", "")
cut("function pinEdMult(n){", "function pinMarket(", "")
cut(" let base=PFAME[m.t+'|'+m.mf]||ERAB", " const tags=['collector','home use'", """ if(m._f==null)m._f=REFP.est('pinball',{t:m.t,mf:m.mf,y:m.y,era:m.era||'Unknown',pr:m.pr,pl:m.pl},PFAME[m.t+'|'+m.mf],m.i);R();
 const eds=m.ed||[],ed=eds[edIdx],fair=refB('pm-'+m.i,(eds.length>1&&ed?ed.n+', ':'')+PCL[condIdx],((ed&&REFP.live('pinball',m.i+'~'+ed.n)||{}).p||m._f*(ed?REFP.pinEd(ed.n):1))*PMULT[condIdx]);
""")
# Funko
cut("/* (Dec 22 audit) worked out once per Pop", "function fkMarket(", "const fkFair=m=>m._f||(m._f=REFP.est('funko',{t:m.t,x:m.x,v:m.v,y:m.y,pk:m.pk?1:0},FFAME[m.t],m.i));\n")
rep("const fair=fkFair(m)*FMULT[ci];", "const fair=refB('fk-'+m.i,FCL[ci],fkFair(m)*FMULT[ci]);")
cut("function fxFair(m){", "function fxMarket(", "const fxFair=m=>m._f||(m._f=REFP.est('funko_more',{base:FXT[m.k].base,x:m.x,v:m.v,y:m.y,k:m.k},0,m.i));\n")
rep("const fair=fxFair(m)*fxMult(m.k,ci);", "const fair=refB('fxi-'+m.i,fxCL(m.k)[ci],fxFair(m)*fxMult(m.k,ci));")
# arcade
cut("const ABASE=y=>", "function arcMarket(", """function arcFair(m,ei){const key=ei||0;m._f=m._f||[];if(m._f[key]!=null)return m._f[key];const kit=AKIT[m.brd]?1:0,eds=arcEds(m),fm=AFAME[m.k],
  f={y:m.y,b:m.b,pl:m.pl,g:m.g,pr:m.pr,ttl:m.ttl,mvs:m.brd==='Neo Geo MVS'?1:0,kit};
 return m._f[key]=REFP.arcEd(REFP.est('arcade',f,kit?(fm<1000?fm:0):fm||AFAME[m.par],m.k),eds[key]||eds[0],f)}
""")
rep("const fair=arcFair(m,ei)*ACM[ci];", "const eds=arcEds(m),fair=refB('arc-'+m.k,(eds.length>1?eds[ei||0]+', ':'')+ACL[ci],arcFair(m,ei)*ACM[ci]);")
# handhelds
cut("const HBASE=m=>", "function hhMarket(", "const hhFair=m=>m._f||(m._f=REFP.est('handheld',{k:m.k,mf:m.mf,y:m.y,disp:m.disp,form:m.form,pr:m.pr},HFAME[m.k]||HFAME[m.par],m.k));\n")
if 'async function auData()' in s: rep(",fair=auFair(m)*AUCM[ci];", ",fair=refB('aup-'+m.k,AUCL[ci],auFair(m)*AUCM[ci]);")
rep("const fair=hhFair(m)*HCM[ci];", "const fair=refB('hh-'+m.k,HCL[ci],hhFair(m)*HCM[ci]);")
# phones
cut("const PNLAUNCH=m=>", "const pnSealed=m=>", """function pnFair(m,ei){const key=ei||0;m._f=m._f||[];if(m._f[key]!=null)return m._f[key];
 return m._f[key]=REFP.est('phones',{b:m.b,n:m.n,y:m.y,os:m.os,f:m.f},PNFAME[m.id],m.id)*(m.st.length>1?1+.12*key:1)}
""")
rep("const fair=pnFair(m,ei)*(ci===0?pnSealed(m):PNCM[ci]);", "const eds=pnEds(m)||[],fair=refB('phone-'+m.id,(eds.length>1?eds[ei||0]+', ':'')+PNCL[ci],pnFair(m,ei)*(ci===0?pnSealed(m):PNCM[ci]));")
# Pokémon cards (PKRB stays: chase lists and colours use it)
cut("function pkmnFair(c,ei){", "function pkmnCM(", """function pkmnFair(c,ei){const key=ei||0;c._f=c._f||[];if(c._f[key]!=null)return c._f[key];const f={t:c.t,r:c.r,y:c.s.y,hol:pkHolo(c)?1:0,sup:c.sup,set:c.s.id},eds=pkmnEds(c);
 return c._f[key]=Math.max(1,REFP.pkEd(REFP.est('pokemon',f,PKFIX[c.id],c.id),eds?eds[key]||'':'',f))}
""")
rep("const b=pkmnFair(c,ei),fair=ci<3?Math.max(TCGF[ci],b*pkmnCM(c,ci)):Math.max(1,b*pkmnCM(c,ci));",
    "const b=pkmnFair(c,ei),eds=pkmnEds(c)||[],fair=refB('pkmn-'+c.id,(eds.length>1?eds[ei||0]+', ':'')+TCL[ci],ci<3?Math.max(TCGF[ci],b*pkmnCM(c,ci)):Math.max(1,b*pkmnCM(c,ci)));")
# sealed products and complete sets
cut("const TCSKIND={", "\n", "/* sealed prices: tools/price/ref.js */")
cut(" else if(x.p)v=x.p;else{const R=rng('psf'", " return x._f=Math.max(3,v)}\nfunction tcseMarket", " else v=x.p||REFP.est('sealed',{m:x.m.key,n:x.n,k:x.k,y:x.y},0,x.m.key+':'+x.id);\n")
rep("fair=tcseFair(x)*CM[ci];", "fair=refB(x.m.p+'-'+x.id,CL[ci],tcseFair(x)*CM[ci]);")
rep("thumbKind:'pks',kindLabel:C.kindN,", "thumbKind:'pks',tcgp:x.p?1:0,kindLabel:C.kindN,")
# Magic
cut(" if(!v){v=(MTGRB[c.r]||1)", " return c._f[key]=Math.max(1,v)}\nfunction mtgCM", " if(!v){const P=c.e?c.e.p:[];v=REFP.est('magic',{r:c.r,y:c.s.y,set:c.s.code,ty:c.s.ty,fin:f,np:P.length||1,ly:Math.max(0,...P.map(p=>p.s.y)),land:/^Basic (Snow )?Land/.test(c.tl||'')?1:0},0,c.s.code+':'+c.key+(key?':'+f:''))}\n")
rep("const f=(c.fin||'n').split('')[key]||'n';const R=rng('mf'+c.s.code+c.key);", "const f=(c.fin||'n').split('')[key]||'n';")
cut("const MTGRB={", "\n", "")
rep("const b=mtgFair(c,ei),fair=ci<3?Math.max(TCGF[ci],b*mtgCM(c,ci)):Math.max(1,b*mtgCM(c,ci));",
    "const b=mtgFair(c,ei),eds=mtgEds(c)||[],fair=refB('mtgc-'+c.s.code+'-'+c.key,(eds.length>1?eds[ei||0]+', ':'')+TCL[ci],ci<3?Math.max(TCGF[ci],b*mtgCM(c,ci)):Math.max(1,b*mtgCM(c,ci)));")
rep("tc:mtgCol(c),thumbKind:'tc',", "tc:mtgCol(c),tcgp:({n:c.u,f:c.uf,e:c.ue}[(c.fin||'n')[st.ed]]||0)?1:0,thumbKind:'tc',")
# Other TCGs
cut("const OTSEST={", "\n", "/* prices without a TCGplayer figure: tools/price/ref.js */")
cut(" if(x.kd==='p'){v=x.p;if(!v){const R=rng('ots'", "function otMarket(", """ if(x.kd==='p')v=x.p||REFP.est('tcg',{kd:'p',gm:x.g.s,k:x.k,y:x.s.y},0,x.g.s+'-'+x.id);
 else v=(x.pr[k]&&x.pr[k].p)||REFP.est('tcg',{gm:x.g.s,t:x.t,r:x.r,y:x.s.y,e:x.pr[k]?x.pr[k].e:''},0,x.g.s+'-'+x.id+(k?':'+k:''));
 return x._f[k]=Math.max(x.kd==='p'?3:.05,v)}
const OTCM=[3.4,1.9,1.4,1,.8,.6,.35];
""")
rep("fair=ci<3?Math.max(TCGF[ci],b*OTCM[ci]):Math.max(1,b*OTCM[ci]);", "eds=otEds(x)||[],fair=refB(otHref(x).slice(1),(eds.length>1?eds[ei||0]+', ':'')+TCL[ci],ci<3?Math.max(TCGF[ci],b*OTCM[ci]):Math.max(1,b*OTCM[ci]));")
rep("fair=otFair(x)*PKSCM[ci];", "fair=refB(otHref(x).slice(1),PKSCL[ci],otFair(x)*PKSCM[ci]);")
rep("tc:sp?`hsl(${otsCol(x)[0]} 52% 55%)`:otTint(x),", "tc:sp?`hsl(${otsCol(x)[0]} 52% 55%)`:otTint(x),tcgp:sp?x.p:pr,")
# LEGO
cut("const LGHOT=/", "\n", "/* every other set: tools/price/ref.js */")
cut("function lgFair(x){", "function lgMarket(", """const lgFair=x=>x._f||(x._f=x.kd==='f'?REFP.est('lego_figs',{t:x.t,parts:x.parts,ns:x.ns,y:x.sets.length?Math.min(...x.sets.map(s=>s.y)):0,root:x.sets[0]?x.sets[0].th.root.n:''},0,x.k)
 :REFP.est('lego',{t:x.t,parts:x.parts,y:x.y,th:x.th.n,root:x.th.root.n,nf:x.nf},LGFAME[x.k],x.k));
""")
rep("fair=lgFair(x)*CM[ci];", "fair=refB(lgHref(x).slice(1),CL[ci],lgFair(x)*CM[ci]);")
# cars
cut(" const bm={Coupe:1.05,Convertible:1.1", " const tags=['driver','collector','commuter'", """ const v=REFP.est('cars',{mk:e.mk,md:e.md,body:carBody(e),col:e.col?1:0,y1:carY1(e),dec,tier},0,e.s+':'+dec);R();
 const classic=dec<1990,fair=refB('car-'+e.s,dec+'s, '+(classic?CCLASSIC:CMILES)[ci],v*(classic?CCMULT:CMULT)[ci]);
""")
# member items: their own price, blended the same way
rep("const fair=Math.max(3,base*(S[ci]??.5));", "const fair=refB(`c-${b.h}-i${it.id}`,bConds(b)[ci],Math.max(3,base*(S[ci]??.5)));")
rep("const fair=Math.max(5,(Number(c.fair)||(kind==='pinball'?4000:kind==='funko'?20:40))*(mult[ci]||1));", "const fair=refB('cx-'+c.id,cxCL(kind)[ci],Math.max(5,(Number(c.fair)||(kind==='pinball'?4000:kind==='funko'?20:40))*(mult[ci]||1)));")
# card notes and the TCGplayer rows follow CARDREF
TN = "Product name, kind, contents and market price come from TCGplayer\\'s catalog (via tcgcsv.com)."
assert s.count(TN) == 2, 'ANCHOR sealed note'
s = s.replace("note:'" + TN, "note:(CARDREF==='market'?'" + TN + "':'Product name, kind and contents come from TCGplayer\\'s catalog (via tcgcsv.com). The price is our own estimate from the kind of product and its age.')+'")
rep("note:'Card name, number, rarity, set and market price come from TCGplayer\\'s catalog (via tcgcsv.com).", "note:(CARDREF==='market'?'Card name, number, rarity, set and market price come from TCGplayer\\'s catalog (via tcgcsv.com).':'Card name, number, rarity and set come from TCGplayer\\'s catalog (via tcgcsv.com). The price is our own estimate from set, rarity, printing and age.')+'")
rep("note:\"Card details come from Scryfall; starting prices follow Scryfall's daily USD price for this printing and finish. The", "note:\"Card details come from Scryfall; \"+(CARDREF==='market'?\"starting prices follow Scryfall's daily USD price for this printing and finish.\":\"the price is our own estimate from set, rarity, finish and age.\")+\" The")
rep("Starting prices follow Scryfall's daily USD prices. Magic", "${CARDREF==='market'?\"Starting prices follow Scryfall's daily USD prices.\":'Prices are our own estimates.'} Magic")
OTN = "Card names, numbers, rarities, sets and market prices come from TCGplayer's catalog (via tcgcsv.com). Other prices"
assert s.count(OTN) == 2, 'ANCHOR other TCGs note'
s = s.replace(OTN, "Card names, numbers, rarities${CARDREF==='market'?', sets and market prices':' and sets'} come from TCGplayer's catalog (via tcgcsv.com). ${CARDREF==='market'?'Other prices':'Prices are our own estimates; listings'}")
rep("['Market price',x.p?money(x.p)+' (TCGplayer)':'']].filter(f=>f[1]),", "['Market price',CARDREF==='market'&&x.p?money(x.p)+' (TCGplayer)':'']].filter(f=>f[1]),")
rep("['Released',x.s.d],['Market price',x.p?money(x.p)+' (TCGplayer)':'']]\n", "['Released',x.s.d],['Market price',CARDREF==='market'&&x.p?money(x.p)+' (TCGplayer)':'']]\n")
rep("['Market price',pr?money(pr)+", "['Market price',CARDREF==='market'&&pr?money(pr)+")
# listing averages load with the catalog; the updater's admin page
rep("load('data/platforms.json').then(async d=>{P=d;", "load('data/platforms.json').then(async d=>{P=d;await Promise.race([refFile('live').then(REFP.setLive),new Promise(r=>setTimeout(r,1200))]);")
ADM = open(os.path.join(HERE, '..', 'refupdate', 'admin.js'), encoding='utf-8').read(); assert '</script' not in ADM
rep("function viewAdminConds(){", ADM + "function viewAdminConds(){")
rep("  else if(h==='admin-fresh')await viewAdminFresh();", "  else if(h==='admin-fresh')await viewAdminFresh();\n  else if(h==='admin-ref')await viewAdminRef();")
rep("with Check and Fill</span></a></div>", "with Check and Fill</span></a><a class=\"admtool\" href=\"#admin-ref\"><b>Ref prices</b><span>The monthly update from outside listings: sites and their scores, progress, prices waiting for a look</span></a></div>")
# the name (JD, Dec 23): "Ref price" everywhere, "reference price" where a sentence explains it. Members' own words (sample reviews and
# messages) keep "fair value". Done by pattern, not anchors, so wording the UI chat adds is renamed too.
KEEP = ["Worth the fair value, in my experience", "Will pay fair value.", "way more than fair value", 'Where last was have fair value")']
for i, k in enumerate(KEEP): s = s.replace(k, k.replace('fair value', f'@@FV{i}@@'))
before = len(re.findall('fair value', s, re.I))
for a in ["each item's ", "each item\\'s ", "a ", "average ", "today’s ", "today's ", "Starting ", "sets how ", "100 means ", "share of the ", "% of the ", "priced at ", "shared out by "]:
    s = s.replace(a + 'fair value', a + 'reference price')
for a, b in [('sets how reference', 'sets how the reference'), ('100 means reference', '100 means the reference'), ('priced at reference', 'priced at their reference')]: s = s.replace(a, b)
s = s.replace('Fair value of all', 'Reference price of all').replace('Fair value of ${W?', 'Reference price of ${W?')
s = s.replace('Fair value', 'Ref price').replace('fair value', 'ref price')
for i, k in enumerate(KEEP): s = s.replace(k.replace('fair value', f'@@FV{i}@@'), k)
rep('<i class="qk">Fair</i>', '<i class="qk">Ref</i>')
rep('` · fair ${money(x.fair)}`', '` · ref ${money(x.fair)}`')
rep('<small>Under fair</small>', '<small>Under ref</small>')
rep('% under fair</i>', '% under ref</i>')
open(P, 'w', encoding='utf-8').write(s)
print('wired', len(done), 'hooks; renamed', before, 'fair value to ref price')
