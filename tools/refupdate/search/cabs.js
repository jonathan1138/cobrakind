// Arcade cabinets people really trade, picked by hand Dec 24 2026 (JD asked for more than the first 150). The app's own order holds many clones and boards that were
// never sold as a cabinet here. Ids in our arcade catalogue; no prices.
const L=`720 rampage tapper gauntleg spyhunt gauntlet btime dkong dkong3 dkongjr ddragon ddragon2 popeye punchout mario mpatrol mooncrst mk mk2 umk3 mk4 kinst
kinst2 stargate defender digdug sinistar joust jrpacman journey robotron astdelux bzone berzerk carnival centiped cclimber arkanoid asteroid mwalk
mikie milliped missile tempest baddudes bagman galaga zaxxon galaxian docastle dowild mspacman invaders tron mtrap mrdo narc nbajam nbajamte gaiden
simpsons smashtv skysoldr crusnwld crusnusa cyberbal cyberbal2p blitz99 tmnt frogger dlair trackfld outrun opwolf paperboy qbert 10yard bublbobl cadash
atompunk area51 a51site4 arctthnd offroad halleysc mvsc2 mvsc mshvsf matmania megazone xmvsf calspeed goldnaxe gorf gladiatr altbeast archrivl nibbler
klax knights kidniki tekken buckrog vcop wrestwar policetr dstlk daytona dassault devstors djboy dorunrun mslug svc aerofgt pbobble openice tmnt2
robocop tigeroad sf2 pacman term2 wwfwfest hotd 18wheelr alpinerd alpines cvs2 confmiss crusnexo cryptklr gunblade harley hotd2 hydrthnd indy500
lostwsga mslug4 offrthnd outr2 p911ud propcycl sf2049 sfrushrk sscope voyager chasehq2 cobrata crzytaxi crtaxihr daytona2 finfurl ghostsqu hotd3 hotd4
manxtt revx sscopex swtrilgy maxf_ng rangrmsn sshooter slyspy ikari silkworm starwars esb polepos polepos2 sharrier hangon aburner aburner2 shangon
toutrun mhavoc indytemp xmen mk3 llander marble bwidow gravitar spacduel gaunt2 xevious pengo timeplt elevator mappy bosco kungfum phoenix rtype
scramble tutankhm venture turbo nitedrvr sprint2 breakout sbrkout sprint4 sprint8 csprint ssprint harddriv racedriv chasehq warlords bnj omegrace qix
ripoff reactor shollow starcas armora spaceace dotron twotiger kick kickman timber domino wacko kroozr solarfox bubbles blaster joust2 sheriff radarscp
spnchout suprmrio gyruss pooyan scobra contraj scontra jackal rushatck hcastle aliens ssriders vendetta bucky lethalen ccastles foodf quantum cloak
irobot jedi roadrunn peterpak xybots toobin vindictr apb eprom stunrun pitfight primrage steeltal atetris rthunder rallyx nrallyx kingball superpac
pacland pacmania profpac tekken2a tekken3 timecris timecrs2 timecrs3 ptblank ridgerac souledgea soulclbr alpinr2b vf vf2 vr shinobi aliensyn congo
astrob startrek tacscan spacfury elim2 legend qbertqub mplanets krull mach3 usvsthem zookeep jungleh frontlin rastan othunder xenophob rmpgwt totcarn
wwfmania nbahangt blitz nbashowt sfrush gauntdl carnevil 1942 1943 gng ghouls commando bionicc ffight strider sf hbarrel karnov captaven pepper2
crossbow chiller deathrac gunfight seawolf seawolf2 boothill wow spacezap pong ladybug cavenger panic gunsmoke pow victroad ikari3 raiden raiden2 radm
radr gloc ddra gt3d gtfore01 gtg wcbowl capbowl mkartagp initd topskatr primevah xtrmhunt luckywld finallap cischeat otwalls solarq barrier warrior
wotw cchasm targ spectar timetrv maddog cliffhgr kbadlands thndrbld gwar twocrude galpanic dino avsp spidman superman batman jdredd hitice tbowl
quarterb hiimpact shimpact rimrockn punkshot snowbros toki tumblep`.split(/\s+/);
/* what sellers call it, where our catalogue name is longer or different */
const NAME={calspeed:'California Speed',sfrushrk:'San Francisco Rush The Rock',sfrush:'San Francisco Rush',mvsc:'Marvel vs Capcom',mvsc2:'Marvel vs Capcom 2',cvs2:'Capcom vs SNK 2',svc:'SVC Chaos',openice:'2 on 2 Open Ice Challenge',manxtt:'Manx TT',offroad:'Super Off Road',mslug:'Metal Slug',sf2:'Street Fighter II',kidniki:'Kid Niki',
 aerofgt:'Aero Fighters',term2:'Terminator 2',indy500:'Indy 500',lostwsga:'Lost World Jurassic Park',swtrilgy:'Star Wars Trilogy',tmnt2:'Turtles in Time',daytona2:'Daytona USA 2','18wheelr':'18 Wheeler',moonwlkr:'Moonwalker',bosco:'Bosconian',umk3:'Ultimate Mortal Kombat 3',tmnt:'Teenage Mutant Ninja Turtles',harley:'Harley Davidson LA Riders',robotron:'Robotron',ddragon2:'Double Dragon II',dstlk:'Darkstalkers',buckrog:'Buck Rogers',joust2:'Joust 2',apb:'APB','1943':'1943',ikari3:'Ikari III',snowbros:'Snow Bros',voyager:'Star Trek Voyager',cobrata:'Cobra The Arcade',wwfmania:'WWF Wrestlemania',spidman:'Spider-Man'};
module.exports=new Map(L.map(i=>[i,NAME[i]||'']));
