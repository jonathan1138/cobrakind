# Reference prices

Every item in every market has a price worked out from catalog facts by one module, `ref.js`. Finished Cobra Kind deals take over as they add up.

| File | What it is |
|---|---|
| `ref.js` | The formulas, one block per market with its facts listed above it; the category factors (`ADJ`); the blend; the label words |
| `anchors.txt` | 300+ well-known items with a usual selling range and where the range comes from. The formulas were tuned by hand against these |
| `catalog.js` | Reads every catalog and turns each item into facts (Node) |
| `build.js` | Writes `data/ref/<market>.json`, one price per item, `source: "estimate"`. `--cards` also makes the card switch |
| `cards.js` | The card switch (below) |
| `anchors.js` | How close the bare formulas come to the anchors: `node tools/price/anchors.js [market]` |
| `check.js` | The private check against a CSV, by category only |
| `wire.py` | Adds all of it to `index.html` (after otcg, funko and lego) |
| `tests/formula.js`, `tests/app.py` | Module and stored files; the wired app |

**In the app** the same module runs on the item's own facts, so nothing extra is downloaded. `data/ref/` is the stored copy for the server and
the checks; `tests/app.py` fails if the two differ. Prices are for each market's base condition; the market's own condition table does the rest.

Base conditions: games loose · hardware loose, tested · pinball excellent · arcade working · handhelds loose, working · phones good · cars excellent
(older) or 30k to 60k miles · Funko near-mint box · cards near mint · sealed factory sealed · LEGO sets new, sealed · minifigures new.

## Order of prices
1. a hand-set price: the middle of the item's range in `anchors.txt`, else the app's own table of famous items (AFAME, HFAME, LGFAME...)
2. the formula x the category factors in `ADJ`
3. blended with sales: `w = n / (n + 5)`, `price = w x median sale + (1 - w) x estimate`. 0 sales = estimate, 5 = half, 20 = 80%

The item page says **Estimate**, **Based on N Cobra Kind sales**, or (cards, until the switch) **TCGplayer price**.

## Sales
`refTrades()` in `index.html` is the only place that supplies them. Today it reads the finished deals on the device. With a server, fill the same
map from the site's completed trades: `page|condition label` → list of prices, e.g. `lgs-10179-1|New, sealed`. Exact item, edition and condition
only; trades of goods for goods and cancelled deals never count. Decide then how old a sale may be and how to catch fake ones.

## The card switch
Magic, other card games and sealed products still show TCGplayer's price from the data files (Magic's come through Scryfall, which says it uses
TCGplayer's market price: scryfall.com/docs/faqs/where-do-scryfall-prices-come-from-7). `node tools/price/build.js --cards` after wiring replaces
every one of those numbers in the data files with ours, and changes the labels, notes and rows. Bump CKDV with it. Undo with git checkout.
The old prices stay in the public repo's history.
Pokémon single cards never used TCGplayer prices.

**Not tuned on TCGplayer.** Their API terms (help.tcgplayer.com, "Restricted Activities") bar derivative works of their content, mixing their
prices with others, getting them from third parties, and competing products. Whether that binds data read from tcgcsv is a lawyer's question, so
the card formulas use facts and anchors only. `check.js <market> --raw` compares them; it changes nothing.

## Adjusting
Private check: `node tools/price/check.js games ~/private/pc.csv --price loose-price`. It prints categories, never items. Put a round factor in
`ADJ` in `ref.js`, run `build.js` and the tests. Never add an anchor from a price guide. The CSV stays out of this public repo.

eBay: sold prices come only from its Marketplace Insights API (last 90 days), a Limited Release open to developers eBay approves. Not used.

## Coins
`F.coins` is ready (metal, fine ounces, face, number struck, year) and has 14 anchors; there is no coin catalog yet. `SPOT` is the 22 Dec 2026 level: use a live feed.
