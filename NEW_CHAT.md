# Cobrakind Classifieds: start here (new chat handoff, updated Dec 18 2026, evening)

Paste this file into a new chat, or attach it. It covers where everything lives, how to work on it safely, the rules JD has settled on, and what is still open.

`IMAGES.md` in the repo lists every picture we have: sources, licences, counts, where the files are and how to host them.

`HANDOFF.md` in the repo is the full history: about 3,100 lines, one note per published version, newest at the bottom. Look there for *why* something is the way it is. Where it conflicts with this file, this file wins.

---

## 1. What it is

Cobrakind Classifieds (still "Cobra Kind" / `cobrakind` in code and the repo) is JD's two-sided marketplace prototype, "Reddit for markets". Every item has its own market:
- **Wants (bids)** on the **left** in **marigold** (`--buy #F5B82E`).
- **Sellers (offers)** on the **right** in **cyan** (`--sell #67E8F9`). These are the board's colours everywhere since Dec 16.
- **Reviews** mode: buttons Good Stuff / Ugh, board headings "Positive N" / "N Negative" (green / rose).
- Members post wants and sells, message each other, make offers, counter, trade, agree a deal, meet up, pay, rate. **Cobrakind never takes or holds money.**

**Live markets**
- Retro and modern video games: about 64k games, plus hardware markets.
- Pinball: about 6,300 machines.
- Arcade machines: **4,985**. These come from MAME, plus 45 games from Wikipedia's list that aren't in MAME, plus 194 adult ("Mature") games.
- Cars and trucks; phones (9,808).
- Funko Pop, plus 14 other Funko lines.
- **Pokémon**: 20,776 cards in 177 sets, plus **2,992 sealed products** and a complete-set market for every set.
- **Magic**: 1,008 sets, plus **3,858 sealed products**.
- Jobs, member-made markets (m/handle) and **Baskets**.

**How it's built**
- Everything is static with **no backend**. Prices, people, distances and history are sample data. The exceptions are names, contents and market prices of sealed products, which come from TCGplayer's catalog via tcgcsv.com.
- Member data (posts, deals, trades, messages, baskets, watchlist) lives in localStorage.

**How JD works**
- **Phone-first.** iPhone Air, inside the Claude app's artifact viewer, mostly light mode, with **Reduce Motion ON**.
- He sends screenshots and screen recordings, and expects every change tested before it goes live.

## 2. Where things live

| What | Where |
|---|---|
| The app | `index.html`, one file of about 2.4 MB. All CSS is inline in one `<style>` and all JS in one big `<script>`. Hash routing via `route()`. Phone breakpoint ≤760px (`SHMQ=matchMedia('(max-width:760px)')`, `sheetsOn()`) |
| GitHub | `jonathan1138/cobrakind`, branch `main`. In a new chat, add the repo with **push** access and clone it to `/home/claude/cobrakind` (tests assume that path) |
| Live artifact | https://claude.ai/artifact/VmUx6XrrUCBQYFwruAe5wX, title **Cobrakind Classifieds** |
| Artifact slug | `e8f5d546-b451-4ff9-9c31-1138eff5dc02` (read mode `owner`) |
| Latest version | **1797818596-2fa6**. Always confirm with `get_artifact` before publishing |
| GitHub Pages copy | jonathan1138.github.io (JD pushes index.html there himself) |
| Data | `data/*.json`: markets (price ticks `tk`), platforms + `data/p/<console>.json`, pinball, `arcade.json`, cars, phones, funko, `pokemon.json`, `pokemon_sealed.json`, `mtg/` (sets, names, chunks), `mtg_sealed.json`, search. Map regions in `data/geo/` |
| Build scripts | `tools/arcade/` (MAME → arcade.json; see its README), `tools/tcg/` (Pokémon, Magic, sealed products), `tools/mock/` (all mockups), `tools/perf/` (cssbucket, deadcss, deadjs, bench), `tools/bench/` (Dec 18 speed pass) |
| Tests | `tools/check/` (section 9). Helper: `tools/check/l2sheet/harness.py` |

## 3. How to work: the procedure every change follows

1. **Start the server** each turn (it dies between turns), from the repo:
   `export CKROOT=/home/claude/cobrakind; (curl -s -o /dev/null localhost:8765 || (python3 -m http.server 8765 >/dev/null 2>&1 &))`
   - err.py and err_light.py need it; the harness checks don't.
   - If a check prints `ERR_CONNECTION_REFUSED`, restart the server and run it again.
