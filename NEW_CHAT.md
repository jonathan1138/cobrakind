# Cobrakind Classifieds: start here (new chat handoff, updated Dec 13 2026, night)

Paste this file into a new chat, or attach it. It covers where everything lives, how to work on it safely, the rules JD has settled on and what is still open.

`HANDOFF.md` in the repo is the full history: about 2,200 lines, one note per published version, newest at the bottom. Look there for why something is the way it is. Where its opening summary conflicts with this file, this file wins (for example the background is navy, not black; Collections is now Baskets; Sets are parked).

---

## 1. What it is

Cobrakind Classifieds (the app is still "Cobra Kind" / `cobrakind` in code and the repo) is JD's two-sided marketplace prototype, "Reddit for markets". Every item has its own market:
- **Wants (bids)** on the **left** in **marigold** (`--cobra #F5B82E`).
- **Haves (offers)** on the **right** in **cyan** (`--kind #67E8F9`).
- A Reviews mode, sides **Good Stuff** / **Not Great** (green / red).
- Members post wants and haves, message each other, make offers, counter, trade, agree a deal, meet up, pay, rate. **Cobrakind never takes or holds money.**

Live markets: retro and modern video games (about 64k games + 421 hardware markets), pinball (about 6,300), arcade machines (4,739, from MAME), cars and trucks, phones (9,808), Funko Pop + 14 other Funko lines, Pokémon cards (20,776), Magic (111,114 printings), Jobs, member-made markets (m/handle), and **Baskets**.

Everything is static with **no backend**. Prices, people, distances and history are sample data. Member data (posts, deals, trades, messages, baskets, watchlist) lives in the browser's localStorage.

JD (Milwaukee) works **phone-first**, mostly from his phone, sends screenshots, and expects every change **tested before it's published**.

## 2. Where things live

| What | Where |
|---|---|
| The app | `index.html`: one file of about 2 MB, all CSS (one `<style>`) and JS (one big `<script>`) inline, hash routing via `route()`. Phone breakpoint ≤760px |
| GitHub | `jonathan1138/cobrakind`, branch `main`. In a new chat add the repo with **push** access and clone it to `/home/claude/cobrakind` (tests assume that path) |
| Live artifact | https://claude.ai/artifact/VmUx6XrrUCBQYFwruAe5wX, title **Cobrakind Classifieds** |
| Artifact slug | `e8f5d546-b451-4ff9-9c31-1138eff5dc02` (owner-only, read mode `owner`) |
| Latest version | **1797540487-5f11**. Always confirm with `get_artifact` before publishing |
| GitHub Pages copy | jonathan1138.github.io (JD pushes index.html there himself) |
| Data | `data/*.json` (markets.json with price ticks `tk`, platforms + `data/p/<console>.json`, pinball, arcade, cars, phones, funko, pokemon, mtg, search), `data/geo/` map regions |
| Tests | `tools/check/` (err.py, err_light.py, jump.py, plus folders: `baskets/`, `chat/`, `trade/`, `l2sheet/`, `onboarding/`, `housekeeping/`). Test helper: `tools/check/l2sheet/harness.py` |

## 3. How to work: the procedure every change follows

1. **Start the server** each turn (it dies between turns):
   `(curl -s -o /dev/null localhost:8765 || (python3 -m http.server 8765 >/dev/null 2>&1 &))` from the repo, and `export CKROOT=/home/claude/cobrakind`.
2. **Edit** with small Python scripts that replace an exact anchor and **assert the count** (usually 1). Watch indentation in anchors. New CSS goes just before the only `</style>`, in a named, commented block (`/* … (JD, Dec 13): why */`).
3. **Syntax check:**
   `python3 -c "import re;s=open('index.html').read();open('/tmp/big.js','w').write(max(re.findall(r'<script>(.*?)</script>',s,re.S),key=len))"; node --check /tmp/big.js`
4. **Error sweeps**, both must print `ERR []` (slow; give the shell call a 600000 ms timeout):
   `timeout 590 python3 tools/check/err.py` and `timeout 590 python3 tools/check/err_light.py`
