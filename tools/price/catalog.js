// Every item in every market as {m, id, t, f:facts, fame}. Node only; the app builds the same facts itself (tools/price/wire.py),
// and tests/app.py checks that both give the same price.
const fs=require('fs'),path=require('path');
const ROOT=path.join(__dirname,'..','..'),J=f=>JSON.parse(fs.readFileSync(path.join(ROOT,f),'utf8'));
function mod(hand){let s=fs.readFileSync(path.join(__dirname,'ref.js'),'utf8');if(hand)s=s.replace('/*HAND*/{}/*END*/',()=>JSON.stringify(hand));return new Function(s+';return REFP')()}
// tables of well-known items already in the app (and in the queued modules)
const SRC=[path.join(ROOT,'index.html'),path.join(ROOT,'tools/lego/lego.js'),path.join(ROOT,'tools/handheld/handheld.js')].filter(f=>fs.existsSync(f)).map(f=>fs.readFileSync(f,'utf8'));
function grab(name){for(const s of SRC){const i=s.indexOf('const '+name+'=');if(i<0)continue;let j=i+name.length+7,k=j,d=0,q='';for(;k<s.length;k++){const c=s[k];if(q){if(c==='\\')k++;else if(c===q)q='';continue}if(c==="'"||c==='"'||c==='`'){q=c;continue}if('([{'.includes(c))d++;else if(')]}'.includes(c)){d--;if(!d){k++;break}}}
  return new Function('return ('+s.slice(j,k)+')')()}throw Error('no table '+name)}