2. **Edit** with small Python scripts that replace an exact anchor and **assert the count** (usually 1).
   - New CSS goes just before the last `</style>`, in a commented block (`/* (JD, Dec 18) why */`).
   - Write new rules with an id, class or tag on the rightmost part (see section 7, speed).
3. **Syntax check:**
   `python3 -c "import re;s=open('index.html').read();open('/tmp/big.js','w').write(max(re.findall(r'<script>(.*?)</script>',s,re.S),key=len))"; node --check /tmp/big.js`
4. **Checks, limited to what you touched.** JD's rule: "have checks and limit checks so return isn't long"; small CSS changes get only the related checks.
   - Always run `err.py` and `err_light.py`; each must print `ERR []`.
   - Then the checks for the area (section 9).
   - For long runs, put a list in a shell script, run it with nohup in the background and poll for DONE.
   - **Never break swiping.** Run `dec16/swipeback.py` and `push.py` after anything that touches page structure or routing.
5. **Look at it.** Use Playwright with Chrome at `/usr/bin/google-chrome`, through the harness:
   - `from harness import *` → `ctx,pg,errs=page(browser, phone, light, extra_init)`, then `pg.goto(BASE+'#route')`.
   - Phone is 390×844 with touch; desktop is usually `set_viewport_size({'width':1280,'height':900})`.
   - Screenshot both themes, and phone plus desktop where it matters.
   - App functions and `st` are **not** reachable from `pg.evaluate`. Drive the app with `location.hash`, clicks and localStorage.
   - `.brquick a` matching: compare the `<b>` text, not `textContent.includes` (small lines like "Consoles since 1972" match too).
6. **Mock first when asked.** Inject CSS/JS into the real page (pattern: `tools/mock/top100.py`), send screenshots, and wait for the greenlight.
7. **Publish** with `publish_files`:
   - slug as above, `base_version` = the live version;
   - files `[{"as":"index.html","path":"/home/claude/cobrakind/index.html"}]`, plus any data file (`"as":"data/xxx.json"`);
   - a short label.
   - Tell JD you "updated the artifact", never "published".
8. **Record it:**
   - `sed -i -E 's/^  - Latest version:.*/  - Latest version: <v>/' HANDOFF.md`, and append a dated `### …` note to HANDOFF.md.
   - `sed -i -E 's/\*\*1797[0-9]+-[0-9a-f]+\*\*/**<v>**/' NEW_CHAT.md`.
   - `git add -A && git commit -qm "…" && git -c push.negotiate=true push -q origin HEAD`. GitHub sometimes returns 503; wait and push again.
9. **Reply to JD briefly**, in plain words: what changed and what to try. Offer one next step.

