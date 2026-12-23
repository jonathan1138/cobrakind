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
