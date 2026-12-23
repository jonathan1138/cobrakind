// Writes a reference price for every item:  node tools/price/build.js            → data/ref/<market>.json
//                                           node tools/price/build.js --cards    → also puts OUR estimate in place of the TCGplayer price
//                                             in data/mtg, data/mtg_sealed.json, data/pokemon_sealed.json and data/otcg (see README.md)
// File format: {v, source:'estimate', unit:'USD', n, ids:'<hash of the item ids in order>', p:[price, ...]}, in the catalog's own order
// (tools/price/catalog.js lists it). ids changes when the catalog changes: build again.
const fs=require('fs'),path=require('path'),crypto=require('crypto'),C=require('./catalog'),H=C.hand(),R=C.mod(H),OUT=path.join(C.ROOT,'data','ref');
if(fs.existsSync(path.join(OUT,'live.json')))R.setLive(JSON.parse(fs.readFileSync(path.join(OUT,'live.json'),'utf8')));
const round=v=>v<10?+v.toFixed(2):+v.toPrecision(3);
const price=(m,x)=>round(R.est(m,x.f,x.fame,x.id));
if(require.main===module){fs.mkdirSync(OUT,{recursive:true});let tot=0;
 C.markets.forEach(m=>{const I=C.items(m),p=I.map(x=>price(m,x));const bad=p.findIndex(v=>!(v>0&&isFinite(v)));if(bad>=0)throw Error(`${m}: no price for ${I[bad].id} ${I[bad].t}`);
  fs.writeFileSync(path.join(OUT,m+'.json'),JSON.stringify({v:'2026-12-23',source:'estimate',unit:'USD',n:p.length,ids:crypto.createHash('sha1').update(I.map(x=>x.id).join('\n')).digest('hex').slice(0,12),p}));tot+=p.length;console.log(m.padEnd(11),String(p.length).padStart(7),'median $'+R.median(p),'top $'+p.reduce((a,v)=>v>a?v:a,0))});
 console.log('total',tot);
 if(process.argv.includes('--cards'))require('./cards').write(C,price)}
module.exports={price,round,R};