**Network.** Allowed: GitHub, raw.githubusercontent, en.wikipedia.org (raw wiki pages) and tcgcsv.com (JD allowed it Dec 18). Blocked: fonts.googleapis and accounts.google (proxy messages in test output are expected), and the Playwright CDN (no WebKit, so Safari bugs can't be reproduced here).

## 4. Design rules (settled; don't undo them without asking)

**Look**
- Sleek glass, **minimal first**. Solve with styling and placement before adding elements.
- Small fonts, app-standard colours, **no standout borders**, **no layout jumps**.
- **No scroll bars anywhere. No price text over pictures. Never violet.**
- **No bold in lists**; section and group headers stay bold.

**Colours and themes**
- Navy page `--pg #0E1524`; risen cards are `#18223a` in dark and white in light.
- **Light mode is the dark theme inverted** (`filter:invert(1) hue-rotate(180deg)` on the page), so **CSS is written in dark values**.
  - To keep an element's true colours in light mode (ribbons, the Explore switch, sealed box drawings), re-invert it with `filter:invert(1) hue-rotate(180deg)`.
  - Light-only tweaks go under `html[data-theme=light]`.
- Deal action fills: `--mbuy` / `--msell` (marigold / cyan mixes) and `--mtrd` (slate) for trades. Green / rose (`--up/--dn`) for trades given/got and for reviews.

**Type and sizes**
- Inter and Space Grotesk. Buttons 38px, 13px/600, pill ends.

**Motion: page transitions (Dec 16–18)**
- Phone: forward taps slide in, and Back / crumb / swipe slide out, at 420ms.
- Explore-row taps (TABSEL, which starts with `.brbar`) and in-page tabs swap in place.
- Desktop cross-fades.
- **Page and card movement ignores Reduce Motion.** JD's phone has it on. Never add a prefers-reduced-motion check to page movement.
- The back-swipe dim is `ckSH()` (.16 light / .32 dark).

**Platform limits**
- Native `confirm()` / `prompt()` are blocked; use **`ckAsk({...})`**.
- No outside hosts from inside the artifact.

**Deals and chat**
- Nothing is bought in one tap: Request to buy / Offer to sell / Offer a trade.
- A deal exists only when both sides confirm.
- The message list shows only what people wrote; all workflow lives in the guidance box (`flowOf` / `flowHTML`).
- Every line says who buys and who sells.
- Three counters each; offers lapse after 48h.
- "I have it" is now **Sell Mine**.

**Top 100 is about ratings only** (JD, Dec 17): no prices or post counts. Tapping opens the item's reviews (`data-mpmode=ratings`).

**Sets vs baskets (JD, Dec 18)**
- A complete set or a sealed box is an **item with its own market**, not a basket.
- In card markets, "Sets" means boxed / complete-set products. In video games the matching idea is hardware.
- The older "Sets" collecting feature (tick what you own in a set, `SETS_ON=false`) is still parked; set routes redirect to #baskets.

**Licensing and pictures**
- No real box art or logos except in the "real picture" modes (admin images page).
- Sealed products use drawn stand-ins (`tcBox`: pack, box, ETB, tin, deck, case shapes; set code on them, no logos).

## 5. What was built Dec 14–18 (newest first). Details in HANDOFF.md

**Dec 18 (today)**
- **Desktop Top 100** (`mpTop`, when `!SHMQ.matches`):
  - Podium for the top 3 (`.mkpc p1/p2/p3`, gold/silver/bronze): score ring, % recommend bar from `x.r.like`, review count, and the first like/dislike from `x.r.likes/x.r.dis`.
  - Rows `.mkr` inside `.hlist.mkls`, with the recommend bar in the middle. **One centred column** (podium and rows max 1040px wide; JD dropped the two columns). Phone keeps `.mptrb` rows.
  - Crossing the 760px phone breakpoint with a Top 100 showing redraws the page (`SHMQ` change → `route()`), so a resized window gets the right layout.
  - Every child of `.mkpc/.mkr` is placed with an explicit `grid-area`, because the board's `#band .rth` rule names a grid area `th`.
- **Explore switch on every market with two kinds of things** (`XSCOPE`, `xsBar(key, sub)`, `xsQuick`, `xsLinks`, `xsSw`):
  - Pokémon and Magic: **Cards | Sets | All**.
  - Retro and modern games: **Games | Hardware | All**.
  - Funko: **Pops | Other lines | All** (six biggest lines).
  - **All = every link of both, and is the default.**
  - Links may carry a preset (`data-xpre="state:field:value"`, e.g. `pks:kind:Booster box`, `ag:kind:consoles`).
  - More than six links → class `bw`, two rows on desktop (`--bwn` columns); phone scrolls.
  - Switch colours: bold #F5B82E in dark (chosen one filled), red #C62828 in light (re-inverted).
  - `glassKick(bar)` redraws the blurred backdrop after the row resizes (Safari stripes).
  - **Lesson from a bug today:** the old brbar markup ends with three `</div>` (brquick, brgrp, brbar). Leaving one behind broke the games/Funko heroes on phone.
- **Sealed products engine** (`TCGS` config for pokemon and mtg; `tcSealed`, `viewTcse`, `viewTcSealedAll`, `tcSealedTab`, `tcBox`, `tcseMarket`, `tcseInside`; the old `pk*` names are aliases):
  - Routes: `#pokemon-sealed`, `#mtg-sealed`, `#pkse-<id>`, `#mtse-<id>`, and `#pkse-set-<setid>` (Pokémon complete set).
  - Refs `pkse:<id>` / `mtse:<id>` are wired into hrefRef, collInfo, wlCalc, mpCtx, HREFCAT, the market-of-hash map and search (facet "Cards or sealed": Cards / Sealed / Sets).
  - Set pages: Pokémon has **Cards | Sealed | Complete set** tabs, Magic has **Cards | Sealed**, both with a stats row.
  - Sealed conditions: Factory sealed / Damaged box / Opened, complete / Opened, incomplete.
  - A "What's inside" button opens a sheet with the contents from TCGplayer's product text (Magic reads OracleText, Pokémon CardText). Sentences without a count show as lighter notes.
- **Arcade**:
  - Backfill against Wikipedia's list, plus a whole-word fix to the bootleg/hack filter (Chack'n Pop, Pirate Ship Higemaru were missing).
  - Maker pages that are small lists show "All N games, oldest first".
  - 194 Mature games are now in, labelled "Content: Mature, adults only" (flag 16).
- **Speed pass** (`tools/bench`):
  - Cause found: `pinCut` looped on every open and idle check. Fixed.
  - Recent shelves are lazy.
  - Opening a market at 4× CPU went from 3.2–4.5s to 1.4–1.8s.
