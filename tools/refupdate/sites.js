// Every site we know of for each market, and what we may do with it. One line per site.
// access: 'api'     official API, open sign-up: needs only our key
//         'ask'     official API or data service, but the site must approve us or sell us access
//         'page'    pages may be read under the site's published rules (robots.txt checked on the date in `checked`)
//         'unchecked' nobody has read its rules yet: the updater will not touch it
//         'no'      its rules or its owner say no
// price:  'ask' asking prices, 'sold' real sales, 'guide' someone else's calculated value (private check only, never averaged in)
// origin: where its numbers come from. Sites with the same origin count as ONE voice when sites are compared.
// gap: seconds between requests. day: most requests a day.
const S={
 ebay:{n:'eBay',u:'ebay.com',price:'ask',access:'ask',gap:1,day:4500,checked:'2026-12-23',note:'API license bars using its data to model prices, alone or mixed with other sites, and to build a competing marketplace. Only with written permission from eBay'},
 pinside:{n:'Pinside',u:'pinside.com',price:'ask',access:'ask',gap:10,day:2000,checked:'2026-12-23',note:'Terms bar automated collection without written consent. Has its own API with market prices, for approved apps; apps built on scraped data are refused'},
 mrpinball:{n:'Mr. Pinball classifieds',u:'mrpinball.com',price:'ask'},
 klov:{n:'KLOV / Arcade Museum',u:'arcade-museum.com',price:'ask'},
 coinopetc:{n:'Coin-Op Parts Etc',u:'coinoppartsetc.com',price:'ask',note:'robots.txt allows product pages, 10 seconds apart. Terms not read yet'},
 vintagehall:{n:'Vintage Hall Games',u:'vintagehallgames.com',price:'ask',note:'No robots.txt. Terms not read yet'},
 goldenwest:{n:'Golden West Games',u:'goldenwestgames.com',price:'ask',access:'ask',checked:'2026-12-23',note:'robots.txt allows product pages, its terms bar crawling and scraping: ask'},
 billiardsuper:{n:'Billiard Superstore',u:'billiardsuperstore.com',price:'ask',note:'robots.txt allows product pages. Terms not read yet'},
 retroarcadeus:{n:'Retro Arcade Games',u:'retroarcadegames.us',price:'ask',note:'robots.txt allows product pages. Terms not read yet'},
 gorilla:{n:'Game Room Gorilla',u:'gameroomgorilla.com',price:'ask',note:'robots.txt allows product pages. Terms not read yet'},
 liveauc:{n:'LiveAuctioneers',u:'liveauctioneers.com',price:'sold'},
 heritage:{n:'Heritage Auctions',u:'ha.com',price:'sold'},
 maxsold:{n:'MaxSold',u:'maxsold.com',price:'sold'},
 invaluable:{n:'Invaluable',u:'invaluable.com',price:'sold'},
 pinprices:{n:'PinballPrices',u:'pinballprices.com',price:'guide',origin:'pinside'},
 dkoldies:{n:'DKOldies',u:'dkoldies.com',price:'ask',access:'ask',checked:'2026-12-23',note:'robots.txt allows product pages, its terms allow personal, non-commercial use only: ask'},lukie:{n:'Lukie Games',u:'lukiegames.com',price:'ask',access:'ask',checked:'2026-12-23',note:'Turns automated visitors away: ask'},jj:{n:'JJGames',u:'jjgames.com',price:'ask',access:'page',gap:10,day:1000,checked:'2026-12-23',origin:'pricecharting',note:'robots.txt allows it, 10 seconds apart; no terms of use found. Its shop is drawn by a script, so the pages may hold no prices. Believed to share an owner with PriceCharting: confirm'},
 estar:{n:'eStarland',u:'estarland.com',price:'ask',access:'page',gap:10,day:1000,checked:'2026-12-23',note:'robots.txt allows product pages; no terms of use found in its help pages'},capn:{n:"Cap'n Games",u:'capngames.com',price:'ask',access:'ask',checked:'2026-12-23',note:'robots.txt allows product pages, its terms bar crawling and scraping: ask'},retroplus:{n:'Retro Games Plus',u:'retrogamesplus.com',price:'ask',access:'ask',checked:'2026-12-23',note:'Checks visitors before letting them in: ask'},osgv:{n:'Old School Game Vault',u:'theoldschoolgamevault.com',price:'ask',note:'Buying prices, lower than retail'},
 gameover:{n:'Game Over Videogames',u:'gameovervideogames.com',price:'ask'},gamestop:{n:'GameStop Retro',u:'gamestop.com',price:'ask'},
 pricecharting:{n:'PriceCharting',u:'pricecharting.com',price:'guide',access:'ask',origin:'ebay',note:'Paid, internal use only: tools/price/check.js'},
 mercari:{n:'Mercari',u:'mercari.com',price:'ask'},whatnot:{n:'Whatnot',u:'whatnot.com',price:'sold'},stockx:{n:'StockX',u:'stockx.com',price:'sold'},
 hobbydb:{n:'hobbyDB / Pop Price Guide',u:'hobbydb.com',price:'guide',access:'ask',checked:'2026-12-23',origin:'ebay',note:'Sells API access to its values, which are built from eBay, Mercari, StockX and Whatnot sales'},
 toynk:{n:'Toynk',u:'toynk.com',price:'ask'},entearth:{n:'Entertainment Earth',u:'entertainmentearth.com',price:'ask',note:'Current products only'},
 bricklink:{n:'BrickLink',u:'bricklink.com',price:'sold',access:'ask',gap:1,day:4500,checked:'2026-12-23',note:'API has a price guide with sales history; needs a registered seller account. API terms not read yet'},
 brickowl:{n:'Brick Owl',u:'brickowl.com',price:'ask',access:'ask',checked:'2026-12-23',note:'Terms bar scraping; API allowed, catalog prices need their approval'},
 lego:{n:'LEGO.com',u:'lego.com',price:'ask',note:'Retail price, sets on sale only'},
 cardkingdom:{n:'Card Kingdom',u:'cardkingdom.com',price:'ask'},starcity:{n:'Star City Games',u:'starcitygames.com',price:'ask'},coolstuff:{n:'CoolStuffInc',u:'coolstuffinc.com',price:'ask'},trolltoad:{n:'Troll and Toad',u:'trollandtoad.com',price:'ask'},
 channelfb:{n:'ChannelFireball',u:'channelfireball.com',price:'ask'},abu:{n:'ABUGames',u:'abugames.com',price:'ask'},miniature:{n:'Miniature Market',u:'miniaturemarket.com',price:'ask'},dacard:{n:'Dave and Adam\'s',u:'dacardworld.com',price:'ask'},steelcity:{n:'Steel City Collectibles',u:'steelcitycollectibles.com',price:'ask'},
 cardmarket:{n:'Cardmarket',u:'cardmarket.com',price:'ask',access:'ask',note:'European, euros'},
 tcgplayer:{n:'TCGplayer',u:'tcgplayer.com',price:'ask',access:'no',checked:'2026-12-23',note:'API closed to new users; terms bar derived and competing uses'},
 scryfall:{n:'Scryfall',u:'scryfall.com',price:'guide',access:'no',origin:'tcgplayer',checked:'2026-12-23',note:'Its dollar prices are TCGplayer\'s'},
 pwcc:{n:'Fanatics Collect',u:'fanaticscollect.com',price:'sold'},goldin:{n:'Goldin',u:'goldin.co',price:'sold'},
 swappa:{n:'Swappa',u:'swappa.com',price:'sold',access:'ask',checked:'2026-12-23',note:'Publishes average prices and has a data service'},
 backmarket:{n:'Back Market',u:'backmarket.com',price:'ask'},gazelle:{n:'Gazelle',u:'gazelle.com',price:'ask'},reebelo:{n:'Reebelo',u:'reebelo.com',price:'ask'},amazonrn:{n:'Amazon Renewed',u:'amazon.com',price:'ask',access:'ask'},
 marketcheck:{n:'MarketCheck',u:'marketcheck.com',price:'ask',access:'unchecked',gap:1,day:15,checked:'2026-12-23',note:'Has a paid API. Its terms are not read yet. Dealer listings across the US. Free tier for testing (500 calls a month by one account), then paid per call'},
 autodev:{n:'Auto.dev',u:'auto.dev',price:'ask',access:'unchecked',gap:1,day:30,checked:'2026-12-23',note:'Has a paid API. Its terms are not read yet. US dealer listings, 1,000 free calls a month'},
 bat:{n:'Bring a Trailer',u:'bringatrailer.com',price:'sold'},classic:{n:'Classic.com',u:'classic.com',price:'sold'},hemmings:{n:'Hemmings',u:'hemmings.com',price:'ask'},carsbids:{n:'Cars & Bids',u:'carsandbids.com',price:'sold'},classiccars:{n:'ClassicCars.com',u:'classiccars.com',price:'ask'},autotrader:{n:'Autotrader',u:'autotrader.com',price:'ask'},cargurus:{n:'CarGurus',u:'cargurus.com',price:'ask'},
 pcgs:{n:'PCGS',u:'pcgs.com',price:'guide',access:'ask'},ngc:{n:'NGC',u:'ngccoin.com',price:'guide'},apmex:{n:'APMEX',u:'apmex.com',price:'ask'},jmbullion:{n:'JM Bullion',u:'jmbullion.com',price:'ask'},sdbullion:{n:'SD Bullion',u:'sdbullion.com',price:'ask'},greatcoll:{n:'GreatCollections',u:'greatcollections.com',price:'sold'},littleton:{n:'Littleton Coin',u:'littletoncoin.com',price:'ask'},stacks:{n:"Stack's Bowers",u:'stacksbowers.com',price:'sold'}};
