# Cobrakind Classifieds: start here (new chat handoff, updated Dec 24 2026, 16:45 CT)

Paste this file into a new chat, or attach it. **Two chats work on this at once** (a UI chat and a markets chat): run `git pull origin main` before editing, and check `get_artifact`'s version right before every publish. It covers where everything lives, how to work on it safely, the rules JD has settled on, and what is still open.

- `IMAGES.md` lists every picture we have: sources, licences, counts, where the files are, how they are hosted.
- `HANDOFF.md` is the full history: about 3,600 lines, one note per change, newest at the bottom (Dec 20 notes run (1)–(41)). Look there for *why* something is the way it is. Some older notes were later superseded; **where it conflicts with this file, this file wins.**

---

## 1. What it is

Cobrakind Classifieds ("Cobra Kind" / `cobrakind` in code and the repo) is JD's two-sided marketplace prototype, "Reddit for markets". Every item has its own market:
- **Wants** on the **left** in **marigold** (never "bid" in anything a user sees, Dec 24) (`--buy #F5B82E`, `--cobra`).
- **Sellers (offers)** on the **right** in **cyan** (`--sell #67E8F9`, `--kind`).
- **Reviews** mode: Good Stuff / Ugh, "Positive N" / "N Negative" (green / rose).
- Members post wants and sells, message, offer, counter, trade, agree a deal, meet, pay, rate. **Cobrakind never takes or holds money.**

**Live markets:** retro and modern video games (~64k) plus hardware; handheld electronic games (2,597); pinball (~6,300); arcade (4,985); cars; phones (9,808); Funko Pop (19,026 Pops, 14,412 photos) + 14 other Funko lines; Pokémon (20,776 cards, 177 sets, 2,992 sealed products, complete-set markets); Magic (1,008 sets, 3,858 sealed); **Other TCGs** (18 games, 198k cards); **LEGO** (18,468 sets, 17,435 minifigures); **US coins** (3,037 in 50 series); **Bullion** (18 programs); jobs; member markets (m/handle); **Baskets** (lots and want lists) and **collections** on profiles.

**How it's built:** static, **no backend**. Prices, people, distances and history are sample data (sealed-product names/contents/prices come from TCGplayer via tcgcsv.com). Member data lives in localStorage; a few shared bits (views, image settings) use the artifact db.