const M={
 games(){const P=J('data/platforms.json'),CL=grab('CLASSICS'),MC=grab('MCLASSICS'),FM=grab('FAME'),out=[];
  P.forEach(p=>J('data/p/'+p.key+'.json').games.forEach((g,i)=>out.push({id:p.key+'-'+i,t:g.t,where:p.key,fame:FM[p.key+'|'+g.t],f:{key:p.key,mk:p.mk,t:g.t,y:g.y,p:g.p,g:g.g,fr:g.fr,rc:g.rel.map(r=>r.rc),unl:g.rel.every(r=>r.unl)?1:0,cl:(p.mk==='modern'?MC:CL).has(g.t)?1:0}})));return out},
 hw(){const out=[];J('data/platforms.json').forEach(p=>p.hw.forEach((h,j)=>out.push({id:p.key+'-'+j,t:h.n,where:p.key,f:{key:p.key,mk:p.mk,k:h.k,n:h.n}})));return out},
 pinball(){const F=grab('PFAME');return J('data/pinball.json').map(m=>({id:m.i,t:m.t,where:m.mf,fame:F[m.t+'|'+m.mf],f:{t:m.t,mf:m.mf,y:m.y,era:m.era||'Unknown',pr:m.pr,pl:m.pl}}))},
 arcade(){const D=J('data/arcade.json'),F=grab('AFAME'),K=grab('AKIT');return D.r.map(r=>{const brd=r[14],kit=!!K[brd],fm=kit?(F[r[0]]<1000?F[r[0]]:0):F[r[0]]||F[r[15]];
  return {id:r[0],t:r[1],where:D.m[r[2]],fame:fm,f:{y:r[3],b:r[10],pl:r[8],g:D.g[r[6]],pr:r[11]&1,ttl:r[11]&4?1:0,mvs:brd==='Neo Geo MVS'?1:0,kit:kit?1:0}}})},
 handheld(){const D=J('data/handheld.json'),F=grab('HFAME');return D.r.map(r=>({id:r[0],t:r[1],where:D.m[r[2]],fame:F[r[0]]||F[r[12]],f:{k:r[0],mf:D.m[r[2]],y:r[3],form:r[5],disp:r[6],pr:r[10]&1}}))},
 a1up(){const D=J('data/arcade1up.json');return D.r.map(r=>({id:r[0],t:r[1],where:D.lines[r[2]],f:{n:r[1],l:D.lines[r[2]],y:r[3],lp:r[5]}}))},
 phones(){const D=J('data/phones.json'),F=grab('PNFAME');return D.r.map(r=>({id:r[0],t:r[1],where:D.b[r[2]],fame:F[r[0]],f:{b:D.b[r[2]],n:r[1],y:r[3],os:r[6],f:r[4]}}))},
 cars(){const T=grab('CTIER'),B=grab('CBASE'),O=['Coupe','Convertible','Sedan','Hatchback','Wagon','SUV','Pickup','Van/Minivan'],out=[];
  J('data/cars.json').forEach(e=>{const S=new Set();e.y.forEach(([a,b])=>{for(let y=a;y<=b;y++)S.add(Math.floor(y/10)*10)});const body=e.col&&e.bs.includes('Coupe')?'Coupe':O.find(b=>e.bs.includes(b))||'Sedan',tier=B[e.mk]||(T.luxe.includes(e.mk)?250000:T.prem.includes(e.mk)?62000:34000);
   [...S].sort((a,b)=>b-a).forEach(dec=>out.push({id:e.s+':'+dec,t:e.mk+' '+e.md,where:dec+'s',f:{mk:e.mk,md:e.md,body,col:e.col?1:0,y1:e.y[e.y.length-1][1],dec,tier}}))});return out},
 funko(){const F=grab('FFAME');return J('data/funko.json').map(m=>({id:m.i,t:m.t,where:m.s,fame:F[m.t],f:{t:m.t,x:m.x,v:m.v,y:m.y,pk:m.pk?1:0}}))},
 funko_more(){const T=grab('FXT');return J('data/funko_more.json').map(m=>({id:m.i,t:m.t,where:m.k,f:{base:T[m.k].base,x:m.x,v:m.v,y:m.y,k:m.k}}))},
 pokemon(){const D=J('data/pokemon.json'),F=grab('PKFIX'),H=/holo|secret|rainbow|ultra|shining|star|illustration|hyper|legend|prime|lv\.x|gx|vmax|vstar|amazing|shiny|radiant|break|prism|ace|classic|double|mega|futuristic/i;
  return D.cards.map(r=>{const s=D.sets[r[0]],id=s[0]+'-'+(r[10]||r[1]),rr=D.rar[r[3]]||'';return {id,t:r[2],where:s[1],fame:F[id],f:{t:r[2],r:rr,y:+s[3].slice(0,4),hol:H.test(rr)?1:0,sup:D.sup[r[4]],set:s[0]}}})},
 sealed(){return [['pokemon','data/pokemon_sealed.json'],['mtg','data/mtg_sealed.json']].flatMap(([m,f])=>{const D=J(f);return D.P.map(r=>({id:m+':'+r[0],t:r[3],where:m,raw:r[5],f:{m,n:r[3],k:D.k[r[4]],y:+(r[6]||'0').slice(0,4)}}))})},
 magic(){const S=J('data/mtg/sets.json'),N=J('data/mtg/names.json'),np=new Map();N.n.forEach(([t,,,ps])=>{const P=ps.split(';').map(x=>x.split(':')),k={np:P.length,ly:Math.max(...P.map(x=>+S.sets[+x[0]][3].slice(0,4)))};P.forEach(x=>np.set(S.sets[+x[0]][0]+':'+x[1],k))});
  const out=[],B=new Map(S.sets.map(s=>[s[0],s]));fs.readdirSync(path.join(ROOT,'data/mtg/c')).forEach(file=>{const D=J('data/mtg/c/'+file);Object.keys(D).forEach(code=>{const s=B.get(code);if(!s)return;D[code].forEach(r=>{const p=np.get(code+':'+r[0])||{np:1,ly:0},land=/^Basic (Snow )?Land/.test(r[4]);
   (r[8]||'n').split('').forEach((fin,j)=>out.push({id:code+':'+r[0]+(j?':'+fin:''),t:r[2],where:code,raw:({n:r[9],f:r[10],e:r[11]}[fin]||0)/100,f:{r:r[3],y:+s[3].slice(0,4),set:code,ty:S.types[s[2]],fin,np:p.np,ly:p.ly,land:land?1:0}}))})})});return out},
 tcg(){const G=J('data/otcg/games.json'),out=[];G.g.forEach(g=>{const D=J('data/otcg/'+g.s+'.json'),y=i=>+String(g.sets[i][3]||'0').slice(0,4)||0;
  D.c.forEach(r=>{const E=r[6].length?r[6]:[-1,0];for(let j=0;j<E.length;j+=2)out.push({id:g.s+'-'+r[0]+(j?':'+j/2:''),t:r[3],n:r[2],where:g.s,raw:E[j+1],f:{gm:g.s,t:r[3],r:D.r[r[4]]||'',y:y(r[1]),e:E[j]>=0?D.e[E[j]]:''}})});
  D.p.forEach(r=>out.push({id:g.s+'-'+r[0],t:r[2],where:g.s,raw:r[4],f:{kd:'p',gm:g.s,k:D.k[r[3]],y:y(r[1])}}))});return out},
 lego(){const D=J('data/lego.json'),F=grab('LGFAME'),root=i=>{while(D.th[i][1]>=0)i=D.th[i][1];return D.th[i][0]};return D.s.map(r=>({id:r[0],t:r[1],where:root(r[3]),fame:F[r[0]],f:{t:r[1],parts:r[4],y:r[2],th:D.th[r[3]][0],root:root(r[3]),nf:r[6]}}))},
 lego_figs(){const D=J('data/lego.json'),root=i=>{while(D.th[i][1]>=0)i=D.th[i][1];return D.th[i][0]};return J('data/lego_figs.json').f.map(r=>{const S=r[4].map(i=>D.s[i]);return {id:r[0],t:r[1],where:S[0]?root(S[0][3]):'',f:{t:r[1],parts:r[2],ns:r[5],y:S.length?Math.min(...S.map(s=>s[2])):0,root:S[0]?root(S[0][3]):''}}})}};