- **Pictures**:
  - `svgU` makes SVG defs ids unique in the text (Safari blank pictures).
  - ckBake keeps shelf heights (`containIntrinsicSize`), fixing the picture shift in slides and swipe-back.
- **Smaller changes**:
  - "Stay in this market" in the posted pop-up.
  - "Go to this market's review board".
  - The keyboard Done button sits above the field.
  - Chat has profile and market buttons.
  - Request to buy is brighter; the "They Want This" ribbon is blue.

**Dec 17**
- Market tabs: **Recent | Stats | Trends | Lots | Reviews | Top 100**; markets open on Recent.
  - Recent = shelves of listings: seller, want, price drops, best deals, closest to a deal, near you, watchlist, new lots, recently sold, open to offers.
- Listing hero tinted in its side's colour, with corner ribbons ("For Sale" / "They Want This").
- General chats (`openDM`); the crossed-price pop-up; showcase baskets; the Lots tab controls.
- CSS speed rule (`cssbucket.py`).

**Dec 16**
- Level 2 board (`l2Depth`) and review ladders drawn like the home card; the deal strip.
- The page transition standard (`routePush`, `ckBake`, `snapPut`, `freeze`/`underlay`, `#cklive` live swipe-back).
- Quantity on posts; dark "rise" cards.

**Dec 14–15**
- Baskets revamp: Holdings Preview | List, pull-up sheets on Blotter/Watchlist/Baskets, "What I paid".
- A–Z everywhere; risers/fallers.
- The CK basket mark.

## 6. Map of the code (main pieces)

- **Routing:** `route()` fires `ck:routed`; `NAV.h`, `stack`, `goBack()`; slides `routePush`; swipe back `freeze`/`underlay`/`SNAP`; `TABSEL` decides what swaps in place.
- **Market pages:** `MPCFG`, `mpMount`, `mpData`, `mpSt`.
  - Tabs: `mpRecent` (warm loader `mpRecWarm`), `mpStats`, `mpTop` (`MPTOPREST` lazy rows), `mpLotsTab`, `mpRev`.
  - Hero: `heroFix`. Explore bar: `xsBar`, or `brPanel` for markets without a switch (pinball, arcade, phones, cars).
- **Item pages:** `itemPage(o)`, each market's `fooMarket` / `fooRatings`, the L2 board `l2Depth`, the pull-up sheet `lfMeasure`/`pinCut`/`--mpcut`.
- **Pokémon:** `pkmnData`, `viewPokemon`, `viewPkmnSet`, `PKQUICK` (= `xsBar('pokemon')`).
- **Magic:** `mtgSets`, `mtgNames`, `viewMtg`, `viewMtgSet`, `MTGQUICK` (= `xsBar('mtg')`).
- **Games:** `GMK`, `PM(gm)`, `viewGames`, `viewAllGames` (`st.ag` / `st.agm`, kind games/consoles/acc), `gameLinks` (= `xsBar(gm,1)`).
- **Funko:** `FXT`/`FXK`, `viewFunko`.
- **Arcade:** `arcData` (flags: 1 prototype, 2 not working, 4 discrete logic, 8 not in MAME, 16 mature), `viewArcMaker`, `ARSRCH`.
- **Search:** `srIndex`, `SRF` facets.
- **Baskets:** `myStuff`, `st.colls`, `openGoLive`, `bkPull`, `viewColl`, `marketLots`; Staged/Live, lots and pieces as listings.
- **Messages and deals:** `viewMessages`, `flowOf`, `openContact`, `openTrade`, `createDeal`.

## 7. Gotchas

- Never put `</script>` in a JS comment. Many short names are taken (`card`, `home`, `PH`, `lk`, `.me`, `.w`, `.lpx`…): grep before declaring.
- CSS is layered with high-specificity overrides. Check the computed style, and beat it with an id in `:is()` if needed.
- **CSS speed:** rules written `html body :is(A,B,#zz#zz)` with nothing on the rightmost part made style work slow. Write rules with an id, class or tag on the rightmost part, or run `python3 tools/perf/cssbucket.py` (it can run more than once safely) before publishing.
- iPhone Safari:
  - Masks on scrolling rows break taps (use overlay fades).
  - `content-visibility:auto` blanked rows.
  - Duplicate SVG ids blank drawings (use `svgU`).
  - backdrop-filter keeps stale backdrops after a resize (`glassKick`).
  - The message box must be 16px on phones.
