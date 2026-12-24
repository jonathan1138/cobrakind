/* ---------- Reference prices (JD, Dec 23): one place for every market's formula ----------
   REFP.est(market, facts, fame)  → dollars for one item in the market's base condition, worked out from catalog facts only.
        Same facts, same answer: nothing here is random. The markets and their facts are listed above each formula (F.<market>).
   Order: a listing average from the monthly update (setLive), else a hand-set price for a well-known item (HAND from tools/price/anchors.txt, or the app's own fame table passed as `fame`),
        else the formula, times the category factors in ADJ.
   REFP.cats(market, facts)       → the categories an item belongs to ("theme:Star Wars", "state:retired"). ADJ keys and the
        private check (tools/price/check.js) both use them. Factors are set per category, never per item.
   REFP.blend(est, trades)        → {v, n, w}: ref = w x (median Cobra Kind sale) + (1 - w) x estimate, w = n / (n + 5)
        (0 sales = the estimate, 5 = half, 20 = 80% sales). Sales are for one item in one condition and edition.
   No outside price list is used or stored. Card formulas do not use TCGplayer prices. See tools/price/README.md. */
const REFP=(()=>{
const HAND=/*HAND*/{}/*END*/;
/* category factors: {market:{'category:value':factor}}. Change these after a private check; keep them round. */
const ADJ={};
const NOW=2026;
const pick=(T,s,d)=>{for(const [re,v] of T)if(re.test(s))return v;return d};
const all=(T,s)=>T.reduce((v,[re,m])=>re.test(s)?v*m:v,1);
const age=y=>y?Math.max(0,NOW-y):0;
const F={},C={};

/* ---- games: loose copy (disc only). {key,mk,t,y,p,d,g,fr,rc:[regions],unl,cl:well known,gen} ---- */
const GB={odyssey:25,channel_f:12,studio2:15,atari2600:8,astrocade:15,odyssey2:10,vc4000:15,intellivision:9,creativision:30,arcadia2001:15,atari5200:14,colecovision:14,vectrex:35,adventurevision:250,pv1000:60,videopacplus:25,
 sg1000:35,nes:12,scv:30,fds:15,sms:15,atari7800:11,tg16:28,supergrafx:60,tgcd:35,genesis:11,gameboy:11,lynx:16,neogeo:170,gamegear:9,snes:14,cdi:18,segacd:28,supervision:12,'3do':22,jaguar:35,'32x':20,neogeocd:35,pcfx:35,
 saturn:28,psx:11,jaguarcd:60,virtualboy:45,loopy:60,n64:16,gamecom:12,gbc:10,ngp:20,ngpc:30,'64dd':130,wonderswan:12,dreamcast:18,wsc:18,ps2:8,gba:11,gc:17,xbox:8,pokemini:35,ngage:10,nds:9,psp:10,x360:7,ps3:8,wii:8,
 '3ds':16,vita:22,wiiu:14,ps4:12,xone:10,switch:24,ps5:27,xsx:24,switch2:48};
const GG={'Role-playing (RPG)':1.9,'Action role-playing':1.9,Sports:.55,'Sports with Animals':.55,Racing:.8,Platform:1.35,"Shoot'em Up":1.8,"Beat'em Up":1.7,Fighting:1.15,Puzzle:.9,Adventure:1.15,Simulation:.85,Board:.6,Card:.8,Casino:.5,Gambling:.5,
 Educational:.5,Quiz:.45,'Casual Game':.6,'Hunting and Fishing':.6,Pinball:.95,Compilation:1.1,'Music / Dancing':.9};
const GF=[[/^Pok[eé]mon/,3],[/Legend of Zelda/,1.9],[/Smash Bros/,1.9],[/Super Mario|^Mario|Kirby/,1.25],[/Fire Emblem|Mother|EarthBound/,2.4],[/Metroid|Castlevania|Mega Man/,1.7],[/Donkey Kong|Contra|Resident Evil|Shin Megami|Persona|Chrono/,1.7],
 [/Silent Hill|Suikoden|Panzer Dragoon|Valkyrie|Little Samson/,2.6],[/Final Fantasy|Dragon Quest|Gradius|Phantasy Star|Shining|Ninja Turtles|Dragon Ball Z|Zone of/,1.35],[/Madden|FIFA|NHL|NBA|PGA|WWF|WWE|MLB|NCAA|Pro Baseball|J\.League/i,.4],[/Barbie|Spongebob|Looney|Harry Potter|Bratz|Disney Princess/i,.75]];
const GP=[[/Working Designs|Natsume|Enix$|^Enix/,1.7],[/Atlus|^Square$|Squaresoft|Square Co/,1.4],[/^Nintendo/,1.1],[/^Konami|^Capcom|^SNK|^Hudson|NIS America|Taito|Sunsoft/,1.2],[/EA Sports|2K Sports|THQ|Acclaim|Majesco|GameMill|Outright|Crave/,.75]];
/* last years of a system's shops: small print runs, dearer today */
const GL={nes:1992,snes:1996,genesis:1995,gameboy:1997,sms:1990,gamegear:1995,segacd:1994,saturn:1998,psx:2001,n64:2000,dreamcast:2001,gc:2005,gbc:2001,ps2:2008,gba:2006,xbox:2006,nds:2011,psp:2011,ps3:2015,x360:2014,wii:2011,'3ds':2018,vita:2015,wiiu:2015,ps4:2021,xone:2021,atari7800:1989,tg16:1992,tgcd:1993};
F.games=f=>{let v=GB[f.key]||12;const mod=f.mk==='modern',p=mod?.5:1,m=Math.pow;v*=m(GG[f.g]||1,p)*m(pick(GF,f.fr||f.t||'',1),mod?.6:1)*m(pick(GP,f.p||'',1),p);
 if(GL[f.key]&&f.y>=GL[f.key])v*=f.g==='Sports'?1.1:1.55;
 if(!mod&&f.cl)v*=1.15;if(mod&&f.y>=NOW-1&&f.cl)v*=1.35;
 const na=f.rc.includes('NA');if(!na)v*=f.rc.includes('JP')?(f.g==='Sports'||f.g==='Quiz'?.6:.75):f.rc.includes('PAL')?.95:.7;if(f.unl)v*=.9;
 return Math.max(mod?5:3,v)};
C.games=f=>['platform:'+f.key,'genre:'+(f.g||'none'),'region:'+(f.rc.includes('NA')?'NA':'other')];
/* a boxed copy against a loose one depends on the box: card for cartridges, a jewel case for discs. [sealed, complete, game and box, loose] */
const gameCM=(kind,mod)=>mod?[1.45,1.12,1.04,1]:kind==='disc'?[2.8,1.4,1.2,1]:kind==='card'?[1.8,1]:[6,2.3,1.65,1];

/* ---- game hardware: loose, tested. {key,mk,k:kind,n:name,y} ---- */
const HC={odyssey:230,channel_f:90,studio2:110,atari2600:75,astrocade:160,odyssey2:70,vc4000:90,intellivision:80,creativision:150,arcadia2001:90,atari5200:95,colecovision:100,vectrex:240,sg1000:140,nes:75,fds:90,sms:70,atari7800:100,tg16:150,supergrafx:260,
 tgcd:230,genesis:50,gameboy:60,lynx:95,neogeo:430,gamegear:50,snes:85,cdi:180,segacd:110,supervision:45,'3do':190,jaguar:200,'32x':65,neogeocd:230,pcfx:230,saturn:85,psx:40,jaguarcd:450,virtualboy:190,loopy:250,n64:70,gamecom:40,gbc:60,ngp:60,ngpc:110,
 '64dd':900,wonderswan:50,dreamcast:75,wsc:75,ps2:60,gba:55,gc:65,xbox:60,pokemini:70,ngage:70,nds:45,psp:75,x360:50,ps3:75,wii:40,'3ds':115,vita:140,wiiu:90,ps4:130,xone:100,switch:160,ps5:380,xsx:330,switch2:430};
const HN=[[/Heavy Sixer/,200],[/Light Sixer/,110],[/Net Yaroze/,600],[/Panasonic Q/,480],[/TurboExpress|PC Engine GT/,260],[/PC Engine LT/,900],[/TurboDuo/,380],[/Nomad/,200],[/CDX/,330],[/Wondermega|X'Eye/i,380],[/Twin Famicom/,170],[/PSX \(DESR\)/,170],
 [/SP \(AGS-101\)/,110],[/SP \(AGS-001\)/,75],[/micro$/,110],[/Game Boy Light/,130],[/Game Boy Pocket/,55],[/top-loader/,140],[/R\.O\.B\. set|with R\.O\.B/,230],[/R\.O\.B\./,110],[/\(60GB\)/,170],[/PlayStation 5 Pro/,620],[/Series S/,200],[/Xbox One X/,140],
 [/PlayStation 4 Pro/,170],[/Switch OLED/,220],[/Switch Lite/,110],[/New Nintendo 3DS XL|New Nintendo 2DS XL/,190],[/Pikachu Nintendo 64/,170],[/Funtastic/,110],[/PSP Go/,150],[/PlayStation TV/,120],
 [/Satellaview/,160],[/Broadband Adapter/,130],[/Game Boy Player/,75],[/Expansion Pak/,45],[/Game Boy Camera/,35],[/Super Game Boy 2/,50],[/Super Game Boy/,22],[/WaveBird/,60],[/Duke/,30],[/PocketStation/,40],[/3D Imager/,600],[/Light Pen/,110],
 [/Supercharger/,60],[/Arcade Card/,70],[/Power Pad/,30],[/DK Bongos/,30],[/PlayStation VR2/,300],[/PlayStation VR$/,75],[/Portal$/,170],[/DualSense Edge/,140],[/Elite/,75],[/Pro Controller/,42],[/Joy-Con 2/,75],[/Joy-Con/,45],[/Storage Expansion/,120],[/Hard Disk Drive/,45],
 [/4 MB RAM/,40],[/Net Link/,60],[/Neo Geo AES controller/,70],[/Link Cable|Jump|Memory (Card|Unit)|Controller Pak|Visor|Adapter \/ Tap|AC adaptor/i,12]];
F.hw=f=>{const con=f.k==='console'||f.k==='handheld',mod=f.mk==='modern',b=HC[f.key]||90;let v=pick(HN,f.n,0);if(v)return v;
 if(con)return b*pick([[/II$|Jr\.|Slim|Mini|Model 2|two-port|Super Slim|2DS$/,.9],[/XL|Elite|OLED/,1.15],[/Japan|white|limited/i,1.15]],f.n,1);
 if(f.k==='controller')return mod?42:Math.max(14,Math.min(70,b*.24));if(f.k==='add-on')return mod?40:Math.max(20,Math.min(420,b*(/CD|32X|Disk|64DD|Module|Exp/.test(f.n)&&HC[f.key]?1:.5)));
 return Math.max(9,Math.min(35,b*.17))};
C.hw=f=>['platform:'+f.key,'kind:'+f.k];

/* ---- pinball: excellent, standard edition. {t,mf,y,era,pr:made,pl} ---- */
/* an edition against the standard one */
const pinEd=n=>pick([[/anniversary/i,1.4],[/limited|\ble$/i,1.5],[/premium|collector|special|platinum|gold/i,1.25]],n||'',1);
F.pinball=f=>{const y=f.y||0;let v=f.era==='Mechanical'?500:f.era==='Woodrail'?850:f.era==='Unknown'?1100:0,mf=f.mf||'';
 if(!v){if(y<1960)v=1100;else if(y<1977)v=(/Gottlieb|Williams|Bally/.test(mf)?1500:900)*(f.pl>=4?.85:f.pl===1?1.05:1);
  else if(y<1981)v=/Bally|Williams|Stern/.test(mf)?2200:1300;else if(y<1986)v=/Bally|Williams/.test(mf)?2500:1500;else if(y<1991)v=/Bally|Williams/.test(mf)?3400:/Data East/.test(mf)?2600:1900;
  else if(y<2000)v=/Bally|Williams|Midway/.test(mf)?5600:/Data East|Sega/.test(mf)?4000:/Capcom/.test(mf)?5000:2600;else if(y<2013)v=/Stern/.test(mf)?5000:3200;
  else v=/Stern/.test(mf)?6600:/Jersey Jack/.test(mf)?8800:/Chicago Gaming/.test(mf)?8500:/Spooky|American|Barrels|Multimorphic/.test(mf)?7600:5200}
 return f.pr?v*(f.pr<300?1.4:f.pr<1000?1.2:1):v};
C.pinball=f=>['era:'+(f.era||'Unknown'),'maker:'+(f.mf||'')];

/* ---- arcade: working. {y,b:play score 0-100,pl:players,g:type,pr:prototype,ttl,brd:board system,mvs:Neo Geo cartridge,kit:sold as a cartridge or board set} ---- */
F.arcade=f=>{const y=f.y,q=(f.b||0)/100;if(f.kit)return Math.max(40,(f.mvs?60:90)+q*(f.mvs?460:360));
 let v=(!y?850:y<=1977?1500:y<=1983?1300:y<=1989?1150:y<=1999?950:1300)*(.42+q*1.15);if(f.pl>=4)v*=1.15;if(/Driving|Simulation/.test(f.g))v*=1.35;if(f.pr)v*=1.6;if(f.ttl)v*=1.2;return Math.max(35,v)};
/* the other ways one is sold: 'In a cabinet' (kits), 'Conversion cabinet', 'Board only' */
const arcEd=(v,ed,f)=>ed==='In a cabinet'?v+(f.mvs?650:900):ed==='Conversion cabinet'?v*.6:ed==='Board only'?Math.max(35,v*(f.y&&f.y<=1985?.17:.2)):v;
C.arcade=f=>['decade:'+(f.y?Math.floor(f.y/10)*10:'none'),'format:'+(f.kit?'kit':'cabinet')];

/* ---- handheld games: loose, working. {k,mf,y,disp,form,pr} ---- */
F.handheld=f=>{let v=f.disp==='VFD'?(f.form===1?92:70):f.disp==='LED'?(f.y&&f.y<=1979?45:38):/^gnw_/.test(f.k)?110:f.y>=2000?14:f.mf==='Tiger Electronics'?22:f.mf==='Konami'?30:f.mf==='Elektronika'?32:30;
 if(f.form===1&&f.disp!=='VFD')v*=1.25;if(f.pr)v*=2;return Math.max(6,v)};
C.handheld=f=>['display:'+(f.disp||'other'),'maker:'+f.mf];

/* ---- Arcade1Up: used, working, put together. {n:name,l:line,y,lp:launch price}. Licensed fighters and four-player machines that are no longer made hold their price ---- */
F.a1up=f=>{let v=f.lp*(NOW-f.y<=1?.75:f.l==='Countercade'||f.l==='Partycade'?.55:.6);if(f.y<=NOW-2)v*=pick([[/marvel super heroes$|killer instinct|simpsons|x-men$|marvel vs|tron$|star wars$|turtles|dragon's lair/i,1.45],[/big blue|terminator|nba jam|seated/i,1.2]],f.n,1);return Math.max(15,v)};
C.a1up=f=>['line:'+f.l];

/* ---- phones: good, first storage size. {b:brand,n:name,y,os,f:shape} ---- */
F.phones=f=>{const n=f.n,a=age(f.y||2010);let v={Apple:849,Samsung:699,Google:699,Sony:849,OnePlus:649,Huawei:599,Xiaomi:399,Nothing:449,Motorola:399,LG:499,HTC:499,BlackBerry:499,Nokia:299,Palm:399}[f.b]||229;
 if(f.os===0)v=Math.min(v,180);if(/ultra|pro max|pro xl|note/i.test(n))v*=1.35;else if(/\bpro\b|\+|plus|edge\b/i.test(n))v*=1.15;if(/mini|\ba\d|\d+e$|lite|\bfe\b|\bgo\b|neo|play|\bc\d/i.test(n))v*=.66;
 if(f.f==='fold')v*=2.1;if(f.f==='flipfold')v*=1.2;
 const keep=(f.b==='Apple'?[.88,.74,.62,.5,.4,.32,.25,.19,.15,.12]:[.76,.56,.43,.33,.26,.2,.16,.12,.1,.08])[a]??Math.max(.05,.09-(a-9)*.005);v*=keep;
 if(f.y&&f.y<=2006)v=Math.max(v,f.y<=1992?260:f.y<=1997?85:f.y<=2001?45:32);return Math.max(12,v)};
C.phones=f=>['brand:'+f.b,'age:'+(age(f.y)<=3?'0-3':age(f.y)<=9?'4-9':'10+')];

/* ---- cars: excellent / 30k to 60k miles. {mk:make,md:model,body,col:collectable,y1:last year made,dec:decade shown,tier:new price today for the make} ---- */
F.cars=f=>{const y=Math.min(f.y1,f.dec+5),a=age(y);let v=f.tier*pick([[/^(Porsche 911|Chevrolet Corvette|Dodge Viper|Nissan GT-R)/,1.8],[/^Tesla/,.62],[/^(Volkswagen (Beetle|Golf|Rabbit)|Mazda MX-5|Honda (Civic|Fit)|Toyota (Corolla|Yaris|Prius)|Nissan (Versa|Sentra)|Chevrolet (Spark|Sonic|Aveo|Corvair)|Ford (Fiesta|Focus|Pinto|Falcon)|Hyundai (Accent|Elantra)|Kia (Rio|Forte)|Fiat|smart|MINI)/i,.75],[/^(Ford Mustang|Chevrolet Camaro|Pontiac (GTO|Firebird)|Plymouth .*(Cuda|Barracuda|Road Runner)|Dodge (Charger|Challenger))/,1.3]],f.mk+' '+f.md,1)*({Coupe:1.05,Convertible:1.15,Sedan:.92,Hatchback:.8,Wagon:.95,SUV:1.15,Pickup:1.2,'Van/Minivan':1}[f.body]||1);
 if(f.col&&a>=25)return Math.max(900,v*.3*(1+Math.min(2,(a-25)*.05))*1.2);return Math.max(900,v*Math.max(.12,Math.pow(/^(Porsche|Jeep|Toyota|Ferrari)$/.test(f.mk)?.93:.905,a)))};
C.cars=f=>['decade:'+f.dec,'make:'+f.mk];

/* ---- Funko Pop: near-mint box. {t,x:exclusive,v:variant,y,pk:pack} ---- */
const CON=/sdcc|nycc|eccc|convention|celebration|px|wondercon|designercon|fundays/i;
F.funko=f=>{const x=f.x||'',v0=f.v||'',s=v0+' '+f.t;let v=12;if(CON.test(x))v*=3;else if(x)v*=1.5;
 if(/chase/i.test(v0))v*=2.6;if(/chrome|gold|metallic|diamond|holographic/i.test(v0))v*=1.5;if(/gitd|glow|flocked|black ?light/i.test(v0))v*=1.3;if(/10 in|18 in|jumbo/i.test(s))v*=2;if(f.pk)v*=1.7;if(/pop ride|deluxe/i.test(s))v*=1.8;
 if(f.y&&f.y<=2013)v*=3.5;else if(f.y&&f.y<=2016)v*=1.6;if(/freddy funko/i.test(f.t))v*=7;return Math.max(6,v)};
C.funko=f=>['exclusive:'+(CON.test(f.x||'')?'convention':f.x?'store':'none')];
/* ---- other Funko lines. {base:the line's usual price,x,v,y,k:line} ---- */
F.funko_more=f=>{const x=f.x||'',v0=f.v||'';let v=f.base;if(CON.test(x))v*=3;else if(x)v*=1.4;if(/chase/i.test(v0))v*=3;if(/chrome|gold|metallic|diamond|holographic/i.test(v0))v*=1.6;if(/glow|gitd|flocked/i.test(v0))v*=1.4;if(f.y&&f.y<=2012)v*=2.2;return Math.max(3,v)};
C.funko_more=f=>['line:'+f.k];

/* ---- Pokémon cards: near mint, unlimited or regular printing. {t,r:rarity,y,hol,sup,set} ---- */
const PR={'':1,Common:.2,Uncommon:.3,Rare:.7,'Rare Holo':2.2,Promo:2.5,'Rare Ultra':8,'Illustration Rare':9,'Ultra Rare':4,'Double Rare':1.6,'Rare Secret':14,'Rare Rainbow':14,'Rare Holo EX':2.5,'Rare Holo ex':1.6,'Rare Holo GX':4,'Rare Holo V':2,'Holo Rare V':2,'Special Illustration Rare':42,'Rare Shiny':4,
 'Shiny Rare':3,'Rare Holo VMAX':4,'Holo Rare VMAX':4,'Trainer Gallery Rare Holo':5,'Hyper Rare':9,'Rare Holo LV.X':15,'Rare Holo VSTAR':3,'Holo Rare VSTAR':3,'Rare Shiny GX':12,'ACE SPEC Rare':2,'Pikachu Rare':8,'Rare BREAK':3,'Rare Prism Star':2.5,'Rare Prime':14,'Rare Holo Star':170,'Classic Collection':8,LEGEND:22,
 'Rare Shining':55,'Radiant Rare':1.8,'Rare ACE':5,'Shiny Ultra Rare':7,'Amazing Rare':5,'Mega Hyper Rare':90,MEGA_ATTACK_RARE:9,'Black White Rare':90,'Futuristic Rare':6};
const PC=[[/charizard/i,7],[/umbreon/i,4],[/lugia|rayquaza/i,3],[/blastoise|venusaur|pikachu|\bmew\b|gengar/i,2.6],[/mewtwo|espeon|sylveon|glaceon|leafeon|vaporeon|jolteon|flareon|eevee/i,2.1],[/dragonite|gyarados|giratina|greninja|lucario|snorlax/i,1.7]];
F.pokemon=f=>{const y=f.y,h=f.hol;let v=PR[f.r]??2;const big=v>=10;v*=y<=2000?(h?12:4.5):y<=2003?(h&&!big?16:big?2:4):y<=2007?(big?2:h?3:2):y<=2010?(big?1.6:h?3:1.6):y<=2013?1.6:y<=2016?1.3:1;
 if(f.set==='base4')v*=.8;if(f.sup==='Pokémon'){const c=pick(PC,f.t,1);v*=h||(PR[f.r]||0)>=3?c:1+(c-1)*.6}
 return Math.max(.1,v)};
const pkEd=(v,e,f)=>e==='1st Edition'?v*(f.set==='base1'?(f.hol?12:6):f.hol?2.6:2):e==='Shadowless'?v*(f.hol?2.6:2):e==='Reverse Holo'?v*1.4+.3:v;
C.pokemon=f=>['rarity:'+(f.r||'none'),'era:'+(f.y<=2003?'to 2003':f.y<=2012?'2004-2012':f.y<=2019?'2013-2019':'2020 on')];

/* ---- sealed Pokémon and Magic: factory sealed. {m:'pokemon'|'mtg',n:name,k:kind,y} ---- */
const SK={pokemon:{'Booster box':165,'Elite Trainer Box':60,'Booster bundle':35,'Premium collection':55,Collection:32,'Booster pack':5.5,Deck:18,Tin:26,Blister:13,Case:420,Other:22},
 mtg:{'Booster box':140,'Collector booster box':290,Bundle:50,'Commander deck':48,'Booster pack':5.5,Deck:22,'Gift box':45,'Prerelease kit':32,'Secret Lair':42,Case:750,Other:30}};
/* what a sealed product's age does to it: opened stock does not come back. Points: [age, times] */
const SA={pokemon:[[0,1],[2,1.15],[5,2],[8,4],[11,5],[15,9],[20,22],[25,50],[28,80]],mtg:[[0,1],[3,1.05],[6,1.4],[10,1.9],[15,3.2],[20,5],[25,8],[33,22]]};
const curve=(P,a)=>{if(a<=P[0][0])return P[0][1];for(let i=1;i<P.length;i++)if(a<=P[i][0]){const [x,u]=P[i-1],[z,w]=P[i];return u*Math.pow(w/u,(a-x)/(z-x))}return P[P.length-1][1]};
F.sealed=f=>{const T=SK[f.m]||SK.mtg,soft=/Booster box|Booster pack|Elite|bundle|Collector/i.test(f.k)?1:.62;let v=(T[f.k]||25)*Math.pow(curve(SA[f.m]||SA.mtg,age(f.y||NOW)),soft);
 if(/case|display|set of (4|5|6|8|10)/i.test(f.n)&&f.k!=='Case'&&f.k!=='Booster box'&&f.k!=='Collector booster box')v*=5;if(/collector booster pack|collector booster$/i.test(f.n)&&f.k==='Booster pack')v*=4.2;if(/ultra.?premium/i.test(f.n))v*=2.4;if(/^half /i.test(f.n))v*=.5;if(/\bmini\b/i.test(f.n))v*=.45;if(/collector's edition/i.test(f.n))v*=2.4;if(/foil edition/i.test(f.n))v*=1.2;return Math.max(3,v)};
C.sealed=f=>['kind:'+f.m+' '+f.k,'age:'+f.m+' '+(age(f.y)<=2?'0-2':age(f.y)<=7?'3-7':age(f.y)<=15?'8-15':'16+')];

/* ---- Magic: near mint, one printing and finish. {r:rarity,y,set,ty:set type,fin:n|f|e,np:printings of this card,ly:last year printed,land:basic land} ---- */
const MR={c:.12,u:.25,r:.9,m:3.5,s:2,b:1};
const MS={lea:{c:45,u:140,r:900},leb:{c:25,u:75,r:550},'2ed':{c:3.5,u:9,r:55},'3ed':{c:.4,u:1.2,r:7},arn:{c:14,u:60,r:200},atq:{c:3.5,u:14,r:50},leg:{c:4,u:14,r:75},drk:{c:.7,u:3,r:16},fem:{c:.3,u:.8,r:2.5},hml:{c:.2,u:.4,r:1.5},ced:{c:2,u:5,r:35},cei:{c:2,u:5,r:35},'4bb':{c:.8,u:2,r:9},sum:{c:180,u:450,r:1200},por:{c:.4,u:1.2,r:7},ptk:{c:3,u:10,r:35}};
F.magic=f=>{const y=f.y,S=MS[f.set];let v=S?(S[f.r]??S.r):MR[f.r]||1;
 if(!S){v*=y<=1997?1.7:y<=2003?1.9:y<=2010?1.5:y<=2016?1.15:1;if(f.r==='r'&&y<=1999&&f.ly<=1999)v*=4;
  if(f.ty==='masterpiece')v*=14;else if(f.ty==='promo'||f.ty==='box')v*=2.2;else if(f.ty==='memorabilia'||f.ty==='token'||f.ty==='minigame')v*=.5;else if(f.ty==='masters'||f.ty==='from_the_vault')v*=1.4;else if(f.ty==='commander')v*=.8}
 if(f.land&&!S)v=Math.min(v,.3)*(y<=2003?2:1);if(f.np>=12)v*=.75;else if(f.np===1&&y<=2015)v*=1.2;
 if(f.fin==='f')v*=y<=2006?4:y<=2015?2.4:1.5;else if(f.fin==='e')v*=1.4;return Math.max(.05,v)};
C.magic=f=>['rarity:'+f.r,'era:'+(f.y<=1999?'to 1999':f.y<=2010?'2000-2010':f.y<=2019?'2011-2019':'2020 on'),'finish:'+f.fin];

/* ---- other card games: near mint, one printing. {gm:game,t,r:rarity,y,e:printing} and sealed {gm,k:kind,y,kd:'p'} ---- */
const OR={yugioh:[[/grand master/i,400],[/ghost|starlight/i,45],[/quarter century/i,7],[/ultimate/i,7],[/prismatic secret/i,4],[/prismatic|collector/i,3.5],[/platinum/i,1.2],[/secret/i,2.2],[/gold/i,1.3],[/ultra/i,1],[/super|parallel|foil/i,.5],[/^rare/i,.25],[/./,.13]],
 lorcana:[[/iconic/i,280],[/enchanted/i,45],[/epic/i,7],[/legendary/i,5],[/super/i,1],[/promo|quest/i,4],[/^rare/i,.4],[/./,.12]],
 onepiece:[[/^SEC/,9],[/^TR/,45],[/^SR/,2],[/^L$/,1],[/^PR/,4],[/DON/,1.5],[/^R$/,.25],[/./,.12]],
 riftbound:[[/showcase/i,18],[/epic/i,5],[/promo/i,8],[/^rare/i,.6],[/./,.12]],swu:[[/legendary/i,3.5],[/special/i,1.5],[/^rare/i,.35],[/./,.1]],
 digimon:[[/ultimate/i,30],[/secret/i,5],[/special/i,18],[/super/i,1],[/promo/i,2],[/^rare/i,.25],[/./,.12]],fab:[[/fabled/i,160],[/gold/i,90],[/marvel/i,45],[/legendary/i,35],[/majestic/i,5],[/super/i,1.5],[/promo/i,4],[/^rare/i,.35],[/./,.15]],
 weiss:[[/SSP|SEC/,60],[/^SP/,35],[/OFR|SIR/,18],[/RRR/,3],[/^SR/,2],[/^RR$/,1.5],[/^PR/,3],[/^(R|CR|CC|TD)$/,.6],[/./,.3]],vanguard:[[/SVR|SSP|SEC|DSR/,35],[/^SP|FFR/,14],[/^FR|Frame/,4],[/RRR|^SR|TRR/,1.6],[/^RR$|EX/,.8],[/^PR/,2],[/./,.25]],
 _:[[/serial|signature|god|10000|iconic/i,120],[/enchanted|manga|alternate|showcase|ultra rare|collector|SR\*\*\*/i,18],[/secret|ultimate|special|SCR|SEC|LR\+|SR\*\*|UR|unique/i,8],[/legend|SR\*|^L$|R\*|R\+/i,2.5],[/super|\bSR\b|elite|exceptional|hero|promo|PR|gold/i,1],[/rare|^R$|silver/i,.35],[/./,.13]]};
const OE=[[/manga/i,60],[/serial/i,40],[/\((?:super )?(alternate|alt)\b|parallel|full art|showcase/i,7],[/box topper|treasure|SPR|special art/i,5],[/hyperspace/i,2.5],[/pre-?release|judge|winner|champion|tournament/i,4]];
const OK={'Booster box':95,'Booster pack':4.5,'Starter deck':16,Bundle:40,Collection:32,Tin:22,Case:900,Other:18};
F.tcg=f=>{if(f.kd==='p'){const a=age(f.y||NOW);return Math.max(3,(OK[f.k]||20)*(a>3?1+Math.min(a-3,22)*(/Booster/.test(f.k)?.4:.13):1))}
 let v=pick(OR[f.gm]||OR._,f.r||'',.3)*(f.gm==='yugioh'?1:pick(OE,f.t,1));const y=f.y||2020;if(f.gm==='yugioh')v*=y<=2003?14:y<=2006?4:y<=2010?1.8:1;
 if(/1st/i.test(f.e))v*=y<=2005?2.4:1.15;if(/cold foil/i.test(f.e)&&f.gm==='fab')v*=6;else if(/foil|holo/i.test(f.e)&&!/secret|ultra|enchanted|showcase|marvel/i.test(f.r))v*=1.6;return Math.max(.05,v)};
C.tcg=f=>f.kd==='p'?['kind:'+f.k,'game:'+f.gm+' sealed']:['game:'+f.gm,'rarity:'+f.gm+' '+(f.r||'none')];

/* ---- LEGO sets: new, sealed. {t,parts,y,th:theme,root:top theme,nf:minifigures} ---- */
const LP=[[/Duplo|Primo|Baby|Explore|Quatro/,.75],[/Mindstorms|Power Functions/,.24],[/Train|Educational/,.13],[/Bionicle|Hero Factory/,.13],[/Star Wars|Harry Potter|Marvel|Super Heroes|Jurassic|Disney|Hobbit|Indiana|Minecraft|Super Mario|Speed Champions/,.115],[/Icons|Creator|Architecture|BrickLink|Art|DOTS|Mosaic|Classic|Botanical/,.085],[/Technic/,.1]];
/* what a set gains a year once it is off sale (about two years after release) */
const LA=[[/Modular|Monorail/,.16],[/Lord of the Rings|Hobbit|Pirates|Castle|Space|Adventurers|Monster/,.115],[/BrickLink|Train|Technic/,.075],[/Star Wars|Icons|Creator Expert|Harry Potter|Ideas|Ninjago|Indiana|Architecture|Super Heroes/,.065],[/Technic|Bionicle|Speed|Disney|Town|City|Legoland|System/,.055],[/Duplo|Primo|Explore|Educational|Clikits|DOTS|VIDIYO|Friends|Belville|Scala|Brand Store|Racers/,.03]];
F.lego=f=>{const s=f.th+' '+f.root,p=f.parts||0,a=age(f.y),ppp=pick(LP,s,.1);let v=p*ppp*(p>4000?.78:p>1500?.9:p<120?1.25:1)+(f.nf||0)*1.2+1.5;const g=pick(LA,s,.055),r=Math.max(0,Math.min(a,32)-3);
 v*=1+r*g;if(f.y<2000)v*=1.35;return Math.max(4,v)};
C.lego=f=>['theme:'+f.root,'state:'+(age(f.y)<=2?'on sale':'retired'),'theme and state:'+(age(f.y)<=2?'on sale ':'retired ')+f.root];
/* ---- LEGO minifigures: new. {t,parts,ns:sets it came in,y,root} ---- */
F.lego_figs=f=>{const a=age(f.y||NOW);let v=3.6*(f.parts>6?1.25:1)*(/Star Wars|Super Heroes|Harry Potter|Lord of/.test(f.root||'')?1.7:1);v*=pick([[/Boba Fett|Darth Vader|Darth Revan|Darth Malak|Captain Rex/i,2.6],[/Yoda|Mandalorian|Batman|Spider-Man|Iron Man|Gandalf|Joker|Clone Commander/i,1.7]],f.t,1);
 v*=1+Math.min(a,30)*.045;if(f.ns===1&&a>3)v*=1.35;return Math.max(1.5,v)};
C.lego_figs=f=>['theme:'+(f.root||'none'),'sets:'+(f.ns===1?'one':'several')];

/* ---- coins and bullion (catalog not in the app yet): circulated very fine, or as struck for bullion.
   {metal:'gold'|'silver'|'platinum'|'copper'|'clad',oz:fine ounces,face,made:number struck,y,bullion} ---- */
const SPOT={gold:3590,silver:41.4,platinum:1320}; /* per troy ounce, 22 Dec 2026; use a live feed when coins go in */
F.coins=f=>{const melt=(SPOT[f.metal]||0)*(f.oz||0);if(f.bullion)return melt*(f.metal==='silver'?1.13:1.04)+1;const m=(f.made||5e7)/1e6,a=NOW-f.y;
 const num=a<60?0:Math.min(40000,(a>100?12:1.8)*Math.pow(20/Math.max(m,.003),1.15));return Math.max(f.face||0,.1,melt*1.02+num)};
C.coins=f=>['metal:'+f.metal,'age:'+(f.y<1900?'before 1900':f.y<1965?'1900-1964':'1965 on')];

const cats=(m,f)=>C[m]?C[m](f):[];
const adj=(m,f)=>{const A=ADJ[m];return A?cats(m,f).reduce((v,c)=>A[c]?v*A[c]:v,1):1};
const formula=(m,f)=>F[m](f)*adj(m,f);
/* listing averages from the monthly update (data/ref/live.json, tools/refupdate): {market:{id:{p,n:listings,s:sites,d:date}}}. Older than 200 days = no longer used */
let LIVE={};const setLive=J=>{LIVE=(J&&J.m)||{}};
const live=(m,id)=>{const l=id!=null&&LIVE[m]&&LIVE[m][id];return l&&l.p>0&&Date.now()-Date.parse(l.d)<200*864e5?l:null};
/* id: the item's own key in its market (tools/price/README.md lists them) */
const est=(m,f,fame,id)=>{const l=live(m,id);if(l)return l.p;const h=id!=null&&HAND[m]&&HAND[m][id];return h||fame||formula(m,f)};
const median=L=>{const s=[...L].sort((a,b)=>a-b),k=s.length>>1;return s.length%2?s[k]:(s[k-1]+s[k])/2};
const blend=(e,T)=>{const P=(T||[]).filter(x=>x>0),n=P.length;if(!n)return {v:e,n:0,w:0};const w=n/(n+5);return {v:w*median(P)+(1-w)*e,n,w}};
const label=(n,l)=>n?`Based on ${n} Cobra Kind sale${n===1?'':'s'}`:l?`Based on ${l.n} listings`:'Estimate';
return {est,live,setLive,formula,cats,blend,label,gameCM,pinEd,arcEd,pkEd,median,HAND,ADJ,F,markets:Object.keys(F)}})();