const cache={};const items=m=>cache[m]||(cache[m]=M[m]());
// anchors: [{m,id,t,lo,hi,mid,src,f}]; `miss` lists lines that match no single catalog item
function anchors(){const A=[],miss=[];fs.readFileSync(path.join(__dirname,'anchors.txt'),'utf8').split('\n').forEach(l=>{if(!l.trim()||l[0]==='#')return;const [m,key,lo,hi,src]=l.split('|');const a={m,key,lo:+lo,hi:+hi,mid:Math.sqrt(lo*hi),src};
  if(m==='coins'){a.id=key;a.t=key;a.f=Object.fromEntries(src.split(' ').map(x=>{const [k,v]=x.split('=');return [k,isNaN(+v)?v:+v]}));a.src='k';A.push(a);return}
  const I=items(m);let H=I.filter(x=>String(x.id)===key);
  if(!H.length){const c=m==='pinball'?key.lastIndexOf('/'):key.indexOf(':'),w=m==='pinball'?key.slice(c+1):key.slice(0,c),t=m==='pinball'?key.slice(0,c):key.slice(c+1);H=c<0?I.filter(x=>x.t===key):I.filter(x=>x.where===w&&(x.t===t||x.n===t))}
  if(!H.length){miss.push(l);return}const x=H[0];A.push({...a,id:x.id,t:x.t,f:x.f,fame:x.fame,n:H.length})});return {A,miss}}
const hand=()=>{const H={};anchors().A.forEach(a=>{if(a.m==='coins')return;(H[a.m]=H[a.m]||{})[a.id]=+a.mid.toPrecision(2)});return H};
module.exports={ROOT,J,mod,items,anchors,hand,grab,markets:Object.keys(M)};