for(const k in S)S[k]={k,access:'unchecked',gap:10,day:1000,origin:k,note:'',...S[k]};
const GAMES=['ebay','dkoldies','lukie','estar','jj','capn','retroplus','gameover','gamestop','osgv','mercari','heritage','pricecharting'];
const SINGLES=['ebay','trolltoad','coolstuff','cardkingdom','cardmarket','mercari','heritage','pwcc','goldin','pricecharting','tcgplayer'];
const FUNKO=['ebay','mercari','whatnot','stockx','toynk','entearth','hobbydb','pricecharting'];
const M={games:GAMES,hw:GAMES,
 pinball:['ebay','pinside','mrpinball','coinopetc','vintagehall','goldenwest','billiardsuper','retroarcadeus','gorilla','liveauc','heritage','maxsold','pinprices'],
 arcade:['ebay','klov','coinopetc','vintagehall','goldenwest','retroarcadeus','gorilla','liveauc','heritage','maxsold','invaluable'],
 a1up:['ebay','mercari','heritage'],
 handheld:['ebay','mercari','lukie','estar','heritage','liveauc','invaluable','pricecharting'],
 phones:['ebay','swappa','backmarket','gazelle','reebelo','amazonrn','mercari'],
 cars:['marketcheck','autodev','ebay','bat','classic','hemmings','carsbids','classiccars','autotrader','cargurus'],
 funko:FUNKO,funko_more:FUNKO,pokemon:SINGLES,
 sealed:['ebay','dacard','steelcity','miniature','trolltoad','coolstuff','starcity','cardmarket','heritage','pricecharting','tcgplayer'],
 magic:['ebay','cardkingdom','starcity','coolstuff','trolltoad','channelfb','abu','cardmarket','heritage','tcgplayer','scryfall'],
 tcg:['ebay','trolltoad','coolstuff','cardmarket','mercari','heritage','pwcc','pricecharting','tcgplayer'],
 lego:['ebay','bricklink','brickowl','lego','mercari','heritage','pricecharting'],lego_figs:['ebay','bricklink','brickowl','mercari'],
 coins:['ebay','apmex','jmbullion','sdbullion','littleton','greatcoll','heritage','stacks','pcgs','ngc']};
const NAMES={games:'Video games',hw:'Consoles and hardware',pinball:'Pinball',arcade:'Arcade',a1up:'Arcade1Up',handheld:'Handheld games',phones:'Phones',cars:'Cars',funko:'Funko Pop',funko_more:'Other Funko lines',pokemon:'Pokémon cards',sealed:'Pokémon and Magic sealed',magic:'Magic cards',tcg:'Other card games',lego:'LEGO sets',lego_figs:'LEGO minifigures',coins:'Coins'};
/* a site's prices may be averaged in: it shows real asks or sales, and its rules allow it */
const usable=s=>s.price!=='guide'&&(s.access==='api'||s.access==='page'||s.access==='ask'&&!!s.approved);
module.exports={S,M,NAMES,usable};