**How JD works:** phone-first (iPhone Air; uses both light and dark mode; **Reduce Motion ON**). He sends screenshots and screen recordings. He also runs the app on his own site, where real pictures load (they can't inside the Claude artifact, see section 4). He expects every change tested before it goes live, and short plain replies.

## 2. Where things live

| What | Where |
|---|---|
| The app | `index.html`, one file (~3.1 MB). Line 7 is a tiny `<script>` setting `window.CK_IMG`. All CSS in one `<style>`, the app in one big `<script>` whose code sits inside a block scope `{` right after `<script>`. Hash routing via `route()`. Phone breakpoint ≤760px (`SHMQ`, `sheetsOn()`) |
| GitHub | `jonathan1138/cobrakind`, branch `main`. In a new chat add the repo with **push** access and clone to `/home/claude/cobrakind` (tests assume that path) |
| Live artifact | https://claude.ai/artifact/VmUx6XrrUCBQYFwruAe5wX, title **Cobrakind Classifieds**, slug `e8f5d546-b451-4ff9-9c31-1138eff5dc02` (read mode `owner`; declares db, downloads, user) |
| Latest version | **1798318250-a5c4** (Dec 26 14:50, UI chat: Baskets opens at once). Always confirm with `get_artifact` before publishing: both chats publish |
| JD's site | JD pushes index.html to his own hosting himself (GitHub Pages copy at jonathan1138.github.io); real pictures only show there |
| Pictures | DigitalOcean Spaces bucket `cobrakind-img` (nyc3) + CDN, served at **https://img.cobrakind.com** (CNAME; the raw CDN `https://cobrakind-img.nyc3.cdn.digitaloceanspaces.com` also works). Folders `games/ pinball/ pokemon/ mtg/ arcade/` and (being uploaded) `thumbs/` |
| Data | `data/*.json` (markets, platforms + `data/p/<console>.json`, pinball, arcade, cars, phones, funko, pokemon, pokemon_sealed, `mtg/`, mtg_sealed, search, `data/art/*` picture lists and drawn colours, `data/geo/`) |
| Tools | `tools/art/` (pictures: `thumbs.py`, `usafix/`, matching scripts), `tools/arcade/`, `tools/tcg/`, `tools/mock/` (all mockups), `tools/perf/`, `tools/bench/` |
| Tests | `tools/check/` (section 9). Helper: `tools/check/l2sheet/harness.py` |

## 3. How to work: the procedure every change follows

1. **Server** (dies between turns), needed by err.py / err_light.py:
   `cd /home/claude/cobrakind && (pgrep -f "http.server 8765" >/dev/null || (nohup python3 -m http.server 8765 >/dev/null 2>&1 &))`
   If a check prints `ERR_CONNECTION_REFUSED` or a navigation timeout to localhost:8765, start it again and rerun.
2. **Edit** with small Python scripts: replace an exact anchor and **assert the count is 1**. If an anchor finds 0, re-grep and re-anchor; never loosen the assertion.
   - **Colours: only the tokens** (`var(--n-*)` / `var(--x-*)`, list in `docs/COLOURS.md`). No hex, no `light-dark()` literals, no gradients on surfaces, no blur, no `html[data-theme=light]` colour rules: the tokens switch with the mode by themselves. Pictures/drawings are the only exception (and keep their own colours).
   - **Page-part styles from approved mocks live in `tools/theme/standard.css`**; edit that file and run `python3 tools/theme/apply_standard.py` (writes it between the `/*CK-STANDARD*/` markers just before the FONT GUARD). Other new CSS also goes just before the `/* ===== FONT GUARD (JD, Dec 20)` block; the FONT GUARD stays the last rules before `</style>`.
   - Comment every block `/* (JD, Dec 20) why */`. Give the rightmost part of a selector an id, class or tag (CSS speed).
   - `ld_compile.py` is only for pictures/drawings now (art colours written in dark values). Colours set from scripts as styles go through `LD(c)`.
   - Don't put a multi-argument `:is(a,b)` as the only class/tag in a selector's last part (Chrome then tries it on every element): write `.x:is(#zz#zz,div)` with a real class, or one-argument `:where(.x)`. `tools/style/sel_bucket.py` did this for the whole sheet once (don't re-run it blindly; see HANDOFF Dec 22 night).
   - Grep before using a class or function name: many short names are taken (`.pftr`, `.pft2`, `.bkhub`, `.mrow`, `.lv`, `card`, `home`, `PH`…). Collisions have bitten several times.
3. **Syntax check (all scripts):**
   `mkdir -p /tmp/bk && python3 -c "import re;s=open('index.html').read();open('/tmp/bk/all.js','w').write('\n;\n'.join(re.findall(r'<script>(.*?)</script>',s,re.S)))" && node --check /tmp/bk/all.js`
4. **Checks, limited to what you touched** (JD: keep runs short; small or CSS-only changes get only related checks).
   - Always `tools/check/err.py` and `err_light.py` → each prints `ERR []`.
   - Plus the area's checks (section 9). For page structure / routing / pictures in slides: `dec16/swipeback.py`, `dec16/push.py`, `dec19/exswipe.py`, `dec20/rowkeep.py`. For Baskets / All my stuff pages: `dec20/fonts.py`, `dec20/mgr.py`, `dec20/tags.py`.
   - **Never break swiping.**
   - **"Remove" means back the change out cleanly**: no legacy code left behind (no disabled branches, unused helpers, leftover flags or comments about it).
5. **Look at it:** Playwright + Chrome at `/usr/bin/google-chrome` through the harness:
   - `sys.path` add `tools/check/l2sheet` and `tools/check`; `from harness import *`; `ctx,pg,errs=page(browser, phone, light, extra_init)`; `pg.goto(BASE+'#route')`; `go(pg,'#hash',wait)`.
   - BASE is `http://ck.test/index.html` (served by route; any other host is aborted). Phone 390×844 touch; desktop 1280×900. Check JD's desktop width (~1150–1290) too, and very wide (2576) when changing page containers.
   - Screenshot **phone + desktop, light + dark** for visual changes.
   - App functions and `st` are **not** reachable from `pg.evaluate`. Drive with hashes, clicks, localStorage. If you must reach inside, copy index.html to a temp `zz_mock.html` with `{window.__ckEval=s=>eval(s);` injected after `<script>\n{`, and delete it after.
   - **Testing real pictures:** put files under `testimg/` (gitignored; has games/snes/{431,1205,1887}, games/atari2600/60, pokemon/ex10/102, pinball/1267, and `thumbs/` made by thumbs.py) and in extra_init: `Object.defineProperty(window,'CK_IMG',{value:{base:'http://ck.test/testimg'},writable:false,configurable:false});try{localStorage.removeItem('ck-imgp')}catch(e){}`.
6. **Mock first when JD asks** (inject CSS/JS into the real page, screenshot, wait for a pick). Mocks live in `tools/mock/<name>/`.
7. **Update the artifact** with `publish_files`: slug above, `base_version` = live version, files `[{"as":"index.html","path":"/home/claude/cobrakind/index.html"}]` (+ any data file), short label. Tell JD you **"updated the artifact"**, never "published".
8. **Record:**
   - `sed -i 's/<old version>/<new version>/g' HANDOFF.md NEW_CHAT.md`
   - append `### Dec NN (n) — title` to HANDOFF.md (what changed, why, check names)
   - `git add -A && git commit -qm "…" && git -c push.negotiate=true push -q` (GitHub sometimes 503s: wait and push again).
9. **Reply briefly in plain words:** what changed, what to try. One next step if there is one.

**Network from the workspace:** GitHub, raw.githubusercontent, en.wikipedia.org, tcgcsv.com, package registries. **Blocked:** the picture bucket / CDN (you can't fetch real pictures here; test with testimg), fonts.googleapis and accounts.google (proxy messages in test output are expected), Playwright's WebKit (Safari bugs can't be reproduced; reason from JD's recordings).

**Reading JD's recordings:** `ffmpeg -vsync 0` frames at 60fps, contact sheets with PIL, and look for (a) frames that differ from both neighbours (flashes), (b) mean brightness spikes, (c) black → white → "Loading the catalog" = iOS tab reload.

## 4. Design rules (settled; don't undo without asking)

**Look**
- Sleek glass, **minimal first**; solve with styling and placement before adding elements.
- **Smaller, subtle fonts.** App-standard colours, no standout borders, **no layout jumps**, no scroll bars, no price text over pictures, never violet, no bold in lists (section/group headers stay bold).

**Fonts (JD, firm)**
- **Titles and figures are Inter. Never Space Grotesk there** ("bad fonts", raised three times). The FONT GUARD forces Inter inside `.bkw2 / .pfw / .bkx` and the basket sheets (except cover art `.hasdrw`/svg and the hero banner `h1`); `dec20/fonts.py` fails if Space Grotesk appears on those pages. Any Space Grotesk stack left elsewhere must at least fall back to Inter (`'Space Grotesk',Inter,sans-serif`); ~140 older rules (hero banners) still use it, offered to convert, not asked for yet.

**Colours and themes (Dec 24 revamp; JD: "minimal look", 60-30-10)**
- One navy scale from the page navy `#0E1524` (bg, s1 cards, s2 raised, s3 pressed, line, t1/t2/t3 text) plus four accents only: want gold, sell cyan, up green, down red. Light and dark values are chosen pairs, not a flip. Full list and the build tools: `docs/COLOURS.md`.
- Light mode = the same page with the tokens' light values (`html[data-theme=light]:root{color-scheme:light}`); there are no light-only rules any more. Pictures, drawings, hero art and the map keep their own colours (`color-scheme:dark` rules for them are kept).
- **A chosen chip or switch is filled: `--n-t1` with `--n-on` words, both modes, everywhere you pick something** (JD Dec 24; one rule at the end of `standard.css`; `dec24/picked.py` measures it). Page rulers, tabs and This market / Reviews keep their quieter look. **Only the colour list, never other colours** (JD, again Dec 24).
- One filled button per section (accent or t1 fill, `--n-on` text); everything else quiet outlines. Rows are true lists (hairline dividers). No gradients or glows on surfaces; the board's depth bars are the side's faint tint (`--x-want-t`/`--x-sell-t`). Eyebrows grey.
- List prices: desktop B (price t1 semibold, the "5 wants" / "3 sells" label in its colour); phones C3 (price t1 14px semibold, grey label with a small dot). The board and the post ticket keep coloured prices. Trends/Recent/Top 100 (`.hrow`) and Watchlist do this.
- Dialogs: scrim `--n-scrim`, solid sheet `--n-dlg` (white / one step above the page), no blur.
- `brightness()` hover filters are `var(--ldinv,) brightness(k) var(--ldinv,)` (inverted in light mode).

**Pictures (Dec 20, updated Dec 23)**
- Every real picture (`.hasdrw.rok > img.rimg`) is object-fit contain, centred, never cropped.
- **Item pages (every market): picture on the left, text and icons on the right, always.** A real photo's box runs the full height of the text beside it (a little taller if the text is short); the stage behind real photos is white fading softly at its edges in both modes (JD picked option D, `tools/mock/hwphoto`). Drawings keep their own shape.
- **Row thumbnails** (`.rth`, boards / Trends / cards): a real photo fills the thumbnail box whatever its pixel size. Drawings keep their scaled layout (some drawn boxes, e.g. Game Boy, are smaller on purpose; JD may ask to stretch them).
- Hosted now: games, pinball, Pokémon, Magic, **sealed** (`pokemon-sealed/<id>.webp`, `mtg-sealed/<id>.webp`, over `tcBox`) and **hardware** (`hardware/<console>/<n>.webp`, 306 pieces listed in `data/art/hardware.json` [author, licence, page]; `hwObj`; credit line "Photo: author, licence" on the item page unless Public domain/CC0). Admin → Market images has Pokémon sealed, Magic sealed, Game hardware (all Real by default).
- Tapping the item page picture, a listing photo or a basket slide opens the zoom viewer (`openZoom`): pinch / double-tap zoom, swipe up/down to close.

**Motion**
- Phone: forward taps slide in, Back / crumb / swipe slide out (420ms); Explore-row taps and in-page tabs swap in place; desktop cross-fades. **Page movement ignores Reduce Motion** (JD has it on). Never add prefers-reduced-motion to page movement.
- **Explore pages and their market are one page:** `.brbar` taps swap in place; Back/swipe leaves for the page before the market.

**Platform limits**
- Native `confirm()/prompt()` blocked: use `ckAsk({...})`.
- **The Claude artifact can't load outside images** (only its own files, data: and blob:). Real pictures only show on JD's site; inside the artifact every picture falls back to its drawing. That's expected.

**Deals and chat**
- Nothing is bought in one tap (Request to buy / Offer to sell / Offer a trade). A deal exists only when both confirm. Message list shows only what people wrote; workflow lives in the guidance box (`flowOf`/`flowHTML`). Three counters each; offers lapse after 48h. Chats: Active / Done Deals / Archived; Active ⋯ = Archive; Archived ⋯ = Restore / Delete.

**Baskets, lots, collections (Dec 19–20 refactor; JD's model)**
- **Collections belong to profiles.** All my stuff items are Public by default (`priv` = Private); profiles show a collection card/collage. "What you paid" is set only in All my stuff.
- **Baskets are only lots for sale and want lists, always public**, no per-basket boards or likes. No empty or staged baskets (All my stuff is the only staged one).
- **A LOT = one basket, one price, sells only whole.** "Piece it out" = each item its own listing in its own market. A lot has one main market.
- Tags and sub-collections on All my stuff items.

**Superseded Dec 24:** the Dec 23 card colours (Deep Teal All my stuff, blue lots, listing glows, bright green arrow/buttons, white/ink Explore switch) were replaced by the colour list: (Dec 24 afternoon: every basket card is the lot blue in dark / sky blue in light, see section 5); `#ckshdn` neutral (s2, t1 chevron); Explore switch s2/s3. Mocks JD approved: `tools/mock/dec24/` (home, market, item, listing, baskets).

**Other settled bits:** Top 100 is ratings only. A complete set or sealed box is an item with its own market, not a basket. Sealed products use drawn stand-ins (no logos). The Blotter tab exists (sixth on phones). Toolbar: phone Search, Markets, Baskets, Watchlist, Messages, Blotter; desktop Home first.

## 5. What changed Dec 21–24 (newest first; details at the bottom of HANDOFF.md)

**Dec 26 14:50, Baskets opens at once** (version 1798318250-a5c4; JD: "Load to baskets page is a long time"). The page waited for every catalog its items come from, one after another (11 s with items in every market, slow phone, empty cache). Now `viewCollections` draws straight away from `bkEarly` (name, value and market of each item as last shown, kept in `ck-bkseen`; unknown ones are blanks, `.bkwait`), then `drawBaskets` again when the catalogs are in, keeping the sheet, its scroll and Explore. `collInfo` fetches all catalogs at the same time. Check: `tools/check/dec26_baskets.py`; timing: `tools/perf/baskets.py`.

**Dec 26 14:18, speed audit and code cleanup** (version 1798316286-9edc). Nothing should look different except Search's first second. Measured at 4x slower CPU over 150+ pages: median page opens in 0.37 s (was 0.98), again 0.23 s (0.46), longest freeze 0.23 s (0.57).
- **Search:** the page opens at once and can be typed in; rows are placeholders (`SRWAIT`) until the list arrives. The list is now `data/search_idx/0..7.json` (`srRead`, unpacked in slices with `breath()`), `srBuild` makes it from the catalogs (and is the fallback). `topOf` orders only the rows shown. "By X" pages read counts from `data/by_tags.json`.
- **Lists:** `exSortLabel` rewrote its label every frame; now only when it changes. Broad `:has()` rules became classes (`.bkw`, `.swsheet`, `.bkmap`, `.haseds`, `.hcup`).
- **Pictures:** an item with a photo no longer carries its drawing (~280 elements); `drwShow` draws it if the photo fails or is zoomed. `__ckErr` handles every photo error. `artAhead` loads a market's picture list before drawing.
- **Code:** shared `item()`, `noAcc()`, `loadFail()`, `BRMID`, `I_SRCH`; unused functions and overridden CSS removed.
- **Rules from now on:** run `python3 tools/check/guard.py` before each update. Never write `X:has(Y) > *` (guard fails on it). In `standard.css` write weights as `Z66`, not `#zz` repeated; `apply_standard.py` expands them.
- **Still the heaviest** (4x slower CPU): Magic and Pokémon first open ~2.2 s, modern games ~1.9 s, a condition tap ~0.55 s.

**Dec 26 12:04** (version 1798308252-08b2): Done sits just above the keyboard. The page is in a frame that reports nothing about the keyboard, and the phone slides the page to centre the field, so `#kblay`/`MID` work the spot out from the field's place at the tap (measured from JD's four Keyboard test screenshots). JD hasn't confirmed it on his phone. Also You get / You give tinted headings (`section.trside.get/.give`).

**Dec 26 11:45** (versions 1798305435-5a4b and 1798307106-9744):
- Loading pictures, JD picked 1 "Soft sweep": A PICTURE LOADING in `standard.css`. `.hasdrw.rld` takes the same box rules as `.rok` (`:is(.rok,.rld)`), `.rin` fades the tile off, `__ckNo` puts the drawing back when a photo fails or hangs 15 s. Reduce Motion: the light glows in place. Use `overflow:clip` there, not hidden (hidden changes the box height). Check `dec26_loading.py`.
- Empty board: dotted boxes and Help grow white inside, grey outside; no Map button when nothing is posted (`dec26_empty.py`).
- Search fields: 14px hint; typed words stay 16px on phones or iPhone zooms in (`dec26_search.py`).
- `ckVis()` is the one answer for what the keyboard leaves in view. The Claude app shortens the page and iPhone subtracts the keyboard a second time, which put Done at the top. Check: `dec26_done.py` and `dec26_done.py dbl`.
- `itTh(ref,chip)` works for any number of `.ith` in `#intm` (basket tray, price check). `artFresh` redraws a picture built before its photo list loaded. `#ckzoom` shows Funko. Magic names with several printings open the printing picker. Check `dec26_thumbs.py`.
- This market and Reviews line up (`dec26_lineup.py`), the empty board's heading too on phones.

**Dec 26 10:48** (version 1798303702-09f2): an item board with no wants and no sells is white all through (AN EMPTY BOARD in `standard.css`; check `dec26_empty.py`); the five random lines that said "bidding" are reworded. Loading pictures: JD saw no motion in the HTML mockup (it stops under Reduce Motion, likely on for his phone), so it went out again as a video (`loading.py` films it). When building the pick, don't switch it off under Reduce Motion without a visible stand-in.

**Dec 26 10:37** (version 1798303063-dd85).
- **Your own posts on the board** (JD "5", `tools/mock/dec26/own_posts.py`): `.dpyou` filled tag, filled initials, ring on a photo (`--mine`); phone and computer. The Dec 19 frame rules and `dec19/mineshow.py` are gone. Check `dec26_own.py`.
- **Expand all** shares one line with the A to Z switch or the search box above it (`cgEnhance` moves that control into `.cgbar`). Pages with neither (modern Genres, phone Eras / Types) keep it alone.
- **Console page:** the Games / Consoles / Lots switch sits right under the breakdown, above Featured lots; the Consoles and Lots tabs are at least a screen tall. More room under Most items / A to Z, and above the sealed pages' chips (phones). Check `dec26_lines.py`.
- **L2 card docks on the header's line** (was 2px below since Dec 17). Check `dec26_dock.py`.
- **Picked Market / Explore tile:** 1px `--n-edge` (new token, #9199AC / #65718B). 
- **OPEN: loading pictures.** JD's 10:20 video: the drawing shows, flips to the photo, and the item header jumps (`.ghead>.hasdrw.rok` has a different box from the drawing's). Mockup sent: `tools/mock/dec26/loading.py`, five looks; wait for his pick. Plan: style `.hasdrw.rld` (every picture through `imgShow`, and `.pkphoto`) with the pick, give `.rld` the same box as `.rok`, show the drawing only when there is no photo or it fails; then go through all picture places.

**Dec 26 09:28** (version 1798298928-809f).
- **Item picture at the top of the forms** (post, review, add to collection, add to a basket): `itTh(ref or href, chip)` near `pcN`; filled through `trInfo`, the plain chip stays as fallback, and the filled node is put back on each redraw.
- **Picked Market / Explore tile** has the dark edge again (`--n-t2`, 1.5px); the soft `--n-line` edge stays on This market / Reviews only.
- **Done**: when the Claude app shortens the page to end at the keyboard (`innerHeight` drops 120+), `.kbfit` leaves 57px under the dialog's buttons and Done sits in it. When it doesn't, the Dec 26 00:05 estimate is used.
- The title field no longer redraws the form per letter (likely cause of JD's "This ithi"). Set Ref Price's old left-align rule is gone ($ was after the number).
- Checks: `tools/check/dec26_top.py`, `dec26_done.py`.

**Dec 26 00:05: four things** (version 1798265103-8a84).
- **Title and description are back on posts** (JD 23:36; this undoes his Dec 22 removal): right under the price, required on a sell (title starts as the item's name), optional on a want. `f.ptitle` / `f.note` in `openPost`; also in the basket item's listing editor (`openDraftEdit`, required when it goes on the market) and shown on the listing page (Title, Description). Saved notes are no longer wiped on load. General posts keep "What are you selling?" at the top as their title. Posting a whole basket's pieces at once does not ask for a description per piece. Tests that post a sell must fill `[data-f=note]`. Check `dec25/titledesc.py`.
- **The highlight sits on the box you see** (JD 23:39): `.ffr`, set by the script by `pcN` on the field or on the box around it; never style a dialog field's `:focus` by hand. Check `dec25/ring.py`.
- **Done**, where the keyboard isn't reported (Claude app): height from the screen, .3805 letters, .352 numbers, +58 when the app's top bar is hidden (page taller than .895 of the screen), 10px above, 12px from the right.
- **Sell buttons are the sell blue**: Sell These, offer to sell, listing dock; trade buttons got readable words. `dec25/faint.py` scans 13 pages for faint filled buttons.
Known old test failures, not from this: `dec19b/draft`, `dec23/draftsell` (swipe names), `baskets/private`.

**Dec 25 23:35: basket sale buttons green** (version 1798263358-c9c1): `.glgo` (Use $320, Post 3 listings / wants) joins the solid green rule of `.pgo.sendgo` in `standard.css`; its `sl` / `wt` classes are gone. Asked JD: the basket page's "Sell These" (`.pflb.gs`) has the same faint grey look, not changed.

**Dec 25 23:30: the field in use, everywhere** (version 1798263042-1540), JD "Do the same for all price field inputs … all text field inputs too on dialogs": THE FIELD IN USE block in `standard.css` (replaces the 23:08 one) and the script by `pcN` in `index.html`. Every `.pprice` box: $ beside the number, frame in `--pc` (the side's color), cursor. Text fields in dialogs: same frame. Phones: the rest of a `.sheet.post` dialog gets `.ffade` (.3) from focus to blur; finders, pickers and the one-question box don't fade. New price boxes need `${pcN(value)}` on `.pprice` and a placeholder. Fixes 23:08, which had moved the $ in the offer / counter / trade boxes without setting `--n`. Counter's − and + now sit on either side. Checks: `tools/check/dec25/fields.py`, `pricefocus.py`.

**Dec 25 23:08: price field spotlight** (version 1798261699-d2ac), idea 4 of `tools/mock/dec25/price_focus.py`, JD "Try 4": on the post form, the price field in use has a frame in its side's color (want gold, sell blue) and a drawn cursor while empty; on phones the rest of the form fades to .3 (title, message under the price and bottom buttons stay bright). The $ sits beside the number (`--n` = digit count, set in the template). THE PRICE FIELD block in `standard.css`; `#pprice` only, not the offer / counter / paid price boxes. No transition on purpose: the form redraws on every key. Check: `tools/check/dec25/pricefocus.py`.

**Dec 25 20:57: slimmer quantity field** (version 1798253849-e764): the post form's quantity stepper is 28px tall like the pills around it (was 40); the - and + keep a 40px tap area through `::after`.

**Dec 25 20:46: rating stars and Rate button** (version 1798253153-231e): on the deal page, empty stars are gold outlines (`--x-want`) that fill when picked; the chat's Rate button is a link, so the green go-button rule now covers `a` too; a member's empty small stars (`.stars i`) are `--n-t3` (they were `--n-on`, unseen on the page). Check: `tools/check/dec25/rate.py`.

**Dec 25 20:08: softer picked border** (version 1798250924-4aa7), `tools/mock/dec25/switch_soft.py` idea 2 in light and 1 in dark: the PICKED border is now `--n-line` (switch and Market / Explore tiles). The This market / Reviews track is white with a line in light, `--n-bg` in dark on phone and computer (the computer's was `--n-s2`, same as its card).

**Dec 25 19:46: Market / Explore show what's picked** (version 1798249572-0728), idea 1 of `tools/mock/dec25/explore_selected.py`: the same look as This market / Reviews, one PICKED rule in `standard.css`. A tap moves the mark at once across the whole row (Market included), and the swipe back picture gets its own page's mark. Pages with no Market / Explore row on them, as before: the slow-loading "By genre / rarity / type / mint / color" kind (`viewBy`) and several Magic and Funko pages; JD was told. Check: `tools/check/dec25/explore.py`.

**Dec 25 19:22: the picked side of This market / Reviews** (version 1798248125-29af) has one look, `--n-s3` with a 1px `--n-t2` ring, in both modes. The phone reviews board is one step smaller, like the market board. Check: `tools/check/dec25/switch.py`.

**Dec 25 11:41: review colours** (version 1798220478-55f0; mock `tools/mock/dec25/review_colors_final.py`). Reviews have their own tokens: `--x-good` (#065431 / #71B898), `--x-bad` (#6E3B2A / #CE835F), `--x-badf` the Ugh button's fill (#6E3B2A / #83452E), `--x-badon` words on it. Used on the item's reviews, the market's Reviews tab, an open review, the review form and basket votes. `--x-up` / `--x-dn` are for prices, go buttons and Cancel only. Also: first row outlined in its side's colour, lower rows not faded, the verdict fits its column on phones. Check: `tools/check/dec25/revcolors.py`.

**Dec 25 10:51: suggested buy messages** (version 1798217455-87ad) keep the price part and no longer ask to meet (`buyMsg` and `f.msg` in the contact sheet). Check: `tools/check/dec25/buymsg.py`.

**Dec 25 08:32: the board lettered like Trends** (version 1798209110-595c; idea 11 of `tools/mock/dec25/board_ideas.py`). Phone rows: dot and grey name, semibold 14px price and 11px for the other row text (one step smaller since 15:45); price color in `--n-px` (light #384052, dark as before; JD picked this softer shade at 08:52) with grey miles, no outline on the first row, no fading, lines edge to edge. The picked condition is not repeated on rows; it shows when Any is picked, on graded boards (company + grade), and on a row that differs from the pick (`cdPick`/`cd` in `l2Depth`). This replaces the bold condition line of Dec 23. Desktop keeps its layout with the same condition rule and lighter detail text. **A row's photo is only ever the listing's own photo** (JD: "not the items stock photo"); without one, initials. A basket piece now brings its listing photo (`bk.photo`). The Map button keeps JD's bold option B. Check: `tools/check/dec25/board11.py`.

**Dec 24 23:37: board bars twice as strong** (version 1798177058-1d5c), every board, both modes, same want and sell colours. The strength is set in one place: the light % and dark % in the two "Board depth bars" rules of `standard.css`. JD also saw 3 times, 4 times and bright gold / cyan; he chose 2 times and may change it.

**Dec 24 20:05: set the condition anywhere it shows** (version 1798164299-83d0): `openCond` is one small sheet for any piece in any of your baskets. It opens from the condition pill beside the title in the item's pop-up (pencil; "Set condition" when there is none) and from Condition on your own listing (`cdBtn`; a post of your own opens Edit post). The pop-up's details box stays plain text: JD had its Change links removed. Check: `tools/check/dec24/setcond.py`.

**Dec 24 17:07: card grading** (version 1798153632-bba0), Pokémon, Magic and Other TCGs. `TCL` is ten boards: Graded 10, 9.5, 9, 8 to 8.5, 7.5 and under, then TCGplayer's five ungraded steps (`TCNM`=5). Every graded post also carries company + exact grade + optional certification number (`post.grade`, `condName` = the label, e.g. "PSA 8.5"); `TCCO` lists the grades each company really gives (PSA and TAG have no 9.5). One picker everywhere: `grHTML`/`grBind`; label to parts: `grParse`; label to board: `tcTier`. Wants may say any company ("Graded 9"); crossing uses `grFit`. A basket piece sits only on its own condition's board, and a card in a collection is worth its own condition (`byCond` in collInfo). Old saves convert once (`ck-tcg10`). Sample companies and grades come from `tcRows`; sample posts have no certification numbers. Check: `tools/check/dec24/grades.py`.

**Dec 24 16:40: handheld2 merged** (version 1798152020-8a9c): Handheld is 2,597 games from 249 makers (2,198 from the Handheld Museum, facts only, credited). New keys start with `hm`; facts gain Power and Original price, plus Other versions and a museum link. CKDV ck-data-10.

**Dec 24 15:49-16:31 (UI chat)** (versions 1798148964-6afe, 1798150804-9b40, 1798151494-7c04; checks `dec24/{refprice,bkfold,picked,phonefix}.py`)
- **Item pop-up in All my stuff**: a strip of actions, the same list as the swipe tray (`itActs`, `actB`, `itActOn`): Photo, Paid price, Ref price, Listing, Sell, Remove. The facts under it are plain text. The ref price sheet explains what it is for.
- **Baskets (phone)**: For sale lots, Want list lots, Selling, Wants (`bkGrp`) and Explore fold from their labels and stay folded.
- **No "or better"**; top coin grades read "MS-65 and up" / "PR-69 and up" (a grade range, not a want's wording). Chips in sheets start at the left.
- **Selected chips and switches are filled** (section 4).
- **Listing opened from the map scrolls**: the touch lock took the inert map picture kept for the swipe back for an open pop-up; it now skips `inert`.
- **Messages to chat slide** drew the chat 157px high: iPhone Safari still measured from the old scroll. `ckPic` takes off whatever the sticky header's top reads. Waiting on JD's iPhone.
- Board header on phones is three columns (Sellers at the right edge).

**Dec 24 15:26 (UI chat)** (version 1798147600-8dd4; check `dec24/refprice.py`)
- **Set Ref Price** in All my stuff: your own reference price per item (item field `refp`) in place of the market's fair value. Tap the value in a holding's row, the ⋯ menu, or "My ref price" in the item pop-up. Same sheet as the price paid (`openPaid` with `rp:1`, `setRefP`); "Use Market Price" clears it; rows show "My ref".
- `bkCalc(c,I,1)` applies it, only for the owner's Baskets page and collection page (`x.fair` = yours, `x.mfair` = market's). Never pass 1 for listings, lots, profiles or search: they must show the market's value.
- The price stays fixed until changed; the % beside it is still the market's movement.

**Dec 24 15:11 (UI chat)** (version 1798146659-777f; check `dec24/livefirst.py`)
- **Live sections first ("for now")**: groups holding a live market come first on every Markets tab, the Aggregator and the interests picker (`liveFirst` / `grpRank` in `tabDoms`). Collectibles: `GRP1` = Video games, Trading cards, Funko, Toys; then Coins, then the rest in `data/markets.json` order. Member markets don't count as live. A new live market moves its group up by itself.

**Dec 24 14:29 (UI chat)** (version 1798144189-ece9; check `dec24/condfilt.py`)
- **Condition line** on every board row, own rows too, any condition picked (`cd()` in `l2Depth`, `.dpcd`), exactly the condition the person set (no "or better" anywhere, JD 15:43); distance and stars under it.
- **Holdings Filters**: Showing, Basket and Price paid each filter on their own and work together (`PFF` / `PFON`, `PT.sh`, `PT.lot`, `PT.pd`; the single `PT.f` is gone), Markets is a two-column checklist. The active-filter chips have their own row, so the pop-up no longer moves.
- **Collection card time frame** (`bkRngH` / `bkRngOn`, `PFRL` labels): "past month" on the Baskets page card and beside the My Stuff heading (desktop, 14:42) is one drop-down, kept in step (week, month, 3 months, year, since 2023), shared with All my stuff's range (`st.pfRange`); the change, line, heading, side figures and You vs your markets follow.
- Drop-downs whose words are drawn separately: wrap the select in `.srselw` (tap opens the app's list; `smallSelects` leaves it alone).

**Dec 24 afternoon (UI chat), after the colour revamp** (versions 1798136448-766f … 1798142736-4cf3; HANDOFF.md "Dec 24 afternoon")
- **Any condition** on every item board (desktop + phone): `Any` pill first (`data-c="-1"`). `anyCollect(o)` re-renders the viewer once per condition into `ANYC.ms`; `anyMerge` merges (rows tagged `x.cl`, wants price-desc, offers asc, open-price last; fair = mean, sales = sum); `anyPrints` puts the viewed condition's prints first. Every board row shows the condition line (`.dpcd`, see 14:29). Ticket from Any starts with no condition ("Pick a condition", disabled). Phone condition chips are one sideways row (`.gpcond`, skipped by `wrapChips`).
- **Bid → Want** in every visible word. Internal keys (`side:'bid'`) unchanged; where "bid" meant an amount it reads "price".
- **Basket cards** (bkall2, desktop bkhc, `.bmcards>.bmc`, every `.pfw>.pfb` head, basket listing `.bxhero`): dark = the lot blue #123A63 → #0B1D36 (160deg); light = sky #EEF5FD → #CFE1F6, round buttons / range chip / outlines tinted blue. (Teal, marigold, honey and cornflower were tried and dropped.)
- **Item page upper card** (`.ghead`, option D of `tools/mock/dec24/upper`): s2 in dark, hairline edge + soft shadow both modes; its tab track sinks to bg, chosen condition chip s3.
- **Map button** option B (`tools/mock/dec24/map`): raised s3, 1.5px ring, bold, inverse count.
- **Every dialog Send is solid green** (`.pgo.sendgo`: trade offer, counter, request to buy / offer to sell, basket offer, job reply, Send for review); disabled = faded green. Post a want / Place a sell keep their side colours.
- **Cash / trade switch** (`.kindsw`): the pill is cyan when selling, gold when buying, under either choice.
- **Search (phone):** field alone on line 1 (one box, no inner frame), Choose Market + sort on line 2, chosen markets their own sliding line, then Refine. Choose Market sits left of the field everywhere (search page, Add sheet).
- **Toast** placement decided a frame later (rAF) so it lands in the header after a sheet closes.
- Smaller: messages group headers say "N needs you" in red words (no header bells; row bells kept); chat deal box smaller type; swipe Remove tile red; Recent cards' tags follow their side (`--kc` stays contextual in tokens.py); reviews board up/down colours; phone listing crumb one line; sticky market toolbars solid; home sample glow toned, light logo eyes filled; desktop All my stuff card click clears the sub-collection.
- **Rule for the theme pipeline:** `tools/theme/revamp.sh` rewrites index.html from the pre-revamp commit; if it is ever re-run, splice only its `<style>` into the current file (the JS has moved on). New styling goes in `tools/theme/standard.css` + `apply_standard.py`, as before.


**Dec 24 (UI chat): colour revamp, whole app** (version 1798134044-8801)
- Every page, route, dialog and menu on the colour list (tokens at the top of the `<style>`). Light-only rules removed (479 declarations: light mode is now the same page with the tokens' light values), 109 backdrop blurs, 89 shadows, 28 glows, 72 surface gradients gone; 286 dead rules (classes used nowhere) and 197 always-overridden declarations removed. CSS 1.31 MB → 1.19 MB (with the 68 KB standard block).
- Item page (desktop ≥1024): Post a want / Post a sell to the right of the price bar (JD option A). Listing (phones): title and price above the photo, seller card below (option A). Spread pill hidden on phones (board and listing).
- Rebuild from scratch: `tools/theme/revamp.sh <commit before the revamp>`; screenshots of every route in four modes: `tools/check/revamp/crawl.py`, `sheet.py`, `audit.py`.

**Dec 24 (07:40): Explore by tag** (version 1798134044-8801)
- `BYX` (just before the search section) lists, per market slug, the item tags that get a "By X" link in that market's Explore bar. One shared page `viewBy` (route `#by-<market slug>-<tag>`) lists the values with counts; a value opens search filtered to that market and value (`#by-<slug>-<tag>=<value>` jumps straight there; `#in-<slug>` = search inside a market). New tags in the search index: game, tset, rarity, year (Other TCGs); denom, cser, mint, strike, metal (coins); metal, country, year (bullion); fran, year (Funko); year (LEGO). With a market chosen, search's Refine chips show exactly the tags that market's items carry (`srKeys`).
- Other TCGs' main page now has an Explore bar.

**Dec 23 (evening, UI chat)** (details: HANDOFF.md "Dec 23 18:00" onwards, the dated lines 20:03–22:03)
- **Post a want / Post a sell** pills on every item header (`.ghead>.gpost`; phone above the price bar, desktop upper right of the card from 1024px). The board's I want this / Sell Mine row is gone. Reviews mode has Good Stuff / negWord buttons in the same place.
- **Inquire card** (`openCross`): a new want at or above a seller's price (or a sell at or under a want), *or an edit of an existing post's price that now meets the other side*, shows sellers/wants it crosses: Inquire (sends a request at their price, holds your post off the board, `ck-holds`, hold bar in the chat) or "Just post my want". Crossing uses `mergeMine` for the post's condition from any page. Check: `dec23/crossing.py`.
- Desktop market tab bars 38px in 44px tracks; titles don't wrap; picked items slide in. Desktop Trends ruler: one copy, the lens slides.
- All my stuff (desktop): card 9fr / 11fr beside Sub-collections; no All / New tag cards, zero-item tags get none; **Collection button, Show everything, or tapping the chosen card again clears tag + search + Filters**; the Showing bar (`PFCARSEL`) is its own full-width row 3 under both (grid rows: pfset 4, pfh 5, pfperf 6, pfbelow 7). Holdings rows are cards; Public/Private a plain switch with no toasts.
- Lot / want-list cards restyled (see Card colours); desktop icon row `.pfico` removed with its handler and CSS. "Manage My Baskets and Listings". Basket piece listings use the item's picture (`x.art` before `x.draw`; caption "Catalog picture. No seller photo yet").
- Home (`#welcome`, desktop only) sample basket in the new look: SNES lot 12 Item Lot $1,240, Zelda want list 7 Items $460, All my stuff 24 items.
- Sheets: no sideways play (`.sheet{overflow-x:hidden}`; the post sheet's footer was 4px wider). Item page: the line under the title sits 18px below the post buttons.
- **Resize flashing fixed:** crossing 760px redraws at once on the matchMedia change (was a 150ms debounce that showed the new layout's CSS on the old page).

**Dec 24 (morning): new markets merged** (another chat; version 1798117040-44cc)
- Live now: **Other TCGs** (`#otcg`, 18 games, 198k cards, refs `ot:`), **LEGO** (`#lego`, 18,468 sets and 17,435 minifigures, refs `lgs:`/`lgf:`), **US coins** (`#coins`, 3,037 coins in 50 series, refs `cn:`) and **Bullion** (`#bullion`, 18 programs, refs `bu:`). **Funko** grew to 19,187 Pops (series like "Metallica" now searchable) with 14,412 photos; handheld has 77 more photos with a credit line.
- Code for each market lives in `tools/<market>/*.js` and is spliced in by `tools/<market>/wire.py` (already run; don't run again). Tests: `tools/{otcg,lego,coins,handheld}/tests/func.py` and `smoke.py`.
- Market homes have no Post a want / Place a sell buttons now (UI chat change), so the tests open the finder through the hidden `[data-deal=a]` control.
- Queue history and price caveats: `docs/QUEUE_markets2.md`. Prices in these markets are sample values until the reference-price layer lands.

**Dec 23 (morning)**
- Maker pages (`#maker-*`): Systems are a picture grid like a series list (`conItem`: console photo or drawing, name, "1972 · 28 games · About $385"); header figures in one row.
- Item photos: full height beside the text; white soft-edge stage (option D). Row thumbnails: photos fill the box.
- **Ruler colour** (selected tab + icon, selected chip, lens): matches the big cobra in the cobrakind mark: light mode **#185A86**, dark mode brightened teal **#2DD4BF** (cobra is #14897A). Light rules near "light mode ruler colour" (color-scheme:dark ones); dark rules `html:not([data-theme=light])` just before the FONT GUARD.
- Another chat added the **Handheld electronic games** market (399 games); pull before editing and check `get_artifact`'s version before publishing (other chats publish too).

**Dec 22 (night): performance pass**
1. **Light mode without the page flip.** No full-screen backdrop-filter pane any more: every CSS colour is `light-dark(LIGHT,DARK)` (`tools/theme/ld_compile.py`, LIGHT = what the old flip made), `html[data-theme=light]:root{color-scheme:light}`. Former `#ckinv` turn-backs are `color-scheme:dark;filter:none`; hero art, Leaflet canvas, map tiles and cvshot keep the flipped look with `filter:url(#ckinv)` (box-relative filter region; the old 10000px region failed at DPR 2). CSS data-URL pictures: `var(--lduN)`; brightness() filters invert in light via `--ldinv`. Dark mode is pixel-identical; light matches except real pictures now show true colours. Compare tools: `tools/theme/lddiff.py light|dark` (REF=dir), `tools/style/cssdiff.py REFDIR`.
2. **Selector cost:** multi-arg `:is()` split into one-arg `:where()` + never-matching `:not(#zzp)` padding (same specificity), `:not(svg|*)` via `@namespace svg`. One rule kept as written (`#zzsel x4` brbrowse rule).
3. Picture arrivals swap in at most 6 per frame (`__ckOK`); Recent cards drawn ahead skip the fade (`.mpartf.nf`); idle art drawing waits while scrolling (`__ckScrT`).
4. Swipe-back copies: far-off parts copied as empty boxes (`ckTrimMark/ckTrimCopy`).
5. Wheel-scrolling the page turns off hover (`body.ckwh`), never on touch.
Result (headless): Recent scroll slow-frame time roughly halved, light mode now same as dark. JD: light mode "bad", dark "ok" before; ask how it feels now.

**Dec 22 (day):** sealed photos, ticket title/description removed, BMS sample panel, desktop shared header (Watchlist/Messages/Blotter), rows option A, Baskets header like Markets, Holdings picked bar, Explore switch in the bell coral (light), map radius steps 10/50/100/200/any, map item index fix, home "Search everything" and "Trends and Top 100" cards.

## 5b. What changed Dec 19–20 (newest first; details in HANDOFF.md)

**Dec 21: the back-swipe flash, root cause** (HANDOFF Dec 21 (1)): the returning page's market sheet (z-index 3) drew over the swipe picture while it settled; now the page is held beneath it (`body.ckland`) until the picture goes, `attop` is set before, drawn art is deterministic, pictures keep animated looks. Picture vs real page: 0 changed pixels (`dec21/swapdiff.py`).

**Dec 20 night: back-swipe jump and keyboard** (HANDOFF Dec 20 (42)–(43))
- Back swipe "flash" = the page froze then leapt 85–177px. Fixed: a `:has()` on a `style` attribute made every style change cost ~17ms (now a class `.pfmv`); no universal `body.ckback *` rule (animations paused from JS); underlay built ahead in idle (`idleU`); 130ms catch-up glide. 1×: first move 70ms (was 345).
- KEYBOARD KEEPER: every field (not chat) centred above the keyboard with room; pop-ups fitted to the visible area while typing (`.ckkb`); no swipe-close while typing; form sheets close only from grab bar/title; scroll closes keyboard only in search boxes; no Done pill in chat; Inter everywhere except wordmark and drawn art.

**Dec 20 evening: pictures and iPhone stability**
- **Small picture copies (thumbs):** cards and rows use `<base>/thumbs/<same path>` for a folder once `thumbs/<folder>/_ok.webp` exists in the bucket; the item page hero, listing slides and the viewer use the full picture (`data-full`). Missing small copy → full picture → alt host. Why: full-size Magic scans (488×680, ~1.3 MB decoded each) ran iPhone Safari out of memory and the tab reloaded. `tools/art/thumbs.py` makes them from JD's zips (fit 360×420, WebP q74) and uploads with boto3.
- **Pictures load ahead:** market rows draw cards ~1000px sideways ahead (was 360px); pictures in drawn rows load at once; other scrollers load all their pictures when within ~1 screen; page pictures start ~1 screen early (`ahead()` in the image observer).
- **Zoom viewer** on the item page picture; listing/basket zoom reuses the picture that actually loaded (`zoomReal`).
- **Listing/basket "Catalog picture"** fills its frame (an old listing-photo rule had pinned real pictures at their pixel size, top-left).
- **Rows keep their sideways scroll** in slide and swipe-back pictures (scrolled boxes are marked before cloning; index mapping broke when offscreen shelves were emptied).
- **Docked market sheet:** no gold line under the header (plain edge when `.attop`).
- **Flash fixes:** `rld` (loading: img invisible over the visible drawing) / `rok` (loaded: drawing hidden); loaded URLs in `__ckok` render as `rok` at first paint; failed URLs in `__ckbad` skip the img; copies of loaded pictures get `decoding=sync`; Recent cards drawn once draw at once (`__ckart`); iOS tap highlight off.
- **Resets:** SNAP keeps 3 page copies (was 8); `ckRest()` stops the sheet sliding back up after swipe back; phone message field scrolls into view when the keyboard opens.
- **Real pictures by default:** retro, modern, pinball, pokemon, magic default to Real when CK_IMG.base is set (an admin's saved mode wins). `CK_IMG={base:'https://img.cobrakind.com',b0:…,alt:<raw CDN>}`: a failure at b0 retries the raw CDN once and switches base for the visit.
- **USA box art:** 311 games re-matched to USA/World scans ("Image - Games USA box fixes.zip" sent to JD, upload pending).

**Dec 20 day: Baskets page and All my stuff (desktop)**
- Baskets page: **My Stuff** hub (grey wings with value / sell-now / gain | buyers / demand / sold, "You vs your markets" strip, centre card opens the collection), then **My Baskets and Listings**: Lots / Individual listings cards left, manager right (sortable headers, search, filters, always 8 rows tall, empty state centred).
- All my stuff page: tag/sub-collection **carousel** that filters a **Holdings table** (Item, Market, In basket, Tags, Showing, Price you paid, Value, ⋯; sort, search, Filters pop, pick → Sell / Add to basket; 12 rows then scroll), Totals 6 across, then Performance.
- Header banners with the spectrum wash on Markets, Baskets ("Bundle up, buttercup."), Watchlist, Messages, Search; header chips filter their page.
- Messages: phone pull-up sheet, desktop chat opens in the centre pane, grouped chat rows. Watchlist and Messages share one grouped-list look.
- Home: "Your collection, managed." section and "First of its Kind Two Sided Marketplace" label.

**Dec 19:** info bar fixed heights; own posts spotlighted on boards; edit in place; desktop board type; simplify audit (no Join bar on items, Sold by row, own-listing ⋯ menu, simpler post sheet); Messages back as a tab; Blotter back; collections refactor (above); the add-items builder; draft listings; lot rules; market Reviews as one list on phones; market picker with Listings history; many font/size fixes.

**Earlier (Dec 14–18), in brief:** sealed products engine (`TCGS`), Explore switch (Cards | Sets | All etc., `XSCOPE`/`xsBar`), desktop Top 100 podium, speed pass, arcade backfill + Mature games, page transition standard (`routePush`, `ckBake`, `snapPut`, `freeze`/`underlay`), L2 board, Recent tab shelves, listing ribbons.

## 6. Map of the code

- **Routing:** `route()` fires `ck:routed`; `NAV.h`, `stack`, `goBack()`, `PREVH`; slides `routePush` with page pictures from `ckPic` (clone of #app); swipe back `freeze`/`underlay`/`SNAP` (`snapPut`, max 3), `ckRest`; `ckBake(src,clone)` prepares clones (empties offscreen `.mprecm` shelves, keeps heights, sync-decodes known pictures). `TABSEL` decides in-place swaps.
- **Pictures:** `imgMode(mk)` (generic / drawn / real; `IMGREAL`, `IMGP` admin settings in db `settings/images` + ck-imgp), `imgBase()`, `TH` + `thumbUrl()` (small copies), `imgShow(gen,mk,draw,url,src)` builds `.hasdrw` + `.drwov` drawing + `img.rimg` (onload → `rok`, onerror → thumb→full→alt→`__ckbad`). One MutationObserver (just before `const gameSrc`) runs `full()` (big places get the full picture), `ahead()` (preload) and the rld→rok upgrade for every inserted `img.rimg`. `svgU` makes SVG ids unique. Zoom: `openZoom(SL,start,onClose)` (items `{html,cap,bg}` or `{raw,ar,mw,html}`), `zoomReal`, the item-hero click listener just above openZoom.
- **Market pages:** `MPCFG`, `mpMount`, `mpData`, `mpSt`; tabs `mpRecent` (shelves: first 3 cards drawn, the rest via IntersectionObservers rooted at the panel / row), `mpStats`, `mpTop`, `mpLotsTab`, `mpRev`. Hero `heroFix`; Explore `xsBar` / `brPanel`.
- **Item pages:** `itemPage(o)`, `l2Depth` board, pull-up sheet `lfMeasure`/`pinCut`/`--mpcut` (`.mppin`, `.attop` when docked), `ihPush` (listing history).
- **Listings:** `viewPost(key)` (slides `SL`, `[data-zoom]`, `.ppart`), `POSTREG`.
- **Baskets / collections:** `viewCollections` → desktop `bkMgrShell` / `bkMgr` / `bkHubFill` / `bkPerf`; `myStuff`, `st.colls`, `openGoLive`, `openCollAddItem` (builder), `bkCopyMove` (Sell some), `bkPubSheet`, `openPaid`, tags `bkTag*` / `openSubColl`, `collOf` / `collCardHTML`, `commAll` / `commBaskets`, `bkLst`, `bkMain`, All my stuff page `pfLay` (PW2 grid, carousel `[data-pfcar]`, table `.pftbl`).
- **Messages and deals:** `viewMessages`, `flowOf`, `openContact`, `openTrade`, `createDeal`, `arcSw`, `thRmd`.
- **Markets data:** Pokémon `pkmnData`/`viewPokemon`, Magic `mtgSets`/`viewMtg`, games `GMK`/`viewGames`/`viewAllGames`, Funko `FXT`, arcade `arcData`, search `srIndex`/`SRF`.

## 7. Gotchas

- **Two chats publish.** Pull first; re-check `get_artifact` right before `publish_files`; if the version moved, pull again and re-test.
- **CKDV** (currently `ck-data-11`) is the data cache key: bump it whenever any `data/*.json` changes, or phones keep old data.
- After changing any item's tags or titles, **rebuild search**: `python3 tools/search/build_index.py` (~10 s), then `tools/search/verify_index.py`, then publish `data/search_idx/*.json` and `data/by_tags.json` with index.html. Phones keep the old page until reloaded (JD saw "10,939 Pops" until a refresh).
- Market code for Other TCGs / LEGO / coins / bullion / Funko / handheld was spliced in by `tools/<market>/wire.py` (already run): **edit index.html directly; don't re-run wire.py**.
- Funko photos: `data/art/funko.json` values are 1 (photo under the Pop's own id) or another id (shared photo of a folded duplicate); `fkObj` reads both. Don't revert to `${m.i}` only.
- Market panel rows: drawn Funko/LEGO boxes with no photo need the holder-width rule after `.mppanel.mp-st .hrow>.rth .rthi{zoom:.37!important}`; if you restyle those rows check `#fk-10856` (Freddy Funko #08) still shows its drawing.
- Market homes have no Post a want / Place a sell buttons; the market tests open the finder through the hidden `[data-deal=a]` control. If `dealBar()` is ever removed, tell the markets chat.
- Coin and bullion prices use a sample spot table (`CNSPOT`); TCG prices are TCGplayer-derived and need a licence before launch (`docs/QUEUE_markets2.md`).
- Never put `</script>` in a JS comment. Code at the very end of the main script is outside the block: there `app` isn't the page and `st` isn't reachable (use `document.getElementById('app')`).
- CSS is layered with high-specificity overrides: check the computed style, and win with ids in `:is(#zz#zz…,tag)` when needed. Old rules can silently override new pictures (e.g. `.ppart > :not(.pm) img{width:auto!important}`).
- Clones of the page: never map elements between the page and a clone by index after `ckBake` (it removes nodes). Mark elements with a data attribute before `cloneNode`, then find by mark.
- iPhone Safari: masks on scrolling rows break taps; duplicate SVG ids blank drawings (`svgU`); backdrop-filter keeps stale backdrops (`glassKick`); message box must be 16px; `content-visibility:auto` shelves count as 417px until drawn (`shelfHold`); async-decoded image copies blank for a frame (`decoding=sync` for known pictures); too many full-size pictures = the tab reloads.
- Claude iPhone viewer: use `--ckvh` (measured), not `100dvh`.
- Native lazy loading never looks sideways inside a scroller, and IntersectionObserver rootMargin doesn't extend past a clipping scroller: preload per row (`ahead()`).
- **Never use an attribute selector on `style` inside `:has()`** (every inline style change re-checks the page). Avoid universal rules keyed on a body class (`body.x *`): adding the class restyles every node. ~170 `:has()` rules on big containers still make some class changes cost 30–50ms (lfOff/lfMeasure): convert to render-time classes if more speed is needed.
- `| head` on a long script can kill it (broken pipe) before it finishes: log to a file.
- JS string offsets are UTF-16: cut large functions with node, not Python offsets.

## 8. Outstanding items

**Open from the markets chat**
- Group "By rarity" for Other TCGs by game (~250 rarities in one list).
- Sneakers market: waiting on JD (open version vs licensed data). Next markets: vinyl/CDs, learning toys, digital pets.

**Offered Dec 24, not answered:** desktop Search still has A to Z alone on its own row (phone fixed); Post a want / Place a sell could go green like Send.

**Known check failures (not caused by recent work):** `dec20/mgr.py` (2), `dec20/tags.py` (4) and `dec19/mineshow.py` (3) expect older layouts; `dec23/crossing.py` needs `/tmp/bk/bx.py`, which isn't in the repo. `dec23/ownacts.py` and `dec16/more.py` (FAILS 2) fail the same way on older commits.

**JD is in the middle of (Dec 20 night)**
1. **Uploading the small copies.** thumbs.py made 137,325 copies in `~/cobrakind-thumbs` (mtg, pokemon, pinball). `aws` couldn't install (Homebrew wants Xcode Command Line Tools on Ventura), so the script now uploads itself: `pip3 install boto3` then `python3 ~/Downloads/thumbs.py --zips ~/Downloads --upload` (asks for the Spaces key + secret; skips what's already uploaded; marker last per folder). Afterwards: reload the app; if cards don't switch within an hour, purge the CDN cache for `thumbs` only (bucket → Settings → CDN → Edit → Change → Purge CDN Cache → tick `thumbs`). Then confirm the Magic market stops resetting on his iPhone.
2. **USA box fixes zip:** upload to `games/` (same paths) and purge `games/*` on the CDN.

**Asked Dec 23, not answered yet**
- Whether wide console photos may crop slightly to fill (offered), whether drawn thumbnails should stretch to fill like photos, whether the light-mode ruler blue should go darker.
- Fair value: all sample formulas except Magic (Scryfall USD) and sealed (TCGplayer market price). JD asked where it comes from; PriceCharting (paid) was suggested for games/consoles. Nothing decided.
- Ribbons (For sale / Wanted) on the listing's big photo: JD said they were missing; tags show on shelves and the listing card corner. Asked whether he wants one on the big seller photo.

**Waiting on JD's iPhone (can't reproduce here)**
0. Check the back swipe (no jump) and keyboard on every field on his iPhone.
3. Flashing (older note): the row jump is fixed; JD still reported "flashing" — ask for a timestamp in a recording. Check whether he has reloaded the latest version first.
4. Resets: should stop once thumbs are live (memory). If not, next levers: fewer page copies, smaller shelves, check SNAP clones.
5. Swipe-back sheet slide (`ckRest`), message field scroll on keyboard open.
6. Some items' real pictures fail on his phone (Royal Flush pinball shows only the drawing; Mole Mania, Pit-Fighter, Lolo 2 earlier): check those files exist in the bucket.

**Pictures, open**
7. Arcade, phones and cars pictures aren't hosted (arcade zip not on JD's Mac; can be rebuilt). Drawn-mode colours still come from the old (non-USA) scans; TheGamesDB rows not checked for region.
8. (fixed Dec 22 night: light mode shows real pictures and drawings in their true colours now; no page invert.)
9. Games box art (400px wide) has no small copies (little gain); add `--folders games` if memory is still tight.

**Offered, not started**
10. Convert the ~140 remaining Space Grotesk stacks (hero banners) to Inter.
11. Sealed products in markets' Recent shelves; item page speed (~1.3s at 4× CPU); Magic complete-set markets; Funko "Other lines" shows 6 of 14; baseball cards via `TCGS`/`XSCOPE`.

**Older open questions:** simulated Top 100 weekly moves; Top 100 vs item-page counts; trade page piece links; basket live health / automatic lot pricing / wish-list matches; licence-blocked sources (ACCOUNT_FOR_LATER.md).

**Infrastructure (parked):** backend (JD leans to a DigitalOcean droplet, FastAPI + Postgres at api.cobrakind.com, away from the trading relay VPS); map provider key (`CK_MAP`); data licence checks (Funko, phones, TCGplayer); member-market items in Search.

## 9. Checks worth knowing (`tools/check/`, each prints `FAILS 0` or `ERR []`)

- **Core:** `err.py`, `err_light.py` (need the 8765 server); markets: `tools/{otcg,lego,coins,handheld}/tests/func.py` and `smoke.py`; `jump.py` (slow); `hero_sweep.py [light]`.
- **Keyboard / swipe start (Dec 20 night):** `dec20/kbkeep.py [routes]` (env KBOFF, LIMIT, AUTOLINK), `dec20/ticketkb.py`, `dec20/kbmsg.py`, `dec20/swipestart.py` (env CPU). Harness needs `/home/claude/files.json` (list_files output, `[]` works). `testimg/` is gitignored: recreate stand-ins if missing.
- **Pictures (Dec 20):** `dec20/thumbs.py` (small copies, full on big places, fallback), `dec20/ahead.py` (rows preload), `dec20/lightbox.py` (zoom viewer, swipe down, swipe back), `dec20/rowkeep.py` (row scroll in slide/back pictures).
- **Dec 23:** `dec23/crossing.py` (Inquire card, incl. price edits), `collnew`, `tabswipe`, `sheetdrag`, `stuckpos`, `afterbar`, `draftsell`, `l2live`, `qty`, `ticketkb`, `offerbtn`, `mkchips`, `mkpick`, `rowrm`.
- **Baskets / All my stuff (Dec 20):** `dec20/fonts.py` (no Space Grotesk), `dec20/mgr.py` (hub + manager, 504px list), `dec20/tags.py` (carousel + table), `dec20/chips.py`, `dec20/addstay.py`, `dec20/chatmenu.py`, `dec20/kbclose.py`.
- **Transitions:** `dec16/swipeback`, `push`, `liveback`, `rmo`, `fades`, `holdedge`, `pinswipe`, `dockback`, `tuck`, `sheetup`; `dec19/exswipe`, `xsback`, `recback`.
- **Boards, posts, deals:** `dec16/mptabs`, `l2live`, `panel_dark`, `wantart`, `rvsheet`, `deal`, `dealbtn`, `mybtns`; `dec19/mineshow`, `ribbon`, `editstay`, `lapsed`, `rvone`, `cancelstay`.
- **Messages:** `dec19/rmchat`, `unreadfind`, `msgactive`, `msgback`, `xall`; `chat/keyboard`, `chat/flow_actions`, `chat/room_layout`.
- **Baskets older:** `dec19/refactor`, `nobshow`, `bxlist`; `dec19b/addback`, `draft`; `baskets/*`.
- **Sealed / Top 100:** `sealed/func.py`, `func2.py`, `top100_func.py`.
- **Speed:** `l2sheet/scroll_perf.py` (frames while scrolling a market panel and an L2 board at 4× CPU; a few long tasks are normal noise), `tools/bench/bench.py`.
- Screenshot helper: `dec19b/shot.py` (`out hash "js@@js"`, env D=phone, L, W, H, PRE).

**Speed and safety tools:** `tools/check/guard.py` (2 s, before every update), `tools/check/samepix.py OLD.html [routes]` (old and new builds pixel by pixel), `tools/perf/pages.py OUT.json [routes]` (every kind of page; ~25 min for all), `tools/perf/taps.py` (common taps), `tools/perf/prof.py ROUTE open|idle|scroll` (what a page spends its time on), `tools/perf/deadcss.py`, `tools/perf/deadjs.py`.
