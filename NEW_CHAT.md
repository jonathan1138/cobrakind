# Cobra Kind: start here (new chat handoff, updated Dec 9 2026, night)

Paste this file into a new chat, or attach it. It covers where everything lives, how to work on it safely, the rules JD has settled on and what is still open.

`HANDOFF.md` in the repo is the full history: 900 lines with one note per published version. It is the place to look up why something is the way it is. Where its opening summary conflicts with this file, this file is the current one: for example the background is navy, not black, and Collections is now Baskets.

---

## 1. What it is

Cobra Kind is JD's two-sided marketplace prototype, "Reddit for markets". Every item has its own market:
- **Wants (bids)** sit on the **left** in **marigold** (`--cobra`).
- **Haves (offers)** sit on the **right** in **cyan** (`--kind`).
- There's also a Reviews mode, with the sides **Good Stuff** and **Ugh**. People markets (jobs, services, community, real estate) say "Not Great" instead of "Ugh".
- **Colour roles (Dec 9):** markets and the logo are marigold / cyan; reviews are green / red (`--like #4ADE80`, `--dislike #FB7185`); every buy / sell *action* button is green / red (`--buy` / `--sell`); member stars are yellow (`--star #FACC15`); prices are plain white (dark) / black (light), except the market component (Markets and Listings tabs), where wants are marigold and for-sale cyan (Dec 9 night). **Never violet.**