5. **No-jump check**, must print **48**: `timeout 580 python3 tools/check/jump.py | grep -ci "diffs: none"`
6. **Run the tests for what you touched** (list in section 9) and **look at it**: Playwright, Chrome at `/usr/bin/google-chrome`, through the harness:
   `from harness import *` → `ctx,pg,errs=page(browser, phone, light, extra_init)`; then `pg.goto(BASE+'#route')`. BASE is `http://ck.test/index.html`, served from CKROOT by the harness (no server needed). Phone = 390×844 with touch. The harness sets `ck-onb='skip'` (skips the Getting started wizard) unless extra_init mentions `ck-onb`.
   - Measure with `getBoundingClientRect`; don't eyeball.
   - App functions aren't global: drive it with `location.hash`, clicks and localStorage (`ck-colls`, `ck-posts`, …).
   - Real touch drags: CDP `Input.dispatchTouchEvent` with 16ms steps. Don't start a synthetic swipe within 44px of the left edge (that's swipe-back).
7. **Publish** with `publish_files`: slug above, `base_version` = live version, files `[{"as":"index.html","path":"/home/claude/cobrakind/index.html"}]`, short label.
8. **Record it:**
   - `sed -i 's/^  - Latest version:.*/  - Latest version: <v>/' HANDOFF.md`, append a `## <what> (<v>)` note to HANDOFF.md, and update the version in this file.
   - `git add -A && git commit` with the session's attribution line, then `git -c push.negotiate=true push -q origin HEAD`.
9. **Reply to JD briefly**, in plain words: what changed, what to try.

## 4. Design rules (settled; don't undo them without asking)

**Look**
- Sleek glass, **minimal first**. Solve with styling and placement before adding elements.
- Small fonts, app-standard colours, **no standout borders**, **no layout jumps** (nothing moves when switching tabs, opening, loading).
- **No bold in lists** (rows of games, makers, holdings…); section and group headers stay bold.