- The Claude iPhone viewer: use `--ckvh` (measured), not `100dvh`.
- Edit anchors drift: if a replace finds 0 matches, re-grep and re-anchor; never loosen the assertion.
- `| head` on a long build script can kill it with a broken pipe before it writes its output. Write logs to a file instead.

## 8. Outstanding items

**Waiting on JD to confirm on his iPhone** (none of these reproduce in Chrome here)
1. Blank pictures on iPhone (Lots, VB/NES): fixed with `svgU` everywhere.
2. Picture shift in slides and swipe-back: fixed with `containIntrinsicSize` in ckBake.
3. Stripes on the desktop Market button after the Explore row resizes: `glassKick` is a best guess.
4. General speed after the Dec 18 pass.

**Offered or partly done**
5. Sealed products don't yet appear in the markets' Recent shelves.
6. Item page speed: about 1.3s at 4× CPU even from #home (`itemPage`, `glassBook`, `l2Depth`). Offered, not started.
7. Magic: about 1,400 sealed products have no contents in TCGplayer's catalog; 33 are kind "Other". There's no Magic complete-set market (Pokémon only), and Magic set pages have no Explore bar.
8. Funko "Other lines" in the switch shows six of the 14 lines; the rest are under "More Funko markets".
9. Arcade pictures: the 194 Mature games, 45 Wikipedia games and 7 backfilled games use the drawn stand-in. To add pictures, rerun `tools/arcade/match.py` + `process.py` (libretro-thumbnails clone).
10. JD mentioned **baseball cards** will have sets too. The `TCGS` engine and the `XSCOPE` switch are generic, so add a config entry per new card market.
11. Sealed data is a Dec 18 snapshot. To refresh:
    - Pokémon: `python3 tools/tcg/fetch_tcgcsv.py 3 <W>`, copy `pk_tcgcsv_map.json` to `<W>/map.json`, then `build_pk_sealed.py <W>/ data/pokemon_sealed.json pokemon`.
    - Magic: `fetch_tcgcsv.py 1 <W>`, copy `mtg_tcgcsv_map.json` to `<W>/map.json`, then `build_pk_sealed.py <W>/ data/mtg_sealed.json mtg`.

**Older open questions**
12. Top 100 weekly ▲/▼ moves are simulated (seeded random). Offered to make them real; no answer yet.
13. Top 100 row counts use `x.M()` while the item page uses mergeMine, so counts can differ (noted Dec 17).
14. Trade page: what should the other side's offered pieces open? (Currently a Details card.)
15. Baskets: "Blotter vs Baskets" rule (a "from <basket>" tag on Blotter rows); live health on a basket (views, watchers, offers); automatic lot price upkeep; wish-list matches. All proposed, not built.
16. ACCOUNT_FOR_LATER.md: sources blocked on licences or keys (OPDB token, IGDB/Twitch keys, Funko permission).

**Infrastructure (parked)**
17. Backend. JD leans toward his own DigitalOcean droplet (FastAPI + Postgres at api.cobrakind.com), kept off the trading relay VPS; Supabase was recommended. Sign-in by email first.
18. Image hosting: DigitalOcean Spaces + CDN, then set `CK_IMG.base`.
19. Map provider key (`CK_MAP`).
20. Data licence checks: Funko (hobbyDB), phones (GPL repo), and TCGplayer catalog use for sealed products.
21. Member-market items aren't in the main Search.

## 9. Checks worth knowing (all under `tools/check/`)

- **Core:**
  - `err.py`, `err_light.py` (`ERR []`)
  - `jump.py` (48 "diffs: none"; slow)
  - `hero_sweep.py [light]`
- **Transitions and sheets** (`dec16/`, each prints `FAILS 0`):
  - Slides and back: `swipeback`, `push`, `liveback`, `rmo`, `fades`, `holdedge`, `pinswipe`
  - Docking and sheets: `dockback`, `tuck`, `sheetup`
  - Market panel and boards: `mptabs` (counts `.mkpc/.mkr` on desktop), `l2live`, `panel_dark`
  - Posts, reviews, deals: `wantart`, `rvsheet`, `deal`
- **Sealed, switch, Top 100** (`sealed/`):
  - `func.py` (Pokémon sealed)
  - `func2.py`: switch on five markets, presets, Magic sealed, watchlist, search
  - `top100_func.py`, `top100_shots.py`
  - `shots.py`
- **Arcade:** `tools/arcade/tests/func.py` (33/33)
- **Baskets, chat, trades:** `baskets/*`, `chat/*`, `trade/*` (list in HANDOFF.md).
- **Speed:** `tools/bench/bench.py` (old vs new at 4× CPU; `/tmp/oldsite` holds an older index.html for comparisons) and `tools/perf/bench.py <tag>`.
