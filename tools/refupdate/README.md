# Monthly ref price update

Each month the busiest items of every market are looked up on 3 to 5 outside sites; the average is stamped as the ref price.
Order of prices in the app: Cobra Kind sales (blended in), else the listing average, else a hand-set price, else the formula.

| File | What it does |
|---|---|
| `sites.js` | Every known site per market: asks, sales or guide; what its rules allow; how fast we may go; who feeds it |
| `engine.js` | The rules, no network: clean listings, score sites, pick sites, average |
| `connectors.js` | eBay's Browse API (off: see below); hand-filled CSV; `polite` (robots.txt, our own name, stop at the first refusal) for sites added later |
| `run.js` | `plan`, `score`, `run`, `approve`, `status`. Stops and carries on by itself |
| `admin.js` | Admin console > Ref prices (wired in by tools/price/wire.py) |

**Prices by web search: `search/`** (Dec 24, built, not yet run with a real login). Looks an item up through a search service instead of
visiting each site. `node tools/refupdate/search/run.js` lists the commands; `search/tests/test.js` needs no network.

| File | What it does |
|---|---|
| `search/ident.js` | What to search for each item, whether a title is that item (system, edition, longer names, parts, copies), used / with box / new, the average |
| `search/services.js` | DataForSEO (Google Shopping, then ordinary results when under 3 prices came back) and Brave (own index). Keys stay in `~/.cobrakind/search.json` |
| `search/run.js` | `setup`, `test` (200 items), `plan`, `run --budget`, `report`, `publish`, `clean`, `drop <store>`, `halt`, `resume` |

- Google Shopping has no used/new field: it is read from the title, tags and store, else from the item's age. The report counts those guesses.
- Kept per listing: title, price, condition, store, date. `publish` writes averages only and deletes the listings.
- Never used: Pinside, TCGplayer, price guides. The report shows every market with and without eBay, and without all stores that want a yes first.
- One store is one voice in the average. Under 3 prices is "weak" and is not published. Shipping is left out. These are asking prices.
- DataForSEO's terms (June 12, 2026): derived numbers may be shown to users, raw results may not be passed on, section 7.2 makes us cover its
  costs if our use breaks a search engine's terms. A lawyer should read that before a full run. A complaint comes in: `run.js halt`.

**Arcade.** 398 cabinets people really trade are in the `best` run (`search/cabs.js`, with the names sellers use). Dec 24: asking prices for 166 of them were read by hand
from six dealers; the raw list stays in `state/arcade/seen.txt` (git-ignored). Dealers ask about twice our estimates, and our estimates for cabinets from about 1994 on are far too low
($90-$540 against $1,400-$6,000): correct the arcade formula when the search results are in. Next month's reading of dealer sites needs their terms checked first.

**Cards: `cards/run.js`** (tested with a real key Dec 24: Magic 100%, Pokémon 99%, other games 79-100%, sealed products 80%. Full run waits for the subscription). Licensed prices from JustTCG: 15 of our
20 card games and sealed products, 262,339 cards, about 2,750 requests, so three days on Starter ($19 a month). Not offered there: Weiss Schwarz, Vanguard, Final Fantasy, Star Wars Destiny, MetaZoo; they keep our estimate.
- All but Pokémon go by TCGplayer number. Magic's are in `cards/mtg_ids.json` (105,306 of 111,114 cards; the rest are mostly art cards, helpers and tokens). When new sets are added,
  rebuild it with `cards/mtg_ids.py` from Scryfall's free Default Cards file (ids only, no prices taken).
- Pokémon goes by set, card number and name: 175 of 177 sets match. Names that differ are in `NAMES`; `report.json` lists what did not match.
- A batch request must not carry a `condition` filter: with one, no sealed product comes back.
- Paid plans may show and store the prices. The right to stored prices ends with the subscription: `run.js remove` takes every one of them out (they are marked `j:1`).
- The free plan is private use only: `run` and `publish` refuse it.
- `publish` writes `data/ref/cards.json`, which is git-ignored: this repo is public and their terms bar publishing the data as a dataset. The app must get
  one card's price at a time from the server, not download the file. That part is not built.

**Which items.** Top 500 of a market every month, the next 2,500 once a quarter, the rest keep the formula. "Busiest" = `data/ref/activity.json`
({market:[ids]}) once the site has traffic; until then well-known items first, then dearest.

**Site score, 0-100**, on the 40 busiest items: agreement with the other sites 45, coverage 25, fresh listings 20, depth 10. A site never judges
itself, sites fed by the same source are one voice, real sales count double, and each month is smoothed with the last. Valid = 8+ shared items,
typically within 25% of the others, score 50+. With fewer than 3 independent sites nobody can be judged ("unproven"); those are still used.

**An item's price.** Wrong editions, parts, repros and doubles are dropped, then prices beyond half or double the middle. Each site settles on its own
middle price; sites are averaged by score. Needs 2 sites, or 3 listings on one. A move over 40% waits for approval. Averages older than 200 days lapse.

**Adding a site.** Read its robots.txt and terms (or get its OK), record that in `sites.js` with the date, write one function in `connectors.js`.
For an 'ask' site add `approved:'date, who'`. Nothing marked 'unchecked' or 'no' is ever contacted. No proxies, no getting round a block.

**Where permission stands (Dec 23).** docs/SITE_PERMISSIONS.md. eBay's connector is written but stays off: its license bars price modelling and
competing marketplaces. robots.txt alone is not enough: two stores allow crawling there and forbid it in their terms.

**By hand.** `state/import/<market>.csv`: `site,item,title,price,cond,date`. Item = the id in the page address (pinball editions: `6841~Premium`).

**Server.** Nightly: `15 3 * * * cd /srv/cobrakind && node tools/refupdate/run.js run all`; monthly: `run.js score all`. eBay keys in EBAY_ID and
EBAY_SECRET. For the admin buttons set `window.CK_API` and add POST /admin/ref/run and /admin/ref/approve behind an admin sign-in.
`state/` (raw listings) is not in this public repo; `data/ref/live.json` and `status.json` are public.