**Colours**
- Navy ink `--pg #0E1524` is the base. **Never violet.**
- Markets: marigold / cyan. Reviews: green / red. Stars yellow. Prices plain.
- **Deal actions use the muted colours**: `--mbuy` (green), `--msell` (red), `--mtrd` (trade), with dark text `#0B0A08`. Fixed marigold accent is `--ckm` (#F5B82E dark, #EF9753 light).
- **Light mode** is a page-level `filter:invert(1) hue-rotate(180deg)`. So colours are written **pre-flip**, and light-only tweaks go under `html[data-theme=light]`. Photos, art and maps are flipped back. Light page is grey `#EBECEF` with white tappables (after Reddit).

**Type and sizes**
- Inter and Space Grotesk; type tokens `--t-xs … --t-h1`.
- **Buttons are 38px** (STANDARD SIZES block, `:is(…,#zzstd×3)` selectors), 13px/600, pill ends.

**Platform limits**
- Native `confirm()` / `prompt()` are blocked in the artifact. Use **`ckAsk({title, body, list, ok, no, input, danger})`** (returns a promise).
- No outside hosts from inside the artifact (fonts.googleapis etc. fail in tests; that's expected).

**Deals and chat (JD rules)**
- Nothing is bought in one tap: Request to buy / Offer to sell / Offer a trade.
- A deal exists only when both sides confirm. No suggested meeting places or times.
- **The message list shows only what the two people wrote.** Everything workflow (offers, counters, trades, deal steps) lives in the **guidance box** (`flowOf` / `flowHTML`).
- Every line says who buys and who sells ("you buy at $27", "Selling to Ana for $150").
- Three counters each, then yes or no; offers lapse after 48h.
- Deal step 1 text: "Agree in chat with the seller / buyer / <name> on where to meet up to trade, then mark it arranged."

**Licensing and pictures**
- No real box art or logos except in the "real picture" modes (admin images page).
- Keep the VectorStock logo source out of the repo.

## 5. Baskets (the area worked on most recently)

**Model (Dec 13)**
- **All my stuff** (`id 'mystuff'`, `all:1`): every member has it by default and it always holds everything they own. The wizard fills it, buying adds to it, selling or trading takes out of it, deleting removes it. Functions: `myStuff()`, `stuffLive()`, `stuffAdd(ref,o)`, `stuffSync()` (on load), `stuffRemove(ref)`, `takeOutEverywhere(ref,how,skip)`. Items: `{ref,cond,note,photos,added,sold?,paid?,from?,ask?,pub?}`.
- Other baskets: `st.colls` (localStorage `ck-colls`), `side` 'have' or 'want' (a want basket is a **wish list**). Copy or move between baskets: `bkCopyMove(src,done,pre)`.
- **Staged or Live**: every basket is Staged (private, the workbench; optionally "Show on my profile" in settings = `vis 'show'`) or Live (`vis 'sale'` / `'want'`). One tap each way.
  - `openGoLive(mc,c,cc,done)`: the review sheet. How it goes out: **Each piece** (its own listing in its own market) or **One lot** (only when everything is in one market, `bkMkts`; defaults to lot at 5+ pieces). Price chips (My prices / Fair value / 5% / 10% under; wants 10% / 20%). Lists every item, market and price, the total; the button says what happens ("Post 6 listings", "Post the lot, $720").
  - **An item can be live in one place at a time**: `bkLiveElsewhere` warns and offers "Pull back <other basket>"; Post is disabled until then.
  - `bkPullBack` → `bkPull`: back to staged (`sale.prev`), prices and photos kept, deals under way carry on.
  - Data: `sale.mode` 'pieces' | 'lot' (`bkMode`, legacy = lot), `sale.pieces`, `sale.ask` (lot price), `sale.lotName` (`lotAuto`: "Lot of Atari 2600 games"), `sale.off`, `sale.prev`.
- **Lots in markets**: a lot = a live basket sold or wanted as one, all in one market (`bkIsLot`). `marketLots(mkt,refOk)` + `lotCard`. Console pages (`viewPlatform`) have a **Featured lots** horizontal scroll and a **Lots** tab (`#p-<key>-lots`). Sample lots `l1`–`l4` in `COMMC` (three Atari 2600, one NES).
- **Basket pieces are listings**: `bkPKey(c,k)` = `bk<id>x<k>`, `bkBuildIdx` / `bkIdxP()` (cleared by `saveColls`), `bkPostEntry`, `POSTREG`. Private (staged) pieces are private listings; `bkPubSheet` makes one piece public on its own.

**Pages**
- **Baskets tab** (`viewCollections`, Dec 13 night): only your own things. Collection header (＋ Add to collection) over the All my stuff card (value, month change, sparkline, Sell some), Selling (＋ New For Sale Lot), Wishlists (＋ New Wishlist; one word everywhere), rows `bkRow2` with a Staged / Live chip (empty ones say Add items), lines to From people you follow (`#baskets-following`) and Basket done deals (`#baskets-done`), and a "Shopping for a lot?" card. Browsing other people's baskets moved out: lots to each market's **Lots tab**, showcases to member pages.
- **Lots in markets**: every market page has a Lots tab (`mpLots`, `mpLotsTab`, `lotRow`); item pages show "Also in N lots" under the board and an In N lots strip (`itemLots`); member pages have a Lots tab (live lots + showcases).
- **Basket page, yours** (`viewColl`, `PFPAGE`): a portfolio. Crumb "Baskets / name"; band `.pfb` with total, change, sparkline (`pfSpark`, ranges `PFR`, simulated history `pfWalk`/`pfAt`/`pfChg`), what you paid / gain, the **Staged/Live bar** (`.pflive`), lot price panel when live as a lot (`.pfsale`), action icons (Add, Copy or move, Photos, Board, Share), gear → settings card `#pfset` (× close, rename, Show on my profile, stock photos, photos, delete). Holdings `.pfh` on the same L2 pull-up sheet as item boards (`lfMeasure` picks `.pfw>.pfh`), Sort by, Gaining / Falling chips, rows `.pfr` with swipe actions (`pfSwipe`) and a ⋯ menu (phone action sheet `pfMenu`).
- **Basket page, someone else's**: the `.bkx-shelf` page, laid out like a listing (`.ppw`): photos, header, About this basket, In this basket (item cards), Posted by, Board. No ratings on baskets or board posts.
- Archived is called **Done Deals** on Blotter, Deals, Listings and Baskets (Messages keeps Archived).
- **Getting started wizard** (`viewStart`): Account → Interests (every market, in the Markets page's tabs) → All my stuff → Done. `onbDone`.
- **Sets are parked** (`SETS_ON=false`): routes redirect to #baskets. JD's thinking: a set is just a filter over a market (a year of Topps, a Funko series); later maybe "make a basket from this filter, tick what I have, show what I need".

## 6. Map of the rest of the code

- **Routing**: `route()` fires `ck:routed`; `NAV.h`; `stack`, `prevHash()`, `goBack()`, `backTo(h)`; edge-swipe back (`freeze`, `underlay`, `SNAP` keeps 8 pages, `INNER` lists restored by `restoreInner`); in-page stops `ckStop`.
- **Item pages**: `itemPage(o)`; each market supplies `fooMarket` / `fooRatings` / `fooBand`; L2 board `.book`, `l2card()`; mode switch `.modesw`.
- **L2 sheet / LF** (pull-up card used by item boards, market page panels and basket holdings): `lfMeasure`, `lfApply`, `LF.S`, `.mppin` + `--mpcut`; pulling down at the top lowers it (`lfScroller`). Map list card moves by transform (`cardTo`); `sheetDrag` is rAF.
- **Market pages** (every market): "MARKET PAGE" block (`MPCFG`, `mpMount`, `mpData`): tabs Activity / Top 100 / Trends / Reviews; hero with Market / Explore row, title, picture (`tvScene`, `pinSvg`, `arcScene`, `phoneScene`, `figScene`, `cardScene`) and Join market (`addJoinBtn`). Hero = two halves at every width (`heroFix`, block "MARKET HERO, one layout"): 60% title, intro, Join (30px) on the half's right edge; 40% the picture, scaled down to phones. Check with `tools/check/hero_sweep.py [light]`.
- **Header**: ☰ (marigold / cyan lines), wordmark, **market picker** (`#mkpw/#mkp/#mkpm`, `mkpCurrent`, recently visited `ck.rmk`).
- **Messages and the guidance box**: `viewMessages(id,soft)`; `flowOf(th)` decides the step (Offer · Agree · Handoff · Paid/Swapped · Done), `flowHTML`, History (`flowHist`), `?` (`flowSheet`); `chatPrice` catches prices named in chat; `simReply` simulates the other side; phone room layout `--roomh`.
- **Tickets**: request sheet `openContact` with the cash / trade switch `kindSw` / `kindSwap`; price ticks `tickOf` (from `markets.json` `tk`). Post sheet `openPost`; `mpPostHere(h,side,fallback)` opens it from anywhere.
- **Trades**: `st.trades` (`ck-trades`), `openTrade` / `trBuilder`, `trAnswer`, `trSeed`, `viewTrade`.
- **Deals**: `createDeal`, `dealSettle` (pending → sold, listings leave the market), `cancelDeal`, deal page `#deal-<id>`.
- **Search filters**: `openFacet` with Select all / Unselect all; `setLists` opens A–Z groups on desktop; `scrollHints()` adds ‹ › to tab rows.
- **Maps**: Leaflet (`lib/`), `openMap`, provider-ready via `window.CK_MAP`.
- **Images**: admin `#admin-images`, Generic / Drawn / Real per market; real pictures load from `window.CK_IMG.base` (hosting not set up yet).

## 7. Gotchas

- Never put `</script>` in a JS comment. Many short names are taken (`card`, `home`, `PH`, `lk`…): grep before declaring.
- `.w` is the page-wrapper class (and `.s`-like one-letter classes are risky): don't use them as modifier classes.
- CSS is layered with high-specificity overrides (`html body #app …!important`, `:is(…,#zzmw#zzmw#zzmw)`). Check the computed style, and beat it with one more id in `:is()` if needed.
- Always `export CKROOT=/home/claude/cobrakind` (the harness default is now that path too), or an old build is served.
- The local server and long Playwright runs die; restart the server, and give long checks a big timeout or run them in the background and wait.
- Masks on scrolling rows break taps in iPhone Safari; use overlay fades. `content-visibility:auto` left holdings rows blank in iPhone Safari (Dec 14): don't use it. Message box must be 16px on phones (iOS zoom).
- Edit anchors drift: if a replace finds 0 matches, re-grep and re-anchor; never loosen the assertion.

## 8. Open items

**Baskets / lots (next steps JD asked about)**
1. Done Dec 13 night: Lots tab on every market page, In N lots on item pages. Still open: Featured lots strip on the Activity tab?
3. Blotter vs Baskets: proposed rule "Baskets manages groups, the Blotter shows every single order", with a small "from <basket>" tag on Blotter rows. Not built.
4. Live health on a basket (views, watchers, offers), automatic upkeep (piece sells → lot price drops), wish-list matches in Needs you; later scheduled go-live. Proposed, not built.
5. JD said the portfolio page "needs testing more"; he hasn't come back on the Staged/Live build yet.

**Waiting on JD**
6. Top 100 weekly moves are simulated (seeded random). Offered to make them real (store weekly ranks, or recompute from dated reviews); no answer yet.
7. Older: light-mode grey #D9DAE0 idea, share sheet icons, Top 100 famous-title weighting, hiding the top app bar in phone chats.
8. ACCOUNT_FOR_LATER.md: sources blocked on licences / keys (OPDB token, IGDB/Twitch keys, Funko permission).

**Infrastructure**
9. **Stage 2 backend (parked)**: Supabase recommended; JD leans to his own DigitalOcean droplet (FastAPI + Postgres at api.cobrakind.com), kept off the trading relay VPS. Sign-in email first, then Google / Apple. Public: posts, ratings, markets. Private: messages, deals. The bad-language check must also run on the server.
10. **Image hosting**: the image zips were sent to JD (Dec 9, plus arcade Dec 10). Upload to a DigitalOcean Spaces bucket + CDN, then set `CK_IMG.base`.
11. **Maps on the real domain**: pick a provider (MapTiler / Mapbox / Stadia), add `CK_MAP` with a key.
12. Data licence checks before launch: Funko data (hobbyDB), phones (GSMArena-derived GPL repo).
13. Member-market items aren't in the main Search yet.

## 9. Tests worth knowing (all under `tools/check/`)

- Core: `err.py`, `err_light.py`, `jump.py` (48). Market heroes: `hero_sweep.py [light]` (0 fails).
- Baskets: `baskets/settings_scroll.py` (settings card scrolls, docks after), `baskets/stage_live.py` (Staged/Live, review sheet, one place at a time, lots, Baskets tab), `portfolio.py`, `portfolio_sheet.py` (real CDP touches), `all_my_stuff.py`, `private.py`, `pieces.py`, `new_look.py`. Args: `[light] [desktop]`; screenshots go to `/tmp/ks/` (create it).
- Chat / deals: `chat/flow_shots.py`, `flow_actions.py`, `counter_cap.py`, `offer_expiry.py`, `tick_counter.py`, `listing_gone.py`, `deal_done.py`, `room_layout.py`, `keyboard.py`.
- Trades: `trade/trade_flow.py`, `trade_more.py`, `ticket_switch.py`, `muted_colours.py`, `trade_takes_out.py`.
- Sheets and back: `l2sheet/pull_down.py`, `swipe_test.py`, `back_frames.py`, `back_stop.py`, `scroll_perf.py`; `map_card.py`, `sheet_drag.py`, `facet_selectall.py`, `search_basket.py`, `onboarding/wizard.py`, `hero_gap.py`.

## 10. Recent run of work (newest first)

**Dec 14**
- Initials from first and last word (`iniOf`, `myIni`); Collection header; Wishlist one word; basket board folds; add sheet suggestions folded at the bottom. JD: a major basket revamp is next.

**Dec 13**
- Night: Baskets tab is yours only; Lots tab on every market page; In N lots on item pages; member Lots tab; Done Deals; market hero Join under the intro, right-aligned to the title.
- Market hero title and picture centred at every width; tab title "Cobrakind Classifieds"; meet-up wording on deals.
- Staged / Live baskets, Go live review sheet, Pull back, Selling and Wish lists sections, Featured lots and Lots tab on console markets.
- Sets parked; basket crumb "Baskets / name".
- Explore strip fits on desktop; A–Z lists open on desktop; Select all / Unselect all in search filter sheets.
- Basket portfolio page (band, sparkline, holdings sheet, swipe, ⋯ sheet, settings card); drag cards sweep (map card by transform, rAF sheet drag).
- All my stuff, Getting started wizard, basket button beside watchlist stars, Copy or move.
- Deals: who buys / who sells in every line, finished deals say so, counter cap and expiry, chat price mismatch, price ticks per market, items leave the market when sold.

**Dec 12**
- Basket pieces are listings; private (staged) listings; the guidance box owns the chat workflow; one ticket for cash or trade; muted deal colours; phone chat layout; keyboard fix.

**Dec 11**
- Market page on every market; drawn hero scenes; standard 38px buttons; Join market everywhere; back keeps your place inside lists; trades.

- JD's iPhone has Reduce Motion on: page and card movement ignores it (never gate slides/glides on prefers-reduced-motion).
