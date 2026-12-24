"""The card games in the Other TCGs market (JD, Dec 23). cat = TCGplayer category id (tcgcsv.com).
facts: (label, TCGplayer extendedData field) shown on the card page; the first is the card's colour or element,
used to tint the drawn stand-in. col: the game's accent (never violet)."""
GAMES = [
 dict(slug='yugioh', cat=2, n='Yu-Gi-Oh!', col='#C08A2C', facts=[('Attribute', 'Attribute'), ('Card type', 'Card Type'), ('Monster type', 'MonsterType'), ('ATK', 'Attack'), ('DEF', 'Defense')]),
 dict(slug='lorcana', cat=71, n='Disney Lorcana', col='#2F6FB5', facts=[('Ink', 'InkType'), ('Card type', 'CardType'), ('Cost', 'Cost Ink'), ('Classification', 'Classification')]),
 dict(slug='onepiece', cat=68, n='One Piece Card Game', col='#C8382E', facts=[('Color', 'Color'), ('Card type', 'CardType'), ('Cost', 'Cost'), ('Power', 'Power')]),
 dict(slug='riftbound', cat=89, n='Riftbound', col='#2E8C9A', facts=[('Domain', 'Domain'), ('Card type', 'Card Type'), ('Energy', 'Energy Cost'), ('Might', 'Might')]),
 dict(slug='swu', cat=79, n='Star Wars: Unlimited', col='#3A6FA0', facts=[('Aspect', 'Aspect'), ('Card type', 'CardType'), ('Cost', 'Cost'), ('Arena', 'Arena Type')]),
 dict(slug='digimon', cat=63, n='Digimon Card Game', col='#2F86C4', facts=[('Color', 'Color'), ('Card type', 'CardType'), ('Level', 'LevelLv'), ('Play cost', 'PlayCost')]),
 dict(slug='fab', cat=62, n='Flesh and Blood', col='#A8322D', facts=[('Class', 'Class'), ('Card type', 'CardType'), ('Pitch', 'Pitch Value'), ('Cost', 'Cost')]),
 dict(slug='gundam', cat=86, n='Gundam Card Game', col='#3D6E9E', facts=[('Color', 'Color'), ('Card type', 'CardType'), ('Level', 'Level'), ('Cost', 'Cost')]),
 dict(slug='dbsfw', cat=80, n='Dragon Ball Super: Fusion World', col='#D9822B', facts=[('Color', 'Color'), ('Card type', 'CardType'), ('Cost', 'Cost'), ('Power', 'Power')]),
 dict(slug='unionarena', cat=81, n='Union Arena', col='#C0532E', facts=[('Series', 'SeriesName'), ('Card type', 'CardType'), ('Energy', 'RequiredEnergy'), ('BP', 'BattlePointBP')]),
 dict(slug='weiss', cat=20, n='Weiss Schwarz', col='#6D7A88', facts=[('Color', 'Color'), ('Card type', 'CardType'), ('Level', 'Level'), ('Cost', 'Cost')]),
 dict(slug='vanguard', cat=16, n='Cardfight!! Vanguard', col='#2E7A6A', facts=[('Nation', 'Nation'), ('Clan', 'Clan'), ('Grade', 'Grade'), ('Power', 'Power')]),
 dict(slug='fftcg', cat=24, n='Final Fantasy TCG', col='#4A7FB0', facts=[('Element', 'Element'), ('Card type', 'CardType'), ('Job', 'Job'), ('Cost', 'Cost')]),
 dict(slug='sorcery', cat=77, n='Sorcery: Contested Realm', col='#8A6A3A', facts=[('Element', 'Element'), ('Card type', 'CardType'), ('Cost', 'Cost'), ('Type line', 'Type Line')]),
 dict(slug='grandarchive', cat=74, n='Grand Archive', col='#3F7F8C', facts=[('Element', 'Element'), ('Card type', 'CardType'), ('Class', 'Class'), ('Level', 'Level')]),
 dict(slug='dbsm', cat=27, n='Dragon Ball Super: Masters', col='#D06A2A', facts=[('Color', 'Color'), ('Card type', 'CardType'), ('Character', 'Character'), ('Power', 'Power')]),
 dict(slug='swdestiny', cat=26, n='Star Wars: Destiny', col='#8C3A3A', facts=[('Color', 'Color'), ('Affiliation', 'Affiliation'), ('Card type', 'CardType'), ('Cost', 'Cost')]),
 dict(slug='metazoo', cat=66, n='MetaZoo', col='#5E8A3A', facts=[('Aura', 'AuraType'), ('Page type', 'PageType'), ('Tribe', 'Tribe'), ('LP', 'LP')]),
]
