# (JD, Dec 24) Wire the Arcade1Up market into index.html, beside Arcade and Handheld.
# Run from the repo root on an up-to-date main:  python3 tools/arcade1up/wire.py
# Every anchor must appear exactly once; if the app changed one, this stops with ANCHOR xN and changes nothing. Refuses to run twice.
import sys, os, re
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')) if len(sys.argv) < 2 else sys.argv[1]
P = os.path.join(ROOT, 'index.html'); s = open(P, encoding='utf-8').read()
if 'async function auData()' in s: sys.exit('already wired (auData is in index.html)')
MOD = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'arcade1up.js'), encoding='utf-8').read(); assert '</script' not in MOD
done = 0
def rep(a, b):
    global s, done
    n = s.count(a)
    if n != 1: sys.exit(f'ANCHOR x{n}: {a[:140]}')
    s = s.replace(a, b); done += 1
def after(a, b): rep(a, a + b)
def before(a, b): rep(a, b + a)
before("/* ---------- Phones (Dec 10): every phone, one market per model, in Electronics ----------", MOD)
before(" 'handheld-electronic-games':{like:['Fun to play',", " 'arcade1up':{like:['Easy to build','Great artwork','Fits a small room','Fun with friends','Online play','Good value'],dis:['Cheap buttons','Too short without the riser','Dim screen angle','Weak sound','Artwork wears','Awkward to move'],pl:['Went together in about an hour','I swapped the buttons and it feels much better']},\n")
# boards, live markets, search
after("hb=await hhBand(),", "aub=await auBand(),")
after("...tg(pick(hb.a,x=>x.price>60,6),'handheld-electronic-games'),", "...tg(pick(aub.a,x=>x.price>150,6),'arcade1up'),")
after("...tg(pick(hb.b,x=>x.price>60,6),'handheld-electronic-games'),", "...tg(pick(aub.b,x=>x.price>150,6),'arcade1up'),")
rep("...pick(hr.a,16,'handheld-electronic-games'),", "...pick(hr.a,16,'handheld-electronic-games'),...pick((await auRated()).a,12,'arcade1up'),")
rep("const LIVE_TOP=['pinball-machines','arcade-machines',", "const LIVE_TOP=['pinball-machines','arcade-machines','arcade1up',")
rep("PND,HHD,OTI,LGX,CNX,BUX]=await Promise.all([", "PND,HHD,OTI,LGX,CNX,BUX,AUD]=await Promise.all([")
m = re.search(r"buData\(\)\.catch\(\(\)=>null\)(?=\]\))", s)
if not m or len(re.findall(r"buData\(\)\.catch\(\(\)=>null\)(?=\]\))", s)) != 1: sys.exit('ANCHOR search data list')
s = s[:m.end()] + ",auData().catch(()=>null)" + s[m.end():]; done += 1
rep("MK_handheld=Object.freeze(['handheld-electronic-games'])", "MK_handheld=Object.freeze(['handheld-electronic-games']),MK_a1up=Object.freeze(['arcade1up'])")
before(" if(HHD)HHD.R.forEach(m=>out.push(", " if(AUD)AUD.R.forEach(m=>out.push({t:m.t,k:'a',mks:MK_a1up,href:'#aup-'+m.k,sub:I_('Arcade1Up '+auSub(m)),y:m.y,pop:auTop(m)?14:0,mc:auColor(m),f:{maker:'Arcade1Up',decade:dec(m.y)},s:AUSRCH(m,DA)}));\n")
rep("ar=has('arcade-machines')||has('handheld-electronic-games'),", "ar=has('arcade-machines')||has('handheld-electronic-games')||has('arcade1up'),")
# links, finders, photos
after("[/^#hh-/,'handheld-electronic-games'],", "[/^#aup-/,'arcade1up'],")
before(" if((m=h.match(/^hh-(.+)$/))){const D=await hhData()", " if((m=h.match(/^aup-(.+)$/))){const D=await auData(),x=D.byK.get(m[1]);return x?auCtx(x):null}\n")
after("if(c==='handheld-electronic-games')return 'handheld';", "if(c==='arcade1up')return 'a1up';")
after(" if(kind==='handheld')return openHhFinder(side,then,opts);", "\n if(kind==='a1up')return openAuFinder(side,then,opts);")
rep("it.kind==='handheld'?'Front':", "it.kind==='handheld'?'Front':it.kind==='a1up'?'Whole machine':")
rep("it.kind==='handheld'?['Front','Back','Box','Instructions','Other']:", "it.kind==='handheld'?['Front','Back','Box','Instructions','Other']:it.kind==='a1up'?['Whole machine','Control panel','Screen','Box','Other']:")
after("'handheld-all':'handheld',", "'arcade1up-all':'arcade1up',")
after("handheld:'handheld-electronic-games',", "a1up:'arcade1up',")
before(" if(/^#arc-/.test(s)||/^#arcade/.test(s)", " if(/^#aup/.test(s)||/^#arcade1up/.test(s))return {k:'a1up',n:'Arcade1Up',href:'#arcade1up'};\n")
rep("'arcade-machines','handheld-electronic-games','pokemon-tcg',", "'arcade-machines','arcade1up','handheld-electronic-games','pokemon-tcg',")
# refs: baskets, watchlist, reviews
after("[/^#hh-(.+)$/,'hh'],", "[/^#aup-(.+)$/,'aup'],")
after("if((m=h.match(/^#?hh-([a-z0-9_]+?)(?:-(?:reviews|ratings|market))?$/)))return 'hh:'+m[1];", "if((m=h.match(/^#?aup-([a-z0-9_]+?)(?:-(?:reviews|ratings|market))?$/)))return 'aup:'+m[1];")
after("const HHD=refs.some(r=>r.startsWith('hh:'))?await hhData():null;", "const AUD=refs.some(r=>r.startsWith('aup:'))?await auData():null;")
before("  if(a[0]==='hh'){const m=HHD&&HHD.byK.get(a[1]);if(!m)return;out[r]=", "  if(a[0]==='aup'){const m=AUD&&AUD.byK.get(a[1]);if(!m)return;out[r]={t:m.t,sub:auSub(m),grp:m.l,href:'#aup-'+m.k,kind:'Arcade1Up',art:`<div class=\"clfk\">${auObj(m)}</div>`,fair:(M=auMarket(m,AUCW)).fair,mkt:M};return}\n")
after("hh:'handheld-electronic-games',", "aup:'arcade1up',")
after("'Handheld games':'handheld games',", "'Arcade1Up':'machines',")
after("handheld:r=>r.startsWith('hh:'),", "a1up:r=>r.startsWith('aup:'),")
after("handheld:'Every maker',", "a1up:'Every type',")
rep("const WLORDER=['video-games','modern-video-games','pinball-machines','arcade-machines',", "const WLORDER=['video-games','modern-video-games','pinball-machines','arcade-machines','arcade1up',")
after("'handheld-electronic-games':['#handheld','handheld game'],", "'arcade1up':['#arcade1up','machine'],")
after("const HHD=W.some(x=>x.ref.startsWith('hh:'))?await hhData():null;", "const AUD=W.some(x=>x.ref.startsWith('aup:'))?await auData():null;")
rep("MTD,ARD,PND,HHD})", "MTD,ARD,PND,HHD,AUD})")
before(" else if(a[0]==='hh'){const m=D.HHD&&D.HHD.byK.get(a[1]);if(!m)return null;", " else if(a[0]==='aup'){const m=D.AUD&&D.AUD.byK.get(a[1]);if(!m)return null;CL=AUCL;c=Math.min(x.c,CL.length-1);M0=auMarket(m,c);id='aup'+m.k;cat='arcade1up';t=m.t;sub='Arcade1Up '+auSub(m);href='#aup-'+m.k}\n")
before("if((m=it.match(/^hh([a-z0-9_]+)$/)))return '#hh-'+m[1];", "if((m=it.match(/^aup([a-z0-9_]+)$/)))return '#aup-'+m[1];")
# basket picker
before(" {const HD=await hhData().catch(()=>null);if(HD)", " {const AU=await auData().catch(()=>null);if(AU)AU.types.forEach(x=>L.push({k:'a1up',id:'au:'+x.n,n:'Arcade1Up '+x.n,sub:`${fmt(x.L.length)} machine${x.L.length===1?'':'s'}`,q:x.n,grp:'Arcade1Up types',pop:x.L.length,words:mkToks(x.n+' arcade1up arcade 1up')}))}\n")
before("['handheld','Handheld games','Game & Watch, Tiger LCDs, LED sports and tabletops'],", "['a1up','Arcade1Up','Home cabinets, countercades, tables and pinball'],")
before("handheld:t.some(w=>/^(lcd|led|vfd|tabletops?|tiger|watch)$/.test(w))", "a1up:/arcade ?1 ?up|\\b1up\\b|countercade|partycade/.test(t.join(' ')),")
rep("arcade:'Arcade',handheld:'Handheld',otcg:", "arcade:'Arcade',a1up:'Arcade1Up',handheld:'Handheld',otcg:")
after("handheld:['handheld-electronic-games'],", "a1up:['arcade1up'],")
rep("arcade:'Makers',handheld:'Makers',otcg:", "arcade:'Makers',a1up:'Types',handheld:'Makers',otcg:")
# market panel, routes, back, section
before(" handheld:{mk:'handheld-electronic-games',finder:'handheld',", " a1up:{mk:'arcade1up',finder:'a1up',n1:'machine',n2:'machines',band:()=>auBand(),\n  items:async()=>{const D=await auData();return D.R.map(m=>mpI('aup-'+m.k,m.t,auSub(m),{l:m.l,fam:m.fam},auRatings(m),()=>auMarket(m,AUCW),()=>auObj(m),[m.l,m.fam]))},\n  fil:[['l','All types',null],['fam','All game families',null]]},\n")
before("   else if(h==='handheld')await viewHandheld();", """   else if(h==='arcade1up')await viewArcade1up();
   else if(h==='arcade1up-all')await viewAuAll(last!==h&&!/^aup/.test(last.replace(/^#/,''))?{}:null);
   else if(h==='auptypes')await viewAuGroups('l');
   else if(h==='aupfams')await viewAuGroups('fam');
   else if((m=h.match(/^aup-([a-z0-9_]+?)(?:-(reviews|ratings|market))?$/))){if(last!==h){st.cond=AUCW;st.ed=0}if(m[2])st.mode=m[2]==='market'?'market':'ratings';wlApply(h);await viewAu(m[1])}
""")
before("if(h==='handheld')return 'm-items';", "if(h==='arcade1up')return 'm-items';if(/^(aup|arcade1up-all)/.test(h))return 'arcade1up';")
before("[/^(arcade|arc-|armk-|armakers|argenres|areras|arseries)/,'arcade'],", "[/^(arcade1up|aup)/,'arcade1up'],")
mm = re.search(r"const CKDV='ck-data-(\d+)'", s)
if not mm: sys.exit('ANCHOR CKDV not found')
s = s.replace(mm.group(0), "const CKDV='ck-data-%d'" % (int(mm.group(1)) + 1))
MP = os.path.join(ROOT, 'data', 'markets.json'); mj = open(MP, encoding='utf-8').read()
a = '{"n":"Arcade machines","s":"arcade-machines"'
if mj.count(a) != 1: sys.exit('ANCHOR markets.json')
open(P, 'w', encoding='utf-8').write(s)
open(MP, 'w', encoding='utf-8').write(mj.replace(a, '{"n":"Arcade1Up","s":"arcade1up","mm":"catalog","ka":"Type, year, model number, games","cs":"working; completeness","src":"Arcade1Up product pages, pacman.fandom.com","note":"Home machines; original coin-op cabinets are in Arcade machines.","tk":1},' + a))
print('wired', done, 'hooks')