Live markets:
- Retro video games and modern video games (about 64k games, plus 421 hardware markets)
- Pinball (about 6,300 machines)
- Arcade machines (4,739 arcade video games from MAME's driver list; see HANDOFF "Arcade machines market")
- Cars and trucks
- Funko Pop, plus 14 other Funko lines
- Pokémon cards (20,776 English cards, 177 sets; see HANDOFF 1796688915-5ee2)
- Magic: The Gathering (111,114 paper printings, 1,008 sets, Scryfall; see HANDOFF 1796691276-6a60)
- Jobs (the first people market)
- Member-made markets (m/handle)
- Baskets (bundles and collections, with sets)

Everything is static, with **no backend**. All prices, people and distances are sample data. Member data (posts, deals, messages, baskets, watchlist) is kept in the browser's localStorage.

JD works **phone-first**, sends screenshots and expects every change to be **tested before it's published**.

## 2. Where things live

| What | Where |
|---|---|
| The app | `index.html`: one file of about 1.3 MB, all CSS and JS inline, hash routing via `route()` |
| GitHub | `jonathan1138/cobrakind`, branch `main`. In a new chat, add the repo with **push** access and clone it to `/home/claude/cobrakind` |
| Live artifact | https://claude.ai/artifact/VmUx6XrrUCBQYFwruAe5wX |
| Artifact slug | `e8f5d546-b451-4ff9-9c31-1138eff5dc02` (owner-only, read mode `owner`) |
| Latest version | **1796960801-4e8d** (pinball home is now the market page: This week, Top 100, Market statistics, Reviews; phones: item page board slides up over the header like a sheet as you scroll, browser-driven where supported; 67 phone photos matched with credits; Phones market in Electronics: 9,808 phones from 117 brands, generic / drawn / real pictures, storage as the edition, on the Electronics board and in search; AggreGator field white in light mode; Combine / filter Markets: 90% pop-up over a blurred page; views count once per person per item per day; counters on category market pages; makers A to Z letters fold; view counter under every item title, shared db views/<id>; light mode: watchlist groups are white cards; browse-page groups fold, all closed, with Expand all / Collapse all; Arcade machines market: 4,739 arcade games from MAME, Format chips, generic / drawn / real pictures, admin image page; home sections white with list rows, side menu white cards on grey, white sample card; profile/Blotter tabs white content panels; watchlist rows white; review board cards white / card colour; tabs/drop-downs unfilled again, pop-ups grey, L2 prices marigold/cyan, AggreGator/Start as text actions; market sub-tabs unfilled; Search shortcut row scrolls border to border; light mode: grey page #EBECEF, white tappables, after Reddit; all 11 audit fixes: picture lists load in pieces, market rows in batches, labels, AA light-mode colours, fonts non-blocking, meta description; card colour lab: compact on phones, fades while dragging, drag matrix, movable window; lists scroll up to the header rule on all three market tabs; card colour lab in the ☰ menu: one card colour per mode for every board; vendor-link switch for Pokémon/Magic pictures, off by default; pull-to-page on desktop wheel too; cards white in light mode on the market component and L2, off-blue #112233 in dark mode on the market component; MC prices marigold/cyan again, white listing cards in light mode, pull-to-page on L2 too; smoother pull on Listings; pull a market list at its top to move the page; back-to-top button; deal step "Paid", no escrow wording; header market picker, centred on phones instead of search; sortable search columns; ☰ icon marigold outside, cyan inside; market tabs equal height with the same frame rules; logo: hidden heart, snake deep teal in dark / ocean in light; markets marigold and cyan; reviews and buy/sell green and red). Always confirm it with `get_artifact` before publishing |
| Data | `data/*.json`: markets, platforms plus `data/p/*` per console, search, franchises, pinball, cars, funko. `data/geo/` holds map regions (`mke.json` Milwaukee, `dfw.json` Dallas–Fort Worth) |
| Map library | `lib/leaflet.js` and `lib/leaflet.css`, vendored |
| Tests and build scripts | `tools/check` (core checks), `tools/lang` (bad-language gate), `tools/tcg` (card data fetch/build and tests), `tools/maps`, `tools/theme`, `tools/style`, `tools/member`, `tools/games`, `tools/pinball` |

## 3. How to work: the procedure every change follows

1. **Start the server.** It dies between turns, so start it each turn: `bash tools/check/srv.sh` serves the repo on http://localhost:8765. If a background server isn't allowed, skip it and run every check through `python3 tools/check/local.py <check>.py` instead, which answers localhost:8765 from the repo folder inside the browser.
2. **Edit** with small Python scripts that replace an exact anchor, and assert the anchor appears exactly once. Add new CSS just before the last `</style>`. Prefer a named block, e.g. `/* MEMBER TIGHTEN — ... */`.
3. **Run the syntax check:**
   ```
   python3 -c "import re;s=open('index.html').read();open('/tmp/big.js','w').write(max(re.findall(r'<script>(.*?)</script>',s,re.S),key=len))"; node --check /tmp/big.js
   ```
4. **Run the error sweeps.** Both must print `ERR []`:
   - `timeout 100 python3 tools/check/err.py` (14 routes, desktop and phone)
   - `timeout 100 python3 tools/check/err_light.py` (the same in light mode)
5. **Run the no-jump check.** It must print **48** (40 before the two phone pages, 32 before the two arcade pages, both added on Dec 10). It's slow, so give the shell call a 300000 ms timeout:
   ```
   timeout 280 python3 tools/check/jump.py | grep -c "diffs: none"
   ```
   It checks that switching This market / Reviews on item pages moves nothing.
6. **Look at it.** Take Playwright screenshots (Chrome at `/usr/bin/google-chrome`) at **390×844 mobile with touch** and **1280 desktop**, in **both themes**: set localStorage `ck.theme` to `light` with an init script. `tools/member/shots_member.py` is a small template to copy.
   - Measure with `getBoundingClientRect` rather than eyeballing.
   - The app's functions aren't global. Drive the app with `location.hash`, clicks and localStorage.
7. **Publish** with `publish_files`: slug as above, `base_version` = the live version, files `[{"as":"index.html","path":"/home/claude/cobrakind/index.html"}]`. Add a short label.
8. **Record it:**
   - `sed -i 's/^  - Latest version:.*/  - Latest version: <v>/' HANDOFF.md`
   - Append a `## <v> — <what>` note to HANDOFF.md.
   - Commit, ending the message with the session's attribution lines.
   - Push: `git -c push.negotiate=true push -q origin HEAD`.
9. **Reply to JD briefly.** Say what changed, in plain words.

## 4. Design rules (settled; don't undo them without asking)

**Look**
- Sleek glass, **minimal first**: as little on screen as possible.
- Solve with styling and placement before adding elements.
- Tell neighbouring controls apart by style and rank, never with extra labels, frames or rows.

**Colours**
- Navy ink `--pg #0E1524` is the base.
- Marigold `--cobra #F5B82E` marks wants. Cyan `--kind #67E8F9` marks haves. Reviews green/red, buy/sell actions green/red, stars yellow, prices plain (see section 1). **No violet, ever.**
- Per-market colour pairs were tried and rejected.

**Type**
- Inter and Space Grotesk.
- Use the **type tokens** `--t-xs … --t-h1`. TYPE SWEEP 2 set one weight per role: titles and headings 600.
- **Don't change fonts** in the market component (`#band`, which JD calls "MC"), the item board (`.book`, "L2") or the Markets hub unless JD asks.

**Controls**
- *Primary switch* (Markets / Listings / Reviews; This market / Reviews): outlined pills.
- *Secondary filter* (Games / Consoles / Accessories / Baskets): plain text tabs on the divider. The picked tab is white and bold with a 2px underline.
- *Chips*: the uniform selected style (10% white fill, 50% white outline).

**Sizing**
- Desktop buttons are compact: main 40px, default 34–38px, small 30–32px. Phones keep their own sizes.

**Platform limits**
- Native `confirm()` / `prompt()` are blocked inside the artifact. Use **`ckAsk`**.

**Deals and requests**
- Nothing is bought in one tap. Buttons say Request to buy / Offer to sell.
- A deal exists only when both sides confirm.
- No suggested meeting places or times anywhere.

**Light mode**
- See section 6. Keep the contrast on the MC and L2 tiles.

## 5. Map of the code (the parts touched most recently)

**Routing and navigation**
- `route()` fires a `ck:routed` event.
- `NAV.h` uses `location.replace` on touch devices.
- `stack`, `prevHash()` (no `#`), `goBack()`.
- Edge-swipe back: `freeze`, `underlay`, `SNAP`, `setPull`, `endPull`. `freeze` pins the page with a navy top border sized to the header so nothing drops.

**Menu**
- Phones use the slide-aside drawer.
- **Desktop (>760px)** shows ☰ left of the logo. It opens a pop-out (`openPop` / `closePop`, `.ckdrawer.pop.in` over `.ckscrim.popsc`) that starts below the header (`--hdh`).

**Item pages**
- `itemPage(o)` draws every item page.
- Each market supplies `fooMarket` / `fooRatings` / `fooBand` / `fooRated`.
- The L2 board is `.book`; `l2card()` builds its cards.
- The mode switch is `.modesw`. The control row is `.ctlrow`, with `fitChips` / `deskDD` / `wrapChips`.

**Market component (MC)**
- `renderBand` / `paintBand` draw it. `paintBand` sets `--tier` on rows; tiles step from grey to black by price tier.
- `glassHeads()` builds the glass column headers. `bandTabsIn()` adds the tabs. `.bdock` holds the docked want / sell buttons.

**Maps**
- Leaflet with a canvas renderer (`tolerance` 16 on touch). The "you" dot uses `L.svg` on its own pane; a second canvas there swallowed taps.
- Entry points:
  - `openMap(ctx, opt)` opens the map.
  - `drawBase()` draws the region or provider tiles.
  - `goTo(i, now)` frames a dot slightly above centre and opens its popup, with a gentle flyTo of 0.9s.
  - `det` / `view` show a dot's details and open its post.
  - `goHome()` is "Back to me".
- Context comes from `st.mapCtx` (item pages) or `BAND.mapCtx` (`bandMapCtx`, MC).
- Every Map button carries `data-mapit`; one document click handler opens it.
- The Map pill is centred between the headings on L2 (`.spine.smap .mapcta`, positioned by `placeL2Map`) and on the MC (`.bmapc`, positioned by `placeBandMap`, which sets left/top and the divider's own `--dvt`).
- The sheet:
  - footer `.mapft` with Back to me (`.maprec`) and Close (`.mapclose`, spectrum border)
  - rows `div.maprow` with a View button
  - on phones the list is a swipe-up card (`#mplist`, `data-state` min/max, `cardTo`)
- Swipe-down to close is global for sheets (`SHEET_HANDLES='.sheethd,.mapsub,.mapctl,.mapft'`). It closes past 30% or on a flick faster than 0.4.
- Back from a post reopens the map instantly where it was: `st.mapBack = {h,o,k,s,post,shot,was}`, plus `sheetShot()` for the swipe underlay.
- **Real domain:** set `window.CK_MAP={provider:'maptiler'|'mapbox'|'stadia'|'custom', key:'…'}` in a script tag before the app. `MAPPROV`, `mapCfg()` and `mapLive()` (one probe tile) switch to street tiles nationwide, and `zipPoint()` geocodes the ZIP. Inside the artifact outside hosts are blocked, so it falls back to `data/geo` regions. Everything drawn on top stays the same.

**Member page**
- `viewMember(slug, tab)` builds it: `.mhead`, `.mhact`, `.mstats`, `.mtabs2`, `.mlist>.mrow`.
- Watch out: a section-header `.mrow` rule elsewhere in the CSS clashes with this class. It's neutralised by `.mlist>.mrow{margin:0}`.

**Header (Dec 9)**
- ☰ (`.hbic`): top and bottom lines marigold (wants, `var(--lga)`), middle cyan (haves, `var(--lgb)`). The logo mark (`.ckmark`) is hidden in the header but kept: the Markets hero clones it (`hubHead`, ids `ckl*` → `ckh*`).
- The search box (`#sf`) is hidden (still in the DOM). In its place is the **market picker** (`#mkpw` / `#mkp` / `#mkpm`): "You're in" (`mkpCurrent`: the page's market, `BAND.mk`, the crumb trail, then route prefixes `MKP_SEC`), "Recently visited" (localStorage `ck.rmk`, updated on `ck:routed`), "My markets" (`favList`), then All markets / Search every market. Desktop: in the search box's place. Phones: pinned to the header's centre, as wide as its name, capped by `--mkpmax` (set by `mkpCentre`) so the full-size wordmark is never squeezed.

**Search lists (Dec 9)**
- Column headings on every `.aglist` search list (pinball, cars, Funko, fx, Pokémon, Magic, retro and modern games): `colHead` / `colSort` / `bindCols`, columns per list in `CC`. Tap to sort, again to flip; the Sort menu returns to its own order. Phones show them as sort pills. Not yet on the hardware lists (`.hwlist`).

**Logo (Dec 9)**
- Hidden-heart cobra on the 4° market block; drawn from the licensed VectorStock 56905917 head. Snake deep teal `#14897A` (dark) / ocean `#185A86` (light, pre-flip `--lgsn:#79BBE7`); eyes `#06262E`, glint `#4F5A66`.
- Rebuild scripts in `brand/cobra23` (`vheart.py` with `SHIFT=1.3`, `v=2.6`, `hw=2.5`; `ship.py` writes the header mark and favicon). The VectorStock source and traced files stay **out of the repo** (licence).

**Other features**
- **Messages:** `viewMessages(id, soft)`. Soft updates keep the keyboard up. Conversations are grouped by market; the bell marks ones that need action.
- **Deals:** `createDeal`, `dealLog`, `cancelDeal`. Steps go Matched → Confirmed → Handoff arranged → Paid → Done. **Cobra Kind never takes or holds money** (Dec 9): the step card is "Paid" ("When you have the item in hand and paid, click here to complete the deal."), button "Paid"; then both rate.
- **Baskets:** `st.colls` (`ck-colls`), `bkCalc`, `SETS`, photo stage and carousels.
- **Active / Archived switches:** `arcSw` / `bindArc` / `arcTable`.

## 6. Light mode (added Dec 7)

**How it works**
- `html[data-theme=light]{filter:invert(1) hue-rotate(180deg)}` flips the whole page.
- Photos, art and the map are flipped back: `img:not(.cvshot), video, .obj, .pm, .fkob, .carob, .hwo, .thumb, .devart`.
- So **colours in light-mode CSS are written pre-flip**: to show colour C, write ≈ `hue180(255 − C)`.
- The theme is saved under localStorage `ck.theme`. An early script after the theme-color meta applies it before first paint.
- `setTheme()` / `isLight()` are the helpers.

**Switches**
- Under "Profile and settings" in the avatar menu and the drawer: `button.mtheme[data-theme-sw]`, with a bold label.
- Settings → Profile → Appearance: `#lightsw`.

**Looks JD approved**
- Board tiles on the MC and L2 are a light blue stepping by tier: #C6D7ED to #D4E1F3, set via `--tier`.
- MC titles are 600 and **all prices bold**.
- Brand colours show as burnt amber #B45309 and ocean cyan #0E7490. Written pre-flip they are `--cobra:#EE8D43; --kind:#4CB2CE`, with `--mka/--mkb` overridden on `#band` and `.book`.
- Pre-flip maths lives in `brand/cobra23/flip.py` (`pre(shown)`, `shown(pre)`).
- Map dots: `isLight()?(a?'#EE8D43':'#4CB2CE'):(a?'#F5B82E':'#67E8F9')`.
- The Map pill and the Close button are flipped back to navy with the spectrum border.
- The logo is pre-coloured: amber shows #D97706.

**Limit**
- The double flip washes out saturated colours. Full marigold can't show in light mode, so pre-colour instead.
- Blur **does** work under the flipped root.

**Drop-downs (both themes)**
- `.ckpick, .menu, .memenu, .favm` are see-through glass: `rgba(17,27,46,.5)`, 10px blur, white 18% border.
- Exception: the account menu under the avatar (`#mem`) is solid, with no blur (JD, Dec 7).

## 7. Gotchas learned the hard way

**Script and naming**
- Never put `</script>` inside a JS comment: it ends the script.
- Many short identifiers are already taken (`card`, `home`…). Search before declaring new top-level names.

**CSS specificity**
- Leaflet's CSS loads after ours. Map overrides need `html body .leaflet-container …`.
- Many MC and L2 styles are pinned with `html body #app …!important`. Overrides need equal or higher specificity; check the computed style, not the rule.

**Map and layout**
- The Leaflet attribution corner (z-index 1000) covers things. The list card sits at z 1200 and `.leaflet-bottom` is lifted 18px.
- `fitIn` zoom clamps must use `animate:false`, or they overwrite a restored view.
- On L2 the tier colour goes straight onto the tile via inline `--tier`: `.fill` is a 0-width bar forced to opacity 0.

**Phones**
- Masks on scrolling rows break taps in iPhone Safari. Use overlay fades.
- Playwright's touch events are about 50ms apart, so flicks look slow. Use CDP `Input.dispatchTouchEvent` with 16ms timestamps to test flicks.

**Edits**
- Edit anchors drift. If a replace finds 0 matches, re-grep and re-anchor; never loosen the assertion.

## 8. Open items

1. **Verify on a real iPhone:** swipe-to-close on the map sheet since the handle-zone fix. JD hasn't confirmed it yet.
2. **Maps on the real domain:** pick a provider (MapTiler, Mapbox or Stadia), get a key and add the `CK_MAP` tag. Only Milwaukee and DFW have region files in the artifact; `tools/maps/build_region.py` builds more.
3. **Stage 2 backend (parked):**
   - Supabase is recommended. JD leans toward his own DigitalOcean droplet (FastAPI + Postgres at api.cobrakind.com), kept **off** the trading relay VPS.
   - Sign-in: email link and email/password first, then Google and Apple.
   - Public: posts, ratings, reviews, markets. Private: messages and deals.
4. Items in member markets don't appear in the main Search yet.
5. Decide whether to drop the "Funko Soda" sample member market, which overlaps the official Vinyl Soda market.
6. Funko data stops at Jan 2021. Check hobbyDB / Funko terms before a public launch.
7. The bad-language filter now covers every member text field (Dec 7). In Stage 2 the same check must also run on the server.
8. **Trading cards:** Pokémon and Magic are live. Next could be Yu-Gi-Oh!, Lorcana or One Piece (Scrydex covers them; YGOPRODeck is free for Yu-Gi-Oh!). Refresh Magic prices by rerunning `tools/tcg/build_mtg.py` on a new Scryfall file.
10. **Reminder for JD (asked Dec 8): come back to the card characteristics we may not have.** Raise it when we return to trading cards.
11. **Images (status Dec 9):** per market Generic / Drawn / Real and per-source take-downs live on `#admin-images`. Real loads from our hosting (`window.CK_IMG.base`), not set up yet. Old plan note:  drawn art is primary in every market, with a switch to flip to real images. Image references on hand today: games 19,667 of 63,971 (libretro-thumbnails box-art names in `img`); pinball 6,281 IPDB ids; Pokémon about 95% by URL pattern; Magic by set+number only (Scryfall ID not kept); Funko and cars none.
12. **Image hosting.** All image zips were sent to JD again on Dec 9, each named `Image - …zip` (38 files, about 12 GB; list in HANDOFF, last section). Still to do: upload to a DigitalOcean Spaces bucket + CDN, then set `CK_IMG.base`. Earlier note (JD to do within ~30 days of Dec 8; about 14 GB in all, card zips included: cards-pokemon.zip, cards-mtg-part1..5.zip):** web copies are packaged in the workspace /home/claude/work/boxart: retro boxart-web-part1..4.zip (~1.3 GB, `games/<key>/<i>.webp`), modern boxart-modern.zip (48 MB, same `games/` layout, 1,385 games), pinball boxart-pinball.zip (210 MB, `pinball/<ipdb>.webp` plus `-flyer`, `-cab`, `-pf` extras, 1,239 machines). Each zip has its manifest CSV. Walk JD through a DigitalOcean Spaces bucket + CDN, upload, then set CK_IMG.base. See HANDOFF Dec 8.
15. **Waiting on JD:** ACCOUNT_FOR_LATER.md lists the sources still blocked and what he needs to do (licences, OPDB token, Twitch/IGDB keys, Funko permission).
14. **Catalogue freshness pass:** when JD asks (or presses Check/Fill/Request a fill), read `db_list fills` on the app (docs `img-<market>` are image requests), run tools/fresh/check.py (web-search pinball and Switch 2 first, write pending), fill.py, republish data, write `state:'done'` + result to each fills doc. See HANDOFF Dec 8.
13. **Image gaps:** modern box art came only from libretro-thumbnails (3DS 96%, Wii U 33%, PS4/Vita under 1%, none for Switch, Switch 2, PS5, Xbox One, Series X|S). Pinball came from the virtual pinball community (vpinmediadb backglass/flyer/cabinet, VPS screenshots), 20% of IPDB machines. Better sources (IPDB, OPDB, TheGamesDB, IGDB) are blocked from the workspace; JD can allow them in claude.ai settings.
16. **Vendor-link switch for Pokémon and Magic pictures: built (1796881001-ceff), off by default.** Admin → Market images → set the market to Real and "Real pictures from: Vendor link". JD does not want to link yet. Details in HANDOFF's last note.
17. **Car photos:** only 15 are downloaded; `tools/art/car_photos.py` must run off the workspace (Wikimedia throttles it).
18. **Logo pack:** `Logo - Cobra Kind.zip` was sent to JD on Dec 9 (SVG + PNG marks, lockups, app icons). Header/favicon at very small sizes may still want a simpler mark.
19. **Arcade:** upload `Image - Arcade flyers and title screens.zip` (`arcade/` folder, 138 MB, sent Dec 10) to the image host with the others. 1,394 games (mostly obscure Japanese titles) have no real picture; member photos can fill them.
9. Earlier backlog:
   - Rent / Buy split for real estate
   - replace the Twilight Zone placeholder photo
   - profile collection cards in one row
   - maybe trim the hub hero

## 9. Recent run of work

**Dec 10 (newest)**
- Market page (pinball first): the market component is gone from #pinball; block "MARKET PAGE (JD, Dec 10)" (`MPCFG`, `mpMount`, `mpData`), tabs This week / Top 100 / Market statistics / Reviews, empty states with a preview switch in the page note. Browse tile is now **Market**, Search label **Explore** (all markets). Some sample items now have nothing posted (`emptySide` 'ab') and their item page shows a "Help grow this market" card. Other markets still have the old board until JD signs off.
- Phones market (`#phones`, category `cell-phones`, Electronics): code block "Phones (Dec 10)" before the Pokémon block, `phn`/`PN` prefixes (`PH` is taken). Data `data/phones.json` from `tools/art/build_phones.py` (GSMArena listing to Sept 2021, GPL repo: legal check before launch) plus `tools/art/phones/added.json`. Real photos: `tools/art/phone_commons.py` (Wikipedia lead image, free Commons licences only, credited under the title); Wikipedia throttles hard, see tools/art/phones/README.md.
- Combine / filter Markets opens as a 90%-height pop-up over a blurred page.
- Views count once per person per item per day (private note per account + browser note); the counter is on category market pages too; makers A to Z letters fold.
- View counter under every item title ("Viewed 23 times"), counted in the shared db (`views/<id>`), per device on GitHub Pages.
- Light mode: watchlist market groups are single white cards with hairlines, like the home sections.
- Browse pages: every group card (genres, eras, decades, consoles by maker) and set list folds, all closed to start, with Expand all / Collapse all (`cgEnhance`, `setLists`).

**Dec 10: Arcade**
- Arcade machines market: every arcade game from MAME (parents and named official clones), Format = original cabinet / conversion / board (or cartridge for Neo Geo, NAOMI, ST-V…), browse by maker, genre, era and series; generic cabinet, drawn cabinet in the flyer's colours, real flyer or title screen for 3,345 games; `#admin-arcade`. `tools/check/local.py` runs the checks without a server.

**Dec 8–9**
- New cobra logo (licensed head), hidden heart in the coil, deep teal / ocean snake; logo and wordmark marigold / cyan.
- Colour roles reset: markets marigold / cyan, reviews green / red, buy / sell actions green / red, stars yellow, prices plain.
- Phone boards: one "Join this market" bar (item) / "Join the … market" row (category) opening a sheet with the two actions.
- Market component: same frame on all three tabs; equal header height so flipping tabs never jumps.
- ☰ menu icon in brand colours; header market picker instead of search.
- Sortable columns on search lists; genre cards: tags bold, names regular.
- Deals: "Paid" step, no escrow wording.
- Ticket: price under the description; chips in one row; compact post celebration.

**Dec 6–7**

**Swipe back**
- Fixed swipe back for baskets.
- No height drop while swiping.

**Maps**
- Provider-ready street tiles.
- Map pill made prominent and centred on L2 and the MC.
- Map sheet:
  - tap a dot to zoom to its details and open the post
  - Back to me, and a bottom Close bar
  - swipe-down to close
  - back from a post returns straight to the map
  - list as a 50/50 swipe-up card on phones
- On the MC map, item names are bold and poster names are not.
- Gentler, slower zoom, then made 10% faster.

**Boards**
- Pill spacing and the section top line on the MC.
- Less horizontal padding on the cards.

**Type**
- TYPE SWEEP 2: one weight per role, plus a desktop type scale.

**Light mode**
- Built, then refined: tiles, Map pill, switch in the menus, bold prices, glass drop-downs, glass title bar, MC weights, light blue tiles a notch darker, burnt amber and ocean cyan brand colours.

**Menu**
- Desktop ☰ with a pop-out menu.

**Member page**
- Slimmer buttons and header.
- Shorter stat tiles.
- Listing rows flush, after fixing the `.mrow` margin leak.
