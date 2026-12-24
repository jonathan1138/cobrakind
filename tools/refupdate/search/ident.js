// Is this listing our item, and is it used or new? No network. Used by run.js on what a search service returns.
// A listing here: {t:title, p:price, s:store, x:other words shown with it (tags, snippet)}
const C=require('../../price/catalog'),X=require('../sites');
const FIX=[[/\bjr\b/g,'junior'],[/\bvs\b/g,'versus'],[/\bii\b/g,'2'],[/\biii\b/g,'3'],[/\biv\b/g,'4'],[/\bvi\b/g,'6'],[/\bvii\b/g,'7'],[/\bviii\b/g,'8'],[/\bix\b/g,'9'],[/\bl e\b/g,'le'],[/\bgitd\b/g,'glow dark'],[/\bmark 2\b/g,'2']];
const N=s=>FIX.reduce((a,[r,v])=>a.replace(r,v),String(s||'').replace(/²/g,'2').replace(/(\d)\+/g,'$1 plus ').replace(/\b([A-Za-z])\.(?=[A-Za-z]\b)/g,'$1').normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase().replace(/&/g,' and ').replace(/['’`]/g,'').replace(/[^a-z0-9]+/g,' ').trim());
const WEAK=new Set(['the','a','an','of','and','for','in','on','to','with']);
const words=s=>[...new Set(N(s).split(' ').filter(w=>w&&!WEAK.has(w)))];
const med=L=>{const s=[...L].sort((a,b)=>a-b),k=s.length>>1;return s.length%2?s[k]:(s[k-1]+s[k])/2},mean=L=>L.reduce((a,b)=>a+b,0)/L.length;

/* ---- what the item is called, and what sets it apart ---- */
const PL=C.J('data/platforms.json'),PNAME=Object.fromEntries(PL.map(p=>[p.key,p]));
/* how sellers write a system. Only the ones where the plain name is not enough */
const SYS={nes:'nes|(?<!super )nintendo entertainment system|original nintendo',snes:'snes|super nintendo|super nes',n64:'n64|nintendo 64(?!dd)',gc:'gamecube|game cube|ngc',gameboy:'(?:game boy|gameboy)(?! (?:advance|color|colour|sp|micro))|dmg',gbc:'gbc|(?:game boy|gameboy) colou?r',gba:'gba|(?:game boy|gameboy) advance',nds:'nds|ds','3ds':'3ds',
 wii:'wii(?! u)',wiiu:'wii u|wiiu',switch:'switch(?! 2)|nsw',switch2:'switch 2',psx:'ps1|psx|psone|playstation(?! (?:2|3|4|5|portable|vita))|playstation 1',ps2:'ps2|playstation 2',ps3:'ps3|playstation 3',ps4:'ps4|playstation 4',ps5:'ps5|playstation 5',psp:'psp|playstation portable',vita:'vita',
 xbox:'xbox(?! (?:360|one|series))',x360:'(?:xbox )?360',xone:'xbox one|xb1|xbone',xsx:'series x|series s|xbox series',genesis:'genesis|mega drive|megadrive',sms:'master system|sms',saturn:'saturn',dreamcast:'dreamcast',gamegear:'game gear|gamegear',segacd:'sega cd|mega cd','32x':'32x',tg16:'turbografx(?: 16)?(?! cd)|tg16|pc engine',tgcd:'turbografx cd|pc engine cd|cd rom2|super cd',
 atari2600:'2600|vcs',atari5200:'5200',atari7800:'7800',colecovision:'coleco ?vision|coleco',intellivision:'intellivision',odyssey2:'odyssey ?2|odyssey 2',lynx:'lynx',cdi:'cd ?i',sg1000:'sg ?1000',jaguar:'jaguar(?! cd)',neogeo:'neo ?geo(?! (?:cd|pocket|mvs))|aes',neogeocd:'neo ?geo cd',ngp:'neo ?geo pocket|ngp',ngpc:'neo ?geo pocket|ngpc',fds:'famicom disk',vc4000:'vc ?4000'};
const sysRe=k=>new RegExp('(?:^| )(?:'+(SYS[k]||[PNAME[k].name,PNAME[k].short].map(N).join('|'))+')(?= |$)');
const MTG=Object.fromEntries(C.J('data/mtg/sets.json').sets.map(s=>[s[0],s[1]]));
const OG=Object.fromEntries(C.J('data/otcg/games.json').g.map(g=>[g.s,g.n]));
const PKS=Object.fromEntries(C.J('data/pokemon.json').sets.map(s=>[s[0],s[1]]));
const PKT=Object.fromEntries(C.J('data/pokemon.json').sets.map(s=>[s[1],s[4]]));
const PKSET=(D,i)=>{const g=(D.g||[])[i];return String(Array.isArray(g)?g.find(y=>typeof y==='string'&&/[a-z]/.test(y))||'':g||'').replace(/^[A-Z0-9& ]+:\s*/,'')};
const FN=Object.fromEntries(C.J('data/funko.json').map(f=>[String(f.i),f.n])),FK={proto:['prototype','prototype'],other:['',''],minis:['mystery minis','mystery mini'],dorbz:['dorbz','dorbz'],pez:['pop pez','pez'],wobblers:['wacky wobbler','wobbler'],pocket:['pocket pop','pocket'],pint:['pint size heroes','pint'],action:['action figure','action'],plush:['plush','plush'],soda:['vinyl soda','soda'],pins:['pop pin','pin'],hikari:['hikari','hikari'],apparel:['shirt','']};
let SG=null;const sealedSet=id=>{if(!SG){SG={};[['pokemon','data/pokemon_sealed.json'],['mtg','data/mtg_sealed.json']].forEach(([m,f])=>{const D=C.J(f);D.P.forEach(r=>SG[m+':'+r[0]]=r[1]?(m==='mtg'?MTG:PKS)[r[1]]||'':PKSET(D,r[2]))})}return SG[id]||''};
/* `shared`: several Pops carry the same name and we hold no box number: they all get the average of that name */
/* sellers shorten edition names: "Premium Monsters" is sold as "Premium" */
const ED=e=>/\ble\b|limited/i.test(e)?'limited':/premium/i.test(e)?'premium':/\bpro\b/i.test(e)?'pro':/collector|\bce\b/i.test(e)?'collector':N(e);
const EDRE={limited:/ (?:limited|le) /,premium:/ premium /,pro:/ pro /,collector:/ (?:collectors?|ce) /};
/* one name of a game listed under two ("Sengoku 2 / Sengoku Denshou 2") */
const gameT=t=>t.replace(/~.*/,'').split(/ \/ | _ /)[0].trim();
const SQ={nes:'Nintendo NES',snes:'Super Nintendo SNES',psx:'PlayStation 1',xsx:'Xbox Series X',neogeo:'Neo Geo AES'};
/* sold in Japan only: the Japanese name of the system counts too */
const JPS={snes:'(?:^| )(?:sfc|super famicom)(?= |$)',nes:'(?:^| )(?:famicom|fc)(?! disk)(?= |$)',tgcd:'(?:^| )(?:pce|pc engine)(?= |$)',tg16:'(?:^| )pce(?= |$)'};
/* the name without its subtitle, when no other title in the list could be meant by it. `x.solo` is worked out in siblings() */
const shortT=t=>{const p=String(t).split(/: | - /)[0].trim();return p!==t&&words(p).length>=2?p:''};
const shortOf=(x,t)=>{const p=shortT(t);return p&&x.solo?words(p):null};
const HB=['mattel','sony','microsoft','sega','atari','nintendo','magnavox','console','system'],hwNeed=t=>{const w=words(strip(t)),k=w.filter(y=>!HB.includes(y));return k.length?k:w};
const strip=s=>s.replace(/\([^)]*\)/g,' ').replace(/\s+/g,' ').trim();
/* x: a ranked item from ../run.js → q (what is searched), need (words a title must carry), must (patterns), no (patterns),
   vague (nothing in our catalog tells it from its namesakes, so a search could not either: it is not searched) */
const CABS=require('./cabs'),cab=x=>CABS.get(x.id)||x.t;
function ident(x){const m=x.m,o={q:'',need:[],must:[],no:[]};
 if(m==='games'){const p=PNAME[x.where];const t=gameT(x.t);o.need=words(t);o.must=[sysRe(x.where)];if(!(x.f.rc||[]).includes('NA')&&JPS[x.where])o.must=[new RegExp(sysRe(x.where).source+'|'+JPS[x.where])];if(/^neogeo/.test(x.where))o.no.push(/ (?:mvs|pcbs?|laserdisc|marquee|aca|arcade game) /);if(x.where==='neogeo')o.no.push(/ (?:cd|ngcd) /);o.alt=shortOf(x,t);o.q=t.replace(/ - /g,' ')+' '+(SQ[x.where]||(/Entertainment|Interactive/.test(p.name)?p.short:p.name.split(' / ')[0]))}
 else if(m==='hw'){const t=strip(x.t),p=PNAME[x.where];o.need=x.f.k==='console'?hwNeed(x.t):words(x.t).filter(w=>!HB.includes(w));o.q=words(t).some(w=>words(p.short+' '+p.name).includes(w)&&w!=='64')||x.where==='n64'&&/64/.test(t)?t:p.short+' '+t;if(x.f.k==='console'){o.q+=' console';o.must=[/ (?:consoles?|system|handheld|unit) /];o.no=[/ (?:controller only|no console|shell|skin|faceplate|game cartridge|flashback|tomee|hyperkin|retron|analogue|clone|ips|backlit|backlight|modded|tower of power|intv system) /,/ (?:with|and|w|plus|included) (?:\\d+ )?(?:\\w+ )?(?:games?|software|cartridges?) /,/ games? (?:included|and|set|bundle) /,/ \\d+ (?:\\w+ )?games? /];if(o.need.every(w=>words(p.name+' '+p.short).includes(w))){o.need=[];o.must.push(sysRe(x.where))}}else if(o.need.every(w=>words(p.name+' '+p.short).includes(w))){o.must=[/ (?:unit|consoles?|system|add on|addon|adapter|expansion) /];o.no=[/ (?:cd|games?|boxed with instructions) /]}}
 else if(m==='pinball'){o.need=words(x.t).filter(w=>w!=='netflix');{const p=shortT(x.t);o.alt=p&&words(p).length>=2?words(p):null;o.altBy=x.solo?null:[N(x.where).split(' ')[0]]}const e=x.ed&&ED(x.ed);if(e)o.must.push(EDRE[e]||new RegExp(' '+e+' '));(x.not||[]).map(ED).filter(y=>y!==e&&EDRE[y]).forEach(y=>o.no.push(EDRE[y]));o.q=`${x.where==='Unknown'?'':x.where} ${x.t.replace(/[™®]/g,'')} ${e||''} pinball machine`}
 else if(m==='arcade'){const t=cab(x);o.need=words(t);o.must=[/ (?:arcade|cabinet|upright|cocktail|video game) /];o.q=t+' arcade machine'}
 else if(m==='handheld'){o.need=words(x.t);o.must=[new RegExp(' (?:electronic|hand ?held|tabletop|vfd|lcd|led|watch|'+(N(x.where).split(' ')[0]||'handheld')+'\\w*) ')];if(!/game boy|sega|playstation/i.test(x.t))o.no=[/ (?:saturn|ps ?[1-5]|ps2|psp|playstation|game ?boy|gba|gbc|nes|snes|n64|switch|xbox|3ds|ds|wii|dreamcast|genesis|word scramble) /];o.q=x.t+(/game/i.test(x.t)?'':' handheld game')}
 else if(m==='phones'){const w=words(x.t),b=words(x.where);const r=w.filter(y=>!b.includes(y));o.need=r.length>1||/\d/.test(r.join(''))?r:w;o.q=x.t+(x.f.y&&x.f.y<2016?' phone':' unlocked')}
 else if(m==='cars'){const d=+x.id.split(':').pop();o.need=words(x.t);o.must=[new RegExp(' '+String(d).slice(0,3)+'\\d ')];o.no=[/ (?:hot wheels|die ?cast|model kit|1 18|1 24|1 43|1 64|poster|brochure|manual|rims?|bumper|floor mats?) /];o.q=`${d+5} ${x.t} for sale price`}
 else if(m==='funko'){const t=x.t.replace(/\[[^\]]*\]/g,' ').replace(/#\d+/g,' ').replace(/bobble-?head|(\d+)-inch/gi,'$1');o.need=words(t);o.no=[/ (?:jumbo|plush|signed|autographed?|keychain) /].filter(r=>!r.test(' '+N(x.t)+' '));o.must=[/ (?:funko|pop) /];const n=FN[x.id];o.q='Funko Pop '+x.t+(n?' '+n:'');if(x.twin){if(n)o.must.push(new RegExp(' '+N(n)+' '));else o.shared=1}}
 else if(m==='funko_more'){const [k,kw]=FK[x.where]||[x.where,x.where];o.need=words(x.t);o.must=[/ funko /];if(x.where==='other')o.no=[/ (?:pop|dorbz|wobbler|mystery minis?|pint size|soda|plush) /].filter(r=>!r.test(' '+N(x.t)+' '));if(kw)words(kw).forEach(w=>o.must.push(new RegExp(' '+w.replace(/s$/,'')+'\\w* ')));o.q=`Funko ${/prototype/i.test(x.t)&&k==='prototype'?'':k} ${x.t}`}
 else if(m==='lego'){const n=String(x.id).replace(/-\d+$/,'');o.need=/\d{2}/.test(n)?words(n):words(x.t).filter(w=>w.length>1);if(+(/-(\d+)$/.exec(x.id)||[])[1]>1)o.need=[...o.need,...words(x.t)];o.must=[/ (?:lego|\w*brick\w*) /];o.q=`LEGO ${n} ${x.t}`}
 else if(m==='lego_figs'){o.need=words(x.t.split(',')[0]);o.must=[/ (?:minifig\w*|lego|\w*brick\w*) /];o.q=`LEGO minifigure ${x.t.split(',').slice(0,2).join(' ')}`}
 else if(m==='sealed'){const s=sealedSet(x.id),t=strip(x.t.replace(/[[\]]/g,' '));const g=x.where==='mtg'?'magic the gathering':'pokemon';o.need=[...new Set([...words(s),...words(t)])].filter(w=>w!=='set');{const own=' '+N(s+' '+x.t)+' ',other=['commander','jumpstart','collector','case','display','japanese','korean','chinese','sleeved','half','jumbo','deck box','storage','sleeves'].filter(w=>!own.includes(' '+w));o.no=[new RegExp(' (?:'+other.join('|')+')s? ')]}o.q=`${g} ${s} ${t}`;if(!s&&words(t).length<4)o.vague=1}
 else if(m==='pokemon'){const n=x.id.split('-').pop();o.need=[...words(strip(x.t)),N(n).replace(/^0+/,'')];o.tot=PKT[x.where];if(/★/.test(x.t))o.must=[/ star /];o.q=`Pokemon ${x.t} ${n} ${x.where}`}
 else if(m==='magic'){const s=MTG[x.where]||x.where;o.need=[...new Set([...words(x.t.split(' // ')[0]),...words(s)])];o.q=`Magic the Gathering ${x.t.split(' // ')[0]} ${s}${/:f$/.test(x.id)?' foil':''}`;if(/:f$/.test(x.id))o.must=[/ foil /];else o.no=[/ foil /]}
 else if(m==='tcg'){o.need=x.n?[...words(strip(x.t)).slice(0,6)]:words(strip(x.t));if(x.n)o.must=[new RegExp(' '+N(x.n)+' ')];o.q=`${OG[x.where]||''} ${strip(x.t)} ${x.n||''}`}
 o.q=o.q.replace(/[~"%]/g,' ').replace(/\s+/g,' ').trim().slice(0,180);return o}
/* longer names that hold this one: "Advance Wars" must not collect "Advance Wars 2" */
const SIB=new Set(['games','hw','pinball','arcade','handheld','phones','funko','funko_more']);
function siblings(m,items){if(!SIB.has(m))return ()=>({sib:[],twin:0,solo:false});const at=new Map(),W=new Map(),own=x=>m==='games'?words(gameT(x.t)):m==='hw'?hwNeed(x.t):words(x.t),g=x=>m==='games'||m==='hw'||m==='funko_more'?x.where+'|':'';const done=new Set();
 items.forEach(x=>{const k=g(x)+x.id.split('~')[0];if(done.has(k))return;done.add(k);const w=own(x);W.set(k,w);w.forEach(y=>{const a=g(x)+y;at.has(a)||at.set(a,[]);at.get(a).push(k)})});
 return x=>{const k=g(x)+x.id.split('~')[0],w=W.get(k);if(!w||!w.length)return {sib:[],twin:0,solo:false};const L=w.map(y=>at.get(g(x)+y)).sort((a,b)=>a.length-b.length)[0],sib=[];let twin=0;L.forEach(j=>{if(j===k)return;const v=W.get(j);if(!w.every(y=>v.includes(y)))return;if(v.length===w.length)twin=1;else{const e=v.filter(y=>!w.includes(y));if(sib.length<400)sib.push(e)}});const p=words(shortT(m==='games'?gameT(x.t):x.t)),solo=p.length>1&&(at.get(g(x)+p.slice().sort((a,b)=>(at.get(g(x)+a)||[]).length-(at.get(g(x)+b)||[]).length)[0])||[]).every(j=>j===k||!p.every(y=>W.get(j).includes(y)));return {sib,twin,solo}}}

/* ---- does a title name this item ---- */
const JUNK=['parts','repair','broken','as is','not working','untested','repro','reproduction','replica','bootleg','proxy','poster','flyer','manual only','box only','case only','empty','no game','lot','bundle','wanted','decal','sticker','keychain','t shirt','shirt','hoodie','mug','magnet','replacement','compatible with','inspired','custom','digital code','download','rental','rent'];
const JM={games:['strategy guide','players guide','guide','soundtrack','vinyl','cover art','insert only','box art','artwork','cover only','multicart','multi cart','in 1','rom','fan made','homebrew','english patch','translation','cheats'],pinball:['virtual','arcade1up','1up','mini','toy','tabletop'],arcade:['arcade1up','1up','supreme series','deluxe series','deluxe arcade machine','countercade','counter series','mini','quarter','countertop','replicade','micro player','tiny arcade','jamma','plug and play','multicade','bar top','bartop','retro cade','multi game','multigame','click on the picture','cocktail multi','plays'],
 phones:['screen protector','housing','lcd','locked icloud','icloud locked','dummy','digitizer','holster','case for','cover for'],lego:['instructions','no figs','no minifigures','incomplete','moc','lighting kit','light kit','led light','display case','display stand','stand for','minifigure only','box only','alternative','alt of','universal bricks','building blocks','high quality','store exclusive','no fig','no figure','figure only'],lego_figs:['set of'],hw:['bag','stickers','cable only','charger only','skin'],handheld:['screen protector','strap'],funko:['protector','protectors','case','stand','keychain','pin','tee'],funko_more:['protector','case'],sealed:['empty','opened','code card','code cards','single pack','acrylic','case only'],pokemon:[],magic:[],tcg:[]};
/* words a whole machine or phone may carry too ("with topper", "new battery"): they only count against it at a part's price */
const JP={pinball:['topper','backglass','translite','plastics','playfield','mod','mods','rubber','rubbers','led','keyfob','art blades','board','kit','shooter','cover','decals','speaker','ramp','manual','cabinet'],arcade:['marquee','side art','bezel','pcb','board','control panel','overlay','joystick','glass','manual'],phones:['case','cases','cover','charger','battery','cable','screen'],hw:['case','controller','cable','adapter','game','games'],handheld:['case','battery','cover','manual']};
const CARD=new Set(['pokemon','magic','tcg']);
const JR={};const junk=m=>JR[m]||(JR[m]=[...JUNK,...(JM[m]||[])]);
const DESC=new Set('manual box case instructions map insert registration more poster sleeve tested works working book inlay cover adventure complete cart cartridge disc game stand box pop figure figures exclusive collectibles consoles new white black gold silver warranty 5g screen battery free'.split(' '));
function matches(title,x,p,store){const T=' '+N(title)+' ',W=new Set(T.trim().split(' ')),I=x.id_,own=' '+N(x.t+' '+(x.ed||''))+' ',TS=T+N(store)+' ',has=L=>L.every(w=>W.has(w));
 if(!has(I.need)&&!(I.alt&&has(I.alt)&&(!I.altBy||has(I.altBy))))return 'words';if(!I.must.every(r=>r.test(['pinball','arcade','lego','lego_figs','funko','funko_more'].includes(x.m)?TS:T)))return 'system or edition';if(I.no.some(r=>r.test(T)))return 'other edition';
 /* pages that quote a price instead of selling the thing, and listings where the buyer picks one of many */
 if(/ (?:price (?:guide|history|and|value|rarity)|value and price|price on|price value|prices|rarity|consoles for sale|review) |^ [^|]* price \d/.test(T)&&x.m!=='cars'||/^(?:www\.)?(?:nerdyscore|brickranker|brickeconomy|psprices|dlcompare|trueachievements|doubleholo|app\.getcollectr|pops\.today|xbdeals|gsmarena|fonearena|vg247|brickpicker|app\.brickpicker|kbb)/i.test(store||''))return 'price page, not a listing';
 if(/ (?:pick your|pick and choose|you pick|u pick|choose your|select your|styles may vary) /.test(T))return 'pick one of many';if(/ (?:signed|autographed) /.test(T)&&!/ (?:signed|autographed) /.test(own))return 'signed';
 if(['games','lego'].includes(x.m)&&/ (?:limited|special|collectors?|deluxe|anniversary) edition | steelbook | loaded coffin /.test(T)&&!/ (?:limited|special|collectors?|deluxe|anniversary) /.test(own))return 'other edition';
 /* "Dual Strike & Days of Ruin": two things sold together */
 if(['games','funko'].includes(x.m)){for(const m of String(title).matchAll(/(?:&|\+|\band\b)\s*([\w']+)/gi)){const w=N(m[1]);if(w&&!DESC.has(w)&&!own.includes(' '+w+' '))return 'bundle'}}
 if(CARD.has(x.m)&&/ (?:german|italian|french|spanish|portuguese|korean|japanese|chinese) | \d+x | x\d+ | (?:tag|ace|mint) \d+ | metal card | gold plated /.test(T)&&!/ (?:japanese) /.test(own))return 'other language, graded or several';
 if(I.tot){const d=/(?:^|\D)(\d{1,3})\s*\/\s*(\d{2,3})(?!\d)/.exec(title);if(d&&+d[2]!==I.tot)return 'other set'}
 const nm=words(x.m==='games'?gameT(x.t):x.t);if((x.sib||[]).some(e=>e.length===1&&/^\d{1,2}$/.test(e[0])?nm.some(w=>T.includes(' '+w+' '+e[0]+' '))||x.m==='games'&&new RegExp(' '+e[0]+' (?!players?|controllers?|discs?|disks?|games?|pack)').test(T):has(e)))return 'another title';
 if(x.m==='games'||x.m==='arcade'){const l=N(x.m==='games'?gameT(x.t):cab(x)).split(' ').pop();if(new RegExp(' '+l+' (?:[2-9]|two|three|four) (?!players?|controllers?|discs?|disks?|player|pack)').test(T)&&!new RegExp(' '+l+' (?:[2-9]|two|three|four) ').test(own))return 'another title'}
 if(x.twin&&x.m==='pinball'&&!W.has(N(x.where).split(' ')[0])&&!W.has(String(x.f.y)))return 'same name, other maker';
 for(const j of junk(x.m))if(!(x.where==='apparel'&&/shirt|hoodie/.test(j))&&T.includes(' '+j+' ')&&!own.includes(' '+j+' '))return 'not the item';if(p&&p<x.val*.35&&(JP[x.m]||[]).some(j=>T.includes(' '+j+' ')))return 'not the item';if(/ \d{1,2} (?:games|in 1|pack|pcs|cards) /.test(T)&&!/\d/.test(own)&&x.m!=='sealed')return 'bundle';if(/ (?:psa|bgs|cgc|wata|vga|graded) /.test(T))return 'graded';if(x.m==='arcade'&&/ \d{2,5} (?:plus )?games /.test(T))return 'not the item';
 if(x.m==='lego'){const o=T.match(/ \d{4,6} (?!p(?:cs|ieces) )/g)||[],y=I.need[0];if(o.map(z=>z.trim()).some(z=>z!==y&&!own.includes(' '+z+' ')&&!(+z>=1950&&+z<=2030)&&/^\d{5,6}$/.test(z)))return 'bundle'}
 if(x.m==='lego'&&/^(?:www\.)?lego\.com/i.test(store||'')&&NOW-(+x.f.y||0)>2)return 'old shop price of a retired set';return ''}

/* ---- used or new ---- 'used' (loose), 'cib' (old game with its box), 'new'. g=1: nothing in the listing says so, we went by the item's age */
const NOW=+(process.env.REF_DATE||new Date().toISOString()).slice(0,4);
const RE={old:/ (?:used|pre ?owned|preowned|refurb\w*|renewed|restored|loose|cartridge only|cart only|game only|disc only|console only|second hand|open box|tested|played|like new|very good|good condition|acceptable) /,cib:/ (?:cib|complete in box|complete|boxed|with box|w box|in box|with case|box and manual) /,nw:/ (?:brand new|factory sealed|new sealed|sealed|new in box|new in sealed box|nib|nisb|bnib|misb|new) /,fake:/ (?:like new|new other|new label|new battery|new save battery|new controllers?|new screen|new shell|new rubbers?|renewed) /g};
const USEDSHOP=/gamestop|dk ?oldies|lukie|estarland|jj ?games|cave ?gamers|retro|vintage|back ?market|gazelle|swappa|reebelo|goodwill|pre ?owned|second|pawn/i;
const agey=x=>{const y=+x.f.y||0;if(['sealed','lego','lego_figs','funko','funko_more'].includes(x.m))return 'new';if(x.m==='phones'||x.m==='pinball')return y&&y>=NOW-1?'new':'used';if(x.m==='games'||x.m==='hw')return ['ps5','xsx','switch2'].includes(x.where)?'new':'used';return 'used'};
function cond(l,x){const own=N(x.t+' '+(x.ed||''));let T=' '+N(l.t)+' ';if(/\b(?:new|sealed|complete)\b/.test(own))T=T.replace(own,' ');T+=N(l.x)+' ';const nw=RE.nw.test(T.replace(RE.fake,' ')),old=RE.old.test(T),cib=RE.cib.test(T);
 if(CARD.has(x.m))return {c:'used',g:0};if(x.m==='lego'&&!nw&&/ (?:complete|no box|without box|assembled|vintage|missing) /.test(T))return {c:'used',g:0};if(nw&&!(old&&!/ sealed /.test(T)))return {c:'new',g:0};if((x.m==='games'||x.m==='hw')&&cib)return {c:'cib',g:0};if(old)return {c:'used',g:0};if(USEDSHOP.test(l.s||''))return {c:'used',g:0};return {c:agey(x),g:1}}

/* ---- stores ---- */
/* never kept: owners who said no to this use, and price guides (someone else's calculated number, not a listing) */
const OFF=Object.values(X.S).filter(s=>s.k==='pinside'||s.access==='no'||s.price==='guide');
/* kept, but shown apart in the report: stores whose rules want a yes first */
const ASK=Object.values(X.S).filter(s=>s.access==='ask'&&!OFF.includes(s));
const same=(s,L)=>{const a=String(s||'').toLowerCase(),b=a.replace(/[^a-z0-9]/g,'');return L.some(o=>{const d=o.u.toLowerCase(),n=o.n.toLowerCase().replace(/[^a-z0-9]/g,'');return a.includes(d)||b===n||n.length>4&&b.startsWith(n)})};
const store=s=>/ebay/i.test(s||'')?'eBay':String(s||'?').replace(/^www\./i,'').replace(/^(etsy|walmart|amazon|mercari|poshmark)\b.*/i,(a,b)=>b[0].toUpperCase()+b.slice(1).toLowerCase()).trim().slice(0,40);
const COPY=/affordable ?brick|temu|aliexpress|alibaba|dhgate|wish\.com|shein|joom/i;
/* old cartridges are copied a lot: an unknown shop far below the shops that check their stock is taken for a copy */
const KNOWN=/gamestop|dk ?oldies|lukie|estarland|jj ?games|cave ?gamers|cap.?n games|retro games plus|game over|ebay/i;

/* below this a listing is a part, a toy or a copy, whatever its title says (the Dec 24 test: a $16 "Indiana Jones pinball", $19 to $51 "Rivendell"s).
   Counted from our own estimate, so it only applies where that is high enough to mean something */
const FLOOR={pinball:x=>Math.max(250,x.val*.15),arcade:x=>Math.max(CABS.has(x.id)?500:250,x.val*.3),lego:x=>x.val>=100?x.val*.2:0,phones:x=>x.val>=60?x.val*.25:0,hw:x=>x.f.k==='console'?x.val*.25:0,cars:x=>x.val*.15,sealed:x=>x.val>=100?x.val*.15:0,pokemon:x=>x.val>=100?x.val*.15:0,magic:x=>x.val>=100?x.val*.05:0,tcg:x=>x.val>=100?x.val*.05:0};
/* listings of one item → {used,cib,new}: each {p,n,s} or missing, plus why others were dropped. opt.skip(store) leaves stores out */
function price(rows,x,opt={}){const why={},keep=[],seen=new Set(),no=w=>{why[w]=(why[w]||0)+1};
 rows.forEach(l=>{if(!(l.p>0))return no('no price');if(same(l.s,OFF)||(opt.off||[]).some(o=>String(l.s).toLowerCase().includes(o)))return no('store left out');if(opt.skip&&opt.skip(l.s))return no('store left out');if(COPY.test(l.s))return no('likely copy');const w=matches(l.t,x,l.p,l.s);if(w)return no(w);if(FLOOR[x.m]&&l.p<FLOOR[x.m](x))return no('part or copy price');const k=store(l.s)+'|'+N(l.t).slice(0,14)+'|'+l.p;if(seen.has(k))return no('twice');seen.add(k);keep.push({...l,st:store(l.s),...cond(l,x)})});
 if(x.m==='games'){const T=keep.filter(l=>l.c==='used'&&KNOWN.test(l.s));if(T.length){const t=med(T.map(l=>l.p));for(let i=keep.length-1;i>=0;i--){const l=keep[i];if(l.c==='used'&&!KNOWN.test(l.s)&&l.p<t*.65){keep.splice(i,1);no('likely copy')}}}}
 const out={why,kept:keep};for(const c of ['used','cib','new']){let L=keep.filter(l=>l.c===c);/* asking prices pile up at the high end, because what is overpriced stays listed: the middle is taken a little below half way */
  if(L.length>=3){const Z=L.map(l=>l.p).sort((a,b)=>a-b),m=Z.length>=6?Z[Math.floor((Z.length-1)*.4)]:med(Z);const K=L.filter(l=>l.p>=m*.5&&l.p<=m*2);if(K.length<L.length)why['far off']=(why['far off']||0)+L.length-K.length;L=K}/* two prices that far apart: no telling which is right */
  if(L.length===2&&Math.max(L[0].p,L[1].p)>3*Math.min(L[0].p,L[1].p)){why['do not agree']=2;L=[]}if(!L.length)continue;
  const S={};L.forEach(l=>(S[l.st]=S[l.st]||[]).push(l.p));const v=mean(Object.values(S).map(med));out[c]={p:v<10?+v.toFixed(2):+v.toPrecision(3),n:L.length,s:Object.keys(S).length,lo:Math.min(...L.map(l=>l.p)),hi:Math.max(...L.map(l=>l.p)),g:L.filter(l=>l.g).length}}return out}
/* the condition our stored price stands for */
const base=m=>['sealed','lego','lego_figs','funko','funko_more'].includes(m)?'new':'used';
/* list: ranked items of one market (all of them, so longer titles are known) → pick(x) readies one */
function ready(m,all){const f=siblings(m,all);return x=>{const y={...x,...f(x)};y.id_=ident(y);return y}}
module.exports={N,words,ident,ready,matches,cond,price,base,store,same,OFF,ASK,med,mean};
