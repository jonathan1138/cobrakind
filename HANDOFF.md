# Cobra Kind — handoff for a new session

This file is the summary to paste or attach when you start a new chat.

**New chat? Read `NEW_CHAT.md` first** — the current start-here summary, the publish procedure and open items. This file is the full history.
It covers what the site is, how it's built, what's done and what's still open.

## What it is

Cobra Kind is a two-sided marketplace site. It works like "Reddit for markets." Every item has its own market:
- What people want (bids) sits on the left in gold.
- What people have (offers) sits on the right in jade.
- A Reviews mode shows likes (blue) and dislikes (coral). (Renamed from "Ratings" on Dec 3. Code still calls it `ratings`/`rated` internally; item links end in `-reviews`, and old `-ratings` links still open.)

JD (the owner) works phone-first, sends screenshots, and wants changes tested before they're published.

- Live artifact: https://claude.ai/artifact/VmUx6XrrUCBQYFwruAe5wX
  - Artifact slug: `e8f5d546-b451-4ff9-9c31-1138eff5dc02`
  - Latest version: 1798117040-44cc
- Everything is static. There is no backend yet. Member data (posts, deals, watchlist, collections, member markets, admin decisions) lives in the browser's localStorage.

## Design rules JD has settled on

- **Colors and type**
  - Black background, Inter and Space Grotesk fonts, a modern sleek glass look.
  - **Minimal first (core rule, Dec 5).** Aim for as little on screen as possible: glass, sleek, toned down. Solve with styling and placement before adding elements. When two controls sit near each other, tell them apart by their style and their rank, never by adding labels, frames or extra rows:
    - *Primary switch* (what kind of view, e.g. Markets / Listings / Reviews): outlined pills, with the selected one in the uniform selected style.
    - *Secondary filter* (what is shown inside that view, e.g. Games / Consoles / Accessories / Baskets): plain text tabs sitting on the divider line, the selected one white and bold with a 2px white underline, no pill, no fill.
    - *Chips* (narrowing a list): the uniform selected style (white 10% fill, 50% white outline, white text).
  - Marigold `--cobra #F5B82E` is the want side. Cyan `--kind #67E8F9` is the have side (were gold #D9A520 and jade #3FB8A6 until Dec 4). Both are used in every market. Per-market color pairs were tried and rejected.
  - Likes are `--like` (blue). Dislikes are `--dislike` (coral).
- **Market boards**
  - Boards use grey glass tiles that step down from grey to black by price tier, reaching black at the 5th tier.
  - Headings and prices are in the side colors.
  - On an item's order book there's a thin centre line. Swiping on it scrolls the page.
- **Item pages** (Dec 3)
  - The info bar (last price, spread, fair value, volume) sits right under the picture. On phones the price change always goes on its own line, so the bar keeps one height for any price.
  - Switching This market / Reviews must not move anything: both modes use the same info-bar layout (`.figs.f4`, plus `.rv` in Reviews) with a reserved second line, chips have a fixed height, Reviews adds a hidden spacer row (`.gpb.ghost`) when the item has editions, and `addBack()` keeps the breadcrumb's back button after redraws. It runs from a MutationObserver on `#app`, so the button is back in the same frame; it used to come back one frame late, which made the page jump on every condition switch (seen on desktop). Checked at 375, 390 and 430 px.
  - **Desktop control row (Dec 3, layout C).** On wide desktop (1000px and up) the switch and the chips sit in one centered glass capsule (`.ctlrow`, 62px tall): the This market / Reviews switch (360px), a thin divider, then labelled groups of round glass chips (the picked chip glows in its colour). Labels (`.gpl`): Condition (Mileage for cars from 1990 on, `condName`), Decade (`edName`), Reviews from. `.ctlrow` is display:contents on phones and narrow screens, so those are unchanged. No jumping when switching This market / Reviews: the chip area holds both chip sets stacked in one cell (`.gpcur` is the live one, `.gpalt` is a hidden copy of the other mode with its data attributes removed), so it always takes the size of the larger set. On phones `.gpcur` is display:contents and `.gpalt` is hidden. The spacer rows (`.ghost`) are only used on phones now. Group labels use the dim `--smoke` colour. The label and chips are always centered as a group in their half of the bar (equal padding on both sides of that half). Each chip row (Decade, Mileage, Condition, Reviews from) is always one line: `fitChips()` (run after every redraw and on resize) adds `.tight` then `.tighter` (smaller chips) when a row overflows, and if it still does not fit the row scrolls sideways (no scrollbar) with the picked chip scrolled into view. Options A, B and the Layout switch were removed. Desktop (761px and up) spacing was trimmed: crumb, item header, book, sections, filter bars, hero. Add to my collection / Watchlist / Share are 34px tall on desktop.
- The This market / Reviews switch is two large halves with colour dots and live counts (wants and offers; reviews and like %). Condition and edition filters below it are light outline chips.
- **Market main pages** (Dec 3)
  - Two groups, kept visually different on purpose:
    - **Search**: one bordered panel (`.brgrp`) holding a search-icon label (`.brlab`) and the shortcut cards (`.brquick`: All games, By console, ...). Raised cards with colour dots; on phones they scroll sideways and the right edge fades until the end. These go to other pages.
    - **Markets | Listings | Reviews** chip tabs (`.lmtabs.inband`, built by `MODEBTNS()`) sit inside the top of the board's frame (`.hotb` or `.bframe`) and switch what it shows. `renderBand()` adds them with `bandTabsIn()` after every draw; clicks re-render the page through the function saved by `bindBand()`. Styled like the item page's condition chips. Same on the aggregator. `bandToggle()` now returns nothing.
  - The large two-part switch (`.modesw`) is only on item pages (This market / Reviews).
  - Browse pages (All games, By console, By maker, By series; pinball All machines / By maker / By era; cars All cars / By make / By decade) use the same Search panel via `brPanel()` in `gameLinks`, `pinLinks` and `carLinks`. The current page's card is lit in its own colour and scrolled into view on phones. The right-edge fade is an overlay on the panel (`.brgrp::after`, hidden by `.atend`), not a CSS mask on the scroller: masks on scrolling rows break taps in iPhone Safari. Page order everywhere the panel exists: breadcrumb, Search panel, title and lede, then (browse pages) the find field (`BSRCH`) and the list. The panel sits in a `.brbar` row (`.brtop` on market pages, above the hero `<h1>`; `.brsub` on browse pages via `brPanel()`) with a small **Browse** box (`.brbrowse`) on its left. Browse links to the market's main page (its board: Markets / Listings / Reviews) and is lit there; on browse pages it is unlit and is the way back to the board. The gold button beside browse-page titles reads "Back to Browse" (in `BHEAD`). Counts come from `BRC`, filled by `load()`.
  - Tapping a row on a market board opens the item with that row marked (`fromBanner()`): a solid border in its side's colour, a tinted fill, a pulsing glow (`.fromglow`), and a tip bubble with an arrow (`.fromtip`). The tip is a light card with a red border and pulsing red glow, in two parts: a welcome on top ("Welcome to the <item> Marketplace. Every buyer and seller for this item is here: buyers on the left, sellers on the right.") and a red section next to the arrow about the tapped post ("This is the buyer's post you tapped. Noah P. wants to buy it for $364." or "This is the item for sale you tapped. Raj D. is selling it for $12."), with **See the post** / **See the listing** and **Got it**. It sits above the row when there is room (so the red section is by the arrow) and flips order when it has to go below. A "Don't show me this again" checkbox at the bottom sets localStorage `ck-notip`; after that the row is still outlined but no tip appears. It can be turned back on in Settings > Notifications > Tips > "Show board tips" (`#me-notifications`, `[data-tipsw]`). It pulses until one of those or a tap on the row. Once acknowledged (`st.fromAck`) the tip stays gone and the glow dims. The old "Outlined below" note is hidden; its outline was being overridden by board styles.
- **Watchlist** (Dec 3): when empty it shows a "Build your watchlist" heading and one centred "Search markets" button (`.wlsearch`, to `#search`; not `.wlgo`, which is the "Go to market" link on watchlist groups) and white text explaining the star (`ICO_STAR`) watch icon. No market-specific links. The header search placeholder reads "Search every market".
- **Post pages** (`viewPost`): on phones the top shows only a prominent **Message** button (outlined in the counter side's colour); the main action lives in the sticky bottom bar, filled solid in the counter colour (gold "Buy it" on items for sale, jade "Send an offer" on wants). On desktop, where there is no bottom bar, the top keeps the main button (filled) plus Bid for it / Message.
- **Messages** (`viewMessages`): sleek glass. My bubbles are a faint gold-tinted glass, theirs neutral glass, 14px text. The typing bar (`.cbar`) is one row: an "Offer" chip (`data-mo`), an auto-growing message box, and a round gold send arrow (`.csend`). Quick replies sit under it in a collapsible `<details class="qrd">` (closed by default, open state kept in `st.qrOpen`) and come from `smartQR(th)`: up to 3, skipping anything already asked or answered and moving to next steps. Sample replies come from `sampleReply()`, matched to the question.
- **Deals need both sides** (Dec 3): nothing reads message text to make a deal. A deal is recorded only when the person confirms. When the other side agrees to a Buy request or offer, or a new want/listing meets someone's price on the board, their message is a proposal (`deal:1, price`) shown with **Confirm deal at $X** (`data-cdeal`) and **Not yet** (`data-ndeal`); only Confirm calls `createDeal()`. Accepting a counteroffer they sent is still an immediate deal, since both named and accepted the price. `settleThread()` no longer creates deals. A deal confirmed in chat starts at step 1 (Confirmed) on the deal page, so nobody confirms twice.
- **Deal guidance** (Dec 3): the conversation header shows a filled gold **See the deal** (`.seedeal`) once a deal exists. The chip by the message box is **Deal** (`data-dealbtn`): with no deal it opens the "How deals work" sheet (`dealSheet()`, text from `dealHow()`) with Make an offer / Got it; with a deal it opens the deal page. Until a deal exists, a muted note sits at the top of the conversation (`.dealnote`). The deal page has a "How deals work" section (`details.dhow`), open the first time (`st.dealHowSeen`).
- **Messages grouped by market** (Dec 3): the conversation list is grouped by market (`mktOf()`: Retro video games, Modern video games, Pinball, Cars and trucks, Funko, m/<handle>, Member additions, Other) in collapsible `<details class="thg">` with counts and an unread dot. The open conversation's group is always open; closed groups are kept in `st.thgClosed`.
- **Deal flow** (Dec 3 review). Steps: Matched, Confirmed, Handoff arranged, Paid, Done.
  - No suggested places or times anywhere. The handoff step says to work it out in Messages and has "We've arranged it". Sample replies no longer name places.
  - "Your turn: ..." (`.dturn`) on the deal page; the Deals list says "Your turn".
  - Every step posts a status line in the chat (`from:'sys'`, `.sysm`, `dealLog()`): confirmed, handoff arranged, payment sent/received, done, canceled with reason.
  - Cancel asks first and needs a reason (`cancelDeal()`); the reason goes to the chat.
  - Only one open deal per conversation; other proposals show "A deal is already open in this chat".
  - Buyer finishes with "Mark done and release payment" (money held until then) and has "Report a problem" (stand-in).
  - Finished deals show on the item's "Recent deals nearby" as "Your deal with ..." (`doneDealsFor()`).
  - Finished deals also set the item's **Last price** (with the change from the sale before) and add to **Volume**, on the info bar and in watchlist rows. `dealPrints(href, condLabel)` gives your finished deals newest first as sales, matched to the condition the post was in (conversations and deals now store `cond`; deals store `doneTs`). Only your own deals for now, since they live in this browser. In Stage 2 `dealPrints()` reads everyone's finished deals from the server and the rest stays as is. Until then a test deal mixes with the sample prices.
  - Still open, needs a backend: marking the listing "deal pending" for everyone, reminders when a deal stalls, the other side's own confirmations and rating, price changes after a deal, real disputes.
- **Requests, not purchases** (Dec 3): nothing is bought in one tap. On items for sale the button is **Request to buy** (form: "Request to buy from <name>", note "This is a request, not a purchase..."); on wants it is **Offer to sell** ("Send sell offer"). Chat labels: Buy request / Sell offer / Bid.
- **No repeat requests** (Dec 3): one open request per listing per person (`reqState()`: 'deal' / 'pending' / ''). With a request pending, the post button reads "Request sent · See your chat" and request buttons go to the chat instead. Message on a post you already talk about opens that chat. A request can be withdrawn in the chat (Withdraw on your request; `closeReqs()` also runs on Not yet, declining a counter, countering, and canceling a deal). The send button disables on first tap. The chat blocks sending the same text twice in a row and more than 3 messages in 30 seconds.
- **Action needed bell** (Dec 3): a red ringing bell (`.abell`, `BELL`) marks conversations where the person must act (`needsAction()`: a proposal to confirm, a counteroffer to answer, or an open deal not yet done). It shows on the Messages tab and header button (`updMsg()`, refreshed on every `saveDeals()`), on the conversation row and its market group, on the Deal chip (red, `.cmo.alert`; tapping it scrolls to and flashes the proposal or counter, or opens the deal) and on See the deal.
- **Car posts** (`openPost`): one mileage control. Model years 1990 and later (or no year picked yet) use mileage bands: wants pick bands (Any, Under 30k mi, ...), sells type exact miles and the band is set from it. Before 1990 the chips are condition (Concours, Excellent, Driver, Project) and the miles box shows beside them. `milesBand` only turns off once a pre-1990 year is chosen.
  - Wants only / Offers only was discussed: if added, do it by tapping a column heading to expand that side, not as more switch options.
- **Navigation**
  - Market tabs are Markets | Listings | Reviews. Listings is the middle tab and the default on every visit.
  - The mobile header shows the logo and JD only.
  - The bottom toolbar has Markets, Watchlist, Search, Collections, Messages and Blotter.
- **Lists and wording**
  - Lists use one row per item; tap a row to open it.
  - Section names: Blotter (my buys and sells), Deals, Listings, Collections, My markets, Watchlist.
- **Desktop button sizes (Dec 3):** JD wants sleek, compact buttons on desktop, nothing big. Scale (761px and up, block "one compact button scale" near the end of the CSS): main actions 40px tall (post page actions, `.pgo`, sheet send buttons), default 34-38px (`.btn`, Show more, filters, chips), small 30-32px (`.pbtn`, Save/Share/Report). On post pages the main action, Bid for it and Message sit in one row. The Search panel's shortcut cards are slimmer too. The want/sell pair under boards is shorter. Phones keep their own sizes. Keep new desktop buttons inside this scale.
- **Width and long titles (Dec 3):** on screens 1240px and wider the page content (`.w`, header included) is 1180px max instead of 1240px. Long titles end with "..." instead of wrapping: item, post and deal page titles use `h1.clip` (one line on desktop, two lines on phones, full title on hover), and ticker titles, series cards, car make tiles, pinball spotlight cards, timeline bars and list rows are single lines. The text on cartridge artwork still wraps on purpose.
- **Listing titles (Dec 3):** every post has a short listing title and longer notes. Board rows on item pages show the listing title, not the item's name: your own posts show "You" plus the title you typed (`ltitle` in `st.posts`); sample posts get one from `postDesc()`, seeded by member, title, side and price, so the row and the post always match. Post pages show a "Listing title" card above the notes ("What they are looking for" / "About this item", or "Your note to sellers" / "Your description" on your own posts). Sample notes come from `postNotes()`. Your own post shows no notes card if you left notes empty. Boards on market main pages, the hub and the aggregator still show item titles.
- **Post ticket price note (Dec 3):** the line under the price (`#pstat`) only says "You will be the best bid on the board." (a want priced above the top want, or no wants yet) or "You will be the lowest ask on the board." (a sell priced below the lowest ask, or nothing for sale yet). Otherwise it stays empty (it keeps its height, so nothing moves). The old "This meets the lowest ask... matched right away" and "Your bid would be number N" lines are gone.
- **Bad language filter (Dec 3):** posting a want or sell (listing title, notes, and the "what are you selling" title for uncatalogued items) and posting a like/dislike review are blocked when the text has offensive words. The field gets a red outline and a note with the word masked ("Remove s*** to post"); it clears when you type. `badWords(text, allow)`: strong words (`BADX`) are caught inside other words, milder ones (`BADW`) only as whole words, so Assassin, cockpit, Scunthorpe, spicy, flame retardant and car "tranny" are fine. Also catches number swaps (sh1t), repeated letters (fuuuck), spaced letters (F U C K) and starred spellings (f*ck). Words in the item's own catalog title are allowed (Dick Tracy, Jackass). Not yet on chat messages, member market names or catalog additions; in Stage 2 the same check should also run on the server.
- **Front page groups (Dec 3):** group panels are plain and always open (a fold feature was tried and reverted). Collectibles starts with a full-width **Live now** panel listing every open market in A to Z order (member-made markets included). Inside each group, open markets are listed first. Open markets are marked only by the green dot and brighter text, never a green border (front page and search page).
- **Front page tabs (Dec 3):** Aggregator, Collectibles, Electronics, Vehicles, Real estate, Jobs, Services, Community, Everyday goods (last). The Collectibles tab keeps the internal key `items` (routes `#m-items`, saved prefs). Electronics (key `electronics`) shows the `electronics-and-tech` domain in markets.json: Phones and computers (cell-phones, computers-and-parts), TV, audio and gadgets (electronics), and Cameras and vintage tech (moved out of Collectibles). Everyday goods (key `everyday`) shows the `everyday-goods` domain; its first group is now Home and furniture. Each tab has its own TAB_TITLES, TAB_LEDE, TAB_ICON and sample ROWS. On desktop the tab labels are 16px so all nine fit in one row at 1240px and wider; narrower windows scroll them.
- **Market hero on desktop (Dec 3):** on the game, pinball, car and Funko home pages (761px and wider) the Browse / Search bar sits on its own full-width row above the title, and the art sits beside the title. This stops the chips (All machines, By maker, By era...) from clipping when the window is narrow. The page's hero div uses `display:contents` for this (CSS block "desktop market heroes"). Phones are unchanged.
- **Colour rule (Dec 3):** gold means want and jade means offer (blue/coral for review likes/dislikes), so the rest of the interface is neutral. Browse/Search chips have no coloured dots and a neutral glass active state; era cards, maker lists (pinball, Funko, cars), console/maker cards and the timeline are neutral (CSS block "fewer colours" pins `--mc`/`--gt` to neutral on those). Breakdown bars (BKC, region) and ERAC are warm-grey ramps. Item artwork (cartridges, cabinets, cars, Funko boxes) keeps its colours. Don't add new accent colours to menus or filters.
- **Black and white (Dec 3):** white text on pure black, no grey panels. `tools/style/mono_sweep.py` rewrote 247 neutral grey/glass backgrounds in the CSS to black (solid) or transparent (see-through), skipping artwork, hover and selected states. A block at the end of the CSS ("black and white") sets `--bone:#fff`, lighter neutral `--mist`/`--smoke`, makes `--s1`/`--glass` transparent and outlines panels with white hairlines. The market board and hub boards have no gold/jade side glow and no tile fills; rows are black with hairlines. Selected controls (condition chip, This market/Reviews, Browse chips, era cards) are a white outline on black. Gold and jade remain only on want/offer prices and headings, rating stars, Live dots and the logo. Keep new UI to this: black surfaces, white text, hairline outlines.
- **Tile titles (Dec 4):** in market mode, post titles on the market board and item titles on hub Listings tiles are gold on the want side and jade on the offer side, and prices are white (CSS block "tile titles in CK colours"). Scoped with `.w:not(.rt)` and `#band .split:not(.rated)` so Reviews keeps white titles and blue/coral numbers. Option B (coloured titles and coloured prices) was also mocked up; switching is a one-line change.
- **L2 board (Dec 4, option 3 of the polish mockups):** market board rows in market mode form one warm paper sheet per side (`#F4F1EA`), rows joined with thin rules, top and bottom corners rounded. Black titles, `#5A5650` small text, black initials circles, prices in deep gold `#9A6E00` / deep jade `#087A6A` (brand gold and jade are too pale on paper). The want/offer title colouring is overridden to black there; it still applies to hub Listings tiles. The phone dock buttons (I want this / I have it) and the tab bar are solid black so the paper doesn't show through their blur. CSS block "L2 board". Other mockups JD saw: brand-colour price pills, colour edge with black prices. Still being explored.
- **Independent board columns (Dec 4):** the market board (`itemPage`) no longer pairs a want and an offer in one `.lvl` row. It renders `.lvls.two` holding two scroll containers, `.lvcol.ca` (wants / likes) and `.lvcol.cb` (offers / dislikes), each a list of single-cell `.lvl` rows, so each side scrolls on its own (max 7 rows tall) and the shorter side simply ends. Selectors like `.lvl>.l` / `.lvl>.r` still work. The tapped-post tip scrolls the post's own column (`hit.closest('.lvcol')`). An empty side shows only the dashed 'Be the first' button, no paper behind it.
- **L2 cards v2 (Dec 4):** square corners (no radius on cards or columns). Each card is a two-line grid: the title runs across the top in regular weight (not bold); the second line holds the member line and the price, with the price toward the centre (wants: price right, offers: price left). Desktop rows 74px (`--rowh`), phone 58px; on phone the avatar sits on line 2 and the offer thumbnail is hidden. `.who`/`.tx` are `display:contents` so their children join the grid. The board behind the cards is abyss `--board:#112233` (a blue-teal blend of the cyan offers and the navy page; deep teal #0E2228, jade inks #0F1A19 to #14231F, petrol #0F1F29 and lagoon #0F2630 were also tried). `--board` is set on `:root`, so the market board, the Reviews board and the market home boards (Markets / Listings / Reviews, `#band .bframe` and `.hotb`) all use it, with their cards see-through on it. (on trial with the dark outlined cards; darker jade #0F1A19, oxblood #1C0F10 and espresso #1A1410 were also tried). A thin rule (white 14%) runs under the Wants / Offers header across the full width of the board.. A 10px (phone 6px) gap separates the two sides. The board's middle figure now shows '–' instead of 'Match' when one side is empty.
- **L2 card rounding (Dec 4):** cards are joined again into one sheet per side with thin rules between rows, and the sheet has 8px rounded corners (7px on phone). Separate cards with gaps were tried and dropped.
- **This market / Reviews toggle (Dec 4):** a quiet segmented control: hairline track, 13.5px medium labels in `--smoke`, the selected side a faint white fill (9%) with white text, no outline. Same size in both modes (jump test passes).
- **Sheet corners and Reviews board (Dec 4):** each board column uses `clip-path:inset(0 round 8px)` (7px phone) so the top corners stay rounded while scrolling, including on iPhone Safari. Reviews mode (`.w.rt`) now matches the market board: oxblood board, paper sheets with ruled rows, black avatars, review text across the top (up to 2 lines, regular weight), member line and the agree button on the second line toward the centre. Agree counts are deep blue `#1F64B0` (likes) and deep coral `#B94B26` (dislikes) on paper; a pressed agree button fills with that colour and white text.
- **iPhone board fixes (Dec 4):** the first and last card in each column carry their own rounded corners (8px, 7px phone), because iPhone's bounce scroll pulled the cards away from the column's rounded top and showed square card corners. Columns use `overscroll-behavior:none` (no bounce on iOS 16+), and the paper hover tint only applies on devices that hover, so a tapped card doesn't stay darker on iPhone.
- **Post page photos (Dec 4):** the note under the photo carousel ("Swipe for more. Tap a photo to zoom. Photos are stand-ins..." / "Tap the picture to zoom.") is removed on both want and listing pages.
- **Watchlist empty state (Dec 4):** the Search markets button is an outlined pill (hairline white outline, white text, 44px tall, medium weight) instead of a solid white button.
- **Search sort (Dec 4):** in the search index each item gets `nl` (1 when the title does not start with a Latin letter or a digit, e.g. Japanese or Chinese titles). A to Z and Z to A sort those titles after all the Latin ones; they are still found by searching.
- **L2 prices (Dec 4):** market board prices are regular weight and the same size and font as the card title (Inter 14px, 12.5px on phone). Every price is deep gold (wants) or deep jade (offers); only the first card in each column (best want, lowest ask) is bold.
- **Post page Message button (Dec 4):** on phones it is 42px tall (was 52px) with 15.5px text, 6px below the price block and 14px above the Save / Share / Report row so the visible gaps above and below it match (the big price has extra space under its digits); desktop unchanged.
- **Post page side label (Dec 4):** the "For sale" / "Wanted" label (`.ppside`) has no side padding, so it lines up with the title's left edge (it kept chip padding after its background was removed).
- **Hub board cards (Dec 4):** the Listings and Reviews cards on market home pages follow one rule. Titles are white, regular weight; the number (price or %) is the only colour (gold wants, jade offers, blue likes, coral dislikes), regular weight. On phones each card is three lines, left aligned in both columns, each line cut with '…': title 12px, number 13.5px, details 10.5px, with a small grey 'Listing ›' text link on the number line instead of the outlined pill; all cards are the same height. Desktop keeps its row layout: title 14px, number 17px, details 12px. This replaces the gold/jade tile titles from earlier.
- **L2 dark cards (Dec 4, trial):** the market board and the Reviews board now use the hub card look instead of paper: separate outlined cards (1px white 16% line, 8px radius, 7px phone, 6px gap) on the oxblood board, white regular titles, grey details, translucent initials circles, bright brand colours on the numbers (gold wants, jade offers, blue likes, coral dislikes; best bid/offer still bold). Prices 17px desktop / 13.5px phone; titles 14px / 12px; details 10.5px on phone. CSS block "L2 board, dark cards like the hub boards" overrides the paper styles above it; deleting that block (and the small fix block after it) brings the paper sheet back.
- **Browse button (Dec 4):** quiet like the This market / Reviews switch: hairline outline (white 14%), 13px medium label, thinner 18px icon, grey when not selected. Selected = faint fill (white 6%) with a slightly brighter outline (white 30%) and white text, no thick white border. The selected Browse/Search chip (e.g. By console) uses the same selected look.
- **Selected look (Dec 4):** every selected control uses one style: fill white 10%, 1px outline white 50%, white text (bordered controls set border-color; borderless ones use an inset shadow). Covers the Browse button, Browse/Search chips, This market / Reviews, condition chips, Markets / Listings / Reviews pills, breakdown dimension buttons, segmented controls (Games / Hardware, Community board / Following / My collections, A to Z), Start a market segments, collection filter chips and the home market chips. Navigation tabs (front page tabs, tab bar) keep their underline/colour style, and the watchlist star stays gold. CSS block "one selected look everywhere". Use this for any new selected state.
- **Hub board modes don't jump (Dec 4):** the Markets frame (`#band .hotb`) now matches the Listings frame (`.bframe`): same padding (8px desktop, 5px phone), same tab-pill position, and the same height. `syncBandH()` (next to the addBack MutationObserver) measures the Listings frame and stores it in `--bandh`; `.hotb` uses that height (fallback 562px desktop / 507px phone) with its list scrolling inside and Show more pinned at the bottom, and the Reviews frame uses it as a minimum.
- **Hub board headers (Dec 4):** "Most wanted" sits on the same centre line as its sort menu (its line-height equals the menu button height: 34px desktop, 28px phone). Header sizes one step smaller: Markets title 19px desktop / 15px phone; Listings and Reviews column titles (Wanted near you, For sale near you, Best reviewed, Most disliked) 16px desktop / 15px phone.
- **Hub board tab alignment (Dec 4):** the Listings and Reviews columns have no top padding and tighter outer padding (5px left / 6px right desktop, 4px phone), so their headers ("Wanted near you", "Best reviewed"...) start at exactly the same top and left as "Most wanted" in Markets, and the cards line up with the Markets cards' edges. On phone the column title line is 28px tall like the Markets title. Measured identical in all three tabs.
- **Hub board header rule (Dec 4):** Listings and Reviews have a thin rule (white 14%) running the full width of the frame **above** the column headers, centred between the bottom of the Markets / Listings / Reviews pills and the top of the header text (`.split::before`, `top:var(--rl)`, `--rl:-2px`). The middle divider (`.split::after`) starts at that rule and runs down; it no longer runs up beside the pills. Purely drawn lines, so frame heights are unchanged (no jump).
- **Type balance (Dec 4):** JD wants no oversized stand-outs; when in doubt go a step smaller or tighter. Exception: the front page title "Every market, both sides." keeps its original 54 / 29.64px (`.w.hero.hubhd`). Current sizes (desktop / phone): other page titles (market home heroes, console, collections, messages, start a market) 40 / 26px, maker hero 48 / 30, market item title 34 / 19, post title 32 / 23, post price 40 / 30, section headings 21 / 18, group headings 17 / 16, figures row 20 / 16, board spread 21 / 17, Wants / Offers labels 17, era numbers 21 / 17, recent deal prices 22 / 16, big action buttons 15. CSS block "type balance". Post page photos on phone sit inside the page margins (rounded 12px) instead of running edge to edge.
- **Brand colours on navy (Dec 4):** wants / buys and the "cobra" half of the logo are marigold `--cobra:#F5B82E` (was gold #D9A520); offers / sells and the "kind" half are cyan `--kind:#67E8F9` (was jade #3FB8A6); review likes are green `--like:#4ADE80`; dislikes pink `--dislike:#FB7185`. Every hard-coded old gold/jade (hex and rgb) was replaced too. Cyan was chosen because it stands out most on navy (contrast about 12.6 vs 7.5 for jade); marigold brings the buy side up to balance it. Older notes that say gold/jade mean these colours now.
- **Saved colour palette (Dec 4, JD's reference):**
  - Page: navy ink `#0E1524` (`--pg`). Text white.
  - Wants / Cobra: marigold `#F5B82E`. Offers / Kind: cyan `#67E8F9`. Likes: green `#4ADE80`. Dislikes: pink `#FB7185`.
  - Board colours (behind cards): **Abyss `#112233`** (L2 market board and Reviews board, `--board`), Deep teal `#0C2A2D` (tried on the market home boards; the first deep teal `#0E2228` was too close to petrol to see). The market home boards (`--hubboard`) are now **abyss `#112233`** too, same as L2, Petrol `#0F1F29` (tried on the market home boards), Lagoon `#0F2630` (tried on the market home boards). Earlier: jade ink `#101C19`, oxblood `#1C0F10`, espresso `#1A1410`.
- **Review action colours (Dec 4):** in review mode every action uses the review colours: Post a like / Like it in green, Post a dislike / Dislike it in pink (hub board buttons, market page buttons and phone dock), and the Like / Dislike tag in the review sheet. The warm near-black `#121110` left in UI backgrounds (deal page headers, sheet footers, collection market chips, market hero) now uses `var(--pg)`; artwork keeps its own dark tones.
- **Page colour (Dec 4):** the page ground is a variable, `--pg` (set in `:root` at the end of the CSS), now navy ink `#0E1524`; theme-color meta matches. Every solid black background in the CSS (90 declarations: body, header, panels, buttons, dock, tab bar, sticky filter bar) now uses `var(--pg)`, so changing that one value recolours the whole site. Text stays white. JD was shown black, navy ink and jade ink side by side; navy was picked because it pairs with the oxblood market board (jade plus oxblood read red/green). Use `var(--pg)`, never `#000`, for new solid backgrounds.
- **Text boxes and dropdowns are 16px on phones.** iPhone Safari zooms into any field under 16px when it is tapped (this broke the chat box). A rule near the end of the CSS enforces it; keep new fields at 16px or more.
- **Never use** real box art, logos or character likenesses. Artwork is a generic stand-in.

## Files

```
index.html               the whole app: inline CSS and JS, hash routing via route()
data/markets.json        market directory: domains > groups > categories
data/platforms.json, data/p/*.json, search.json, search_facets.json, franchises.json
                         video games (about 64,000 on 73 consoles), by console.
                         platforms.json `mk` is 'retro' or 'modern'
tools/games/             the scripts that built the new game lists (see Video game markets)
data/pinball.json, pinball_meta.json   pinball (about 6,300 machines, IPDB)
data/cars.json           cars and trucks by model
data/funko.json          Funko Pop! Vinyl: 10,939 Pops in 73 lines
data/funko_more.json     other Funko lines: 12,247 items in 14 product-type markets
img/                     a few photos
```

## Live markets and routes

| Market | Routes |
|---|---|
| Retro video games | `#games`, `#consoles`, `#all-games`, `#makers`, `#maker-<maker>`, `#franchises`, `#fr-<series>` |
| Modern video games | `#modern`, `#mconsoles`, `#mall-games`, `#mfranchises`, `#mfr-<series>` |
| Both game markets | `#p-<console>`, `#g-<console>-<i>` (the console decides the market) |
| Pinball | `#pinball`, `#pinball-all`, `#pm-<id>` |
| Cars | `#cars`, `#cars-all`, `#car-<slug>` |
| Funko Pop | `#funko`, `#funko-all`, `#fseries` (by line), `#fs-<line>`, `#funko-ex`, `#fk-<id>` |
| Other Funko | `#fx-<type>`, `#fxi-<id>` |
| Member markets | `#new-market`, `#c-<handle>`, `#c-<handle>-about`, `#c-<handle>-mod`, `#c-<handle>-i<item>` |
| Hub and other pages | `#m-<tab>`, `#m-aggregator`, `#search`, `#watchlist`, `#collections`, `#me-*`, `#admin` |

- The other Funko types are minis, wobblers, pocket, dorbz, action, plush, pint, apparel, hikari, proto, pins, pez, soda and other.
- `LIVE` maps a category slug to its live route. Categories without one open a preview page at `#cat-<slug>`.
- `itemPage(o)` draws every item page. Each market supplies `fooMarket()` (wants, offers, prints, fair), `fooRatings()`, `fooBand()` and `fooRated()` for the hub board, a finder for "Post a want", and its own branches in `hrefRef`, `wlCalc` and `collInfo` for the watchlist and collections.

## Video game markets (Dec 3)

Video games are two markets now:
- **Retro video games** (slug `video-games`, kept so saved watchlists and posts still work; `#games`): everything up to the PS3, Xbox 360 and Wii generation. 64 consoles. Added after Dreamcast: PS2, Game Boy Advance, GameCube, Xbox, Pokémon mini, N-Gage, DS, PSP, Xbox 360, PS3, Wii.
- **Modern video games** (slug `modern-video-games`, `#modern`): 3DS, PS Vita, Wii U, PS4, Xbox One, Switch, PS5, Xbox Series X|S, Switch 2. Its Search panel has All games, By console and By series (no By maker: only three makers).
- Code: `GMK` holds each market's name, category slug and routes; `gmOf(p)` gives a console's market; `PM(m)` lists its consoles; `gmCat(key)` gives the category slug. `viewGames`, `viewConsoles`, `viewAllGames`, `viewFranchises` and `viewFranchise` take the market. `st.gm` remembers the last one (the post finder shows modern popular titles there). `MCLASSICS` is the modern "best known" list. Modern prices are lower and flatter (`MULTM`). The launch-year timeline sizes itself from the market's years (`--tlc`).
- Where the new lists come from (built by `tools/games/`, paths inside the scripts point at a scratch folder):
  - PS2, GameCube, Xbox, Xbox 360, PS3, Wii, PSP: Redump lists in the libretro database. GBA, DS, 3DS, Vita, Pokémon mini: No-Intro lists there. Release years, publishers and genres from niemasd/GameDB, libretro metadata and the VGChartz 2024 dataset.
  - Wii U, PS4, Xbox One, N-Gage: VGChartz 2024 dataset (retail-tracked titles, plus established publishers).
  - PS5 and Xbox Series: VGChartz plus the PlayStation store list (andshrew/PlayStation-Titles, MIT, updated daily) and the Xbox title list (jnetu/XboxAllTitle). Store titles are kept only when an established publisher put them out, so most digital-only filler is left out.
  - Switch: the Nintendo Revised cart list (via niemasd/GameDB-Switch) plus blawar/titledb for July 2025 on.
  - Switch 2: Wikipedia's List of Nintendo Switch 2 games (CC BY-SA), released titles through Dec 3, 2026 (`tools/games/switch2_wiki.txt`).
  - Known gaps: some years are store dates rather than launch dates; a few big third-party PS5 games had to be added by hand; titles can differ slightly between consoles (VGChartz uses colons, No-Intro uses dashes).
- Series (`franchises.json`): 727 series; new games are tagged by title prefix, and older consoles were tagged only for series the catalog did not have yet (Resident Evil, Halo, Call of Duty and so on).

## Member features (Reddit model)

- **Catalog additions.** Members add missing games, pinball machines and Pops. They go to the admin console (`#admin`) for review, and approved items get `#cx-<id>` pages.
- **Member markets.** These work like subreddits.
  - Who can start one: member for 30 days, at least one completed deal, a rating of 3 stars or more.
  - When starting one, members set a permanent name and address (m/handle), a group, a description, catalog or described, up to 3 item details, a condition scale, Public or Restricted posting, up to 5 rules and first items.
  - The creator is the moderator. Moderators approve item suggestions and posting requests, edit settings and add moderators.
  - Our team approves new markets in the admin console's "New markets" tab before they show in the directory.
  - Preview categories have an "Open this market" button.
- Seed samples:
  - "Funko Soda" is a live member market. It overlaps the official Vinyl Soda market and could be removed.
  - "Vintage Pyrex" is a pending market.
  - "Grogu with Cookie (Flocked)" is a pending catalog addition.

## Data sources and licenses

- **Games:** see Video game markets below.
- **Pinball:** Internet Pinball Database (IPDB). Credited on the pages.
- **Cars:** US Car Models Data (CC BY 4.0) plus hand-added older models.
- **Funko Star Wars, with box numbers:** funko.fandom.com (CC BY-SA). Credited.
- **Other Funko:** the open Funko Pop Database, `github.com/kennymkchan/funko-pop-data`.
  - It is MIT-licensed and was last updated in January 2021.
  - It was downloaded through the fork `andrewfowl/funko-pop-data`.
  - The author built it by scraping, and its image links point to hobbyDB. Check the terms with hobbyDB or Funko, or license a data feed, before a public launch. No images from it are used.
- All prices, people, distances and comments are sample data.

## localStorage keys (browser-only data)

```
ck-profile ck-interests ck-tabs ck-agg ck-watch ck-wlclosed ck-wlsort ck-wlgorder ck-saved ck-savedposts
ck-posts ck-rates ck-deals ck-threads ck-follows ck-colls ck-collposts ck-colllikes ck-cplikes ck-lastpost
ck-reqs ck-cat ck-uph ck-conds ck-mktcolors ck-boards ck-mig-boards ck-notip
```

## How to run and test

- The data loads with `fetch`, so serve the folder rather than opening the file directly:
  ```
  cd site && python3 -m http.server 8765
  ```
  Then open http://localhost:8765.
- **Testing used Playwright with Chrome** at a 390x844 viewport with mobile and touch turned on.
  - The app's functions aren't global, so drive it through `location.hash` and localStorage.
  - `route()` logs errors to the console.
- **Syntax check:**
  ```
  node -e "const fs=require('fs');const h=fs.readFileSync('index.html','utf8');for(const s of h.match(/<script>([\s\S]*?)<\/script>/g)){try{new Function(s.replace(/^<script>|<\/script>$/g,''))}catch(e){console.log('ERR',e.message)}}"
  ```
- **Editing pattern:** Python scripts with an "assert the match appears exactly once" replace helper. New CSS goes before the last `</style>`.

## Open items

1. JD still needs to test member markets: start one, suggest an item, moderate it, approve it in admin.
2. Items in member markets don't show in the main Search yet.
3. Decide about the "Funko Soda" sample now that Vinyl Soda is an official market.
4. Funko data stops at January 2021. Newer Pops come from member additions or a licensed feed.
5. Earlier backlog:
   - a Rent and Buy split for real estate
   - replace the Twilight Zone placeholder photo
   - collection cards on the profile as one row
   - maybe remove the "Every market, both sides" hero or the "Open now" line
6. Stage 2: real accounts, a database and sign-in, so member data is shared instead of stored per browser. Discussed Dec 3, parked to revisit:
   - **Backend, not decided:** Supabase (recommended: hosted sign-in, database, permissions, photo storage, backups; standard Postgres, so it can move later) or JD's own new DigitalOcean droplet (api.cobrakind.com, FastAPI + Postgres; JD leans this way). Keep it off the relay VPS, which runs live trading.
   - **Sign-in:** all four. Email link and email/password first; Google needs a free Google developer console setup; Apple needs an Apple developer account ($99/yr).
   - **Domain:** stay on github.io for now.
   - **What is shared:** public = wants and listings on the boards, member ratings, Reviews, member markets, catalog additions. Private to the two people = messages and deals (still stored on the server so the other person receives them and can confirm). Anonymous = finished deal prices feeding item market value. Private to you = watchlist, saved posts, settings.
   - **First slice when it starts:** sign-in, profiles and shared posts, then member ratings.
7. Put the site on GitHub (see README.md). It's about 9 MB in 65 files, far under GitHub's limits.
- **Post photo outline (Dec 4):** the photo carousel (`.ppcar`) draws its 1px outline (white 14%) as a `::after` overlay above the photo, so the rounded edge shows all the way round (it used to be an inset shadow that the photo covered at the corners and top). The box also clips with `clip-path: inset(0 round 12px)` (10px desktop) so iPhone keeps the corners rounded while swiping.
- **Bottom bars (Dec 4):** the phone tab bar (`.tabbar`) is see-through glass: navy ink at 30% (`rgba(14,21,36,.3)`) with a 14px blur, a touch more tint than the scrolled header. The floating buttons on market and post pages (`.dock .btn`, e.g. I want this / I have it) are solid navy ink `#0E1524` (`--pg`), not see-through; a filled cyan / marigold primary button on a post stays filled.
- **Phone filter dropdowns (Dec 4):** on phones (under 1000px), when any filter chip row on an item page (decades, mileage, conditions, editions) would run past the screen, those rows turn into dropdowns side by side (`wrapChips()`, `.chipdds` / `.chipdd` / `.chipddb`; the chip rows stay in the page hidden with `.ddhide`, and picking an option clicks the matching chip). Each button shows a small label (Decade, Mileage, Condition) and the current pick; the label drops out when the pick is too long to fit. The menu is the glass `.menu` used by the board sort menus. Rows that fit stay as chips (e.g. Everyone / Owners / Collectors). JD rejected the earlier even-grid version (too many rows). The chip area still keeps the tallest height seen on the page (`min-height` on `.ghead .gp`), so switching to Reviews does not move the board.
- **Main market tabs (Dec 4):** Live markets, Collectibles, Vehicles, Electronics, then the rest (`TABS`; Live markets is drawn by `hubHead`/`viewHub` as tab `live`, route `#m-live`, not part of `TABS`). Live markets lists every open market (`liveCats()`, from `LIVE`, one entry per market so the two car categories show once): pinball, retro video games, modern video games, cars and trucks, Funko Pop first (`LIVE_TOP`), then a thin rule (`.livesep`), then the rest A to Z. The landing page still opens on Collectibles. Collectibles no longer has its own "Live now" panel (the tab replaces it); its open markets still sort first in their groups with the cyan dot. Aggregator is no longer a tab. Under the tab bar, on every tab and on the Aggregator view, sit two buttons in their own halves (`.hubbtns`): Aggregator (left) and Start a market (right), each 30% of the row wide (at least 144px on phone, so both match), with even space above and below. The "Open now…" note is gone.
- **Info bar (Dec 4):** the four-figure info bar on item pages (`.figs.f4`: Last price / Spread / Fair value / Volume, or Like it / Top like / Top dislike / Good buy?) keeps four equal columns and a fixed height (52px phone, 56px desktop), and its figures sit centred between the two rules (`align-content: center`, cells top-aligned so the labels line up). In Reviews view the figures used to hug the top rule because an empty placeholder line (the space for the Last price change) still took room; it is hidden now. A short try at spreading the columns by their text width was undone: JD meant the up-and-down centring.
- **Review chips per side (Dec 4):** the Post a like / Post a dislike sheet (`openRate`) takes its chips from `RATE_TAGS[cat].like` or `.dis`, so a dislike never offers praise like "Fun to play". Sets exist for video games, modern video games, pinball, Funko Pop, cars and trucks, classic cars, and a general fallback (`_`); each also carries its own sample line for the text box (`pl`). Switching between Like it and Dislike it clears the picked chips. When editing an older review, any picked chip that is no longer in the list still shows so it is not lost.
- **Text fields (Dec 4):** every text field and text box allows selecting, cutting, copying and pasting (`user-select: text`, iOS callout on); selected text shows cyan (`::selection`). Focus is clearly visible: `.pin` fields get a coloured border and soft ring by sheet (want = marigold `.isbid`, sell = cyan `.issell`, like = green `.islike`, dislike = pink `.isdis`, other sheets white 60%); search boxes (`.favsrch`, `.bsr`) get the white 60% ring; the price box keeps its underline in the side colour. A small round clear button (`.fclr`, one shared element moved next to the focused field) sits at the far right of any focused text field or text box that has text; tapping it empties the field and keeps the keyboard up so you can retype (it fires an `input` event so the form state updates). Number-only fields (price, miles) do not get it. The browser's own search clear button is hidden so there is only one.
- **Item page cards (Dec 4):** Recent deals nearby, Collectors who own this and (pinball) Parts and mods that fit are collapsible cards styled like "About this machine" (`details.rdeals`; Parts and mods is now `details.rdeals.rmods` instead of a plain section): one thin outline round the whole card (`--gline`, 10px radius), title 14px / 15px desktop Space Grotesk bold with its small line under it, chevron at the far right that flips when open, and the content inside the card. Deal rows are a single line (price left, condition / date / distance right) with thin white 10% rules instead of the heavy white lines; parts rows use the same thin rules.
- **Breadcrumb spacing on phone (Dec 4):** the back button / breadcrumb row (`.crumb`) has 12px above and 10px below on phones, so the back button no longer sits right under the header or against the picture below.
- **Mode switch height on phone (Dec 4):** the This market / Reviews switch on item pages (`.modesw.giseg`) is 47px tall per button on phones (was 52px; 42px was too tight), with 3px padding round the pair. Desktop is unchanged (46px).
- **Glass column headers (Dec 4):** on the market home Listings and Reviews boards, each column's header (title + sort menu, `#band .split .half>h3`) floats over its list on light glass (abyss at 50% with a 5px blur, drawn on `h3::before` so the sort menu's own glass still works). `glassHeads()` measures the header, then gives the list that much top padding and the same extra height, so the frame keeps its height (no jump) and cards scroll up under the header instead of being cut off at it. Re-measured on resize. The middle line between the two columns (`.split::after`) is drawn above the glass (`z-index: 5`), so it runs unbroken from the rule under the tabs to the bottom.
- **Page follows a fast flick: removed (Dec 4).** A version that scrolled the page up when a side list was flicked to its top (and let lists chain into the page) was tried and taken out: JD found it hijacked scrolling. The lists are back to `overscroll-behavior: none`; do not bring this back unless asked.
- **Glass header on item boards (Dec 4):** on item pages, the board's Wants / Offers (or Likes / Dislikes) header (`.book>.bkh`) floats over both columns on the same light glass as the market home headers. `glassBook()` (run from the `itemPage` wrapper and on resize) takes the header out of flow, gives each column (`.lvcol`) that much top padding and the same extra max-height, so the board keeps its height and cards scroll up under the header. `placeGrab()` starts the middle divider below the header (`data-gh`). The header text sits the board's top padding plus 2px (`EX`) below the top edge (10px on phone); the padding is set with `!important` because the `.bkh` rule forces `padding:0 …` (the first version lost the top padding, so the text touched the border).
- **Desktop header tabs (Dec 4):** on screens 761px and wider the header carries the same six tabs as the phone's bottom bar (Markets, Watchlist, Search, Collections, Messages, Blotter) at the top right, before the avatar (`#dtabs`, filled at start-up from `#tabbar` so they never drift apart). Icon over a small label; the current tab has a white label and marigold icon; the Messages unread count and bell show there too. The old Markets dropdown, Watchlist button and messages icon are hidden on desktop. The header search box is narrower (up to 420px). From 761 to 1000px the tabs tighten and the logo word hides.
- **Search star (Dec 4):** every item row on the Search page has a star beside Market (`.srstar`, `data-wref`). Tapping it adds the item to the watchlist (default condition, first decade or edition) or takes it off, without opening the item; it fills marigold when watched. On phone the star replaces the Market link column (that column was already hidden there).
- **Docked want / sell buttons (Dec 4):** on the market home boards (Markets, Listings and Reviews, and the Aggregator), Post a want / Place a sell (Post a like / Post a dislike in Reviews) sit locked at the bottom inside the bordered board (`.bdock`) on the same light glass as the headers, each button 70% of its half, centred, with a solid navy ink fill (`--pg`) on the see-through strip. `dockDeal()` copies the page's real deal bar into the board and hides the original (`.dealdocked`); the copies just click the originals, and the copy is rebuilt when the bar's text changes. The lists get bottom padding of the dock's height plus 8px (`--dk`) and their bottom fade is off, so cards pass under the glass and the last one can scroll above the buttons. The middle line stops at the dock. On the Markets tab, Show more markets moves to the end of the scrolling list so the dock does not cover it. All three tabs still share one board height (490px phone, 538px desktop now that the bar below is gone).
- **Market intros (Dec 4):** desktop keeps the full original intro line under each market's big title. On phones only the opening count shows (the rest sits in `.ldx` spans hidden under 761px), e.g. "6,322 machines from 695 makers.", "48,150 games on 64 consoles and handhelds.", "2,549 in the catalog." (JD wanted fewer words and more room on phone).
- **Combine / filter categories sheet (Dec 4):** chips and the Include all button use the one quiet selected look (white 10% fill, 50% white outline, white text, small ×) instead of marigold fills with black text; live markets keep a cyan dot. The header row no longer clashes with the market-list `.mrow` grid (the title was being cut to "Collect" behind a wide yellow bar). "Selected" labels are grey.
- **Blotter rows (Dec 4):** My wants / My haves rows (`.mypost`) are dark outlined cards like the boards (transparent fill, white 14% outline) instead of the old warm brown gradient; titles regular weight.
- **Market component, "MC" (Dec 4):** JD's name for the market home board (Markets / Listings / Reviews tabs with the two columns).
- **Desktop market homes (Dec 4, 761px and wider; phones unchanged):**
  - Hero art sits at the top right beside the browse bar and is capped at 300px wide, so the hero is about as tall as its text and the MC moves up (pinball MC top went from ~676px to ~444px).
  - The MC fills the screen height: list max-height `max(560px, 100vh - 152px)`, so with the board scrolled up under the header its bottom sits about 10px above the window edge (814px tall on a 900px window).
  - Listing rows (`bandRow`) carry the item's own picture on the left (`rowThumb()`: the catalog art thunk `x.th` set in `pinRows` / `gameRows` / `fkRows` / `fxRows`, drawn at 200px and zoomed to .38 into a 76 x 84 tile; rows without art get a tinted initials tile), then four lines: title, maker / year and distance, "Wanted by" or "Posted by" with avatar, name and stars (`rowBy()`, the same seeded person the listing page shows), and "Posted 3d ago · Can deliver / Pickup only". Price top right, Listing button bottom right.
  - Reviews rows get a 52px picture (`ratedRow` now takes the art thunk); Markets rows get a 46px picture after the rank (copied through the group builder).
  - The docked want / sell strip is solid (board colour, no blur) and the buttons are filled abyss `#112233` with a light outline, so they read as part of the MC.
  - Phones: see the phone listing cards note below; Reviews and Markets rows on phones have no picture.
- **Phone listing cards (Dec 4):** on the MC Listings tab, each phone card is five lines with a small picture on the right (40 x 52, the same catalog art zoomed to .2): title on its own row, price, maker / year, distance, and who (avatar, name, stars; no "Posted by" label). Tighter padding (7px 8px). The small Listing button is gone on phones; tapping the picture opens the listing (on desktop too), tapping the rest of the card opens the market as before. The phone dock is now solid like desktop (board colour strip, abyss buttons).
- **Phone MC height and cards v2 (Dec 4):** on phones the MC fills the screen too: list max-height `max(360px, 100svh - 200px)`, so scrolled up under the header its bottom sits about 10px above the tab bar (704px tall on an 844px phone). Phone listing cards are now six lines: title, price, maker / year, distance, who, "Posted 3d ago" (the delivery note is desktop only), with a bigger picture on the right (50 x 76; pinball and game art zoomed .25, Funko .34).
- **Page bottom spacing (Dec 4):** desktop `main` bottom padding is 16px on most pages and 60px on market homes (`main:has(>#band)`), so at the bottom of a market home there is a little breathing room under the MC (JD found 110px too much and 16px too tight). On phones, market homes without an item dock get 14px instead of 110px (the body already pads 64px for the tab bar), so the MC ends about 20px above the tab bar; other phone pages keep 110px.
- **Desktop hero art panel (Dec 4):** on market homes with art (retro games, modern games, pinball, Funko Pop, the other Funko lines, cars), the art sits in a glass panel (rounded 18px, faint cyan glow, thin outline) in the right column that runs from the top of the hero to the end of the intro, so the panel is exactly as tall as the left side (min 240px) and there is no empty space beside the title. The art is centred inside and fitted to the panel (SVG art fills it; Funko boxes zoom .6, cars .66). The browse bar can run over the panel (as on retro games); its parts sit on frosted glass above it. Phones still hide the art.
- **Desktop corner post buttons (Dec 4):** on desktop, when there is at least 140px between the board edge and the centred Markets / Listings / Reviews tabs, `dockDeal()` puts the two deal buttons in the board's top corners (`.bdock.bcorner`, frame gets `.hascorner`): Post a want left, Place a sell right (Post a like / dislike on Reviews), 150px wide max, same height as the tabs, abyss fill with a .22 outline. The bottom dock strip is not shown then, so lists run to the bottom of the board. Phones and narrow windows keep the bottom dock. Re-checked on resize.
- **General post sheet (Dec 4):** the chosen category chip uses the quiet selected style (white 10% fill, 50% outline, small ×). In categories with a catalog, typing in "What are you looking for?" shows up to five live matches (`.psug`; games and pinball) and a "Find <text> in <category>" row (`.pfind`, every catalog: games, pinball, Funko, Funko lines, cars) that opens the finder pre-filled. Picking a title reopens the sheet on that item's own order book and carries over price, note, delivery and duration (`ctx.carry`). `catFinder(cat)` maps a category to its finder. The disabled post button now says what is missing ("Set your bid to post", "Say what you want", "Pick a category").
- **Corner buttons v2 (Dec 4):** the desktop MC corner buttons are tighter (124px max, 13px text) and navy ink (`--pg`) like the floating buttons.
- **Main page mark (Dec 4):** on desktop the hub hero (every Markets tab and the Aggre-gator page) has a glass panel on the right (`.herologo`, `min(300px,30%)` column) holding the Cobra Kind mark with navy-ink face and cyan chevrons. The header logo is unchanged. Hidden on phones.
- **Aggre-gator (Dec 4):** the Aggregator is now "Aggre-gator" everywhere people see it, with an original filled alligator icon (`.gator`, cyan) in place of the arrow icon. The saved pick now starts empty (`loadAgg` default `[]`), so a first visit shows the grey hint "Aggre-gator combines all markets and shows them here" in the bar. Under the bar, a tip row (`.fbar.aggtip`) has a grey description on the left and "Open ..." links on the right (one link per picked market or category; a single pick keeps "Open the X market"). It sits centred between the bar and the board (12px each side). `fitAggTip()` drops the description when the row won't fit on one line, then the whole row (the board moves back to its usual 26px gap). The filter sheet is titled "Combine / filter Markets" and its button reads "Filter my Markets".
- **Main page mark v2 (Dec 4):** JD dropped the glass panel and the cyan: `.herologo` has no background, outline or blur, the chevrons are navy ink like the face, and the mark fills the hero height (`height:min(230px,104%)`) with a soft yellow glow.
- **Main page mark v3 (Dec 4):** the mark is centred between the middle of the board and its right edge (75% across the content): `.herologo` is absolute in the hero, `left:50%; right:24px`, and the hero is one column again. The intro line is capped at `min(60ch, 75% - 120px)` so it never runs under the mark on narrower windows.
- **Aggre-gator v2 (Dec 4):** the grey description in the tip row is gone (JD: "drop it"); the row is now just the Open links on the right. The alligator is green (`--like`) and a little bigger (34 x 17). On desktop the right-hand list header ("For sale near you" / "Offered near you") has 16px left padding so it lines up with its cards; phones unchanged.
- **Hero mark removed; Aggre-gator wording (Dec 4):** JD dropped the Cobra Kind mark from the main page hero (the `.herologo` markup is gone; its CSS is inert). The empty Aggre-gator box now reads "Feed the Aggre-gator: Combine whole markets, like Collectibles or Vehicles, with single categories, like Retro video games or Apartments for rent. Tap here or use Filter to pick your favorites." The Aggre-gator page intro reads "Combine markets and categories into one view. ..."
- **Item control bar (Dec 4):** the item page bar with This market / Reviews and the condition chips (`.ghead>.ctlrow`, and its `.modesw`) is solid navy ink (`--pg`) with no blur, so it no longer picks up a blue tint from what is behind it.
- **L2 photo cards (Dec 4):** the item market view (L2, This market mode) uses photo cards like the MC rows. `itemPage` gets a row-art thunk `o.th` (games `obj(g,p,false,i)`, pinball `pinObj(m)`, Funko `fkObj(m)`, other Funko lines `fxObj(m)`, cars `carObj(e)`); `l2card(x,side,k)` builds each card (`.l2p`): a picture on the outer side (`.l2ph`, 64 x 80 desktop, 44 x 60 phone; the listing's own photo when it has one), then four lines: the note (`.l2t`), condition (" or better" on wants) and distance (`.l2s`, distance in `.txd` so the from-post highlight still finds it), "Wanted by / Posted by" with avatar, name and stars (`.l2by`), and "Posted Xh/d ago · Can deliver / Pickup only" (`.l2r4`, the same seeded age the post page shows). Prices stay toward the spread (wants right, offers left) and keep the depth fill. Wants show the catalog art on a dark tile; offers look like seller photos: a seeded surface colour (`L2SURF`), slight tilt and scale, top-left sheen, vignette and a contact shadow. On phones the note runs full width on top, the condition text, "Wanted by" label and delivery are hidden, and wants prices sit left. Reviews mode is unchanged.
- **AggreGator spelling (Dec 4):** "Aggre-gator" is now spelled "AggreGator" everywhere (button, crumbs, hints, empty box, settings). Earlier notes in this file that say "Aggre-gator" mean the same thing.
- **L2 header buttons (Dec 4, behind `const L2HB=true`):** the order book header (`.bkh.hb`) is solid navy ink (no glass). "I want this" sits in the top-left corner and "I have it" in the top-right (`.bkb`, 34px tall like the condition pills, navy ink with a .22 outline, side-coloured text; Like it / Dislike it in Reviews). On desktop the labels cluster round the spread: Wants right-aligned just left of Spread, Offers left-aligned just right of it. On phones the two buttons fill a row (one per column) above the Wants / Offers labels. With L2HB on, the old buttons under the board (`.deal`) and the phone dock (`.dock`) are not rendered. JD expects he may revert: set `L2HB=false` and everything goes back.
- **L2 header v2, chips, L2 height (Dec 4):** the sell button in the L2 header reads "Post an Offer" (Dislike it in Reviews). On phones the header is one row: [I want this] Wants ... Offers [Post an Offer], with "Highest first / Lowest first" hidden. The L2 lists now fill the screen like the MC (`max-height: max(440px, 100vh - 250px)` desktop, `max(330px, 100svh - 300px)` phone, before glassBook adds the header) and the last card fades out over 26px instead of a hard cut; the "N wants, N offers" note sits tighter under it. Every `.fchip` (except the Aggregator's static ones) uses the quiet selected style (white 10% fill, 50% outline, white text), so the yellow chips on My markets and elsewhere are gone.
- **L2 header reverted; hub buttons smaller (Dec 4):** JD reverted the L2 header experiment: `L2HB=false`, so the header is the glass one again (with Highest / Lowest first) and the "I want this / I have it" buttons are back under the board and in the phone dock (the `.hb` CSS stays but is inert). The L2 photo cards, the screen-filling lists and the bottom fade stay; on phones with the dock the lists stop 60px higher (`100svh - 360px`) so the last card clears it. The AggreGator / Start a market buttons are a little smaller (50% of their half, 34px tall, 13.5px text, gator 30 x 15), and the AggreGator button keeps the usual .14 border when it is the current page.
- **Combine / filter Markets footer (Dec 4):** the sheet footer (`.sheetft.afft`) is a three-column grid: "Clear all" as a quiet grey link on the left, and the main button (`.afgo`, "Filter my Markets" or "Close") centred, navy ink with a .22 outline and white text, 42px tall, 200px+ wide (about 54% of the width on phones). The footer has 16px plus the safe-area inset below it. `aggPanels` no longer repeats the market name as a heading when a market has a single section (the "Collectibles / Collectibles" double heading here and on My markets).
- **Sheet footer bars (Dec 4):** the post sheet, the review sheet and the Combine / filter Markets sheet all end in their own solid navy-ink bar (sticky at the bottom, edge to edge, thin top line, 14px plus safe-area below). Two buttons sit centred side by side, both 42px tall: a quiet outlined secondary ("Cancel" / "Clear all", 96 to 150px) and the main button (navy ink, .22 outline, up to 340px; side colour on post and review, cyan "Filter my Markets" on the filter sheet).
- **Review sheet colours (Dec 4):** the Like it / Dislike it switch, the main button, the picked reason chips and the text box focus ring use green (`--like`) for likes and pink (`--dislike`) for dislikes wherever the sheet is opened from (before, a market home could paint them marigold / cyan through `--a` / `--b`).
- **Uniform selected chips (Dec 4):** selected `.pchips` / `.agdec` pills (decade filters on All games pages, and condition, delivery and duration in the post sheet) use the uniform selected style (white 10% fill, 1px 50% outline, white text) instead of the heavy white ring. The review sheet keeps its green / pink picked reasons.
- **Messages chat room (Dec 4):** inside a conversation (`#messages-<id>`) the page is the room: the crumb reads "Messages / <name>" and its back button always goes to the inbox (`#messages`); the "Messages / N conversations" heading is replaced by `.roomhd`: market › post (label and price, linked) on a small line, the item name as the title (linked to the item), then avatar, name, stars and "N mi away", with "See the deal" on the right when there is one. The old header inside the chat pane (`.thhd`) is hidden there. New threads keep the post's distance (`about.d`); older ones get a seeded distance. On phones the message list is capped (`100svh - 360px`) so the compose bar sits above the tab bar like a chat app. Offer messages with no text no longer draw an empty bubble (`.msg.notext`).
- **Message rate (Dec 4):** the "Slow down a little" nudge now kicks in only after 5 of your messages in 30 seconds (was 3). The "You just sent that" check for an identical repeat stays.
- **Messages keep the keyboard (Dec 4):** sending a message, and a reply arriving, no longer rebuild the whole page: `viewMessages(id, true)` swaps only the room header, the thread list, the message list, the Deal button and the quick replies, and leaves the compose box (and its focus) alone. Tapping send keeps focus in the box (mousedown prevented; on touch the tap submits the form itself), so the phone keyboard stays up while you chat.
- **Chat no longer jumps (Dec 4):** on phones the message list in a chat room has a fixed height (`flex:none; height:max(260px, 100svh - 360px)`), so the compose bar stays in one place while messages arrive. Soft updates keep the `#msgs` element (and its scroll), append only the new bubbles and glide to the bottom; the room header, thread list and Deal button are only swapped when they actually changed.
- **AggreGator note and Add all / Remove all (Dec 5):** the grey note "AggreGator lets you build your own market view. Combine your favorites!" is back on the left of the tip row (it still drops first when the row runs out of room, as on phones). In the Combine / filter Markets sheet the footer's secondary button is a toggle (`[data-allt]`): "Remove all" when anything is picked (clears the pick), "Add all" when nothing is (adds every market whole, `m:<tab>`). It replaces "Clear all". The wide sheet has no bottom padding now, so the sticky footer sits flush at the bottom with nothing peeking out below it.
- **Post celebration (Dec 5):** after a new post (not an edit, and not when it instantly matches someone and goes to Messages), `celebratePost(NP)` opens a centred card (`#celeb`, navy ink, side-coloured ring with a magnifier for wants or a tag for sells, a short burst of marigold / cyan / white dots). It picks one of three headlines per side (wants: "The hunt is on." / "Flag planted." / "Word is out."; sells: "It's on the shelf." / "Open for business." / "Out in the wild."), says the item, price and that people nearby can reach you in Messages, and offers "Go to the market" (the item page, or the category market for a general post) and "See your listing" (`#post-<key>` from `regPost`), plus "Stay here", × and Escape. Replaces the old "Want posted / Sell placed" toast.
- **Review celebration (Dec 5):** a new like or dislike opens `celebrateReview(NR, ctx)`, a stamped ticket: a rotated rubber stamp (thumbs up "LIKED" in green, or thumbs down "NOTED" in pink) that thumps in, a headline (likes: "Love, logged." / "Hype received." / "Thumbs up, on the record."; dislikes: "Fair warning, filed." / "Heard you, loud and clear." / "Honesty, on the record."), the item, the picked reasons and an Owner chip as tags, a perforated tear line, then "See the reviews" (`<item>-reviews`) and "Go to the market", plus Stay here / × / Escape. Edits still just toast "Changes saved".
- **Crossed market (Dec 5):** a post whose price crosses the other side (a bid at or above an ask, or an ask at or below a bid) no longer jumps straight to Messages. The post goes up like any other and the celebration shows ("Prices crossed." / "Sparks are flying." / "You two should talk."), with a **Match candidates** panel: up to three people on the other side whose price crosses yours, best price first, each with avatar, stars, distance, their price and a Message button. Each gets a thread with a system note ("Heads up: your ask of $X crosses Rosa's want of $Y. We let Rosa know too. ... Nothing is a deal until you both confirm."); the best candidate also writes back a few seconds later to get the conversation going. No deal is made automatically: both sides still agree in Messages with the Deal button.
- **Crossed market v2 (Dec 5):** every match candidate (up to three) now writes back, staggered about 2.6 seconds apart (first after 3.2s), each with a different opener (wants and sells have three each), so all of them land in Messages as unread.
- **Reviews revamp: counts of reviews drive everything (Dec 5).** Likes / dislikes are now **Positive / Negative reviews**. The ▲ agree taps stay, but as a lighter signal.
  - **Counts:** `revSplit(like, n)` turns an item's seed (how well regarded, how busy) into a number of written positive and negative reviews (busier items have more, about 3 to 30; a deterministic jitter keeps them from tying). Every rating generator (`ratings`, `pinRatings`, `fkRatings`, `fxRatings`, `carRatings`) now produces that many review lines; `pickMore()` uses the hand-written lines first, then short lines built from the category's review chips ("Fun gameplay, and great music.").
  - **Item page (Reviews mode):** columns "Positive" / "Negative" with "N reviews. Most agreed first"; the spine "Split" is the counts (e.g. 16 / 2); the mode switch reads "16 positive · 2 negative". Info bar: **Reviews** (total, "16 positive, 2 negative"), **Positive** (count, % of reviews), **Negative** (count, % of reviews), **Verdict** (`verdictOf`: Very / Mostly / Leans positive, Split, Leans / Mostly / Very negative, or Too early under 3 reviews; sub-line "agrees ▲ A to ▲ B" so taps are shown but secondary). "Good buy?" and the % like are gone.
  - **MC Reviews tab:** halves "Most positive" / "Most negative", rows show "N positive" / "N negative" with "R reviews, P% positive". Sorts: Most positive / Most negative (by count, then share), Most reviews, Most agreed (taps), Most debated (closest counts), My interests, Rising / Falling, Owners' favorites.
  - **Rules:** you can't ▲ your own review (it shows its count, greyed, "your review"). One review per person per item: trying again opens the one you wrote ("You already reviewed this. ... you can change yours here, including switching it to negative"), saves as an update ("Your review is updated").
  - **Wording:** buttons "Positive review / Say what is good" and "Negative review / Say what is not"; sheet "Write a review" with a Positive / Negative switch and "Post positive review / Post negative review"; celebration stamp "POSITIVE" / "NEGATIVE"; blotter tags Positive / Negative; privacy setting text.
- **Recommend / Don't recommend (Dec 5):** JD picked Recommend / Don't recommend over Positive / Negative. Columns, info bar ("Reviews: 18 / 16 recommend, 2 don't", "Recommend", "Don't recommend", Verdict), the mode switch ("16 recommend · 2 don't"), buttons ("Recommend / Say what is good", "Don't recommend / Say what is not"), the review sheet switch and button ("Post: I recommend it"), the MC Reviews tab ("Most recommended" / "Most not recommended", rows "25 recommend" / "10 don't", "27 reviews, 93% recommend"), blotter tags and the celebration stamp ("RECOMMEND" / "DON'T RECOMMEND", "You recommend X, and your review is on the Reviews board.") all use it. The Verdict words stay Very / Mostly / Leans positive ... negative.
- **Add Stock Photo (Dec 5):** the item page chip reads "Add Stock Photo"; its sheet is titled "Add a Stock Photo for this Market" and says "Thank you for helping out! This market doesn't have a photo yet, so yours could be the first. Every stock photo is reviewed before it shows. Once it's approved, it becomes the picture for <item> across Cobra Kind." Sending toasts "Thank you. Your stock photo is in review".
- **Good Stuff / Ugh (Dec 5):** the two sides of a review are **Good Stuff** and **Ugh** (item columns, buttons "Good Stuff · Like something? Say so" and "Ugh · Something bug you? Say so", MC corner buttons, review sheet switch with "I recommend it" / "I don't recommend it" under each, "Post Good Stuff" / "Post Ugh", blotter tags, stamp "GOOD STUFF" / "UGH"). The info bar and mode switch keep the analytic words: Reviews, Recommend, Don't recommend, Verdict (Very / Mostly / Leans positive ...). The MC Reviews tab reads **Most Positives / Most Negatives**, rows "25 positive" / "10 negative" with "27 reviews, 93% positive" on one line (ellipsis, never wraps).
- **Reviews info bar alignment (Dec 5):** in Reviews mode every figure stacks label, value and note, centred, so the four columns line up at any width; the bar is 64px on desktop in both modes (no jump switching modes). On phones the notes stay hidden, labels are 11px and the verdict is one 12px line.

- **Gentler wording in people markets; review counts in the price font.** `negWord(cat)` returns "Not Great" for categories in jobs, services, community and real-estate (`PPL_TABS`) and "Ugh" everywhere else. It resolves the tab from the category, then the hash (`m-<tab>`, `cat-<slug>`), and in the AggreGator says "Not Great" only when every selected market is a people market. It is used in the item column header, deal buttons and dock, the MC and AggreGator deal bars, the rate sheet (tag, side tab, prior note, post button) and the review stamp ("NOT GREAT"). `openRate` now awaits `aggIndex()` so the category lookup is warm. The sample blotter posts are all collectibles, so they keep "Ugh". The MC Reviews rows now render the count as `<span class="px rvn"><b>25</b><small>positive</small></span>`: the number uses the listing price face (Space Grotesk 17px) and the word sits inline in small Inter, so the row heights stay the same.

- **Rate sheet post button** now reads "Post a Positive Review" / "Post a Negative Review" (any market). The side tabs, tag and stamp keep Good Stuff / Ugh (Not Great in people markets). Fits on one line at 390px.

- **Baskets replace Collections; sets; hardware markets (first pass, to refine with JD).**
  - *Hardware markets.* Every `hw` entry in `data/platforms.json` (421 consoles, handhelds, controllers, add-ons and accessories) is now its own market: ref `hw:<key>:<idx>`, page `#hw-<key>-<idx>` (`viewHw`, built on `itemPage`), conditions `HWCL` (Complete in box / Loose, tested / For parts or repair), sample prices `hwFair`/`hwMarket`, reviews `hwRatings`, art `hwObj` (`deviceSvg` gained `controller` and `accessory` drawings). The platform page tab is now "Consoles and accessories" (`#p-<key>-hw`), grouped Consoles / Controllers / Add-ons and accessories with fair value and lowest ask (`hwGroups`, `hwRow`). The games finder also returns hardware (`hwCtx`). All games search (`viewAllGames`) has a Games / Consoles / Accessories toggle (`f.kind`).
  - *Market board scope.* The retro and modern games boards get a second pill row under Markets / Listings / Reviews: Games / Consoles / Accessories / Baskets (`BAND.scopes`, `scopeRow`, `bindScope`, state `st.gscope[gm]`). Baskets has no reviews, so its pill is dimmed in Reviews (kept in place so nothing moves). The row sits at the same spot in every mode (block vs flex margin collapse handled with `.hotb>.lmtabs.inband+.bscope{margin-top:0}`).
  - *Baskets.* Same storage as before (`ck-colls`, `st.colls`); each basket now has `vis` (`private` / `show` / `sale`; old `pub` maps to show/private), `sale:{ask,pieces,hist,done}`, items can carry `sold:{p,ts,where}`, and `set`. `bkCalc` works out live and sold items, fair value of what is left, ask (owner's price, or for sample baskets 12% under, varied per basket) and the price history. Selling a piece (`openBkSold`) drops the basket price by that piece's share of the fair value left: `new = old × (fair left after) / (fair left before)`. "Sold the whole basket" (`openBkSoldAll`) marks the rest sold. Visitors: "Make an offer on the basket" (`openBkOffer` → `startContact` offer) and "Ask about this piece" when pieces are allowed. Pages: `#baskets` (alias `#collections`) with For sale / Showcases / Following / My baskets, `#basket-<id>` (alias `#coll-<id>`). Item pages show "In baskets for sale" (`#bkhold`, filled by `fillBkHold`, cached in `st.bkHold`) above Collectors who own this. Board scope Baskets lists baskets for sale with any item in that market (`basketBand`, `renderBaskets`). Nav, menu, profile and member pages say Baskets and use a basket icon. Sample baskets for sale include JD's example (`b1`: SNES, two controllers and 30 games, two pieces already sold).
  - *Sets.* `SETS` (member refs built from the data: complete North American libraries for Virtual Boy, 32X, Jaguar, Vectrex; Funko series Empire Strikes Back, Knights of the Old Republic, Star Wars Retro Series, Garbage Pail Kids). `#set-<id>` is a full market for complete sets (`setMarket`, conditions boxed / loose) plus the checklist and "Baskets building this set"; `#sets` lists them, with a note that trading card sets work the same way once that market opens (no card data invented). "Start a basket from this set" makes a basket with `set`; its page shows a checklist with Have it toggles and a progress bar. Game and Funko item pages show "Part of a set" (`setChip`).
  - `itemPage` always wraps the market / reviews toggle in `.gsegrow` (with `noref` when the page has no catalog ref, like set pages), which fixes the phone layout there.

- **Jobs is live, the first people market (a dry run for Community).** Every job field in `JOBSD` is live (`LIVE[cat]='jobs-'+cat`).
  - *Model.* Each role is a market (`JOBROLES`: 14 fields, about 60 roles with a base pay and unit, `/hr`, `/yr`, `/wk` or `/hr + tips`). Left side: people looking for work (lowest rate first). Right side: employers hiring (highest pay first). Pay is the price. Sample posts come from `jobSample(r)` (seeded people from `PEOPLE`; invented businesses from `JOBPLACE` + `JOBCO`; schedule, where, experience, perks). The user's own posts live in `st.jobPosts` (`ck-jobs`).
  - *Pages.* `#jobs` and `#jobs-<field>` (`viewJobs`): field chips, the market board (`kinds` jwants/joffers, titles Looking for work / Hiring; rows from `jobRows`; reviews from `jobRated`, where the negative side reads Not Great), and the role list. `#job-<role>` (`viewJobRole`): typical pay, number looking, number hiring, pay overlap or gap, schedule filter, a two-column book (on phone a Looking / Hiring switch instead), "What people in this line of work say". The `m-jobs` hub has an "Open the Jobs market" link.
  - *Actions.* "I'm looking" / "I'm hiring" (`openJobPost`): field, role, headline, pay with unit, schedule, where, experience, notes. Hiring posts are blocked from mentioning protected traits (`JOBBAD`). Typing only updates the button and the warning, so the keyboard stays up. Message / Apply (`openJobContact`) sends a prefilled, editable first message through `startContact` with new modes `japply` and `jreach`.
  - *Board plumbing.* `rowBy` labels rows Looking / Hiring and takes `x.l4b`. `renderHot` takes `BAND.hot` labels, sorts and a pay overlap column. `hotGroups` keeps `lw` / `ho` and uses `x.gt` / `x.gplat`, so the Markets tab lists roles. The AggreGator's Jobs rows and reviews now come from the same model.

- **Basket photos: a slideshow for the basket and a carousel for each item.**
  - *Basket level (optional).* Up to 8 photos (`BKMAXPH`, was 5); the first one is the cover. The old grid (`.clgal`) is gone from the basket page. In its place is a stage (`bkStageHTML` / `bindStage`) that fans the photos like prints on a table: the front photo is straight and full size, its neighbours sit behind it turned ±5° and dimmed, and the next ones further back. It moves on by itself every 5.5 s, pausing on hover, on focus, when the tab is hidden or while the photo viewer is open, and never with reduced motion. Arrows, dots, the arrow keys and swiping all move it. Clicking the front photo opens the viewer; clicking a side photo brings it to the front. Slides come from `bkSlides`: basket photos, then members' item photos, then catalog photos (pinball `PHOTOS`, exposed as `ph` by `collInfo`), with duplicates dropped. Item drawings fill in up to 5 so a basket always has a spread. On phone the stage is 320 px, full width, with one neighbour peeking on each side and no arrows. The owner manages photos in a strip under the stage (`.bkphm`: Set cover, ×, Add photos).
  - *Item level (optional).* Each item in a basket can hold up to 6 photos (`ITMAXPH`; `items[k].photos`, and an old single `photo` still reads through `itPhotos`). The item card shows them as a small carousel (`icarHTML` / `bindIcars`: fade, arrows on hover, dots, a 2 / 3 count, swipe, click to open the viewer). The owner adds photos when adding to a basket (`openAddColl` photo slots) or later with the item's Photos button (`openItemPhotos`). Shared slot helpers are `phSlots` and `bindPhSlots`. If a basket has no photos of its own, its card on the Baskets page uses the first item photo as the cover.

- **Slideshow dots** are plain round dots now; the current one is white, not a wider pill (JD's request).

- **Board scope as quiet text tabs.** Games / Consoles / Accessories / Baskets on the games board are no longer pills: they are text tabs (`.bsc`, deliberately not `.pill`, so the global pill rules do not apply) sitting on the divider under Markets / Listings / Reviews. The selected tab is white, semi-bold and underlined. Baskets is dimmed in Reviews. The tabs sit in the same spot in every mode on desktop and phone (checked with `meas.py`). This is the first use of the "secondary filter" style in the Minimal first rule.

- **Scope tabs centred vertically.** Each `.bsc` tab now fills the whole gap from the bottom of Markets / Listings / Reviews to the divider (48px on desktop, 44px on phone). A negative top margin cancels the view switch's bottom margin, so the words sit exactly halfway between the two and the underline still lands on the divider. The total height is the same as before, so nothing below moves (checked in every mode with `meas3.py`).

- **By series moved up; console cards open the console's own market.** The games Search links (hero `.brquick` and `gameLinks`) now run All games, By series, By console, By maker, on both retro and current games.
  - On By console (`viewConsoles`, retro and current), the console cards on a maker page (`viewMaker`) and that page's hardware list (`.hwl` rows are now links), a console opens the market for the console itself: `conHref(p)` points to the first console or handhelds entry in `p.hw` (`conIdx`), or the add-on for add-on systems. The console's page links on to its games ("Plays N games").
  - Each card shows the console's fair value (loose), e.g. "About $98, 2,159 games".
  - 7 small retro systems have no console in the hardware list (Videopac+, Arcadia 2001, VC 4000, Super Cassette Vision, PV-1000, CreatiVision, Adventure Vision), so their cards still open the games list.
  - Trading cards will work the same way later: set and card instead of console and games.

- **Phone Browse menu on item pages.** Phones hide the related links (`.rels`) under an item's title. `gDrop(o)`, run at the end of `itemPage`, gathers that page's in-app `.rels` links (plus `o.dropMore`) into a small glass "Browse ▾" pill. The pill sits in the phone icon row (`.gicons`, after basket / watchlist / share), so the header does not get taller. Its menu (`.menu`, navy ink at 94%) drops down across the info column. The first link is in bold.
  - Hardware pages pass `dropLabel` (used as the button's aria-label) and `dropMore`. The menu lists: N games for that console, the sibling consoles or accessories, then "All <console> consoles and accessories".
  - Desktop is unchanged: `.gdrop` is hidden there and the links show as before.
  - Pages whose `.rels` has no in-app links (games, Funko, sets today) get no menu.

- **Browse / Search bar on market heroes is more see-through:** still navy ink, now at 36% (was 62%), with a 5px blur (was 12px), so the hero art shows through while the colour stays the same.

- **Phone glass menu on hardware pages now reads "Games"** (was "Browse"): `gDrop` takes `o.dropBtn` (default "Browse"); `viewHw` passes `dropBtn:'Games'`. The menu still lists the games first, then the other consoles and accessories.
- **Pinball editions, labelled "Edition"** (the chip row was falling back to `itemPage`'s default label "Decade"): `viewMachine` passes `edName:'Edition'`.
- **Stern editions fixed in the data** (`tools/pinball/fix_editions.py`, idempotent; also recounts `pinball_meta.json`). Why they were missing:
  1. IPDB lists every edition as its own record. Our import only grouped the records IPDB links (usually Pro / Premium / LE), so Vault, Home, named LEs (Back in Black, Magneto…), Comic Art and the like stood as separate machines with no editions. 41 of those are now folded into their machine as editions (curated mapping, Stern 2006+). Base titles renamed where IPDB used an edition name: 6354 "Batman 66" (a different game from Batman 2008), 6896 "James Bond 007", 6044 "Star Trek".
  2. Some grouped lists left out the machine's own record (TRON listed only its LE), so the base edition never showed. Every list now includes the machine itself (labelled Pro for Stern 2011+, else Standard).
  3. Machines added by Cobra Kind after the IPDB snapshot (src 'n') had no editions, and anniversary runs after the snapshot were absent. Set from Stern's own announcements (Dec 2026): Jaws = Pro, Premium, LE, 50th Anniversary Premium; Godzilla += 70th Anniversary Premium; John Wick, D&D Tyrant's Eye, King Kong, Fall of the Empire, Pokémon, Transformers MTMTE, Fallout = Pro/Premium/LE; Metallica, Walking Dead and AC/DC Remastered = Premium/LE only. Editions with no IPDB record have no `id`.
  - Old links to a merged record (`#pm-6355` etc.) redirect to the machine with that edition selected (`viewMachine` looks the id up in every `ed` list, `history.replaceState`).
  - `pinEdMult`: anniversary editions price at 1.5x.
  - Still separate on purpose: Stern titles that only had one model (24, CSI, Family Guy…).
- **Desktop: a chip row still too long after tightening becomes one glass dropdown in place** (`deskDD`, called from `fitChips`; e.g. AC/DC's 9 editions). The chips stay in the DOM, hidden (`.gpb.asdd`), and the menu clicks them, so nothing else changes. Phone keeps its own `wrapChips` dropdowns.

- **Search clear (x) button centred:** header rules like `.srch svg{position:absolute;left:15px;top:13px}` (meant for the magnifier) were also moving the x inside `.fclr`. `html body .fclr svg` now resets position, offsets and transform.
- **Active / Archived on Deals, Blotter, Messages, Listings and Baskets.** Each has a pill switch at its top left (`arcSw(key,nActive,nArchived)`, `bindArc(rerender)`, mode in `st.arcv[key]`, per session). Archived is a table (`arcTable(rows,empty,note,head)`) with Item, Why, Price, **Created** and **Inactive** dates, newest inactive first; on phone each row stacks with "Created …" and "Inactive …" on one line. Items move there on their own:
  - Blotter: canceled posts (the × and the post page's Cancel now call `endPost`, no longer delete) and 7- or 30-day posts that ran out. `sweepPosts()` (at load and at the top of every `route()`) moves them from `st.posts` to `st.postsArc` (`ck-postsarc`), so boards never see them.
  - Deals: done (`doneTs`) or canceled (cancel now stamps `d.endTs`). Deals stay in `st.deals`; only the profile view splits them (`dealEnd`).
  - Messages: the chat's deal is done or canceled and nothing was said after, or no messages for 30 days (`threadEnd`, `ARCDAYS`). A new message makes it active again. Archived chats open normally; inside a chat the switch sits at the top of the conversation list.
  - Listings (saved posts): you made a deal on it, or 30 days after you saved it (`savedEnd`). Created there is the day you saved it (noted under the table).
  - Baskets: sold whole (`sale.done`) or every piece sold (`bkEnd`). On the Baskets page the switch shows on the My baskets tab (next to the count); the profile Baskets section has it too. Archived baskets no longer show under For sale or Showcases.

- **Basket workflow strip has arrows** (`bkFlow(want)`): three numbered steps joined by arrow icons, cyan for have baskets (Keep it → Show it → Sell it) and marigold on the Wanted tab (List it → Share it → Bid on it). Still hidden on phones. Markets button now lines up with the basket search box (`.clfrow` centred, the search's 10px top margin removed).
- **Want baskets (wish lists).** A basket now has `side: 'have' | 'want'` (`bkWant`). Want baskets mirror have baskets step for step:
  - Uses (`BKVW`): Wish list (private), Shared (members see it and can offer pieces), Wanted (`vis:'want'`: one bid for the lot, posted in every item's market; "Take single pieces too" works like selling pieces, so the bid drops by a found piece's share of what is left). `bkOnMkt` covers sale and want; `bkWanted` is the want twin of `bkForSale`.
  - New basket sheet starts with "It holds: Things I have / Things I want"; the add-to-basket sheet has the same choice for a new basket and asks "Condition you want, or better" (no photos) for want baskets.
  - Basket page: "Still wanted", "Found it" per item (works even while private), "Bought the whole lot", "Bid changes", "Found so far". Other members see "Offer to fill it" (whole lot, starts a sell-side chat) and, where pieces are allowed or the list is shared, "I have this one".
  - Baskets page: new **Wanted** tab (posted wants and shared wish lists, sorted by bid closest to fair value by default). Tabs scroll sideways on phone.
  - Item pages: "Wanted in baskets" (bid for the lot and this piece's bid, marigold) above "In baskets for sale". Want baskets are not counted as owning an item ("Collectors who own this").
  - Archive: a want basket goes inactive when bought whole or every piece is found.
  - Sample want baskets: w1 Every Zelda (Dana K.), w2 Castlevania (Luis G., whole only), w3 garage pinball wish list (Noah P., shared).

- **Home page (`#welcome`, `viewWelcome`)** — a Home tab sits left of Markets in the desktop toolbar (prepended to `#dtabs`; the phone bottom bar is unchanged, and the logo now goes to Home on both). The page shows what Cobra Kind does: hero "Every market, both sides." (gradient marigold to cyan) with an example two-sided market card (labelled Example); real catalog counts (markets from `markets.json`, games and systems from `platforms.json`, pinball from `pinball_meta.json`, 1,557 car models, 23,186 Funko items); "From want to deal" in four steps joined by marigold-to-cyan arrows; both basket flows (`bkFlow`, have and want, shown stacked on phones too); eight feature cards linking into the app; three trust points; closing CTA. The default landing page is still Markets (`#home`).

- **Home example market redone:** the hero card is now a real catalog item (the SNES classic with the fullest sample book among a few candidates, so the board is always full; today A Link to the Past) using the same `market()` sample data its own page shows, and it links there. Wants and offers meet in the middle with depth bars that grow from the centre, the best row on each side outlined, member initials, a spread pill, a last-deal sparkline (marigold to cyan, fair value dashed) and a gradient glass border. Home classes are now `hm*` (the old `wl*` names clashed with the watchlist's `.wlr`).

- **Home wording:** step 2 now reads "Best want against best offer. When they meet, ready to make a deal."

- **Home: community up front.** Hero lede now names the community side (jobs, local services, leagues, swap meets, rides, free stuff). The Jobs tile became **Community** (links to #m-community); the old Community markets tile is now **Start a market** (links to #new-market).

- **Home:** the hero button "Start a basket" is now "Create a Basket".

- **Market picker for "Add an item" on a basket** (`openCollAddItem`, replaces the flat list of four kinds). Search box on top ("snes", "stern", "mustang"), then two half panels:
  - **Suggested for this basket** (marigold): fuzzy matches of the basket name and description against every market (`mkIndex`: 73 game systems with aliases like super famicom / mega drive, ~690 pinball makers, 77 car makes, 73 Funko lines). `mkSim` handles typos and fragments (prefix, substring, one edit at 5+ letters, two at 7+), so "Super Nitendo" finds the SNES first, then the other "Super" systems and the Nintendo ones. Word hints (games, pinball, cars, pops) favour that kind; systems already in the basket get a boost; common words (games, my, collection…) are ignored. Up to 12.
  - **All markets**: the four kinds, each drilling into a sub panel (game systems grouped by maker, biggest pinball makers, every car make, biggest Funko lines) with a back arrow and "Search all …" at the top. Typing in the search replaces this panel with matching markets.
  - Picking a market opens that kind's finder already searched to it (e.g. "SNES"), so games and hardware for that system show. Want baskets open the finder as "you want".
- **Consoles and accessories in the basket market picker.** Each game system with hardware has its own market entry (`k:'hw'`, e.g. "SNES consoles and accessories"). Suggestions put a system's hardware right under it for the top suggested systems (or rank hardware first when the basket name says consoles, controllers, accessories…). "All markets" has a new **Consoles and accessories** kind next to Video games, grouped by maker. Picking one opens `openHwPick`: every console, handheld, controller and add-on of that system with its drawing, grouped by type, with a back arrow to the picker; tapping one goes straight to the usual add sheet. Searching "snes controller" finds the hardware market.
- **Adding several items to one basket** (from the basket page's "Add an item"): no basket choice and no "New basket" there any more. Flow: market picker → search → `openAddStage` (condition, photos, description or note, back arrow to the picker, **Add**) → `openBkSession`: the list of items added so far (each removable), **＋ Add another** (back to the picker), **Cancel** (asks before dropping unsaved items) and **Save basket** (writes them all to the basket at once). The pending list lives in `st.bkSess` for that basket, so closing a sheet by accident keeps it: "Add an item" reopens the list, and the picker's footer reads "Back to your list (N)". "Add to a basket" from an item page is unchanged (still picks a basket or starts one).
- **Toolbar order and header widths:** Search is now right after Markets in both bars (top: Home, Markets, Search, Watchlist, Baskets, Messages, Blotter; bottom: Markets, Search, Watchlist, Baskets, Messages, Blotter). On desktop the cobrakind wordmark always shows (it used to hide from 761 to 1000px); the header search bar takes what space is left and is hidden below 880px, where the Search tab takes over.
- **Home:** the small "COBRA KIND" line above the headline is gone (the logo already says it).
- **Cars search by model year** (`carHit`): a four-digit year (1800s to 2000s) matches any car built that year, so "2021 Terrain" finds the GMC Terrain (2010 to 2024). Used by All cars, the car finder and the site search; the site search also matches a typed year against game and pinball release years.
- **Stock photos off by default in baskets** (`bkStock`, basket field `stock`): in a have basket an item without the owner's own photos shows its drawing, never a catalog or member stock photo (today that means pinball machines with a catalog photo, like Twilight Zone, and member-added catalog items). A "Use stock photos" switch sits on the new-basket sheet (off) and in "How this basket is used" on the basket page. Want baskets always may use stock photos, since nothing is being sold from them. `collInfo` now keeps a `draw` alongside any `ph`.

- **Home:** section descriptions use the full width (no 640px cap), so the Baskets line fits on one line on desktop.
- **Jobs: distance.** Job role pages have a distance row under the schedule pills (Any distance, Within 5, 10, 25, 50 mi; remote posts always show) and a sort (Best pay or Closest to me), as underlined text tabs; column notes follow the sort. Every board sort menu now says "Closest to me" instead of "Nearest".

## Maps (phase 1)
- **Data** `data/dfw.json` (53 KB) is real geography for Dallas–Fort Worth, built from public datasets (see `tools/maps/README.md`): major highways, rivers and lakes and urban areas from Natural Earth 10m (public domain), county outlines from US Census via `us-atlas` (ISC), and 62 city points (Natural Earth for the big five, otherwise the median of each city's ZIP points in the US Cities Database, MIT).
- **Library**: Leaflet 1.9.4 is shipped with the artifact (`lib/leaflet.js`, `lib/leaflet.css`, BSD-2 licence in `lib/leaflet-LICENSE.txt`) because artifact pages cannot load map tiles or anything from outside hosts (CSP: no remote images, no fetch to other hosts). No tile server: every layer is drawn from our own JSON in our colours. Loaded on first use (`loadLeaflet`).
- **Privacy**: posts never get coordinates of their own. `mapPlace(home, miles, seed)` puts a post at a fixed, seeded bearing at its stated distance from your home area, snapped to a ~0.7 mile grid with a little jitter, and draws it as a soft ~1 km area plus a dot. "near <city>" uses the nearest of the 62 city points.
- **Where**: item pages (desktop: Map button under the spread; phone: a map icon in the glass icon row) and job role pages (Map button by the distance tabs). `openMap(ctx)` opens a sheet: list on the left (All / Wants / Offers, distance tabs, sorted by distance, tap to fly to it) and the map on the right; on phone the map is on top. Your home area is a white dot with your search radius as a dashed ring. Remote jobs are counted, not drawn.
- **Profile**: new "Home area" select (the 62 cities) next to the ZIP; the search radius setting draws the ring. (ZIP to location needs a ZIP centroid dataset we could not fetch here.)
- **Next**: map card on each listing, Map on the market home boards, meetup spots in the deal steps, "Wanted near you" heat map, real street tiles for production (MapLibre + a hosted tile service).

## Maps: Milwaukee default (1796521427-f78f)
- Home is Milwaukee, WI 53202 by default. `PROF_DEF` zip 53202 / home "Milwaukee, WI"; `loadProf` moves an old saved 75201 default over.
- Regions live in `GEOREG` (mke, dfw). `homeReg()` picks one from the ", WI"/", TX" suffix or the ZIP prefix; `homeName()`, `loadGeo()`, `geoHomes()`, `homeCity()`.
- Geo data moved to `data/geo/<key>.json` (old `data/dfw.json` removed). Rebuild with `python3 tools/maps/build_region.py <srcdir> <key>` — larger boxes, ferry routes dropped, lakes and urban areas clipped to the box.
- `mapPlace(home,d,seed,D)` turns the bearing until the spot is on land (`onLand`, `inRing`) and inside the box. Map can't zoom out past the data edge (`fitIn`), and opens framed on posts within the radius.
- Sample shop names, job places and community posts are Milwaukee-local.
- Known limits: no street-level detail; a ZIP maps to the region's centre city, not its own point.

## Edge pull and menu drawer (1796598046-997e)
- Replaces the old `.swipeback` arrow. A left-edge touch (30px) picks a mode: `back` when the page has `.crumb .back`, else `menu` (phone ≤760 only). Drawer open: a drag that starts on the greyed strip closes it.
- Back: `#app` (relative `left:var(--pull)`) and `.dock` (transform) slide right; header and tab bar stay. Under it, `.ckunder` shows the copy of the page before from `SNAP` (`snapPut` in `route()` when the hash changes; last 6 kept). Past halfway, or a quick flick, finishes: `goBack()`, then cleanup on the `ck:routed` event (`route()` now fires it). Short of halfway it snaps home.
- `goBack()` sets `backY` from the snapshot so `route()` returns to the old scroll position; this applies to the back button too.
- Menu: `.ckdrawer` sits under the page; header, `#app`, tab bar and dock slide to `DW()` = min(80vw, 420px) and dock there. `.ckscrim` greys the 20% strip; tap it, Escape, or swipe left to close. Contents from `drawerHTML()`: profile, a marigold "needs you" callout when `actionCount()`, Yours (with My markets), Explore, Account; current row uses the standard selected style.
- `#hamb` sits left of the logo on phones; `updHamb()` (called from `updMsg`) shows a count, marigold when a deal needs you, cyan for unread.

### Edge pull fixes (1796598409-fcfd)
- Menu mode only on `#welcome` and `#home`; every other page pulls back (goBack always has a target via `parent()`).
- What lies underneath stays still: no parallax on the underlay or the drawer. The cloned page carries `id="app"`, so `html body .ckunder>#app.ulapp` pins it at `left:0` (it was picking up the moving `left:var(--pull)`).
- Finishing needs a release past halfway; the quick-flick shortcut is gone.

### Solid tab bar, vertical lock, slower settle (1796598634-2bd1)
- Bottom tab bar is solid `var(--pg)`, no blur (last rule in the final style block).
- Pull touchmove is non-passive: before the direction is decided, sideways-leaning moves are cancelled; once locked, every move is, and `html.ckhold` sets overflow hidden so the page cannot drift vertically.
- Release animation .45s (was .26s), `ckEase` waits 480 ms.

### Pull at 30%; Home hero colors (1796599023-9945)
- Release past 30% finishes: back `p>innerWidth*.3`, menu `p>DW()*.3`; closing the open menu needs a 30% pull back (`p<DW()*.7`).
- Home hero headline is plain white (the "both sides." gradient is off). "Create a Basket" is now "Explore Baskets", cyan (`.hmbtn.cy`); "Explore the markets" stays marigold.

### Menu: My markets collapsible; links go straight there (1796599371-97fe)
- "My markets" is a collapsed row with a count and chevron (`[data-dkmine]`, state in `dkMineOpen`), listing all pinned markets plus "Edit my markets".
- A menu link sets `navFromDrawer`; `route()` then leaves the menu docked while it renders the new page, and `ck:routed` slides that new page in over the menu (1.5 s fallback). A link to the current page just closes the menu.

### Slower settle (1796599682-92bd)
- Release animations are .7s (were .45s); `ckEase` waits 730 ms. Applies to back, menu open/close and the menu-link slide-in.

### Slower again (1796599935-df5f)
- Release animations 1s with an ease-in-out curve `cubic-bezier(.45,.05,.3,1)` (the old curve front-loaded the motion, so it looked like it shot off). `ckEase` waits 1030 ms.

### Smooth edge pull rewrite (1796601652-74c6)
- Motion is now frame by frame: `tween(from,to,ms,ease,step,done)` with requestAnimationFrame moves `#app` (and header and tab bar in menu mode) with inline `translate3d`, set by `setPull(p)`; `endPull()` clears it. No CSS transitions, no `--pull` custom property on body (that restyled the whole page every frame and transitioned `left`, which janked and looked like the page vanished). `ckanim`, `ckEase` and `html.ckhold` are gone.
- Durations scale with distance: back finish 380–900 ms ease-in-out (`EIO`), snap-home 220–520 ms ease-out, menu 260–700 ms.
- `pinFixed(cls)` measures the `.dock` before adding `ckback`/`ckdraw` (that class makes `#app` the frame for fixed children), then pins it `position:absolute` at the same spot so it rides with the page; `unpinFixed()` restores its style.
- On dock pages the tab bar drops its 58px band during a pull and the dock carries its own navy band, so nothing is left behind.
- Reduced motion: tweens finish in 1 ms.

### Edge pull: frozen page (1796602049-9bd4)
- JD on iPhone: the back swipe "jumps off instantly" past 30%; the menu was fine.
- `freeze(cls)` replaces `pinFixed`: at lock it records `scrollY`, measures the docks, then makes `#app` `position:fixed`, screen-height, `overflow:hidden`, with `app.scrollTop` holding the old offset, so only one screen-sized layer moves. Docks are pinned absolute inside it. `unfreeze(y)` restores the style and scrolls to `y` (snap-home: the old spot; back: the snapshot's spot for the page before; menu link: 0).
- `tween` reads `performance.now()` each frame instead of the requestAnimationFrame timestamp (some WebKit builds use a different clock there, which finishes the glide on its first frame).
- If it still jumps on the phone, the next suspect is the Claude app's own edge swipe in its web view; test the artifact link in Safari to tell them apart.

### Phones: no history entries (1796602385-f0f8)
- JD's screenshot showed two swipes at once: the Claude app's web view ran its own history swipe-back (the whole web view sliding over a snapshot of an older page) on top of ours. That native swipe is what made pages "jump off".
- Fix: on touch screens (`TOUCHNAV` = `pointer: coarse`) navigation replaces the address instead of adding history, so the web view has nothing to swipe back to. All 41 `location.hash=` assignments now go through `NAV.h=` (a setter: `location.replace` on phones, `location.hash` on desktop), and a document click handler does the same for `<a href="#…">` links on phones. Going back on phones is our own page stack (back button, edge pull). Desktop keeps browser Back and history.
- Side effect: on Android the hardware back button now leaves the page instead of stepping back through it.

### Edge claim (1796602659-7e90)
- JD still sees the double swipe, also from the GitHub Pages link (Safari). Safari's own back swipe cannot be switched off by a page; it appears whenever the tab has a previous page (e.g. opened from the GitHub repo page). In a fresh tab or from the Home Screen (standalone) it has nothing to go back to.
- touchstart is now non-passive and calls preventDefault for touches starting within 22px of the left edge that are not on a link, button or field, which keeps the browser's swipe out where the browser honours it. Start zone widened to 44px.

### Stuck hover; tab rows on swipe back (1796603047-ad75)
- Phones keep `:hover` on whatever was last touched; `nav a:hover` (and `.mtabs`, `.pnav`, `.favm`, `.aglist`) painted a fill on a tab that was not chosen. Under `@media (hover:none)` those hover fills are off. Nothing was actually selected; the selected tab still has `.on`/`aria-current` and the underline.
- `cloneNode` drops scroll offsets, so the snapshot showed tab rows at the start, then the real page centred the tab and the saved-scroll restore moved it again: the stutter. `snapPut` now records `scrollLeft/scrollTop` of the rows and lists in `SCRL`; `underlay()` applies them to the copy, and the back-swipe cleanup applies them to the real page before it is shown.

### Markets tabs are one page (1796603364-2d6d)
- `isTop(h)`: `welcome`, `home`, and the Markets tabs `m-*` (not `m-aggregator`). In `route()`, moving from one top page to another replaces the top of `stack` instead of pushing, so tab hopping is not something you go back through. The edge pull on any top page opens the menu.
- Checked: Markets → Vehicles → Services → Jobs → a market, pull back lands on the Jobs tab, the next pull opens the menu.

### Jobs tab combined-board link (1796603536-8a9f)
- `.hubbtns` has a negative bottom margin (it expects a section heading next), so `.jobopen` slid up under the AggreGator / Start a market row. `.jobopen` now has its own top margin (26px desktop, 18px phone).
- The link (to `#jobs`, the combined Jobs board) now says what it is: "All jobs on one board", "The N job markets below in one place: people looking for work on the left, employers hiring on the right, pay up front." N is counted from the tab's markets. Layers icon in a cyan tile (`.jobic`) replaces the star.

### AggreGator is for buy and sell markets (1796604256-8d3d)
- `NOAGG` = jobs, services, community; `aggTabs()` = the rest. The filter sheet, chips and "Add all" use `aggTabs()`; `viewAggregator()` drops any saved pick from those three tabs. The AggreGator button is hidden on those three Markets tabs (`.hubbtns.noagg`, Start a market alone). Copy: lede, placeholder and tip say it is for markets where people buy and sell.

### COLOUR TRIAL (same version, on trial)
- Market boards (MC: `#band .bframe`, `.hotb`, rated) and the item board (L2: `.book`, market and Reviews) are navy ink `--pg` outside; the cards inside are abyss `#112233` (`.book .lvl>.l/.r` not empty, `#band .tick`), hover `#16293D`. Glass column headers and the docked strip follow navy.
- **To revert:** delete the CSS block between `COLOUR TRIAL (Dec 6)` and `END COLOUR TRIAL` (last style block). Or republish the version before it: `1796603536-8a9f` (that also drops the AggreGator change).

### Board rule, header glass, jobs copy (1796604878-1875)
- JD likes the navy/abyss colour trial; it stays (still one marked block, see above).
- Item board: `.lvmore` (the "N wants, N offers. Scroll the board for more" line) has a white 14% rule across the board's full width above it, matching the rule under the header (margins follow the board padding: 14px desktop, 8px phone).
- Market home boards: when the sort menu wraps under the column title (phones), only the sort row is glass. `glassHeads()` sets `--ttl` on the h3 to the sort row's offset; the h3 paints a solid band of `--hdsolid` (navy in the trial, board colour otherwise) that tall, and `h3::before` (the glass) starts at `--ttl`.
- Jobs copy no longer says "pay up front": the Jobs tab blurb, the "All jobs on one board" link, the Jobs board lede, the post note (`JOBNOTE`) and the category note; the hiring choice now reads "Post the pay you offer".
- Noticed, not fixed: on phones the "Wanted in baskets" row on an item page overlaps its two price labels ("Bid for the lot" / "This piece").

### Phone board title row: no bleed (1796605210-a2eb)
- On JD's iPhone a few pixels of scrolled cards still showed at the top of a column, above the solid title row (not reproducible in Chrome). Fix by layout: `glassHeads()` now starts the list below the title row (`margin-top: --ttl`, padding-top `hh - ttl`, height reduced by the same), so the list box only reaches under the glass sort row and no card can paint above it. `--ttl` is set on the `.half`; `scroll-padding-top` is `--hh - --ttl`. Desktop (one header row, `--ttl` 0) is unchanged.

### First and last cards abyss (1796605399-66ec)
- An older rule makes the first and last card of each column transparent (`.lvls.two .lvcol>.lvl:first-child>div` / `:last-child>div`, plus first/last/only-of-type), and it outranked the trial's card rule, so the top and bottom cards showed navy. The trial's card selectors are now `.w .book .lvls.two .lvcol>.lvl>div.l/.r:not(:empty)` (and `.lvl:nth-child(n)>div` for one-column boards), which win. Checked on the market and Reviews boards: every card is abyss.

### Jobs tab spacing (1796605555-1309)
- The "All jobs on one board" note sits evenly between Start a market and the Jobs heading: 20px each side on desktop, 16px on phone (`.jobopen` margins; the section after it, `.jobopen+.sec`, has no top padding).
- On tabs without AggreGator (`.hubbtns.noagg`) Start a market keeps its usual size (a half-width slot, centred) instead of stretching.

### Top card navy (1796605678-e2d2)
- JD wants the top card of each item-board column (best want / best offer) to stay navy ink; the rest abyss. The trial's card selectors now carry `.lvl:not(:first-child)`. The bottom card stays abyss.

### More search filters across live markets (1796606374-9dd1)
- **Pinball genres:** `PGEN` groups IPDB's free-text themes (`m.th`) into 15 genres by keyword (Sports, Cars and racing, Space and sci-fi, Fantasy and myth, Horror and monsters, Movies TV and stars, Music and dance, Cards and gambling, Billiards, The Old West, Travel and adventure, Circus and fun fair, History and war, Beach and summer, Animals). `pinGen(m)` caches on the record (`m._g`); a machine can be in several. Shown as a Genre fact on machine pages.
- **Pinball designers:** `pinDes(m)` splits `m.d` on commas (190 people); `pinDesigners(PB)` counts machines, years and top makers.
- New browse pages `#pgenres` (cards with top machines, "Browse all" presets the filter) and `#pdesigners` (A to Z / Most first, like makers; a card opens All machines filtered to that designer). Both are in `pinLinks` and the pinball home panel (now five choices, `.brquick.b5`, one row on desktop; the hero art drops below the panel there).
- **All machines** filters: Maker, Genre, Designer (5+ machines), Players, Number made (`PMADE`: under 100 / 100 to 999 / 1,000 to 4,999 / 5,000+), Sort, plus era chips. Search also matches designer and artist. The pinball home browse bar got Genre too.
- **All games:** Genre select (from `search_facets.json`, row for row with `search.json`; `S0._ix` maps a row to its index); search also matches publisher.
- **All cars:** Class (Exotic / Premium / Everyday, from `CTIER`) and Status (Collector cars / Still made = last year 2024 / No longer made).
- **All Pops:** Variant (Any variant, Regular only, Chase, Glow, Flocked, Metallic/chrome/gold, Glitter/diamond, Bloody) matched on `m.v`. Select id is `favar` (`fav` is the header watchlist button).
- **Job role pages:** Where pills (Any place / On site / Hybrid / Remote) beside Schedule; one row on desktop (`.jobpills`), a row each on phones.
- Filter rows with `.ag3` are three across on desktop. Any `.agbar select` set to something other than "all" gets the selected look (`litSel`, run on change and on every render); Sort never does.
- Noticed, not fixed: some Funko titles carry a literal `&amp;` from the source data (e.g. "Ted DiBiase &amp; I.R.S.").

### Hero glass, basket outline (1796606635-9dbf)
- Market home heroes (desktop, any `.w.hero` with a `.brbar.brtop`): the picture is back to starting at the top, so the browse panel overlaps it, and is taller (`min-height: 380px`, was 240). The panel and Browse box sit above it on glass (navy 42% + 12px blur). The earlier rule that pushed the pinball picture below the panel is gone.
- Basket cards (`.clcard`): the outline was an inset box-shadow, which the solid picture strip painted over, so the line stopped at the picture. It is now drawn on `.clcard::after` above everything (white 18%, 30% on hover), so it runs all the way round.

### Dec 6: hero art fit; modern games filters (1796607391-bc53)
- `fitHeroArt()` (before the collections block, runs on ck:routed, resize, fonts.ready): on desktop market heroes, if the browse panel covers more than 30% of the picture panel's width, the picture panel gets an inline `margin-left !important` so the overlap is exactly 30% (min width 220px). The SVG scales down inside it. Phones untouched.
- Modern games: new pages `#mgenres` (genre cards, top 5 titles, Browse all sets st.agm.gen) and `#mpublishers` (azGrid of publishers, click sets st.agm.pub). Hero and gameLinks have 5 quick links (b5).
- Modern All games filters: Console, Genre, Publisher (≥12 games), Platforms (Exclusives = title on one modern console only / Multi-platform), Region (NA/Europe/Japan/Asia from `data/mregion.json`, one hex mask digit per game, built by `tools/games/build_mregion.py`), Sort.
- `gameFacets(gm)` shared helper; title tallies use a Map (titles like "constructor" broke a plain object).

### Dec 6: hero art below the panel past 30% (1796607683-4fef)
- `fitHeroArt()` changed: when the browse panel would cover more than 30% of the picture's width, the picture keeps its full width and starts 14px below the panel (inline `margin-top` and a reduced `min-height`, both !important), with the same bottom edge. Under 30% it still overlaps on glass (Retro games). Narrowing from the left was dropped.

### Dec 6: Baskets as one board (1796608391-52cb)
- Hub (`viewCollections`) rebuilt like the market board: `.bkboard` navy frame with a top row (New want basket marigold left, pill tabs centre, New basket cyan right), underlined kind tabs (`.bkbsub .bsc`), then search, Markets filter and sort on one row, then the grid.
- Tab order follows the workflow: My baskets, Showcases, For sale, Wanted, Following. Default tab is My baskets if you have any, else For sale.
- `bkFlow(w,who)`: steps renamed Keep it / Showcase it / Sell it with new wording; on the Baskets page each step is a button that opens its tab, and the current one wears the selected look. Want version: List it / Share it / Bid on it. Home (welcome) calls `bkFlow(false)` with no `who`, so its steps stay plain.
- Lede shortened. Sets stays top right. New basket (board and empty state) always makes a have basket; New want basket makes a want one.
- Cards (`.clcard`, `.clit`): abyss #112233, hover #16293D, 1px outline drawn by ::after above the picture so it runs all the way round; picture areas use a dark navy gradient. Item cards in a basket: fair value and single piece on one line, the button full width at the bottom, aligned across a row.
- Phones: flow becomes three compact chips; board buttons split one row, tabs scroll sideways.
- CSS lives in the `BASKETS (Dec 6)` block at the end of the stylesheet.

### Dec 6: in-app confirm and prompt (1796608595-f1e1)
- Native `confirm()`/`prompt()` are blocked in the artifact frame and always returned no, so Delete basket (and Rename) did nothing.
- New `ckAsk({title,body,ok,danger,input,max})` (before the collections block) shows a small dialog in `#ckask` (z-index 60, above open sheets) and resolves true/false, or the text (null on cancel) when `input` is given. Enter confirms, Escape cancels.
- Every confirm/prompt now uses it: delete basket, rename basket, delete board post, remove job post, add a duplicate item (two places), leave the scan session, and the copy-link fallback. Don't add native dialogs again.

### Dec 6: baskets wording and last item (1796608978-5574)
- Step 1 is now "Track it": "Create a basket of what you own, keep it private, and track its value as the markets move." The lede and the New basket sheet say track too.
- More room on the Baskets page: 22px above and below the flow, 56px arrow columns, roomier step boxes (desktop only; phones keep the compact chips).
- Board buttons renamed "Basket what I want" (marigold) and "Basket what I have" (cyan); the empty states match. The profile page's New basket button is unchanged.
- Removing the last item from your basket asks "That was the last item": Delete basket, or Keep basket (keeps it empty). `ckAsk` takes `no` for the cancel label.

### Dec 6: basket page stats strip (1796609840-68d5)
- The stats on a basket's page (Items, Fair value, Basket price or Bid, Likes) are one outlined strip with thin dividers instead of separate boxes. On phones it spans the width in equal columns (it was 2 per row, with Likes alone on a third). On desktop it sits top right, sized to its contents, with labels that no longer wrap.
- Likes is a plain heart and count inside its cell (still a button). The header has less padding on phones, and the slideshow sits 12px below.
- CSS is in the two "basket page ... stats strip" blocks at the end of the stylesheet.

### Dec 6: baskets match the listings (1796610270-dbe5)
- Hearts are gone. Baskets and their board posts use the app's review words: **Good Stuff** (green, --like) and **Not Great** (pink, --dislike), as pill buttons with counts. A vote is one or the other, and tapping again takes it back. `bkVote(c,size)` renders them, and one capturing document click handler on `[data-bkv]` updates every copy in place. State: `st.collLikes` (Good Stuff, existing) and new `st.collDis` ('ck-colldis'); posts use `st.cpLikes` and new `st.cpDis` ('ck-cpdis'). Owners see counts but can't vote on their own basket.
- Basket page (`viewColl`) now uses the listing page's layout and classes (`.ppg/.ppL/.pphead/.ppside/.ppprice/.ppacts/.ppmini/.ppfacts/.ppR`, then `.ppc` sections):
  - The status label is coloured like a listing (cyan for have baskets, marigold for want), with a big price and caption. Showcases show their value in white.
  - The action buttons match a listing's: Make an offer / Message, or Add an item / Rename for your own.
  - The chip row holds Good Stuff, Not Great, Save, Share, and Report (Delete basket on your own).
  - The facts box holds Items, Fair value, Sells as, Markets, Set and Posted, with the slideshow on the right.
  - Below come "About this basket" (description plus how buying works) and "Posted by" (stars, deals, Message, View profile).
  - On phones the main action sits in the bottom dock, like listings.
  - The old stats strip, buy box and owner button row are gone from this page.
- Saved baskets: `st.bkSaved` ('ck-bksaved').
- Basket cards: the owner line reads "Posted by" or "Wanted by", with avatar, name, stars and age, like a listing row. The footer has the Good Stuff and Not Great pills and a "Basket ›" pill like "Listing ›".
- CSS is in `BASKETS match the listings (Dec 6)`.

### Dec 6: want on the left (1796610389-0d6c)
- New basket sheet and the "new basket" choice in Add to a basket: Things I want (marigold) on the left, Things I have (cyan) on the right, matching want-left / have-right everywhere else. The want description now reads "List it, share it, or bid on the lot".
- Basket name fields have autocomplete off, so iOS stops offering AutoFill Contact.

### Dec 6: basket prices use the app's price control (1796610881-a0b8)
- `openBkOffer` rebuilt to match Post a want / Place a sell and Bid for it:
  - Title with a Bid (marigold) or Sell (cyan) tag, and the item tile with the first item's art.
  - A coloured `.pexp` explanation.
  - The `.pprow` control: minus, price, plus, and a step size that cycles 1, 5, 10, 50, 100, 500, 1000.
  - Prices to tap: Asking / Fair value / 5% under, or for a want basket Their bid / Fair value / 5% over bid.
  - A live status line ("$225 under the asking price (15% under). Ben may counter.").
  - The message box, photos when offering to fill a want, the request note and the address note.
  - The send button shows the exact amount and is disabled at $0.
- Your own basket's price ("Basket price" / "Your bid for the lot") uses the same control. Prices to tap: Fair value / 10% under / 20% under. The status shows how far under fair value you are. Steps save 0.7s after the last tap; typing saves on change; tapping a price saves now.
- Sold a piece / Found one and Sold the whole basket use the control too, through the new helpers `pxCtl(id,value,quick,stepIndex)` and `bindPxCtl(root,id)`. Those sheets are now `isbid`/`issell` coloured.
- The `.sheet.post` price-control CSS was copied for `.bkaskp` (39 rules), so the control looks the same outside a sheet. The minus and plus buttons need `data-step="-1"`/`"1"` for their order.

### Dec 6: item board count line (1796612558-21be)
- Removed ". Scroll the board for more" from the line under the item board; it now reads just "14 wants, 9 offers" (or "N recommend, M don't").

### Dec 6: reviews read in full (1796612832-eb4b)
- Item board, Reviews mode: rows show up to 3 lines (4 on phones), and each row is a button (`[data-rv="l3"]`, Enter or Space too) that opens `openReview(...)`. The sheet shows a Good Stuff or Ugh/Not Great tag, the item name, the full text in a green or pink quote, then the reviewer (avatar, stars, tag), plus Agree (it clicks the row's own agree button, so the board updates) and Close. The agree button on a row still just agrees.
- Sample reviews are longer: `revText(x,like)` adds one or two sentences from `REV_MORE_L` / `REV_MORE_D`, picked by reviewer and line (use `>>>` on the hash, since `>>` goes negative). Your own reviews show as written.
- Writing a review: the text box is now 600 characters (was 140), 4 rows.

### Dec 6: basket slideshow zooms (1796613028-9f56)
- Tapping a slide on a basket page (`bindStage` open) always opens `openZoom`. Drawings show as `.ppart` the way they do on listings. Every slide is in the viewer (1 / N): swipe or arrow between them, pinch, double-tap, or use the − / + buttons to zoom from 100% to 400%. Closing the viewer leaves the slideshow on the last picture you looked at. It no longer jumps to the item's market; the item cards below still link to their markets.

### Dec 7: smaller fact boxes (1796651446-1677)
- Start of JD's "not so big font" pass. Fact boxes everywhere are smaller: labels 11px (were 12), values 13px (were 15), rows 7px top and bottom.
  - `.ppfacts` on listings and basket pages
  - `.facts` on item pages and the phone item details
  - `.bdfacts` on boards
- One appended block at the end of the stylesheet ("fact boxes ... smaller labels and values").
- Next candidates if JD wants more: the listing title and "What they are looking for" sections on listing pages (about 17–18px), and the dock buttons.

### Dec 7: board tip restyled (1796651785-b142)
- The "Welcome to the … Marketplace / This is the buyer's post you tapped" tip (`fromBanner`, `.fromtip`) no longer uses cream, red and a pulsing alert. It now has:
  - Navy glass (14,21,36 at 94% with blur), and a 1.5px outline in the side's colour: marigold for wants (`.a`), cyan for listings (`.b`).
  - A 4px halo and a soft glow in that colour, and a short fade-in instead of the pulse.
  - Inside, an abyss box with a 3px coloured left edge, a small coloured "!" and a heading in the side colour.
  - "See the post/listing" filled in the side colour with dark text; "Got it" as a ghost button; the checkbox in the side colour.
- Smaller type: title 13.5px, body 12–12.5px, buttons 12.5px at 32px tall.
- One appended CSS block ("board tip ... one of ours now").

### Dec 7: calmer type on listing and basket pages (1796652113-c64a)
- Below the facts on listing and basket pages (`.ppw .ppc`), sizes now match the fact box.

  | | Phone | Desktop |
  |---|---|---|
  | Section headings (12px, 600, mist; read as labels) | 12px | 12.5px |
  | Body text | 13px | 14px |
  | Posted by: name / details | 14px / 12px, 38px avatar | 15px / 12.5px |
  | Message / View profile buttons | 12.5px | |
  | Go to the market | 14px | 15px |
  | Save / Share / Report and Good Stuff chips | 12.5px | 13px |
  | Main action buttons | 14px | |
  | Fact box labels / values | 11px / 13px | 11.5px / 14px |

  - Section padding is 12–14px on phones and 14–18px on desktop.
- Items in a basket: title 14px (15 on desktop), details 12px, prices 13px (14 on desktop). The picture area is capped at 150px on phones and 190px on desktop.
- A dock with a single button now spans the full width.
- Two appended CSS blocks ("listing and basket pages: the sections below the facts..." and "items in a basket...").

### Dec 7: search page type (1796652379-6d9a)
- The Search page (`.srpage`) is smaller.

  | | Phone | Desktop |
  |---|---|---|
  | Result titles | 13px | 14px |
  | Platform and year | 11.5px | 12px |
  | Count line | 12px | 13px |
  | Market and Refine buttons | 12.5px | 12.5px |
  | "Refine" label | 11.5px | 11.5px |
  | Search box text | 16px (kept) | 15px |

  - Phone rows have 7px padding (about 35px tall, were 43). The search box and its frame are slimmer.
- Sort menu: phones need 16px text in selects or iOS zooms in, so the sort is now a visible 13px pill (`.srselv`) with the real `select.srsel` invisible on top (`.srselw`). The label updates on change. Reuse this pattern for any other select that should look small on phones.

### Dec 7: phone type pass (1796652832-1ba4)
- JD's rule: smaller type, but keep tap room with padding. Leave the market component (#band), the item board (.book / L2) and the Markets hub as they are; JD says those are right.
- **Selects on phones:** `smallSelects()` (before the collections block) runs from a MutationObserver and `ck:routed`. It wraps each select (not in #band/.book/.lvls/.bframe/.srselw, not multiple) in `.ssw`, copies its flex, grid and margins onto the wrapper, hides the select's own text (it stays 16px so iOS doesn't zoom), and lays a 13.5px label `.ssv` over it. The `.ssw::after` chevron replaces the iOS arrow, which takes the text colour and so disappears. Selects are at least 40px tall.
- **`PHONE TYPE PASS (Dec 7)` CSS block** (phones only):

  | Element | Size | Tap room |
  |---|---|---|
  | `.lede` | 13px | |
  | All-items rows (`.aglist`) | 14px title, 12px meta | ≥44px |
  | Era and decade pills | 13px | 38px |
  | `.seg` buttons | 13px | 36px |
  | Back to Browse | 12px | 34px |
  | Show more | 14px | 44px |
  | Maker cards | 14px / 12px | |
  | A–Z letters | | ≥30×32 |
  | Profile nav links | | 38px |
  | Form labels | 13px / 11.5px | |
  | Watchlist start | 14px | |
  | `.pbtn` | | ≥38px |
  | Basket cards | 15.5px name, 18px price | |
  | Baskets board tabs | 13px | 36px |
  | Board buttons | 12.5px | 38px |

- Desktop is unchanged, so it stays a step bigger than phones.

### Dec 7: glass drop-downs (1796653257-54f7)
- Every select now opens our own glass list (`.ckpick`) instead of the browser's white or system one.
  - `openPick(select)` builds role=listbox buttons from the options (optgroups become small uppercase headers) and positions them below the select, or above when there's no room.
  - It scrolls to the current choice. Arrow keys, Escape and Tab work.
  - Picking sets `select.value` and fires `input` and `change`, so every existing handler keeps working.
- Mouse: a capturing `mousedown` on any select stops the native list and toggles ours. Touch: the select inside `.ssw` (phones) or `.srselw` (search sort) has `pointer-events:none`, and a capturing `click` on the wrapper opens ours. Keyboard focus and Space/Enter on a focused select still use the native control.
- The list and the existing `.menu` drop-downs (board sort menus and others) share one frosted look:
  - 17,27,46 at 72% with 22px blur and saturate 160%, a white 16% border, a 14px radius and a deep shadow.
  - Items are 40–42px tall at 14px; the selected one has a white 10% fill and a marigold check.
  - The list opens with a short drop-in.

### Dec 7: genres page speed and loading bar (1796654148-8bec)
- **Speed:** Modern games, By genre took about 3.5s every time. `gameTop` removed duplicate titles with `findIndex` inside `filter`, which is O(n²) on 4,564 Action games. It now sorts once and walks the list with a Set until it has 5, and the genre grouping plus its top 5 are cached on the search rows (`S._gen`). The page now renders in about 40–90ms.
- **Loading bar:** if any route takes more than 120ms, `route()` adds `html.ckbusy`. That draws a thin marigold-to-cyan bar running under the header, removed just before `ck:routed`.
- **Tabs:** tapping a `.brquick` tab (By genre, By maker…) gets its `on` style at once through a capturing click handler, before the page behind it is ready.
- **Type:** genre and era cards on phones use a 15px heading, 12px counts, 14px titles and 12px details, matching the list pages.

### Dec 7: type scale (1796654865-0aa3)
- **One block controls text size** outside the boards: `TYPE SCALE (Dec 7)` at the end of the stylesheet. It defines seven tokens and maps classes to them.

  | Token | Phone | Desktop | Used for |
  |---|---|---|---|
  | `--t-xs` | 11px | 11.5px | tags, fact labels, condition, status chips, `.metag` |
  | `--t-sm` | 12px | 12.5px | meta: platform, year, counts, crumbs, owner lines, notes, form hints |
  | `--t-md` | 13px | 13.5px | body text, ledes, facts values, buttons, pills, tabs, select labels |
  | `--t-lg` | 14px | 14.5px | row and card titles (all-items, search, era/genre, maker, console tiles, basket items, seller name) |
  | `--t-xl` | 15px | 16px | card and group headings, browse tiles, basket names |
  | `--t-2xl` | 18px | 20px | section headings, basket card prices |
  | `--t-h1` | 26px | 34px | list and browse page titles, Baskets, Sets, Messages, member page |

- **Not touched:** the market component (#band), the item board (.book / L2), the Markets hub (.hubhd, .cats, .gpanel, sechd there), hero display titles, listing price displays, and art text inside drawings.
- **For new UI:** use the tokens instead of pixel sizes. To shrink or grow everything, change the two `:root` lines.
- After the pass, phone text outside art sits almost entirely on 11/12/13/14/15/18/26 (scanned across 30 routes).

## 1796655728-a6e2 — tap-for-details sheets
- `openDetail(d)` generalises the review reader: tone (lk/dk/a/b/n), title + tag, sub, media, quote, fact rows, who line, note, actions (`run()` returning 'stay' / 'later' keeps it open and redraws).
- Wired to: recent deals rows (`data-pr`/`data-prm`, sample buyer/seller/distance), collectors who own this (`.cowc[data-own]`: message, basket, profile, follow), profile reviews (`.rvw` on #me-reputation), member reviews (`.rvw2[data-mrv]`), basket board posts (`.cpopen[data-cpo]`, votes + reply act on the row), basket item cards (`[data-itd]` on art, title and note: condition, fair value, piece price, ask / sold / market).
- Board posts clamp at 4 lines, item notes at 2; full text lives in the sheet.

## 1796656050-f833 — swipe back: no strip above the page
- `freeze()` now pins #app at top:0 with a top border of page colour (height of the old offset, content-box), instead of top:T. The 6px gap between the sticky header and #app used to let the page underneath show through across the full width while pulling (seen on Baskets). Drawer pull uses the same freeze and is unaffected.

## 1796656600-8acf — swipe back: no 6px drop
- Baskets' first heading margin collapsed through `.w` out of #app (app top 71 vs header 65). Freezing made #app position:fixed (a new block formatting context), so the margin moved inside and the page dropped 6px as the pull began.
- `#app` is now `display:flow-root` always (margin stays inside, content position unchanged), and `freeze()` measures #app's first child before/after and scrolls by any difference as a backstop.
- Checked: no shift at rest vs during pull at scroll 0/40/300; underlay picture and landed page match to the pixel (baskets↔basket-s2, item↔baskets).

## 1796656995-58df — maps: street tiles ready for the real site
- **Turn it on at deploy:** add `window.CK_MAP={provider:'maptiler',key:'…'}` in its own script tag before the app script. Providers in `MAPPROV`: `maptiler` (default style `dataviz-dark`, raster 256 `{r}` retina), `mapbox` (default `mapbox/dark-v11`, Static Tiles 512 + zoomOffset -1), `stadia` (`alidade_smooth_dark`, key optional with domain auth), `custom` ({tiles, attribution, size}). Optional `style`, `maxZoom` (default 14, kept low for privacy).
- `mapLive()` probes one tile per session; if it loads, `drawBase(...,{live})` draws provider tiles (whole country, minZoom 4, no region clamp, provider attribution). If blocked or missing (as inside the artifact), the region files draw as before. No config = no change.
- `zipPoint(cfg)` geocodes the profile ZIP via the provider (maptiler and mapbox; only the 5-digit ZIP is sent), cached in localStorage `ck.zipll.<provider>.<zip>`. Falls back to the region's home city.
- The region file still keeps posts off lakes and names the nearest town, only when home is inside its box; elsewhere rows read "about N mi" with no "near".
- UI on top is unchanged (sheet, list, filters, ring, rough-area dots, colours); `.cktiles` gets a light saturate/brightness filter.
- Test: `tools/maps/test_live_tiles.py` (none / blocked / live with faked MapTiler tiles + geocoder via playwright routes).
- Before launch: confirm each provider's URL format and attribution against their current docs, and restrict the key to the domain. Google Maps isn't wired: its tiles need Google's own map component or Map Tiles API sessions, so it would be a bigger swap.

## 1796657531-841b — Map pill in the middle of the board
- Item pages (This market): the L2 header's middle (`.spine.smap`) is now one `.mapcta` pill: map icon, "Map", and a count of posts (count hidden on phones). Glass fill, 1px border running marigold → cyan, soft gold/cyan side glow; hover adds the white 10% fill.
- Phones: the spine used to be hidden; with `.smap` the header is `1fr auto 1fr` so Wants | Map | Offers sit on one row ("Highest/Lowest first" kept, nowrap). ≤370px the pill tightens.
- Removed the old places: the map icon in the phone icon row (`.mapico`) and the small Map button under Spread on desktop. The spine's "Spread" figure is gone in market mode (it's in the stats strip right above); Reviews mode still shows Split.
- Jobs role pages: their Map button uses the same `.mapcta` look.
- L2 fonts untouched.

## 1796658342-a958 — map sheet: see the post, back to me, swipe down, close bar
- `mapCtx` entries carry `sel`, the page element that opens their post: item boards `[data-lk="l3"]` / `"r3"` (same index as `M.wants` / `M.offers`), jobs `[data-jc="a:id"],[data-jrm="id"]` with `show:1` (scrolls to the `.jobc` card and flashes it; a toast if the page filters hide it).
- List rows are `div.maprow[role=button]`: price | who + "about N mi, near X" | a **View ›** pill (marigold / cyan outline). Tapping the row still flies to the dot and opens its popup; the popup now has a full-width **View want / View listing ›** button. View closes the map, then opens the post.
- **Back to me**: a Leaflet control under the zoom buttons (`.ckrecenter`, crosshair icon) flies back to the opening frame (you plus nearby posts) and closes any popup.
- **Swipe down to close, any sheet in #intm (phones)**: drag from the grab bar or title row (not buttons, not the map) while the sheet is scrolled to the top. Past ~25% of its height or a quick flick it slides away and clicks the sheet's own `[data-close]`, so each sheet's cleanup runs; short drags spring back.
- **Close bar (phones)**: `.mapft`, pinned to the bottom of the map sheet with a full-width Close.
- Leaflet's stylesheet loads after ours, so popup and control styles now use `html body .leaflet-container ...`. The popup is dark glass (it was showing Leaflet's white).
- Test: `tools/maps/test_map_sheet.py`.

## 1796659490-2e49 — map dots open their details; swipe down from anywhere; spectrum Close
- **Dots were never tappable**: the "you" marker had its own pane, and with `preferCanvas` that made a second full-size canvas on top that swallowed every tap. The you marker now uses `L.svg({pane:'you'})`.
- Dot tap = row tap: `goTo(i)` marks the row, flies to zoom ≥12 with the dot framed low and a little right of centre (so the card opens above it, clear of the zoom buttons), then opens its popup on `moveend`.
- The popup is a details card (`pop()`): price + Want/Offer tag (jobs: Looking/Hiring), the post's title, condition · distance near town, name ★rating, posted · pickup/deliver, job tags and note, and View/Show ›. `det()` reads these off the post's own card on the page under the sheet (`.l2t`, `.l2c`, `.l2by b`, `.l2st`, `.l2r4`; jobs `.jobc`), so the map says exactly what the board says. Popup width follows the map size.
- **Swipe down (all #intm sheets, phones)**: start anywhere except the map, text fields or photo strips. If the thing under the finger scrolls, it only drags once that is at its top; sideways moves are ignored. It closes when released past 30% of the sheet's height or flicked (>0.4 px/ms over 40px); otherwise it springs back. A drag never counts as a tap: trusted clicks are swallowed for 400ms, and the code's own close click goes through.
- **Close bar** wears the Map pill's look: glass, border running marigold → cyan, side glow.
- No focus ring on the map itself (Leaflet focuses it on every click); rows remain the keyboard path.
- Tests: `tools/maps/test_map_dots.py`, `tools/maps/test_sheet_swipe.py` (CDP touches carry real 16ms timestamps).

## 1796660085-09b2 — map: Back to me + Close bar, easier dot taps, iOS swipe fix
- Phone bottom bar (`.mapft`) is two halves: **Back to me** (`.maprec`, white glass and outline, white crosshair: white is your own dot's colour) and **Close** (spectrum). On phones the on-map back-to-me control is hidden; on desktop it stays under the zoom buttons, now white so it stands out. Both call `goHome()`.
- Dots are easier to hit: the map's canvas renderer has `tolerance` 16px on touch screens (6px with a mouse), so a tap near a dot counts. Tested 6/6 taps landing ~13px off-centre.
- Swipe to close on iPhone: the sheet now claims a clearly downward move (>3px, vertical) on the first touchmove, before iOS starts its own scroll. Before, iOS took the gesture, then cancelled our touch, so the sheet snapped back. Taps with up to 6px of finger drift still register.
- Tests: `tools/maps/test_dot_taps.py`, `tools/maps/test_row_jitter.py`.

## 1796660921-26a7 — map: drag handles for swipe-down; back from a post reopens the map
- Swipe down still failed on iPhone. Sheets now have handle zones (`SHEET_HANDLES`: `.sheethd`, `.mapsub`, `.mapctl`, `.mapft`, plus the top 30px grab bar) with `touch-action:none` on phones. iOS never scrolls from them, so a downward drag there always moves the sheet, with no scroll check. Elsewhere (the list) the old rule stands: it drags only once the list is at its top.
- Back to the map: View from the map sets `st.mapBack={h,k,s}`. On `ck:routed`, the first new hash is noted as the post. Coming back to `h` (edge swipe, Back, crumb) reopens `openMap(st.mapCtx,{focus})`, which goes to that post's dot with its details open. Going anywhere else forgets it. Jobs' Show doesn't navigate, so it isn't tracked.
- Test: `tools/maps/test_map_back_and_handles.py`.

## 1796661831-29bb — back from a post goes straight to the map
- View saves `st.mapBack.shot = sheetShot(box)`: a still copy of the open sheet (canvases become `<img>` from `toDataURL`, id dropped, inert). `underlay()` lays it over the board's picture when the pull goes back to `mapBack.h` (note: `prevHash()` has no `#`, `mapBack.h` does). So the map is what you see under your finger.
- It also saves `mapBack.was` = {centre, zoom, open card (`popK`), filters, list scroll}. On landing, `openMap(ctx,{was})` opens synchronously in the `ck:routed` handler (no delay) and restores exactly that view: no fit, no fly, and the card opens without auto-pan. 0 frames of the board alone in testing.
- Fix: `fitIn` (the region-edge minimum zoom) used an animated `setZoom`; its transition end overwrote any view set right after. It's now `setZoom(z,{animate:false})` before `setMinZoom`.
- Tests: `tools/maps/test_back_no_flash.py`, `tools/maps/test_back_restores_view.py`.

## 1796662507-742d — map list as a swipe-up card (phones)
- The map sheet on phones is a fixed-height column (`100dvh - 56px`): title, then `.mapwrap` (map on top, `calc(50% + 18px)` tall), then the bottom bar. The list (`#mplist.maplist`) is a card pinned to the bottom of the wrap: 50% tall at rest (`data-state=min`), `wrap - 40px` when up (`max`). It sits above the map (z 1200, above Leaflet's 1000 control corners) and has its own grab bar (`.mlgrab`, tap toggles). The sheet's note moves to the end of the list (`.maprnote`). Desktop keeps the side-by-side layout.
- Card gestures (own touch handler on `#mplist`):
  - Grab bar or filters: up/down resizes the card.
  - Rows when at rest: up expands; rows don't scroll (`touch-action:none`).
  - Rows when up: scroll normally; at the top, down brings the card back.
  - Down from the card at rest (grab, filters, or rows at the top): moves the whole sheet; past 30% or a flick, it closes.
  - Release snaps by velocity (±0.35 px/ms), else by the midpoint. Drags never count as taps.
- The global sheet swipe ignores `.mapsheet .maplist`.
- Tapping a row or dot while the card is up brings it back down first so the map shows. `mapBack.was.card` restores the card state on the way back from a post.
- `.leaflet-bottom` lifted 18px on phones so the attribution clears the card.
- Test: `tools/maps/test_list_card.py`.

## 1796663042-490a — Map on the market board; back-to-me on the map again
- Market component (#band), Listings mode: a `.mapcta.bmapc` pill sits on the centre line between the two halves (`data-mapit="band"`).
  - Desktop: level with the "Wanted near you" / "For sale near you" headings; the halves' `h3` get 72px padding toward the centre so nothing overlaps.
  - Phones: in the gap between the two sort buttons (count hidden).
  - z-index 30 so the frosted headers don't cover it.
- `bandMapCtx(K,d)` builds the map from the same filtered rows: nearest first, at most 150 a side, `k` = the row's `regPost` key, `sel` = `#band a[href="#post-<key>"]`.
  - `byOf(x,pk)` (split out of `rowBy`) gives the same poster name as the row.
  - Title = the crumb's last part (e.g. "Retro video games"); labels from `BAND.titles` ("Wanted" / "For sale"; jobs "Looking for work" / "Hiring").
  - `det()` reads band rows (`.tickw` / `a.tick`: title, platform, `.rbyn`, `.rbys`, `.r4`).
- Map buttons pick their context: `data-mapit="band"` → `BAND.mapCtx`, otherwise `st.mapCtx`. `mapBack.o` keeps the map you left, so back from a post reopens the right one.
- The on-map back-to-me control shows on phones again (the bottom bar's Back to me stays too).
- Test: `tools/maps/test_band_map.py`.

## 1796663694-b172 — board Map pill level with the headings
- `placeBandMap()` (after each band render, a frame later, at 300ms, on resize and when fonts are ready) places `.bmapc` from real edges, not the centre line. It sits level with the heading text, centred between the left heading's row end (its title, or its sort button if that's on the same row, as on desktop) and the right heading's title start.
- The split divider (`.split::after`) now starts below the headings (`--rl` = heading bottom + 2), so the pill never sits on the line.
- Phones: the halves' headings get 4px outer padding on both sides (was 4 left / 16 right), so there's even room (19px each side at 390). If the gap is under pill width + 24, it switches to `.tight` (icon only, 32px round; 22px each side at 360).
- Checked games, modern, pinball, funko, jobs at 360 / 390 / 1280: equal gaps, 0px vertical offset from the headings. Test: `tools/maps/test_band_pill_place.py`.

## 1796664084-772c — market board map: item first and bold
- `bandMapCtx` sets `itemFirst:true`. Map list rows then read "**Item** · person" (item in the row's bold, person in regular `em`), and the dot card (`.mpd.itf`) shows the person in regular weight. Item-page maps are unchanged ("**Person**"; the item is the page).

## 1796664321-23dd — board Map pill clears the tabs
- The pill (30–34px) is taller than the headings, so it poked 1–2px into the Games / Consoles tab row. With `.hasmap`, both halves' `h3` get `padding-top:12px` (pill now 10–11px clear of the tabs). On phones `.sortw` gets `margin-top:6px` (12px between pill and sort buttons). `placeBandMap()` still centres it on the headings (0px offset, equal side gaps). Test: `tools/maps/test_band_pill_room.py`.

## 1796664568-ff1e — item board Map pill centred between the headings
- `placeL2Map()` (after each item-page render, a frame later, at 300ms, on resize and when fonts are ready) shifts the L2 header's `.smap .mapcta` with an inline `translate`. It centres the pill between the right end of "Wants Highest first" and the left start of "Offers Lowest first" (measured with Ranges), and vertically on their middle. The grid still keeps it in the centre column; it's skipped if the gap is too small. Phones: 23px each side at 390, 10 at 360; desktop is equal too. Test: `tools/maps/test_item_pill_centre.py`.

## 1796666152-66ff — board: top rule back in place, wider cards
- Bug: `placeBandMap()` set `--rl` to move the centre divider below the headings, but `--rl` also places the board's top rule (`.split::before`). That rule dropped under the sort row and ran into the cards. The divider now uses its own `--dvt` (`.split.hasmap::after{top:var(--dvt)}`); `--rl` is untouched again.
- Less room around the market board's cards: halves' inner padding 16 → 10 on desktop. On phones it's 16 → 6 inner, 4 → 3 outer, so the gap between columns is 12px (was 32) and each card is 165px wide at 390 (was 154). Pill placement re-checked: still centred, equal gaps. Test: `tools/maps/test_band_card_room.py`.

## 1796666821-f1db — board: card section top line
- With `.hasmap` the halves' headings get `padding-bottom:16px` and an `h3::after` line 8px above their bottom edge. So there's a line under the headings / sort row (7px below the sort buttons on phones, 11 on desktop) and the first cards start 9px below it. Because the line is inside the floating glass headings, it never sits over the cards when they scroll under.
- It spans the same width as the rule under the tabs (−5px phones, −8px desktop past the split). The centre divider starts at this line (`--dvt` = heading bottom − 9). Test: `tools/maps/test_band_section_line.py`.

## 1796668984-7f50 — map: gentler, slower zoom to a post
- `goTo()` (row or dot tap) zooms to at least 10.5 (was 12), keeping the nearby towns in view; it never zooms out if you're already closer. The fly takes 1s (was 0.6s), i.e. 60% of the old speed. The back-from-post restore is unaffected (it restores the saved view).

## 1796669963-0188 — TYPE SWEEP 2: one weight per role, desktop on the scale
- New CSS block `TYPE SWEEP 2 (Dec 7)` at the end of the stylesheet.
- **Weights:** row and tile titles (`--t-lg`) and card / group headings (`--t-xl`) are 600 everywhere. Before, they were a mix of 600, 700 and display-font 700. Covers `.eratop a>b` (genre / era / publisher lists), `.mkcard`, `.ccard`, `.clitt`, `.cph`, `.mgh h2`, `.pcard h3`, `.cbh h2`, `.clname`, and member rows `.mrow .mmain`.
- **Browse quick tabs** (`.brquick`): titles `--t-lg` 600, subtitles `--t-xs` (were 15/700 and 11.5 on phones).
- **Genre / era / publisher pages:** rows 7px padding, meta centred on the title line, "Browse all" `--t-sm` and 32px tall.
- **Phone strays snapped to the scale:** figs labels, `.lch`, `.prints p`, `.cpown`, `.cpopen`, chip counts, `.bkhow b`, `.tiles span`, `.rdt`, `label.pf small`, `.mbadge`, `.mstats b`, `.mhrate b`, `.setsoon`, `.cpft .pgo`. Phone off-scale (outside Welcome): 47 → 31, all exempt (art labels, avatars, star glyphs, count badges, sr text, hub, title / price displays).
- **Desktop:** 91 component selectors that hard-coded phone px now use the desktop tokens (desktop-only media block, generated by `tools/style/type_gen_desktop.py` from a 44-page scan, then hand-pruned: hub `.sechd`, L2 condition pills, deal CTAs, art `.glass`, price figures left alone), plus `details.sec>summary>h2` → `--t-xl`. Desktop off-scale 135 → 66, the rest exempt.
- Scanner: `tools/style/type_scan.py <width>` lists every text style; `OFF` = not on the scale.
- Still not touched: #band, .book (L2) and its condition pills / mode switch, the Markets hub, the Welcome page's display type, item / basket title and price displays.

## 1796670298-85a1 — map zoom 10% faster
- `goTo()` fly duration 1s → 0.9s. Target zoom unchanged (at least 10.5).

## 1796673929-0c05 — light mode
- **Switch:** "Light mode" in the avatar menu (`[data-theme-sw]`, role=switch) and an Appearance card in Settings → Profile (`#lightsw`). `setTheme('light'|'dark')` sets `html[data-theme=light]`, stores `ck.theme` in localStorage, and swaps `meta[name=theme-color]` (#E4EBFA / #0E1524). A tiny script right after that meta applies the saved theme before first paint, so there's no flash.
- **How it works:** `html[data-theme=light]{filter:invert(1) hue-rotate(180deg)}`. Every dark surface, line and text gets its light counterpart with hues kept; brand colours come out as deep shades (marigold → #7E4100, cyan → #004C5D, like → #006E10, dislike → #CE4C90); navy → #E4EBFA, white text → black. No per-component colours needed, so new UI is covered automatically.
- **Turned back (real look kept):** `img:not(.cvshot)`, video, catalog art roots (`.obj` games, `.pm` pinball, `.fkob` Funko, `.carob` cars, `.hwo` hardware, `.thumb`, `.devart`), and `.logo svg`.
- **Board tiles keep their dark look and contrast:** L2 `.book .lvl>div` and MC `#band .tickw`, `#band .list>a.tick`, `#band .hrow` are turned back as a whole (art inside them gets `filter:none` so it isn't flipped twice). `paintBand`'s tier shading is unchanged.
- The map (our canvas drawing) stays flipped, so it's a light map; the back-pull copy marks its canvas pictures `.cvshot` so they match.
- **Glass:** frosted blur can't see through a filtered root, so in light mode `.menu`, `.ckpick`, `.memenu`, `.favm`, the header, the board's glass headings and dock, `.thpane`, `.gdrop .gdb` and `.fromtip` are nearly solid, and open modals get a soft veil.
- **Caveats:** the whole page is filtered, so very old phones may scroll a little less smoothly in light mode. Tests: `tools/theme/shots_light.py`, `tools/theme/err_light.py`.

## 1796675016-5630 — light mode: white tier cards, navy Map pill
- Board tiles are no longer turned back to dark in light mode; they're white cards. The tier is now a CSS variable: `--tier` (0 = top price tier … 1), set by `paintBand` on MC rows, by `fillSt` on L2 fills, and inline on L2 tiles (`style="--tier:…"` in the `la` / `lb` templates).
- Light mode tile colour (written pre-flip): `rgb(calc(24*(1-t)) calc(23*(1-t)) calc(20*(1-t)))`, which shows as a light cool grey (#E7E8EB) for the top tier stepping to pure white. It's set on `#band .list>:is(.tickw,a.tick,.hrow)` and `.book .lvl>div.l2p`. MC's inner `a.tick` abyss background is cleared. Cards get a hairline edge plus a soft shadow (white shadows pre-flip = dark on screen).
- Note: L2's `.fill` is a 0-width bar (and `.book .fill` forces opacity 0), so L2 tiles are coloured directly.
- `.mapcta` (Map pills) and `.mapft .mapclose` are turned back, so they keep the dark-mode look: solid navy (#141e30) with the bright marigold → cyan edge. Flipped, the blend came out brown → teal.
- Dark mode is unchanged (`--tier` is only read in light mode).

## 1796676138-ec72 — Light mode switch in both menus; bold prices in light mode
- The **Light mode** switch (`.mtheme[data-theme-sw]`, role=switch, bold label, on/off track `.thsw`) sits directly under "Profile and settings" in the avatar menu (`.memenu`) and in the ☰ drawer's Account group (bound in `fillDrawer`). The Settings → Profile Appearance card stays.
- Light mode bolds every price (700): `.px` (L2 / MC tiles), `.clitf b`, `.bkpc b`, `.bkprice b`, `.jobpay`, `.bkhp`, `.mp`, `.ppprice b`, `.figs .d`, `.prints b`, `.hsd b`, `.maprow>b`, `.mpdh>b`. Found by `tools/theme/find_prices.py` (text starting with $). Dark mode weights are unchanged.

## 1796678238-e62d — every drop-down is see-through glass
- Block `DROP-DOWNS: one glass look` (dark mode only, `html:not([data-theme=light])`). It covers `.ckpick` (phone select pickers), `.menu` (board sort menus, the item page's Condition / Edition chip menus `.chipdd`, filter chips, Browse `.gdrop`), `.memenu` (avatar menu, Markets `#mkm`) and `.favm` (watchlist menu).
- Recipe: `rgba(17,27,46,.5)` with `blur(10px) saturate(150%)`, a 1px `rgba(255,255,255,.18)` edge, a soft shadow and a faint top highlight; the selected row gets a white 12% fill. Before, `.menu` / `.ckpick` were 72% with a 22px blur, which read as solid over the dark app, and `.memenu` had no fill.
- Light mode keeps its near-solid surfaces (blur can't see through the flipped page). Test: `tools/style/test_dropdown_glass.py`.

## 1796678961-774c — light mode: glass title bar and drop-downs; logo colour
- Correction to the light mode notes: backdrop blur *does* work under the flipped root (checked: content blurs behind a translucent header). The near-solid overrides are removed, so light mode behaves like dark: the title bar is solid at the top and frosted glass once scrolled (`body.scrolled header`), and drop-downs, menus and board glass headings use the same glass. The `DROP-DOWNS` glass block now applies in both themes. Open modals keep the soft veil in light mode.
- The flip can't show full-strength saturated yellows / cyans (the hue-rotate step clips), and flipping an element back washes those out (marigold came back #EAAD6D). Ordinary photo / art colours (reds, blues, greens, skin) come back essentially exact.
- The logo mark is no longer flipped back. In light mode its fills are pre-set (`#F5B82E` → `#9C6800`, black → white, grey stroke → `#70757F`) so after the page flip it shows a deep marigold #C49028 with a dark face. That's the closest reachable match to marigold's hue (ΔE 20.6, vs 34 for the flip-back).

## 1796679703-72b7 — light mode: semibold MC titles, bold MC prices
- MC tile titles (`#band .tick b`) and prices (`.tick .px`) are pinned to 400 by high-specificity rules (`html body #band .split:not(.rated) .half.a .tick b`, `html body #band .tick .px`), so the earlier light-mode bold-prices rule never reached MC.
- Light mode now overrides with higher specificity: titles 600 (`#band .split:not(.rated) .half .list a.tick>b`, hot rows `.hlist .hrow .hti>b`), prices 700 (`… a.tick .px`, `.hrow .hsd>b`). Dark mode stays 400 / 400.

## 1796680550-726e — light mode: light blue board cards
- L2 and MC tiles in light mode take the basket card's lighter blue. Pre-flip formula `rgb(calc(22 - 7*t) calc(36 - 11*t) calc(54 - 15*t))` with t = `--tier` shows #D0DEF0 for the top price tier, stepping to #DEE8F6. Edge and shadow unchanged.
- To go back to the white cards: `rgb(calc(24*(1 - t)) calc(23*(1 - t)) calc(20*(1 - t)))` (light grey #E7E8EB → white).

## 1796680821-ac75 — light mode board cards a notch darker
- Tile formula `rgb(calc(27 - 7*t) calc(44 - 11*t) calc(66 - 15*t))`: top tier #C6D7ED, stepping to #D4E1F3. Was #D0DEF0 → #DEE8F6 (`22/36/54` base).

## 1796683460-1ddf — light mode brand colours: burnt amber + ocean cyan
- Block `LIGHT MODE BRAND COLOURS`. In light mode, `--cobra` / `--kind` are pre-flip `#EE8D43` / `#4CB2CE`, which show as **burnt amber #B45309** and **ocean cyan #0E7490**. Before, the flipped marigold / cyan showed as near-black #7E4100 / #004C5D: readable but flat.
  - Contrast: amber 3.4:1 on the cards / 4.2:1 on the page; cyan 3.7 / 4.5. Fine for bold prices, headings and buttons.
  - Brighter picks (amber-600 #D97706, cyan-600 #0891B2) fall below 3:1 on the blue cards.
- Market boards: `--mka` / `--mkb` are forced to the same pair on `#band` / `.book` in light mode (per-market custom colours aren't used in light mode; none are set by default, `MKDEF={}`). L2 `.px` inline tier colours are overridden by side (`.l` amber, `.r` cyan).
- Map dots: `openMap` picks `#EE8D43` / `#4CB2CE` when `isLight()`.
- Logo mark fill pre-flip `#D16F00` → shows amber #D97706 (a large shape, so a brighter tone than text).
- Dark mode unchanged. Shots: `tools/theme/shots_brand_light.py`.

## 1796683911-f4f8 — desktop ☰ with pop-out menu
- `.hamb` now shows on desktop (>760px), left of the logo.
- `openPop`/`closePop` reuse the drawer menu as `.ckdrawer.pop.in` over `.ckscrim.popsc`; both start below the header via `--hdh`.
- `openDrawer`/`closeDrawer`/resize branch for the pop-out (closes on Esc, backdrop, item pick, ☰ again, or resize ≤760). Phones unchanged.

## 1796684660-a613 — member page tighter
- MEMBER TIGHTEN block: `.mhead` padding 8/10, gap 14 (12 phone); `.mhinfo` gap 2; `.mhact .pa` 34px desktop / 36px phone, padding 0 10/8; `.mstats` tiles padding 5px 10px 6px (tile 63→51px).
- `.mlist>.mrow{margin:0}` — the section-header `.mrow` rule (line ~317) was leaking an 18/12 margin onto member listing rows.
- Test: tools/member/shots_member.py.

## 1796686573-7905 — Bad-language filter on every member text field
The Dec 3 filter only covered listing posts and reviews. Now one shared check, `langBlock(box, fields, o)`, guards everything a member types that someone else can read:
- **Messages:** the chat composer, the first message to a buyer or seller, job contact and basket offers. The note sits just above the composer.
- **Member markets:** new market name, address, description, item fields, rules and first items; settings (description, rules, adding a moderator); suggesting an item.
- **Catalog additions:** every text field.
- **Jobs:** the post headline and note.
- **Baskets:** new basket name and description, add-to-basket name and note, the stage note, basket board posts, and Rename (`ckAsk` now takes `clean:true`).
- **Deals:** the rating note.
- **Profile:** display name, username and About you (not saved while flagged).
How it behaves: the field gets a red outline (`.pbadf`, beats the focus ring) and a note names the masked words ("Remove s*** to send."), the first field is focused, and typing clears it. One note per group for rule lists and item grids. The old toast is gone: the note already says it, and on phones it covered the composer. Words in the item's own title, and the other person's name, are allowed, as before.
Real names: on catalog additions and member-market item suggestions, if the only hits are in the title, a second tap sends it ("If it's part of the real name, tap Send for review again"). The words are stored as `lang` and the moderator sees "Check the language: d***" on the admin card or in the item queue. Example: Dick Tracy Pop.
Also added the `claude:search` meta tag after the title, as the artifact server asks.
Tests: `tools/lang/test_lang_gate.py` (32 checks, desktop dark and phone light). Still to do in Stage 2: run the same check on the server.

## 1796686942-ed8c — Search filter button says "Show results"
In the Search filter sheets (Genre, Series, Maker, Platform, Decade, Era, Body) the button read "Show results (1)". JD read the number as a result count, but it was the number of ticked options. It now just says "Show results", or "Show all" when nothing is ticked.

## Dec 7 — Trading card markets: prep (no app change)
Researched sources for Pokémon and Magic and wrote `TCG_PLAN.md`. In short:
- **Pokémon:** the English card list on GitHub (PokemonTCG/pokemon-tcg-data, MIT) is reachable and pulled: 177 sets, 20,776 cards, current to Nov 2026. Script `tools/tcg/fetch_pokemon.py`. The pokemontcg.io API shuts down Mar 1 2027. Use TCGdex (free) for later sets; Scrydex is the paid option.
- **Magic:** needs Scryfall, which is blocked in this workspace. JD needs to allow api.scryfall.com and data.scryfall.io in Settings → Capabilities, or attach the bulk file.
- **Pictures:** the artifact can't carry real card scans (gigabytes, and remote images are blocked), so it will get drawn card tiles. On the real domain, a `CK_IMG` switch loads real images from Scryfall and TCGdex/Scrydex.
- **Rights:** card images belong to Wizards and The Pokémon Company. Get a legal read before a public launch.

## 1796688915-5ee2 — Pokémon cards market (live)
Every English Pokémon card is now its own market: 20,776 cards in 177 sets, from Base (1999) to Delta Reign (Nov 2026).
- **Data:** `data/pokemon.json` (1.4 MB, 300 KB gzipped), built by `tools/tcg/build_pokemon.py` from the raw files that `tools/tcg/fetch_pokemon.py` pulls from the PokemonTCG/pokemon-tcg-data GitHub repo (MIT). That repo is frozen; newer sets will come from TCGdex. Unown `!` and `?` get the ids `ex10-excl` / `ex10-quest`.
- **Pages:**
  - `#pokemon` home: Browse/Search panel (All cards, By set, Chase cards), the market board, grails shelf, newest sets, eras.
  - `#pokemon-all` (filters: era, set, rarity incl. "Chase", type incl. Trainer/Energy; sort newest/oldest/A–Z/value) and `#pokemon-chase`.
  - `#pokemon-sets` and `#pokemon-era-<series>`.
  - `#pkmn-set-<set>`: chase shelf plus every card by number, A–Z or value.
  - `#pkmn-<card id>`: the item page.
- **Item page:**
  - Variants use the editions machinery (`st.ed`, `edName:'Variant'`): Base Set gets Unlimited / Shadowless / 1st Edition; other 1st-Edition sets (Jungle, Fossil, Team Rocket, Gym, Neo) get Unlimited / 1st Edition; regular cards from Legendary Collection on get Regular or Holo / Reverse Holo (worked out from set and rarity in `pkmnEds`).
  - Conditions `TCL`: Graded 10, Graded 9, Graded 8, Near mint (default, `TCNM`=3), Lightly played, Played, Damaged.
- **Prices (sample):** `pkmnFair` uses a rarity base × era × famous-Pokémon factor, plus a few fixed grails (`PKFIX`). Variant and grade multipliers come from `pkmnCM`; graded copies have floors.
- **Card picture:** `tcObj()` draws a generic card: yellow border before 2023 and silver after, frame colour by type, holo shimmer, a "1st" stamp. It's flipped back in light mode and is not the real card.
- **Wired in everywhere:**
  - posting finder (`openPkmnFinder`, ranked by name, set and number matches)
  - the post sheet's variant label (`ctx.edName`)
  - watchlist (`pkmn:` refs) and baskets (`collInfo`, add-to-basket market search by set)
  - seven preset sets: Base, Jungle, Fossil, Team Rocket, Neo Genesis, Evolving Skies main set, 151 main set (`pkRange`)
  - Search, with Card set / Rarity / Pokémon type facets when Pokémon is picked
  - Live markets, the Collectibles and aggregator boards
  - Messages grouping, review chips, photo-request labels
- **Fix found on the way:** at 1000–1099px, a market with many chips moved the control bar when switching This market / Reviews. The hidden copy of the other mode's chips (`.gpalt`) now becomes a dropdown too.
- `tools/check/jump.py` now also checks two Pokémon cards, so it prints **24**.
- Tests: `tools/tcg/test_pokemon.py` (22 checks, desktop dark and phone light).
- Magic is still waiting on JD to allow api.scryfall.com and data.scryfall.io.

## 1796689259-f12a — Light-mode chat bubbles match the cards
In light mode, chat bubbles use the same light-blue card look as the board tiles, with the same hairline edge and soft shadow:
- My bubbles use the deeper top-tier blue (#C6D7ED).
- Theirs, and the Sell offer / Counter boxes, use the lighter step (#D4E1F3).
- Colours are written pre-flip like the tile rule: `rgb(20,33,51)` and `rgb(13,22,36)`.
- CSS block "LIGHT BUBBLES". Dark mode is unchanged.

## 1796689600-f69a — Deeper blue for my chat bubbles; solid account menu
- **Light-mode bubbles:** mine are now a clearly deeper blue, pre-flip `rgb(54,76,110)`, which shows as #A1B7D9. Theirs and the offer/counter boxes are the board-tile blue, pre-flip `rgb(20,33,51)`, which shows as #D4E1F3. These were measured from screenshots; the first version rendered lighter than its comment said (#D4E1F3 / #E2EBF9).
- **Tip:** to pick a light-mode colour, paint swatches in light mode and sample the screenshot pixels. The double flip makes guessing unreliable.
- **Account menu:** the menu under the avatar (`#mem`) is solid `rgb(17,27,46)` with no blur. That's solid navy in dark mode and solid light in light mode. The other drop-downs (Markets menu `#mkm`, pickers) stay see-through glass. CSS block "SOLID AVATAR MENU".

## 1796690453-551d — Board headers, light review colours, card lists
- **Light-mode chat bubbles reverted** to the earlier look; the "LIGHT BUBBLES" block is removed. The solid account menu stays.
- **Board headers** (CSS block "BOARD HEADS", both themes):
  - Markets mode: the title is the sort menu itself ("Most wanted ▾", bold, left; `.hoth .hsw`). The second copy on the right is gone.
  - Listings and Reviews: the sort buttons are bold. On desktop each sits right after its column heading (heading row is flex-start, 16px gap). On phones it's centred under the heading and wider (min 132px).
  - Reviews headings get the same padding and rule as Listings (`.split.rated`), so the header is the same height (70px desktop, 104px phone) and the cards start at the same place.
- **Light-mode review colours** (block "REVIEW COLOURS, LIGHT"):
  - `--like:rgb(24,165,76)` shows as #16A34A green.
  - `--dislike:rgb(255,125,105)` shows as #CF4D39 brick red. Both were measured on screen.
  - Pure reds can't survive the double flip; they clamp to pink.
- **Pokémon card lists** (`.aglist.tcl`): wider set/rarity column with an ellipsis and the price right-aligned, so they no longer overlap.

## 1796691276-6a60 — Magic: The Gathering market (live)
Every paper Magic printing is now its own market: 111,114 printings of 38,087 cards in 1,008 sets, from Alpha (1993) to the newest set in Scryfall's file. Arena/MTGO-only printings are left out.
- **Data:** `tools/tcg/build_mtg.py` reads Scryfall's Default Cards bulk file plus `/sets`.
  - JD allowed api.scryfall.com and data.scryfall.io on Dec 7. Get the file's address from `https://api.scryfall.com/bulk-data` (type `default_cards`, `jsonl_download_uri`). Rebuild by rerunning the script.
  - Outputs:
    - `data/mtg/sets.json` (61 KB)
    - `data/mtg/names.json` (2.5 MB, 850 KB gzipped): every card with its printings packed as `setIdx:key:rarity:usd;…`
    - `data/mtg/c/<0-32>.json`: 33 chunks of whole sets, about 3,500 printings each, loaded on demand
  - Printing keys are the collector number with non-alphanumerics turned to `_` and deduplicated.
  - Name slugs are built in the page (`mtgSlugs`, same order and dedupe).
- **Prices:**
  - Starting fair values follow Scryfall's daily USD per finish (`u`/`uf`/`ue`, cents).
  - A printing with no price uses the median of the card's priced printings; Alpha and Beta take the top price × 3 / × 2. Otherwise rarity × age.
  - People and listings are sample data.
- **Pages:**
  - `#mtg` home: Browse/Search (All cards, By set, Chase cards), board, grails (top Scryfall prices), newest sets, kinds of set.
  - `#mtg-all` (name level: color, card type, sort A–Z/value/printings/newest/oldest) and `#mtg-chase`.
  - `#mtg-sets` and `#mtg-type-<set type>` (grouped by year).
  - `#mtg-set-<code>`: chase shelf, every printing, links to parent and child sets.
  - `#mtgn-<slug>`: every printing of one card.
  - `#mtgc-<code>-<key>`: the item page.
- **Item page:** finishes (Nonfoil / Foil / Etched foil) are the editions (`edName:'Finish'`). Conditions are the same `TCL` as Pokémon. The drawn card is `mtgObj` (border from Scryfall, frame colour by colour identity, mana pips, type line, rarity mark).
- **Wired in like Pokémon:**
  - finder (`openMtgFinder`: name plus set words, e.g. "lotus beta")
  - watchlist and baskets (`mtg:` refs, `mtgCardsFor` loads the needed chunks)
  - two preset sets (`mtg-power9`, `mtg-duals`, both Beta)
  - Search at name level with Color / Card type facets when Magic is picked
  - Live markets, boards, Messages grouping, review chips, photo labels, add-to-basket search by set
- **Real card pictures on the real domain:** `window.CK_IMG={mtg:1,pokemon:1}` lays the real image over the drawn card on item pages and drops it if it fails (`tcReal`).
  - Magic uses `api.scryfall.com/cards/<set>/<number>?format=image`.
  - Pokémon uses `images.pokemontcg.io/<set>/<number>_hires.png`.
  - Inside the artifact remote images are blocked, so it stays off.
- **Rights:** Wizards of the Coast notice on pages. Get a legal read before public launch (see TCG_PLAN.md).
- **Checks:**
  - `tools/tcg/test_mtg.py` (22 checks).
  - `tools/check/jump.py` now covers two Magic printings too and prints **32**.

## 1796697968-f4e3 — Solid board headers, centred Map, sell side flipped, faster Reviews
- **Solid headers** (block "SOLID HEADS", both themes): the column headers on market boards (`#band .half.ghd>h3::before`) and item boards (`.book.gbk>.bkh::before`) are solid `--pg` navy with no blur. Rows no longer show through while a list scrolls. The glass layout (`glassHeads`) is unchanged; only the layer is solid.
- **Map pill is always centred:**
  - `placeBandMap` sets `left` to half the board's width and only adds `.tight` when a heading would reach it.
  - `placeL2Map` centres on the item board's header.
  - Measured offset: 0px on desktop and phone.
- **Sell side** (desktop): "For sale near you" / "Most Negatives" are right-justified in their colour, with the sort menu just to their left (`justify-content:flex-end`, `.sortw{order:-1}`). Phones are unchanged (sort centred under the heading).
- **Markets-mode title menu** ("Most wanted", "Hottest"…): 24px desktop, 19px phone. Menu choices are 16px.
- **Reviews stall, the cause:** Reviews on the retro games board drew 3,074 rows (58k page elements) at once. Laying them out, then the header helpers measuring the page, took about 1.4 s per switch. This was already true before Dec 7.
- **Reviews stall, the fix:** each board column now draws its first 100 rows (`BANDLIM`), and a "Show more" button at the end adds 100 at a time in place (`bandMore`, rows kept in `BAND.rows`). `paintBand` skips the button. The switch now takes 0.15–0.25 s on every market.

## 1796754105-01cd — Map pill pinned to the centre; Markets title centred
- **Board Map pill:** horizontal centring is now pure CSS (`left:50%` + `translateX(-50%)`). `placeBandMap` no longer writes `left`, because the late pixel value made the pill lag and jump while the window was resized. Only its height is set by script, every animation frame during a resize (it used to wait 80 ms).
- **Item-page Map pill:** `placeL2Map` also runs every frame on resize.
- **Measured:** 0px off centre at every width from 1280px down to 780px and back, read straight after each step, in both themes.
- **Markets mode:** the title menu and the line under it are centred on the board, and the menu opens centred under the title. Title font is 21px on desktop, 17px on phones (it was 24px / 19px).

## Dec 7 — Set lists (live 1796754105-01cd)
- Magic and Pokémon set pages: `SLBAR` (centred find field + Expand/Collapse all pill) and `setLists()` render year/era groups as `<details class="slsec">`; newest two open by default, open state kept in `st.msOpen<ty>` / `st.psOpen<era>`, a search opens every matching group.
- Set cards `.stiles/.stile` replace the old `.tiles` row (which overflowed at `--t-xl`): grid minmax(220px), name clamps to two lines, meta below. Phone: 2 columns, type/era chips scroll sideways in one row.

## Dec 7 — Review sheet profile link (live 1796754105-01cd)
- `openReview(r)` takes `r.prof` ('#u-<slug>' when the reviewer is a known member, blank for your own review). The name becomes a link and a "View profile" pill sits right of the byline; both close the sheet and open `viewMember`.

## Dec 7 — New logo (live 1796754105-01cd)
- JD picked option W, the "square board": two columns of five market rows, wants in --cobra and offers in --kind, dim row bodies (.42 opacity) with bright price tabs at the centre spread, like the L2 board. Header `.logo` svg (class `ckmark`, viewBox 4 4.7 56 56) uses the theme vars so light mode follows the wordmark; old skull-like hood mark and its light-mode recolour rules removed.
- SVG favicon added as a data URI link after <title>.
- Logo files (SVG/PNG marks, lockups for dark/light, app icons, favicons): brand/logo/. Design history: canvas "Cobra Kind logo options" (artifact 75795fdd-d688-47c2-b8da-a750de5ea2e0), rounds 1-5.
- Dec 7 (live 1796754105-01cd): the hamburger lines are gone; the menu button `#hamb` now shows the ckmark (30px) and still opens the drawer, badge kept. The `.logo` home link is the wordmark only.
- Dec 7 (live 1796754105-01cd): logo rows now tilt 8° down and away from the centre spread (each row rotates about its inner end; wants side -8°, offers side +8°), like a hood. Header mark, favicon and brand/logo files all updated.
- Dec 7 (live 1796754105-01cd): wordmark pulled in beside the menu-button mark, 8px between them at every width (.hamb+.logo margin-left -14px desktop, 0 at 760px and under).

## Dec 8 — Logo X2c, the green wrap (live 1796754105-01cd)
- JD picked X2c from the canvas (Round 7): the tilted square board with a plain green band looped once around it, tapered both ends, no head/eyes/tongue. Back half drawn before the rows, front half after, inside the header `ckmark` svg (44 short stroked pieces).
- Colour var `--snake`: #4ADE80 dark; light mode pre-flip #0DA54C (lands on ~#10A84F after the page flip; measured). Favicon updated to match. brand/logo regenerated.
- Dec 8 (live 1796754105-01cd): JD saw the X2c band through the rows (dim row bodies were .42 opacity, so the back half showed) and switched to X2, the peeking snake: neck and tail tip behind the board, head with one eye and a tongue at top right. Row bodies are now solid: --cobra-dim / --kind-dim = color-mix(var(--cobra|--kind) 42%, var(--pg)). New vars --tongue (#F43F5E dark, #FF7F8A light pre-flip). Favicon and brand/logo updated.
- Dec 8: finalists formalized. brand/README.md (colours, construction, how to swap) and brand/finalists/{x2-peeking-snake,x2c-green-wrap}/ with marks, lockups, app icons, favicons and app-header-mark.svg.html (theme-var markup to paste into #hamb). Canvas has a "Finalists" page (FinalX2, FinalX2c). X2 stays live until JD decides.
- Dec 8 (live 1796754105-01cd): map zoom a third faster: wheelPxPerZoomLevel 45 (Leaflet default 60) and zoomDelta 1.33 on both map builders (drawBase live and region maps). Measured: one wheel notch 1.25 -> 1.5 levels, trackpad scrolling ~33% faster, +/- and double-click 1 -> 1.25.

## Dec 8 — Real box art for retro games + images admin (live 1796754105-01cd)
- **Box art collected:** 37,128 of 48,150 retro games (77%) matched to libretro-thumbnails box art: 19,661 by the catalogue's own image name, 16,212 by same title, 1,255 by close title (flagged "Check match"; spot checks show some wrong, e.g. "Dreamon Volume 20" → Volume 2). 11,022 have none (PS3, Xbox 360 and CD-i are mostly missing from that source).
- **Files (workspace, not in git):** originals in /home/claude/work/boxart/repos (~24 GB, Named_Boxarts PNGs); web copies in /home/claude/work/boxart/web/<platform>/<index>.webp (400 px, ~1.3 GB) packaged as boxart-web-part1..4.zip (each holds games/<platform>/<index>.webp; part 1 also holds boxart-manifest.csv). Workspace files last up to ~30 days: JD plans to upload to hosting before then.
- **In git:** data/art/games.json (per platform → index → [match e|t|f, frame colour, 3 art colours, source file name]), data/art/boxart-manifest.csv, tools/art/{lists.sh,match.py,checkout.py,rawfill.py,process.py}. Pipeline: lists.sh (blobless clone, list Named_Boxarts) → match.py → checkout.py (partial-clone checkout, follows links; ran out of disk once, so drop finished .git dirs) → rawfill.py (direct download for stragglers) → process.py (web copies + colours + games.json).
- **App:** `gbox(g,p,i,pal)` draws the best-effort box (real frame + art colours when known, maker colour otherwise; kept true-colour in light mode via the .gbox counter-flip). `#admin-games` = Images admin for Retro video games: stats, search, console filter, All / Has real art / Check match / Missing filters, each game with Drawn and Real, CSV of the current list (through the `downloads` capability, declared Dec 8; contract moved 0.0.0 → 0.2.107 with it). Links: "Admin: market images" in the avatar menu and "Admin: images" on the retro games hub crumb.
- **Real images in the app:** set `window.CK_IMG={base:'https://<cdn>'}` and the admin page loads <base>/games/<platform>/<index>.webp. The rest of the app still uses the old drawn cartridges; switching game tiles to real art (with gbox fallback) is a next step.
- Dec 8 (live 1796754105-01cd): **Basket listings.** `bkListings(ref)` = baskets for sale (mine + community, not wish lists, not done) holding the item unsold. `mergeMine2` tags the owner's existing offer (`x.bk`) or adds an offer row from the basket owner (price = the piece's own ask, else the board's middle offer, else an open "make an offer" listing). Row's last line becomes `bkTag` ("In basket: <name>", "(sold as a whole)" for whole-only; phones show "In a basket"), linking #basket-<id>; the listing page (`viewPost`, via POSTREG `bk`) shows a note box with the same link. Board-wide rows (#band) don't carry it yet. **Sticky tap highlight:** on touch screens `.brquick a:hover` no longer paints (two chips looked selected). **Map zoom 55% faster than Leaflet default:** wheelPxPerZoomLevel 39, zoomDelta 1.55 (snaps to 1.5); measured: trackpad ~55%, mouse notch 1.25→1.75 levels, +/− and double-tap 1→1.5. Box-art wiring into market pages is on hold (JD) until DigitalOcean hosting.
- Dec 8 (live 1796754105-01cd): map zoom another ~10% faster (wheelPxPerZoomLevel 35, zoomDelta 1.7 → snaps 1.75); zoom-in stops half a level sooner (region maps max 12.5, was 13; live maps max 13.5); zoom-out goes 25% wider than the region filling the view (fitIn min = fit zoom − 0.32; live maps min 3.75). Measured on the item map: desktop min 8.68 max 12.5, phone min 7.68 max 12.5.
- Dec 8 (live 1796754105-01cd): map zoom 10% faster again (wheelPxPerZoomLevel 32, zoomDelta 1.9 → 2 levels per wheel notch and per +/− or double-tap) and 10% wider zoom-out (region min = fit zoom − 0.46; live maps min 3.6). Measured on the item map: desktop min 8.54, phone min 7.54, max 12.5.
- Dec 8 (live 1796754105-01cd): **Your baskets in the market.** JD made a basket and couldn't find it in the market: new "have" baskets default to Showcase, and the market only showed baskets for sale. Now: `basketBand` also returns showcases and your own private baskets; `renderBaskets` lists For sale, then **Showcases** (not for sale, yours first), then a line naming your private ones ("only you can see… set it to Showcase or For sale"). `renderBand0` puts each piece of your for-sale baskets on the market's offers board as your listing ("In your basket: …", "From your basket"). The Add to basket toast now says where the basket shows (for sale / showcase / private).

## Dec 8 — Images for modern games and pinball (admin pages)
- Modern box art: libretro-thumbnails had repos for 3DS, Wii U, PS4 and Vita only. 1,385 of 15,821 games matched (3DS 1,220, Wii U 141, PS4 16, Vita 8). Data in data/art/games_modern.json (same format as games.json). Zip: work/boxart/boxart-modern.zip with boxart-modern-manifest.csv. Scripts: work/boxart/*_modern.py.
- Pinball: vps-db (VirtualPinballSpreadsheet/vps-db, gives IPDB ids) + superhac/vpinmediadb media on GitHub. 1,239 of 6,281 machines: 847 backglass, 212 B2S backglass screens, 180 playfield renders only; extras flyer/cab/playfield. data/art/pinball.json `{ipdb:[kind,frame,a0,a1,a2,extras(f c p),source]}`. Zip: work/boxart/boxart-pinball.zip (210 MB, 3,954 files). Scripts in work/pin/ (process_pin.py, pinmatch.json).
- App: #admin-images hub (account menu "Admin: market images" now goes there), #admin-games (retro), #admin-modern, #admin-pinball. viewAdminGames(gm). pinObj(m,big,pal) takes real colours (--gl, --gt) on the admin page only. Pinball and modern hubs show "Admin: images" in the crumb. Real images still not wired into market pages (JD hold).

## Dec 8 — Catalogue freshness (check and fill) and Funko image page (live 1796758577-2ede)
- **#admin-fresh** (account menu "Admin: catalogue freshness"): one card per market from `data/fresh.json`: status (Current / New entries found / Source behind / No source / Check due once `checked` is older than `cadence` days), items, newest entry, checked, brought current, next check due, found-not-added (`gap`), probably missing (`est`), sources with kind (Automatic / Web check / Closed / Not reachable) and upstream date, note, fill history. CSV report download.
- **Buttons queue requests** in the artifact db (declared `{downloads, db:{rules:[{path:'fills',read:'view',write:'owner'}]}, user}`): `fills/<market>` = `{kind:'check'|'fill', at, state:'queued', by}`. The page can't reach outside sources (CSP), so a pass runs them: **Claude reads `db_list fills`, runs the work, then writes `{state:'done', done, result}` to the same doc** and republishes changed data. On the hosted version a server worker does the same.
- **The pass:** `python3 tools/fresh/check.py [market…]` (writes data/fresh.json and tools/fresh/pending/<market>.json; work clones in /home/claude/work/fresh). Web-only sources are checked by Claude with web search and written into the pending file by hand first: pinball (Kineticist upcoming list, maker news) and Switch 2 (Wikipedia list). Then `python3 tools/fresh/fill.py <market…>` appends (never reorders: indices/ids stay stable), logs history, clears pending, re-checks. `tools/fresh/lib.py` add_games (data/p, search.json, search_facets.json, platforms.json counts, mregion) and add_pinball (src 'n', ids 90001+, pinball_meta counts).
- Sources per market: retro closed (libretro database, yearly); modern: PlayStation Store list (andshrew, daily; new store IDs since `state.ps_commit`, kept only for publisher IDs that map to a publisher we already carry), Switch 2 Wikipedia (web), Xbox list (jnetu) stale since Jul 24 2026, Switch titledb stale since Oct 16 2026 (estimated ~147 missing); pinball web; Pokémon TCGdex GitHub; Magic Scryfall; cars us-car-models-data (stops at model year 2026); Funko none (list ends Jan 2021, ~2,500 estimated missing at our own 2017-19 pace).
- **First fills (Dec 8):** pinball +3 machines (Back to the Future, Dutch Pinball 2027; The Big Lebowski Jesus Edition 2026; Road Trip, Ramp's 2025) + Cirqus Voltaire (Remake) Classic/Ringmaster editions; Resident Evil (World Pinball) skipped, Capcom denied a license. Modern +23 (19 Switch 2 released Nov 26–Dec 8, 4 PS5). New games are not tagged to a series (franchises.json) and have no genre.
- **#admin-funko**: all 23,186 Funko items with drawn boxes, a line filter and a missing-photo CSV. No real photos: hobbyDB, funko.fandom (static.wikia.nocookie.net), funko.com are all unreachable from the workspace, and the kennymkchan repo is gone from GitHub. #admin-images hub now has a Funko card and links to freshness.

## Dec 8 — Allowed sites: what got done (live 1796762116-b25f)
- **TheGamesDB box art:** the public database file (cdn.thegamesdb.net/json/database-latest.json, no key) matched 12,027 more games: tools/art/tgdb_match.py (title + year within 1 = e, title = t, close title >= .92 = f "Check match") and tools/art/tgdb_fetch.py (medium front box art, 8 threads, web copies + colours, source `tgdb:<id>`). Retro now 41,567 of 48,150 (86%), modern 8,973 of 16,199 (55%). Zip: work/boxart/boxart-games-tgdb.zip (424 MB, same games/<key>/<i>.webp layout) + data/art/boxart-tgdb-manifest.csv. Admin pages show "TheGamesDB #id" with a link.
- **Cars:** check.py now uses NHTSA vPIC (GetModelsForMakeYear per make, model years 2025 to next year, car/truck/MPV; raw cached in work/fresh/vpic.json). A vPIC model extends our models of the same make that equal it or start with it and were still sold in 2024 (our list is by cab/body variant); unrelated names are new models; heavy-truck makes, BMW trim numbers and cab/chassis names are left out. Fill: 353 models carried to 2025–2027, 56 new (Acura ADX, Kia K4, Rivian R2, Ferrari Amalfi…). New models have no body style.
- **Switch 2:** check.py now reads Wikipedia's list (API wikitext, cached per day in work/fresh/s2.json, backs off on 429). Our Dec 3 list had missed 355 released games (mostly Jul–Nov 2026): all added. Switch 2 is now 794 games.
- TheGamesDB has nothing for Xbox/Switch after mid 2026, so that gap (~147) still needs IGDB.
- **Not done, waiting on JD:** see ACCOUNT_FOR_LATER.md (hobbyDB/fandom/IPDB behind Cloudflare bot checks; funko.com needs permission; OPDB and IGDB need keys; card images need a hosting decision).

## Dec 8 — Images by market report (live 1796763176-ef8a)
- #admin-images (account menu "Admin: market images") is now the report: one row per market (`IMGM`: retro, modern, hardware, pinball, Funko Pop!, other Funko, Pokémon, Magic, cars) with items, real picture, no real picture, drawn fallback (always 100%), kind, source, next step; totals; CSV. Counts are computed in the page from the data files.
- Each row: Open (its image page where one exists) and Request a fill / Cancel request. Requests are db docs `fills/img-<market>` `{kind:'images', at, state:'queued'|'canceled'}`; Claude answers with `state:'done'` + result, or `state:'blocked'` + result (shown as "Waiting: …") when a licence/key is needed.
- Totals Dec 8: 227,743 items, 51,779 with a real picture (23%).

## Dec 8 — Pokémon and Magic card images stored (live 1796767612-f142)
- **Pokémon:** tools/cards/pokemon_images.py, TCGdex (api + assets.tcgdex.net high.webp), our pokemontcg.io set ids matched to TCGdex sets by id/name/date/code/count, cards by localId. 19,774 of 20,776 (95%); the rest have no scan at TCGdex (shiny vault, trainer/galarian gallery, some e-Card and Shining Legends). WebP at most 488x680 q82. data/art/pokemon.json {set: {number: tcgdex id}}. Zip work/boxart/cards-pokemon.zip (1.2 GB) + data/art/pokemon-manifest.csv. Paths pokemon/<set>/<number>.webp.
- **Magic:** tools/cards/mtg_images.py, Scryfall bulk default.jsonl.gz (work/tcg/mtg) 'normal' 488x680 from cards.scryfall.io, full card only (Scryfall image rules: no crop/recolour/watermark). Both faces for double-faced cards: <cn>.webp and <cn>-b.webp (2,650 cards). 1,489 art-series "Reverse face not yet available" placeholders removed; 570 foreign printings are Scryfall's English stand-in ("Localized image not available"), flagged 'L' in data/art/mtg.json {set: {cn: 1|2|'L'}}. 110,947 of 111,114. Zips work/boxart/cards-mtg-part1..5.zip (8.8 GB) + data/art/mtg-manifest.csv. Paths mtg/<set>/<cn>.webp.
- Card backs (one shared back per game) not stored: backs.scryfall.io not allowed and Wikipedia's API rate-limits this workspace. On ACCOUNT_FOR_LATER.md.
- Freed disk: deleted work/pin/media (vpinmediadb originals) and work/tgdb/img (TGDB jpgs); both re-downloadable, web copies and zips kept.
- Not wired into card pages (JD's hold). Legal: Scryfall images are for Magic software/community content, no paywall; Wizards' Fan Content Policy says fan content must be free; Pokémon images are licensed by The Pokémon Company. Lawyer review before public display.

## Dec 8 — Image display per market + source take-down; admin pages under the Admin console (live 1796768707-d981)
- **Policy layer** (block "IMAGE DISPLAY POLICY" before objD): every item-picture function is now a wrapper over its drawn original (obj→objD, hwObj→hwObjD, pinObj→pinObjD (pal = admin, always drawn), fkObj→fkObjD, fxObj→fxObjD, carObj→carObjD, tcObj→tcObjD, mtgObj→mtgObjD). `imgWrap(html, market, url, source)`:
  - **generic**: adds class `isgen` and a `.genov` overlay (plain tile, market icon from GENICO, item name from the drawing's aria-label).
  - **real**: adds class `hasreal` and an `<img class="rimg">` over the drawing (object-fit contain; `onerror` removes it so the drawing shows). Only when `CK_IMG.base` is set, the item has art in IMGART[market] (loaded by `imgPrep()` from data/art/*.json for markets in Real) and its source isn't taken down. URLs: games/<key>/<i>.webp, pinball/<ipdb>.webp, pokemon/<set>/<num>.webp, mtg/<set>/<cn>.webp (imgFile sanitises).
  - **drawn**: unchanged.
- **Policy store:** `IMGP={mode:{market:'generic'|'drawn'|'real'}, off:{'<market>:<source>':true, '*:members':true}, at, by}`; db doc `settings/images` (rule settings: read view, write owner), cached in localStorage `ck-imgp`; `imgPolicyWatch()` (started after the first route) follows the doc and redraws (not on #admin pages). Sources: games libretro|tgdb (by art a[5] 'tgdb:'), pinball vpinmediadb (bg/flyer/cab) | vps (b2s/tbl), pokemon tcgdex, magic scryfall | scryfall-standin ('L'), and members (userPhoto returns nothing when off).
- **Admin console:** ADMTABS now include "Market images" (#admin-images) and "Catalogue freshness" (#admin-fresh); `admNav(tab)` shows the same section bar on those pages and the per-market image pages (crumb Profile / Admin console / …). `[data-goadm]` click handler routes. Account-menu admin links and the hub breadcrumb "Admin: images" links removed. Routes `admin-*` call notFound() unless `isAdmin()` (prototype: isAdmin() is true for everyone until real accounts).
- #admin-images rows now have Show: Generic / Drawn / Real (Real disabled when a market has no real pictures) and Sources checkboxes; plus a Member photos checkbox. Saves to settings/images; warns that Real shows drawings until the image host is set.
- Light mode: `.hasreal>img.rimg` filter none (its parent is already counter-flipped).
- Testing: a local `testimg/` folder (gitignored) with a few image sets; window.CK_IMG={base:'http://localhost:8765/testimg'} + localStorage ck-imgp to try Real/Generic (/tmp/modeshot.py).

## Dec 8 — Generic vs Drawn redefined (JD); drawings for every market (live 1796769771-d8c8)
- JD's meaning: **Generic** = the market's stand-in we always had (the "micro chip" cartridge, pinball cabinet, Pop box with silhouette, card tile, car tile, device); **Drawn** = the item's own best-effort drawing (the earlier gbox attempt), now made for every market; **Real** = the real picture.
- `imgShow(gen, market, drawFn, url, src)`: generic returns the stand-in; drawn lays `.drwov` (the drawing SVG) over the stand-in (`hasdrw`, the stand-in stays as layout frame); real adds `<img class="rimg">` on top, removed on error so the drawing shows. The old genov overlay is gone.
- Drawings: games gbox (real box colours from data/art/games*.json); pinball `pinDraw` (backglass: genre art from pinGen slug via PGLY, display lettering, era score display: reels / 7-seg / DMD / LCD; real backglass colours where held); Funko `popDraw` (Pop box, line colours FKLINE, figure with head/hair/hat/helmet/cape/metallic/flocked/glow from title words, number badge, exclusive sticker); hardware `hwDraw` (retail box with the device: console/handheld/controller/add-on); cars `carDraw` (profile by body style, paint from hash, showroom); cards `cardDraw` (frame, name, HP/type line, art window in the real scan's colours).
- `imgPrep()` now loads data/art/* for markets in Drawn too (colours), and for Real only when CK_IMG.base is set. Card art files change shape: pokemon {set:{num:[tcgdex id, frame, a0,a1,a2]}}, mtg {set:{cn:[flag, frame, a0,a1,a2]}} via tools/cards/palettes.py (done Dec 8: 130,721 scans; the code accepts both shapes).
- Admin: per-market image pages show the new drawing in the Drawn column (`.admdrw`); report column renamed "Drawn".
- settings/images is "drawn" for every market, so everyone now sees the drawings.

## Dec 8 — Big logo on the Markets hero; admin tool cards; logo body through the gap (live 1796773091-c9cb)
- Markets landing hero (`hubHead`, no side panel): the header mark is cloned at viewBox "0 0.5 64 64" into `.hubmark` on the right (`.hubhd.hasmark` grid 1fr auto), width clamp(150px,15vw,230px), no background; hidden at 760px and under.
- Admin console: `.admtools` cards for Market images and Catalogue freshness above the tab bar (the two tabs were off-screen at the end of the scrolling bar).
- Logo X2 improved (JD): the snake's hidden body now shows through the gap down the middle (gen8 `X_peek_thru`: the hidden path tail→neck drawn under the rows, clipped to x 30.3–33.7, stroke 2.9). App header mark, favicon, brand/logo and brand/finalists/x2-peeking-snake re-exported (export6.py OPTS now peekthru). X2c unchanged.
- Image zips re-split under the 400 MB send limit into work/send/*.zip (34 parts) and sent with the earlier small ones.

## Dec 8 — Logo hidden body redone; hero icon centred (live 1796773680-a1f2)
- JD: the hidden green should follow the line from tail to body, not run down the middle. gen8 `X_peek_thru` now draws a gentle curve (quadratic 12,47 → 27,41.5 → 44,30, width 2.6→3.4) under the rows, unclipped: it shows only in the small gaps between rows and where it meets the third blue row. Header mark, favicon, brand/logo and brand/finalists/x2-peeking-snake re-exported; logo zip resent.
- Markets hero icon: grid `fit-content(680px) minmax(0,1fr)`, `.hubmark` centred in the open space on the right (not right-aligned).

## Dec 8 — Map item card border and ×; faster, gentler zoom; hero icon follows the words (live 1796774506-0061)
- Map item card (Leaflet popup from `pop(x,i)`): popup className `mpop a|b`; 2px inner border `--mpb` = the side colour darkened (color-mix with #000; with #fff in light mode, which shows darker after the flip), tip ringed too. An × (`.mpx`, `[data-mpx]`) top right closes it and clears the row highlight (bound on `popupopen`).
- `goTo`: flyTo duration .9 → .78 (about 15% faster); zoom on arrival max(current, 9.6) on screens under 600px wide (was 10.5 everywhere).
- Markets hero icon: grid `minmax(0,max-content) auto`, justify start, gap clamp(28px,4.5vw,88px), text column max 640px, icon clamp(170px,19vw,260px), so it sits just after the words at every width.
- tools/maps/test_map_sheet.py fails at its last step before and after this change (pre-existing).

## Dec 8 — Hero icon height capped to the word block (live 1796774985-aa5a)
- JD: at 1280px and wider the hero icon was too tall for the headline and lede. `.hubmark .ckbig` width now clamp(170px,19vw,196px) (was max 260px). The drawn mark now spans about the same height as the words at every width (words ~97–265px, mark ~104–270px at 1280+). 800 and 1000 widths unchanged.

## Dec 8 — Hero logo centred over Start a market (live 1796775903-93bd)
- JD: centre the hero logo on the Start a market button when there is room. `placeHubMark()` (next to fitAggTip) measures `.hubbtns .hubnew` and moves `.hubmark` with translateX so the logo's centre sits over the button's centre, but only when that leaves at least 40px after the words block; otherwise the logo keeps following the words (about 1000px and narrower). Runs on #app render (MutationObserver), resize and fonts.ready. Hidden at 760px and under as before.

## Dec 8 — Map card View button text centred (live 1796776202-186a)
- JD: the "View post/want/offer ›" text sat high in its button on the map item card. `.mpd .mpview` (display:flex, min-height 32px) now has align-items:center and line-height 1.2; the text centre is within 1px of the button centre on desktop and phone.

## Dec 8 — Map card stays inside the map (live 1796776544-d62c)
- JD: zoomed right out, a card for a dot near the top opened off the top of the map and could not be reached (the map is held to its data bounds, so it cannot pan further). `fitPop(p)` (next to the popupopen handler in the board map) runs on popupopen, zoomend, moveend and resize: if the card's top is cut off and there is more room below the dot, the popup gets class `mpflip` and an offset that opens it below the dot (tip moved to the top and turned over); it also slides the card sideways within the map with `--mpdx` (translateX on the content wrapper, the tip stays on the dot). It repositions with Leaflet's `_updatePosition()` so the card content (and its × handler) is not rebuilt.

## Dec 8 — Phones: pull a board up; board edge fixed; sparse demo market (live 1796777475-8e2c)
- Item board edge: `.book.gbk>.bkh::before` (the header backing) now sits inside the board's 1px edge (inset 1px 1px 0), so the edge runs round the top; it used to vanish beside the header.
- Pull-up (phones ≤760 only): `l2Pulls()` puts a grab bar (`button.l2pull`) right before the item page's `.w>.book` and before `#band` (a market's board); `.on` only when one side has more than `L2MIN` (4) posts. Drag it up (or tap) → `l2OpenSheet(el)` moves the board node itself into a sheet `#l2m` (class modal, z-index 30 via .modal, appended inside #app so `#app .book…` / `.w .book…` styles still apply; slot has class `w`) with a `.l2hold` placeholder of the same height on the page; each side scrolls on its own (columns flex to the sheet height). Close by ×, backdrop tap, or dragging the sheet down: the generic phone sheet drag is now `sheetDrag(box)` (was an IIFE on #intm) and is attached to #l2m too. Closes on hashchange, on resize past 760, and if the page re-renders (placeholder gone). Runs from a MutationObserver on #app. Card details and the Map open in #intm on top as before.
- Sparse demo: `SPARSE={'#g-ps5-1728':[2,1]}` in `mergeMine` — Stray (PS5) shows only 2 wants and 1 offer (your own posts still show), so no grab bar. "1 offers" label fixed to singular.

## Dec 8 — Pull bar moved into the board header; the board follows the finger (live 1796778553-fc34)
- JD: the bar sat above the board; it now sits inside the board's header, under the Map button, centred: thinner (40×4) and blue (`color-mix(var(--kind) 55%)`). Drawn in the templates (`L2BAR`): item book gets class `l2on` + the bar as the last child of `.bkh` (bkh padding-bottom 22px on phones); a market board's `.split` gets `l2on` + the bar (h3 padding-bottom 30px; `l2Place()` sets its top under the sort row). Shown only when one side has more than `L2MIN` (4, defined next to SPARSE). Hidden above 760px.
- Like the map's list: a drag up on the bar opens the sheet at once, starting where the board sits on the page, and moves it with the finger (`l2To`); let go past 25% of the way (or flick) and it settles, otherwise it sinks back and closes. Tap opens. In the sheet the bar is a handle (in SHEET_HANDLES): drag it down or tap it to put the board back. Backdrop darkens with the pull (`--l2f`).
- Old page-level bar (`l2Pulls`, `l2Count`, `l2Bind`) removed.

## Dec 8 — Want/offer buttons stand out; desktop buttons in the board header; review colours; reviews line up (live 1796779196-c398)
- Want / offer buttons (item page phone dock `#app>.dock:not(.ppdock) .btn`, desktop header `.bkd`, the `.deal` bar, the market board's `.bdock`): tinted in their side colour `--dc` (var(--a)/var(--b); --like/--dislike in reviews), 1.5px coloured edge, soft ring; title in the side colour. Light mode follows through the invert.
- Desktop item page: the two buttons sit in the board header, each centred between its side's title and the Map pill (`.book.bkdon>.bkh` grid auto 1fr 150px 1fr auto); the `.deal` bar under the board is hidden there. Phones keep the dock.
- Market board, Reviews: "N positive / N negative" back in --like / --dislike.
- Item board, Reviews: review text is exactly 2 lines on phones (clamp 2, min-height 2 lines) and 3 on desktops, so the two sides line up (Double Dragon III - The Sacred Stones was off).
- The pulled-up sheet's slot copies `rt` from the page's `.w`, so reviews keep their look in the sheet.

## Dec 8 — Logo arrow tried and reverted (live 1796781515-b549)
- JD asked to revert the logo-bar arrow entirely (the "pop on tap, arrow turns down" version, Map moved to the icon strip, no-blur sheet). The page is back to the previous state: thin blue pull bar in the board header that follows the finger, Map in the board header. The arrow code is in git history (commit 59e145e) if it is wanted again.

## Dec 8 — Pull bar removed (live 1796782303-2651)
- JD: remove the line (the blue pull bar) from the item board and the market board. `L2MIN` is now Infinity, so neither board draws the bar or its extra header row (`l2on`); the sheet code is still there, unused. Set `L2MIN` back to 4 to bring it back.

## Dec 8 — Flash under the market board fixed; consoles timeline is a By year browse page (live 1796783124-b796)
- Cause: `dockDeal()` hides the whole `.w` that holds the page's deal bar (`.dealdocked`), and on many market pages that `.w` also holds sections, so they are invisible (since Dec 4). Before the board loads, nothing was hidden yet, so those sections flashed below the empty board.
- Fix: `preDock()` runs straight from the #app MutationObserver (before paint): while `#band` is still empty it hides the deal bar's block at once; `dockDeal()` also pre-hides while loading and un-hides if the board ends up with no frame. Flash frames measured 0 on 8 market pages, desktop and phone.
- The "Consoles by launch year" timeline was one of those hidden sections (games / modern). It is now its own page: `viewYears(gm)` at `#years` and `#myears` (GMK `yr`), linked as "By year" in the hero's quick links (retro b5, modern b6 — new 6-column desktop rule) and in the games browse panel; parent() and the games section regex know the routes. Removed from viewGames.
- Still hidden by the same docking (not changed, ask JD): Pinball (Eras, Makers, Browse every machine), Pokémon (Grails, Newest sets, Eras), Magic (Grails, Newest sets, Kinds of set), Funko (Grails, More Funko markets, Lines), each Funko line (Browse all N, More Funko markets).

## Dec 8 — Market board tap asks: listing or market (live 1796783580-eb7b)
- Removed: the arrival tip on the item page after tapping a board row (`fromBanner`, `st.fromPost`, the `.fromhit` highlight) and its Settings switch "Show board tips" (`ck-notip`). The `.fromtip` CSS is left, unused.
- New: tapping a listing on a market board (`a.tick[data-from]`, and its thumbnail) opens a sheet from the bottom (`openBoardGo(pk)` in #intm, `.dtsheet.gosheet t-a|t-b`): title bar tinted in the side's colour with the item name and "Wanted / For sale · price · platform"; "You picked a listing in the <item> market."; a line saying what each place is; buttons Go to listing (`#post-<pk>`, filled) and Go to market (the item page, outlined); two checkboxes Always go to the listing / Always go to the market (one at a time, saved at once in localStorage `ck-boardgo`); "You can change this later in Settings."
- With a saved choice, a tap goes straight there. Settings › Notifications › Market boards: "Ask where to go when I pick a listing" switch; on clears the choice, off keeps it (or sets market if none); the line under it says what happens now. Cmd/Ctrl/Shift-click still opens the market directly. The small "Listing ›" link on desktop rows still goes straight to the listing.

## Dec 8 — Solid want/offer buttons; clearer listing-or-market sheet (live 1796784293-6fc5)
- JD didn't like the tinted buttons: the want/offer buttons (phone dock, desktop header `.bkd`, `.deal`, market board `.bdock`) are now solid in their side colour (`--dc`) with near-black text, no edge or glow. Shows as deep orange / deep teal with white text in light mode, gold / cyan with dark text in dark mode.
- Listing-or-market sheet wording: "Open just this post, or the whole market for <item>?" with two option buttons, each with a line saying what it is: Listing — "This one post: wanted by <name> · $price" (filled), Market — "Every want and offer for <item>". Checkboxes "Always open the listing / the market"; "Change this anytime in Settings."

## Dec 8 — Sheet wording and equal options (live 1796784752-cc4b)
- Question now (JD's words): "Open just this listing you clicked, or do you want to see the whole market for <item>?" Both options (Listing, Market) are filled in the side colour (`.goopt.pri` on both).

## Dec 8 — Sheet options on the tile colour; By year labels (live 1796787608-8568)
- Listing-or-market sheet: both options now have the L2 tile background (#112233, light-blue grey in light mode) with bold text in the side colour (`--tn`: wants orange/gold, offers teal/cyan) and a thin side-colour edge.
- By year: the maker / count line on each console (`.plt span`) is cut with an ellipsis instead of running into the next console ("The 3DO Company, 400" overlapped "Tiger, 22").
- Logo: JD has not picked a direction; concepts so far are in brand/cobra9 (gen9–gen16). Latest he reacted to: rearing profile cobra with the market as its chest (gen16) — "Nah, let's come back" to it later.

## Dec 8 — Sheet options white in light mode (live 1796788185-53d6)
- Light mode only: the Listing / Market options are white (`html[data-theme=light] .gosheet .goopt{background:#000}`, shown as white through the light-mode invert). Dark mode keeps the tile colour.

## Dec 8 — Sheet: listing in the side colour, market in violet (live 1796788659-8e82)
- Question: "listing" bold in the side colour (`.gol`), "whole market" bold in violet (`.gom`, `--mk3:#A78BFA` on `.gosheet`). The Market option uses the violet (`.goopt.gomk`); the Listing option keeps the side colour. (Class `.mk` was avoided: it is an old header class that hides spans on phones.)

## Dec 8 — Market in the reviews green; never violet (live 1796789236-8b34)
- JD: no violet, ever. The sheet's market colour (`--mk3`) is now the reviews green `var(--like)` in both modes ("whole market" and the Market option). Don't use violet/purple anywhere.

## Dec 8 — Sheet options: white/black edges and text (live 1796789998-42fa)
- Listing / Market options: edge and description text white in dark mode, black in light mode (set as #fff, flipped by the light-mode invert). Only the titles keep colour: Listing = side colour (`--tn`), Market = reviews green (`--mk3`). Light mode background stays white.

## Dec 8 — Sheet: lighter type (live 1796790114-8b7a)
- Listing-or-market sheet: question regular weight with the two coloured words semibold (600); option titles 600, descriptions 400; edges 1px (1.5px on hover).

## Dec 8 — Sheet: only "market" in green (live 1796790238-6e57)
- The question now reads "…see the whole market for <item>?" with only "market" green; "whole" is plain.

## Dec 8 — Sheet: poster and price in the listing colour; muted edges (live 1796790771-6939)
- Listing option: "wanted by / sold by <name> · <price>" in the side colour (`.gowho`); "This one post:" stays plain. Option edges muted grey (rgba(255,255,255,.26) in dark, black at the same strength in light; .5 on hover).

## Dec 8 — Reviews board titles (live 1796791100-a2e4)
- Market board in Reviews: titles "Most Positive Reviews" / "Most Negative Reviews" (were Most Positives / Most Negatives), in renderBand0 and ratedBand. Phones: the title shrinks with the width (clamp 11.5–15px) and stays on one line.

## Dec 8 — Map pill steady; Reviews titles Positives / Negatives (live 1796791641-9d97)
- The board's Map pill hopped 4px up and back on desktop when the sort, tab or scope changed: `placeBandMap()` measured the headings in the frame before `glassHeads()` restyled them, then fixed itself 300ms later. It now runs `glassHeads()` first, so every placement uses the final layout (traced: one position, no hop).
- Reviews board titles are now "Positives" / "Negatives" (JD). The phone shrink rule for the longer titles is removed.

## Car photos from Wikimedia Commons (1796795461-2b80)

- `tools/art/car_commons.py` matched 1,433 of 1,613 car models to a freely licensed photo (CC0, PD, CC BY, CC BY-SA) on each model's English Wikipedia article, through the en.wikipedia API. 177 have no matching article; 156 still need the slower search pass (`python3 tools/art/car_commons.py match`, then `info`).
- `data/art/cars.json` = `{slug: [author, licence, commons file page]}` (published). `data/art/cars-manifest.csv` holds the image URLs and upload paths.
- Downloading from the workspace is throttled hard by upload.wikimedia.org (about 1.5 images/min), so `tools/art/car_photos.py` is the downloader to run elsewhere: `pip install pillow && python3 tools/art/car_photos.py` writes `out/cars/<slug>.webp` (640px, q80, resumable). Upload the `cars/` folder to `<CK_IMG.base>/cars/`.
- App: `carObj` uses the real photo in Real mode when a base is set; `carCredit` adds "Photo: author, licence, via Wikimedia Commons" under the car lede. Images admin shows the cars row with the Wikimedia source switch.

## Drawn v2 live for retro games and pinball (1796826960-d50d)

- `gbox` now hands every retro game to `gbox2`, and `pinDraw` is replaced: both draw through `D2` (the item's own box form or the era's backglass, real title, publisher and year, a genre or theme symbol, and an art panel of faceted shapes in the real picture's colours, placed where they sit). The old retro and pinball drawings are gone; modern games still use the old `gbox`.
- Data: `data/art/retro_v2.json` ({platform:{index:str}}, 41,567 games, 3.8 MB, 1.9 MB gzipped) and `data/art/pinball_v2.json` ({ipdb:str}, 1,239). One string per item: cols, rows, palette size, 12-bit palette, grid indices, title, left band, frame. Made by `tools/art/drawn2/batch.py` from the work-folder picture zips (colours only; pictures never committed). Loaded by `imgPrep` through `IMGARTF2` whenever the market is not on Generic.
- Items with no real picture get `D2.synth`: a made-up colour layout from their own colours, so every item has the new form.
- Box forms so far: NES, SNES, Genesis, N64, Game Boy, GBC, GBA, PlayStation, Atari 2600; other retro platforms get a plain box.
- No violet (JD's rule): the violet entries in DPAL, MAKERC (Magnavox, Emerson, 3DO), the Funko Television colour, Psychic type, Magic special rarity, pinball and Funko palettes, the browse-tile accents and one gradient were all moved to blue, teal or red. `D2` also moves any violet input to blue.
- Funko drawn v2 exists only as samples (`DRAWN2.pop` in `tools/art/drawn2/draw2.js`, sheet from `funko_items.json`); not wired in.

- 1796827272-42ff: `D2` also moves muted violet greys (hue 250-330, low saturation) to slate, and runs every decoded palette colour through it.

## Drawn v2 in every market with real pictures (1796829667-0001)

- All games (retro and modern), pinball, both Funko markets, Pokémon and Magic now draw through `D2`. Old `gbox` body, `pinDraw` and `popDraw` bodies are gone; `cardDraw` keeps its frame and now fills the art window with `D2.field`.
- New box forms: keep cases with the platform's banner (PS2, PS3, PS4, PS5, Xbox, 360, One, Series, Wii, Wii U, GameCube, DS, 3DS, PSP, Vita, Switch, Switch 2) and jewel cases with a named spine (PlayStation, Dreamcast, Saturn, Sega CD, 3DO, TurboGrafx-CD, Neo Geo CD, CD-i, PC-FX, Jaguar CD).
- Funko: white Pop-style window box with the line colour on side, header, window frame, number and name; exclusive sticker, variant ribbon, 2-packs and rides. Figures generic.
- Colour data is lazy now: `data/art/v2/<group>.json` (12 MB in 120 files): `g/<platform>` (50,540 games), `pinball` (1,239), `pk/<0-15>` (19,774 cards), `mtg/<0-31>` (110,947 cards), bucket = sum of char codes. `d2get` loads a group on first use; drawings made before it lands use `D2.synth` and are tagged `data-d2`, then redrawn in place by `d2redraw`. The startup files `retro_v2.json` and `pinball_v2.json` were removed.
- Tools: `tools/art/drawn2/batch2.py` (+ `batch2b.py` for modern TheGamesDB art) rebuild the groups from the work-folder pictures; `reinsert.py` rebuilds the app module from `draw2.js` + `app_extra.js` and swaps it into index.html.
- Not changed: hardware (no photos; old drawings) and cars (photos not downloaded yet; once `car_photos.py` has run, a cars group can be added the same way).

## Wants green, offers red (1796835062-5346)

- JD: buys (wants) green, sells (offers) red; reviews take the old market colours. `--cobra` (wants, also the brand's first half) is now #4ADE80 dark / rgb(24,165,76) light (shows #16A34A); `--kind` (offers) #FB7185 / rgb(255,125,105) (shows brick red). `--like` is now the old gold (#F5B82E / #EE8D43) and `--dislike` the old cyan (#67E8F9 / #4CB2CE).
- Same swap in: `mkDefault` and the band fallback (market pairs), the light `--mka/--mkb` and L2 price overrides, the board map dots, the hub demo market gradients, the favicon, and every brand gold / cyan tint (rgba 245,184,46 → 74,222,128; the brand cyan glows → 251,113,133). The admin "check" tag keeps amber; ::selection and the eligibility/segment cyan tints are not market colours and stay.
- Logo: bars follow `--cobra`/`--kind`; the snake is `--snake` slate #C7D0DC in dark and #CAD6F0 pre-flip in light (shows navy ink #1E2A44). The AggreGator gator stays green (now `--cobra`).
- The board-tap sheet's "market" colour is `--like`, so it is now gold (orange in light), still distinct from both sides.
- Listing page: the coloured action is last (right): Message, then Offer to sell; Bid for it, then Request to buy; and the same order in the inline buttons.
- Markets a member recoloured in Settings keep their own pair (`ck-mktcolors`).

- 1796835385-7541: review colours swapped at JD's ask: `--like` (positives) cyan #67E8F9 / #4CB2CE, `--dislike` (negatives) gold #F5B82E / #EE8D43. The board-tap "market" word follows `--like`, so it is cyan now. JD: the green / red market colours stay.

## Light mode sell colour: rose red (1796852231-51e0)

- JD asked for a brighter red that goes with the green in light mode. `--kind` light (and `--mkb`, the L2 price override and the board map dots) is now pre-flip rgb(255,110,130), which shows rose red #E15064 (was rgb(255,125,105), brick #CF4D39). Dark mode unchanged.
- The light-mode flip caps how vivid a red can be (about #EE5849 / #E15064 at most). A pure red like #DC2626 would need the sell colour exempted from the flip.
- Logo work (not in the app): JD bought VectorStock 56905917 (Pro). Scripts in `brand/cobra23/`; the source file and traced art stay out of the repo. Current pick is in that README.

## Member star ratings yellow (1796853446-b759)

- JD: star ratings on users are yellow. `--star` is #FACC15 in dark; light is pre-flip #AF870F (shows dark yellow #A07800; the flip cannot make a bright yellow). One rule near the end of the main stylesheet colours `.stars`, `.rbys`, `.sts`, `.l2st`, `.rmst`, `.cmst` (new span around the star in the celebration sheet's member list) and the chosen stars in the deal rating (`.rstars button.on`); `:is(...,#zzstar)` lifts it above the older board star rules. Empty stars keep their dim colour.

## Prices in plain text colour (1796854404-46a7)

- JD: prices on the market boards, the L2 listing cards and the listing post are plain text colour (white in dark, black in light; `#fff` flips to black). One rule right after the star rule covers `#band` board ticks, `.hsd b` (market lists), `.lvl .px` (book levels and L2 cards), the home sample market (`.hmbook .hmc b`), and the post's `.ppprice b`, `.ppwant b`, `.ppwtag b`. Open (no price) prices, review counts in rated boards and the deal-change arrows keep their colours; side labels, buttons and bars stay green and red. Member stars stay yellow everywhere (JD).

## Board tap sheet heading (1796855296-3e2a)

- The "Listing or Market?" sheet (`openBoardGo`, `.gosheet`): no heading band any more (the grey band in 1796854939-bc64 cut the drag handle off). The title sits on the sheet, centred vertically with the close x (`align-items:center`). Only the side word ("For sale" / "Wanted", `b.gosd`) keeps the side colour; price and platform are plain (`--mist`).

## New cobra logo in the app (1796855555-f79c)

- `svg.ckmark` (header, ☰ button) is the new mark: licensed VectorStock 56905917 head (Pro), stripes and tongue removed, both eyes deep abyss #06262E with a grey dot glint, coil behind a 4° market block, tail wrapped over the 3rd buy bar. The Markets hub copies it (`hubHead`) and now keeps its own viewBox.
- Colours are `--lg*` vars: dark snake abyss light #1A7F96, bars green/pink as before; light (pre-flip) snake abyss #155E75, buy green, sell tips oxblood #6D1A1F with rose-red tinted bodies.
- Favicon: the dark mark on the navy rounded square.
- Rebuild with `brand/cobra23` (needs the VectorStock SVG, kept out of the repo). Still to do: a simpler mark for header/favicon sizes (at 30px the snake reads as a blob).

## Markets marigold/cyan again; reviews green/red; buy and sell actions green/red (1796857861-9e6b)

- JD reversed the market colours: `--cobra` (wants) marigold #F5B82E and `--kind` (offers) cyan #67E8F9 again (light #EE8D43 / #4CB2CE pre-flip); boards, L2, band, map dots, `mkDefault`, hub demo and home sample market follow, as before a63760a (that commit's colour lines were reversed; its button order and the logo were kept).
- Reviews: `--like` green #4ADE80 / `--dislike` red #FB7185 (light rgb(24,165,76) / rgb(255,110,130) rose).
- New `--buy` / `--sell` (green / red; light green and rose red). The buy/sell action buttons (`.deal`, `.bdock`, `.bkd`, `.bkb`, `.dock .btn`, `.pa.a/.b`, `.pside` and the post sheets `.sheet.isbid/.issell`) re-point `--cobra/--kind/--a/--b/--mka/--mkb/--like/--dislike` to them, so they stay green/red everywhere, review boards included.
- The wordmark is `--buy`/`--sell`, matching the logo's bars. Prices stay plain text colour (the price rule now also covers `.half .tick .px` on category listing cards and uses `#zzpx#zzpx` to outrank the older board rules).

## Logo and wordmark marigold/cyan (1796858170-41ea)

- JD: logos back to marigold and cyan. Logo bars `--lga/--lgad` marigold #F5B82E with a dim marigold body, `--lgb/--lgbd` cyan #67E8F9 with a dim cyan body; light (pre-flip) shows burnt amber #B45309 / ocean cyan #0E7490 tips with pale tints. Favicon the same. The wordmark follows `--cobra`/`--kind` again. Snake unchanged (abyss); it sits close to the cyan side, so a contrasting snake colour may be worth a look.

## Phone boards: "Join the ... market" row (1796860345-bebe)

- JD: the big fixed I want this / I have it bar on phone market boards was too in-your-face. On phones (≤760px):
  - Item boards (L2): the fixed `.dock` is now `.dock.jdock` and always hidden (`hasdock` ignores it); a colour-coded row sits right above the board: "Join the {title} market / Post a bid or offer" (`.joinrow[data-join=item]`). Reviews mode: "Review {title}".
  - Category boards (market component): `dockDeal` builds one row instead of the two buttons (`.bdock.bjoin`): "Join the {category} marketplace / Find your item, then post a bid or offer"; the category name is the last crumb.
- Both open `openJoin()`: a sheet over the blurred page (reuses `.gosheet` styles, class `.joinsheet`) with Post a want (green) and Place a sell (red). They click the page's own want/sell buttons, so the category finder (search) and the item post form run as before.
- Desktop is unchanged (board header buttons and corner buttons).
- 1796860696-879d: the item-board row now reads "Join this market · Post a bid or offer" (no title; reviews: "Add your review · Say what you think"), is one slim 46px line and is pinned (`position:fixed`) just above the tab bar on phones; the page gets bottom padding while it shows. The sheet still names the item.
- 1796861056-bd35: the item-board row is a flat full-width 40px bar (no rounding) sitting exactly on top of the tab bar: `bottom:var(--tbh)`, where `setTbh()` measures the tab bar on load, resize and route change.
- 1796862111-f0ef: the bar is a solid colour, no gradient: light silver #E6EAF0 with navy text in dark mode, dark grey #1F242C with white text in light mode (pre-flip #D7DCE4); the + is a plain circle in the opposite colour.
- 1796862788-bf91: join bars (item and category) use the grey of the selected This market / Reviews tab (#262C3A = white 10% on the page), a little darker: #1F2430 in dark, pre-flip #353A47 in light (shows #C0C5D2); plain text colour, white + circle (black in light). The join sheet background is the tab grey #262C3A (shows #CED4E2 in light).
- 1796863161-56e7: the join sheet background is almost the page colour: #151C2B (30% of the tab grey on the page; shows #DDE4F3 in light).
- 1796864248-9f10: both phone dialogs (the Listing-or-Market sheet and the join sheet) share the near-page background #151C2B; their option cards are halfway between the old fill and that (#131F2F dark; pre-flip #0A0E16, shows #EEF2FA in light). The item bar's + sits right after the words. The category bar says "Join the {category} market" (not marketplace), 14px so it fits on 375px phones.

## Menu icon, centred join bar, ticket order and chips (1796865411-b88a)

- Header: the menu button (`.hamb`) shows a ☰ (`svg.hbic`) instead of the logo mark; the mark stays in the button hidden because the Markets hub copies it (`hubHead`), and that copy now renames its clip ids (`ckl*` → `ckh*`) so it draws on its own.
- Item join bar (phones): text centred, "Post a bid or offer" with bid in marigold (`--cobra`) and offer in cyan (`--kind`); the + is centred over the last tab (`--jpx`, measured by `setTbh`).
- Post ticket: the price block comes right under the note / description for both want and sell (sell photos moved below the price).
- Ticket chips (phones): 12px with tighter padding so Condition, Delivery and Keep it up for fit one row; a group that still wraps gets `.wrapped` and centres (`postChipWrap`, run on `#intm` changes and resize); titles stay left.
- 1796866025-4763: ticket: an empty price status line (`.pstat:empty`) takes no room, so Photos sits right under "Tap a market price to use it".
- 1796866897-1ec3: the post celebration (`.celeb`, "Out in the wild." etc.) is a compact centred card on every screen: 340px wide, smaller burst (54px), 21px heading, 13.5px text, 36px buttons, tighter padding.
- 1796872548-1b1f: logo has a hidden heart: soft V bottom, thinner coil, right side one step in (brand/cobra23/vheart.py, ship.py). Snake deep teal #14897A dark, ocean #185A86 light (`--lgsn`, light pre #79BBE7); the colour change on theme switch is wanted. Favicon matches dark.
- 1796873285-c5a9: market component: the Markets tab now has the same two rules as Listings and Reviews (under the scope row, under the header: `.hotb>.hoth::before/::after`), and its header is fixed to the Listings header height (62px + 6px desktop, 96px + 6px phones; the subtitle shows on phones), so the first row starts at the same y on all three tabs (checked at 360, 390, 430, 820, 1280, 1440 on games, pinball, funko, pokemon).
- 1796873725-45e0: the ☰ menu icon (`.hbic`) is colour coded like the wordmark: top and bottom lines marigold (wants, `var(--lga)`), middle line cyan (haves, `var(--lgb)`), in both modes.
- 1796874578-191b: three changes.
  - Header: the search box (`#sf`, still in the DOM, hidden) is replaced by a market picker (`#mkpw` / `#mkp` / `#mkpm`). It shows the market you are in (`mkpCurrent`: the page's own market, the band's `BAND.mk`, the crumb trail, then route prefixes `MKP_SEC`), then up to 5 recently visited markets (localStorage `ck.rmk`, updated on `ck:routed`), then pinned markets (`favList`), then "All markets" and "Search every market". Desktop: in the search box's place (max 420px, 250px at 761-879px). Phones: centred in the header (`mkpCentre` nudges it to the screen centre without touching the logo or avatar).
  - Search lists (pinball, cars, funko, fx, pokemon, mtg, retro and modern games) have column headings: `colHead` / `colSort` / `bindCols`, columns per list in `CC`. Tap to sort, tap again to flip; the Sort menu goes back to its own order. Phones show the headings as small sort pills.
  - Genre cards (`.gengrid`, pinball and modern games): the tags line is bold, the names are regular.
- 1796875300-ad76: phone header: market picker dead centre and as wide as the logo side allows (`mkpCentre` sets its width to twice the room between the logo and the centre), 38px tall, 14.5px text. To make room the wordmark is 14.5px, the ☰ is 30px wide and the header's side padding is 10px. About 180px wide at 390px, 150px at 360px.
- 1796876013-0188: two changes.
  - Deals: Cobra Kind does not take or hold money. Step 3 card is "Paid": "When you have the item in hand and paid, click here to complete the deal." (seller: "When <name> has the item in hand and has paid you, ...") with a "Paid" button (`data-ds=pay`). The prototype note, the escrow wording in How deals work, step 4, the problem toast, the log and the turn lines are reworded to match.
  - Phone header: wordmark back to full size (17px). The picker is pinned to the header's centre (absolute, `translate(-50%,-50%)`), is as wide as its name, and is capped by `--mkpmax` (twice the room between the logo and the centre, set by `mkpCentre`, rerun when fonts load). Its menu hangs from it (absolute, centred).

## Dec 9 night — handoff to a new chat (live 1796876013-0188)
JD is starting a new chat with NEW_CHAT.md + this file. Delivered in the old chat:

**Image zips (sent again, renamed to start with "Image")** — 38 files, about 12 GB. Unzipped they keep the upload paths the app expects under `CK_IMG.base`:
- `Image - Retro games box art 1, 2a, 2b, 3a, 3b, 4.zip`: libretro box art, `games/<key>/<i>.webp` (manifest `data/art/boxart-manifest.csv`).
- `Image - Games box art TheGamesDB a, b.zip`: TheGamesDB box art, same `games/` layout (`data/art/boxart-tgdb-manifest.csv`).
- `Image - Modern games box art.zip`: `games/` layout, 1,385 games (`data/art/boxart-modern-manifest.csv`).
- `Image - Pinball art.zip`: `pinball/<ipdb>.webp` plus `-flyer`, `-cab`, `-pf` (`data/art/boxart-pinball-manifest.csv`).
- `Image - Pokemon cards 1 of 3 … 3 of 3.zip`: TCGdex scans, `pokemon/<set>/<number>.webp`, 19,774 cards (`data/art/pokemon-manifest.csv`).
- `Image - Magic cards 1-1 … 5-3.zip`: Scryfall 'normal' scans, `mtg/<set>/<cn>.webp` (+ `-b` back faces), 110,947 printings (`data/art/mtg-manifest.csv`, has each Scryfall ID).
- Not included: car photos (only 15 downloaded; run `tools/art/car_photos.py` elsewhere), Funko (no source), hardware (drawn only).
- In the workspace the same files are hard links in /home/claude/work/imgsend (originals in work/boxart and work/send).

**Logo pack** — `Logo - Cobra Kind.zip`: the hidden-heart mark as SVG (dark, light, with and without page background), PNG at 1024/512/180/64, wordmark lockups (dark/light, transparent and on background), 512 app icons, README with every colour. Built by work/logo/v/pack.py from `vheart.py`. Derived from the licensed VectorStock head: keep it out of public repos.

**Vendor-link switch — built and live in 1796881001-ceff (see the note at the end). Spec:**
- Admin → Market images: Pokémon and Magic each get "Real pictures from: Our hosting / Vendor link". Stored with the image policy (`IMGP.host = {pokemon:'ours'|'vendor', magic:'ours'|'vendor'}`, db doc `settings/images`, cached in `ck-imgp`). **Default Our hosting; nothing links until JD flips it.** Per-source take-downs (`tcgdex`, `scryfall`, `scryfall-standin`) still win.
- Magic, Vendor: card pages use `https://api.scryfall.com/cards/<set>/<cn>?format=image&version=normal` (one redirect per page; API limit 10/s). Lists and tiles use the image CDN (no rate limit) `https://cards.scryfall.io/normal/front/<id[0]>/<id[1]>/<id>.jpg`, with Scryfall IDs from `mtg-manifest.csv` shipped as small per-set files loaded on demand.
- Pokémon, Vendor: `https://assets.tcgdex.net/en/<serie>/<tcgdex set>/<localId>/high.webp` (low.webp for tiles), using the TCGdex card id already in `data/art/pokemon.json` plus a small set → series table built from TCGdex's GitHub data. Cards without a TCGdex scan (about 5%) keep the drawn card.
- Failures fall back to the drawn card (`onerror` removes the img). The old hidden switch `window.CK_IMG={mtg:1,pokemon:1}` (card pages only, pokemontcg.io) is replaced by this.
- The Claude artifact preview blocks outside images; vendor pictures only show on the GitHub Pages site (jonathan1138.github.io/cobrakind) or a real domain.
- Terms: Scryfall: show whole cards (no crop/cover of artist or copyright), credit, add value, don't just republish. Card art belongs to Wizards of the Coast / The Pokémon Company either way (linking or hosting); lawyer review still open.

## 1796878320-1918: pull a market list at its top to move the page; back-to-top button
- Market component lists (`#band .hlist`, `#band .half .list`): when a list is **already at its top as the pull starts** and the finger moves down, the page scrolls up instead (touch handler, `preventDefault` + `scrollBy`, small momentum). A list scrolled mid-way scrolls as before, and the page never follows a flick that reaches the top mid-gesture (the Dec 4 version that hijacked scrolling stays removed). The lists keep `overscroll-behavior:none`. Not applied to the item board (L2 `.book`) yet.
- `#totop`: a small round glass button, bottom-right. It shows when the page is more than 1.2 screens down, or a market list is more than 600px deep and on screen. It sits above the tab bar, the fixed item Join bar, and the market's own Join row (`--ttb`). A tap scrolls the market lists and the page to the top.

## 1796878891-adb4: smoother pull on Listings and Reviews
- JD: the pull worked on Markets but stuttered on the two-column Listings view on his iPhone.
- The page now moves once per frame (touch deltas batched with requestAnimationFrame), and while it follows the pull `#band` gets `.bpull`, which drops the live backdrop blur on the two column headers (`.half.ghd>h3::before`). Nothing sits under them while the list is at its top, so the change is invisible. The class comes off when the glide stops.
- The back-to-top button no longer reads layout on every scroll frame: scrollY plus a cached "market list is deep" flag (updated at most every 120 ms on list scroll); its position is re-measured at most every 150 ms while it shows.
- Headless Chrome (4x CPU throttle) shows no dropped frames on any tab; the iPhone feel still needs JD's check.

## 1796879380-3a08: market component prices in brand colours; white listing cards; L2 pull
- Market component prices are back in the brand colours: wants marigold (`var(--cobra)`), for sale cyan (`var(--kind)`), on the Markets tab (`.hlist .hsd.a/.b>b`, not the "Be first" boxes) and the Listings tab (`.half.a/.b .tick .px`). Reviews, item pages (L2) and the rest keep plain prices (the `#zzpx#zzpx` rule); the new rules win with `#zzca`/`#zzcb` in `:is()`.
- Listings tab cards are plain white in light mode (pre-flip `#000` on `.list>:is(.tickw,a.tick)`). Dark mode cards unchanged.
- Pull-to-page now also works on the item board's columns (`#app .book .lvcol`, not the full-screen `#l2m`); `.bpull` goes on the board being pulled. The back-to-top button also counts deep L2 columns.
- Note: the column headers' blur was already off (`backdrop-filter:none` on `.half.ghd>h3::before` and `.bkh::before`), so the earlier stutter fix that matters is the once-per-frame page move.

## 1796880095-a81f: card backgrounds
- Light mode: every market-component card (Markets `.hlist>.hrow`, Listings and Reviews `.half .list>.tickw / a.tick`) and every item-board card (`.book .lvl>div.l2p`, its `.fill` transparent) is plain white (pre-flip `#000`). The price-tier shading on L2 cards is gone in light mode.
- Dark mode: the market-component cards (all three tabs) take the L2 board's off-blue `#112233`. L2 itself is unchanged in dark mode.
- The rules win over the old `background-color:transparent!important` (Reviews tiles) via `:is(..., #zzbg#zzbg#zzbg)`.

## 1796880377-034e: desktop pull-to-page with the wheel / trackpad
- Same rule as the phone pull, for wheel events on the market-component lists and L2 columns: a wheel gesture (events under 160 ms apart) that **starts** upward on a list already at its top scrolls the page (`preventDefault` + `scrollBy`, deltaMode lines ×16, pages ×innerHeight); a gesture that starts inside the list stays in the list even when it reaches the top part-way. Ctrl-wheel (zoom) and sideways gestures are left alone.

## 1796881001-ceff: vendor-link switch for Pokémon and Magic pictures (ships off)
- Admin → Market images: Pokémon and Magic rows have "Real pictures from: Our hosting / Vendor link" (`data-imh`). Stored in the image policy as `IMGP.host = {pokemon|magic: 'vendor'}` (absent = Our hosting), saved to db `settings/images` with mode/off, followed by `imgPolicyWatch`. **Default Our hosting: nothing links out.** To show vendor pictures, set the market to **Real** and **Vendor link**.
- Helpers next to `imgMode`: `imgHost(mk)`, `imgLive(mk)` (Real and either a base or vendor), `pkVendor(c,a,big)`, `mtgVendor(c,big)`, `sfGet/sfFill/sfUrl`.
- Pokémon: `https://assets.tcgdex.net/en/<series>/<TCGdex set>/<localId>/high.webp` (low.webp for tiles). localId = the TCGdex card id in `data/art/pokemon.json` minus its set prefix; series and set from `data/art/pk_tcgdex.json` (151 sets, loaded by `imgPrep` only when Pokémon is Real + Vendor).
- Magic: Scryfall's image CDN (no rate limit) `https://cards.scryfall.io/<small|normal>/front/<a>/<b>/<id>.jpg`. IDs in `data/art/sf/<0-31>.json` (110,947 front faces, 5 MB in all), bucket `d2b(set,32)`, so a set page loads one file. Until a bucket arrives the img carries `data-sf` and no src; `sfFill` sets the src when it lands. Back faces are not linked.
- Take-down switches (`tcgdex`, `scryfall`, `scryfall-standin`) still win; a failed picture is removed and the drawing shows. Vendor imgs use `referrerpolicy="no-referrer"`.
- The old hidden switch `window.CK_IMG={mtg:1,pokemon:1}` (card pages only, pokemontcg.io / Scryfall API) is gone; card pages get real pictures through `tcObj`/`mtgObj` like every tile.
- Rebuild the tables: `python3 tools/cards/build_vendor_links.py <tcgdex_sets.json>` (the set cache from pokemon_images.py).
- Tested with the vendor hosts routed to a stand-in image: switch off = no outside requests; switch on = correct URLs on set pages, card pages and tiles (checked base1-4 and blb/280 against the manifests). The Claude preview blocks outside images, so on the artifact the drawings stay; the GitHub Pages site will show the scans.

## 1796909072-0257: card colour lab — one card colour per mode across every board (Dec 10)
- All cards on the market component (Markets `.hlist>.hrow`, Listings/Reviews `.half .list>.tickw / a.tick`) and the item board (`.lvl>div.l2p`, also the full-screen `#l2m`) now share one colour per mode: `--ckd-bg` (dark, default #112233) and `--ckl-bg` (light, pre-flip, default white). L2 dark lost its price-tier shading.
- Lab: ☰ menu → "Card colours (lab)" (admins). Floating panel: Mode (Dark/Light, flips the app), six presets per mode + any colour, Outline (As now / None / Soft / Strong → `html.ckol`, `--ck-ol`), Shadow (None / Soft / Lifted → `html.cksh`, `--ck-sh`), Reset, "Use for everyone", minimise to a pill.
- Storage: `ck.cards` in localStorage (`{d:{bg,ol,sh},l:{…},at,draft}`, shown colours); "Use for everyone" writes db `settings/cards` and `ckWatch` makes every viewer follow it (a local draft newer than the shared one wins on that device only). `ckPre(hex)` flips a light-mode colour (1 − M·c, the hue-rotate(180) matrix is its own inverse); `ckApply()` also runs from `setTheme`.
- Presets — dark: Page #0E1524, Ink #121A2B, Off-blue #112233, Slate #1A2231, Lifted navy #18233A, Graphite #1E2128. Light: White, Paper #FBFAF7, Mist #F5F7FA, Cloud #EEF2F7, Ice #EAF1FB, Sand #F6F1E8.



## Dec 10 morning: quality audit and list spacing (1796911164-0e0b)
- Quality scorecard published as its own Data artifact, "Cobra Kind quality scorecard" (slug 47d4dc41-4fe3-4229-af96-21693bee0a94). Inputs and scripts are in /home/claude/work/audit (lh.mjs, axe.py, cc.py, rd.py, mk.py). Top fixes are on that page: the home page loads ~10 MB of art manifests early; the market page has ~19.5k elements; listing aria-labels don't start with the visible title; some light-mode text contrast is just under AA; 9px catalogue codes; desktop "Listing" links under 24px; aria-sort on non-grid headers; breadcrumbs need underlines; the JD avatar contrast; no meta description. None of these are fixed yet.
- Market component (all three tabs): lists now scroll right up to the header rule instead of clipping 6–8px below it. Markets: `.hoth` margin-bottom 0 and `.hlist` padding-top 8px. Listings and Reviews: the opaque `h3::before` stops 8px above the h3's foot, at the rule. Rows still rest in the same place (190px phone, 161px desktop from the band top).

## Dec 10: card colour lab matrix (1796911909-c6d7)
- The phone's native colour picker closed on every tap because the lab redrew on `change`. It is replaced by the lab's own matrix: a shade/strength square plus a hue strip (`ckMatrix`, `ckHex2Hsv`, `ckHsv2Hex`). Pointer-capture drag; the colour stays where you let go; no redraw while dragging; saved to `ck.cards` 200ms after the last move. Arrow keys work too.
- Light mode: the matrix is pre-flipped like the swatches (CSS invert + hue-rotate on the square and strip). Very saturated hues can't pass through the page's light-mode filter exactly, so the hue strip looks a little off in light mode (yellow is pale). Pale card colours are accurate.
- The lab window drags by its title bar and stays put (`ck.labpos`, clamped to the screen; double-click the title to send it back to the corner): `ckDragPanel`, `ckPlace`.

## Dec 10: compact colour lab (1796914319-bf39)
- On phones the lab opens compact (`.cklab.mini`, about 184px tall): title, More, hide, close; swatch row; a 64px shade square and the hue strip. More/Less (`[data-ckmore]`, class `.ckmore` because global `.x` and `.more` rules exist) shows mode, outline, shadow, Reset and "Use for everyone"; the choice is kept in `ck.labfull`. Desktop opens full by default (`ckMini()`).
- With a finger on the matrix, `.mxdrag` hides everything but the square and strip and drops the panel background, so the cards behind show while you drag.

## Dec 10: all 11 audit fixes (1796915982-392e)
Scorecard (Data artifact 47d4dc41-4fe3-4229-af96-21693bee0a94) now shows before/after. Re-audit: axe 0 violations on 8 views x phone/desktop x both modes (was 7 kinds); Lighthouse accessibility 100 and SEO 100 on all 5 pages; warm-load speed avg 84 -> 86; market page blocking 4.6 s -> 1.5 s.
1. **Picture lists load in pieces.** Boot no longer awaits `imgPrep()` loading every art manifest (~11 MB). New `ARTF`/`artReady`/`artTag`/`artRedraw`: games per platform `data/art/g/<plat>.json`, modern `data/art/gm/<plat>.json`, Pokémon `data/art/pk/<d2b(set,16)>.json`, Magic `data/art/mt/<d2b(code,64)>.json`, pinball and cars whole. A picture drawn before its piece lands gets `data-art` and is redrawn in place (no re-route). `imgPrep()` now only loads the 3 KB TCGdex table. Rebuild pieces with `python3 tools/art/split_art.py` whenever the full files change (the full files stay for the admin pages). Home now pulls 0.9 MB of data (was 13.4 MB).
2. **Market lists draw in batches.** `BANDFIRST=16`, `BANDSTEP=16`: `half()` renders 16 rows plus a hidden `.bmore.auto` sentinel; `bandFill`/`bandAuto` add 16 more when a list is within 900px of its end (capture scroll listener), up to `BANDLIM`=100, then the usual "Show 100 more" button. Listings tab: about 4,400 elements (was 19,500).
3. Labels: removed aria-labels that hid the visible text (market cards, category tiles, home book, L2 rows); empty-side "No wants yet" buttons and map pills now start with their visible words; account button reads "JD account menu" via `.sr`.
4. Light-mode colours one step darker for AA (pre-flip values): cobra #EF9753 (shows #A44C08), kind #55B6D1 (#0D6E89), buy/like #55BD7C (#107837), sell/dislike #FF92A9 (#A83B52), star #BD9C39 (#846300), price-down #FF9580 (#AA402B); join bar bid/offer #F2AD77 / #7AC6DC. Logo --lga/--lgb unchanged. Dark mode unchanged.
5. Stand-in label text (cartridge/pinball codes) 10px #A39D92 (was 9px #6F695F).
6. `.tlist` Listing links min-height 24px. 7. Sort headers: `role=group`, buttons with `aria-pressed` and a `.sr` sort note (no aria-sort). 8. Breadcrumb links underlined. 9. Account circle gold #80621F (was #9C7A2E). 10. Google Fonts stylesheet preloaded (non-blocking); `ckFontsIn()` re-runs placements when it lands. 11. Meta description added. Also: Listings/Reviews column headings `aria-level=2` (heading order).

## Dec 10: light mode surfaces after Reddit (1796917667-7f79)
- JD: page and non-tappable frames light grey, everything tappable white. Light mode only; dark untouched.
- Block "LIGHT MODE SURFACES" (before the Map pill rules): `html[data-theme=light]{--pg/--board/--hubboard/--hdsolid:#121316}` (shows #EBECEF, a shade under Reddit's #F1F2F4) plus html background; tab bar and dock buttons solid #121316; theme-color meta #EBECEF.
- White (pre-flip #000) list: market tiles `a.cat`, quick links, unselected pills/segments/scope buttons, sort buttons, header picker, home cards and buttons, inputs/selects/textareas, search and basket buttons, set cards, co-owner chips, basket cards, search/inbox/aglist lists, join bars. Selected (`.on`) pills keep their tint. Board cards come from the card colour lab (light default white).
- The bid/offer darker override on the join bar was removed (bar is white now; standard amber/teal pass on white).
- Checks: err/err_light clean, jump 32, contrast scan clean apart from the known pinball outline-layer false positive.

## Dec 10: sub-tabs and Search row (1796918072-c1c4)
- `.bsc` (Games / Consoles / Accessories / Baskets text tabs in the market component) taken out of the light-mode white list; they're text tabs, not buttons.
- Search group (`.brgrp`): no side padding; the shortcut row (`.brquick`) has 10px at each end with `scroll-padding-inline:10px`, so cards scroll under the group's border on both sides; the "Search" label sits 10px in, level with the first card.

## Dec 10: tabs back to unfilled, grey pop-ups (1796919332-14c8)
- JD: tabs, segments, chips and drop-down buttons stay unfilled on the grey; only the header market picker (`.mkp`) is a white control at the top. Removed from the light-mode white list: `button.pill`, `.sortb`, `.srbtn`, `select`, `.seg>button`, `.bkdims>button`, `.modesw>button`, `.pngrp>a`, `.srselw`, `.chipddb`, `a.aggbtn`, `a.hubnew`. Text inputs, cards, tiles and action buttons stay white.
- Light-mode pop-ups on the page grey: `.sheet` (all, incl. `.gosheet` and phone sheets), `.mkpm`, `#mem`, `.gdrop .menu`, `.mapsheet .maplist` solid #121316; glass menus (`.ckpick`, `.menu`, `.memenu`, `.favm`, `.fromtip`) rgba(18,19,22,.94); chooser option cards `.goopt` white.
- Item board (L2) card prices in market colours, both modes: `.w:not(.rt) .book .lvl>div.l.l2p .px` var(--cobra), `.r` var(--kind).
- AggreGator and Start a market (`.hubbtns`): quiet text actions, both modes; no pill, AggreGator in cyan with the gator, Start a market in marigold with +.

## Dec 10: review board cards (1796919709-9429)
- `.w.rt .book .lvl>div.rvopen:not(:empty)` now uses the card colour: `var(--ckd-bg)` dark, `var(--ckl-bg)` light (white). Before, the first row was see-through and the rest light blue in light mode. The card colour lab now drives review cards too.

## Dec 10: watchlist rows white (1796919918-12be)
- `.wlrow` added to the light-mode white list; the group header (`.wlgh`) stays on the grey frame.

## Dec 10: Blotter / profile tabs white content (1796920453-e7a9)
- Light-mode white list adds `.pbody .pcard` (every content panel on the 17 profile tabs: Blotter, Deals, Listings, Baskets, Following, rating, Profile, Account, Privacy, Notifications, Contact, Payments, Safety, Help, My markets), `a.admtool` and `.admrow` (admin console). Tab bar (`.pnav`) and Active/Archived segments stay on the grey.

## Dec 10: home sections, side menu, sample card (1796922100-de63)
- JD picked option C: in light mode each home market section (`.gpanel`) is a white card (hairline + soft shadow) and its markets (`a.cat.go`) are list rows with a hairline between them, none under the last row (phones: last pair), light grey on hover.
- Side menu (☰ `.ckdrawer`), light mode: grey background; the profile block (`.dkh`) and each group (Yours, Explore, Account: `.dkgrp`) are white cards.
- Home sample market card (`.hmbook`), light mode: white fill, same marigold-to-cyan edge, no tinted glow.
- Dark mode unchanged for all three.

## Dec 10 — Arcade machines market (live 1796924454-11dc)
Built on top of 1796922100-de63.

**What it is.** `arcade-machines` (already in markets.json as a preview category) is live: `LIVE['arcade-machines']='arcade'`, in `LIVE_TOP` after pinball. 4,739 arcade video games from 529 makers, one market per game.
- **Data:** `data/arcade.json` (568 KB, 148 KB gzipped). Built from MAME 0.289's driver source (every `GAME()`/`GAMEL()` line: year, maker, title, screen rotation) and the progetto-SNAPS support files (AntoPISA/MAME_SupportFiles: Parents Arcade.ini, catver.ini genre, players.ini, series.ini, bestgames.ini). Parents plus official clones sold under their own name (Pac-Man beside Puck Man). Left out: gambling, slot, medal, mahjong/tabletop, electro-mechanical, utilities, bootlegs, hacks, adult titles, and cartridge systems (PlayChoice-10, Mega-Tech, Mega Play, NSS). Row format is in `tools/arcade/write_data.py`.
- **Routes:** `#arcade` (home: browse panel, MC board, Grails), `#arcade-all` (filters: genre, maker with 8+ games, era, screen vertical/horizontal, players, board, sort; sortable columns), `#armakers` / `#armk-<maker>`, `#argenres`, `#areras` (Discrete, Golden age, Mid 80s, Fighting years, Modern), `#arseries`, `#arc-<MAME set>` (item page, `-reviews` / `-market`). Refs `arc:<set>`, item ids `arc<set>`.
- **Item page:** Format is the edition (`edName:'Format'`): Original cabinet / Conversion cabinet / Board only; cartridge and board systems (Neo Geo MVS, NAOMI, ST-V, Atomiswave, CPS-2, CPS-3, PGM) get "<system> cartridge or board" / In a cabinet. Conditions `ACL`: Restored, Excellent, Working (default, `ACW`), Needs work, For parts. Facts: maker credit, year, genre, players, screen, board, series, era.
- **Prices (sample):** `AFAME` sets well-known cabinets by hand (Pac-Man $2,600, Star Wars $7,800, Pong $5,200…); otherwise era base × the bestgames score × players, driving and prototype factors. Conversion 0.6×, board 0.32–0.4×. Cartridges priced separately.
- **Wired in like Pinball:** finder (`openArcFinder`, catFinder 'arcade'), watchlist (`wlCalc`, WLORDER/WLLINK), baskets (`collInfo`, market picker: arcade makers, kind "Arcade machines"), site search (k 'a', genre and maker facets), AggreGator and Collectibles boards (`arcBand`, `arcRated`), Messages grouping (`mktOf`), review chips (`RATE_TAGS['arcade-machines']`), photo labels (Whole cabinet, Marquee, Control panel, Board), header market picker (`MKP_SEC`), back (`parent()`).

**Pictures (all three modes, through the image policy; market key `arcade`):**
- *Generic* (`arcObjD`): one plain cabinet for every game, tinted by maker, title on the marquee, `.arob` box (100:136, sized like the card tile in every slot).
- *Drawn* (`arcDraw`): the game's own cabinet: side art and screen from the real flyer's colour layout (D2 field), marquee lit in the flyer's most vivid colour, title in its stand-out colour, screen turned for vertical games, controls by genre and players (wheel, spinner, trackball, guns, 1/2/4 sticks), maker and year on the kick plate. Layouts in `data/art/v2/arcade.json` (D2 string format, loaded by `d2lay('arcade',set)`).
- *Real:* `<CK_IMG.base>/arcade/<set>.webp`; 3,345 games (71%): 2,636 original sales flyers, 709 title screens (shown pixel-sharp, `.arsn`). Source `libretro` (libretro-thumbnails/MAME), take-down switch on Admin → Market images. Colours in `data/art/arcade.json` `{set:[kind f|s, frame, a0, a1, a2, source file]}`.
- Admin: `#admin-arcade` (Drawn beside Real, filters, CSV), and an Arcade row on `#admin-images`.
- Build scripts: `tools/arcade/` (README there has the order). Sent to JD: `Image - Arcade flyers and title screens.zip` (138 MB, `arcade/<set>.webp` + `arcade-manifest.csv`). Upload the `arcade/` folder to the image host next to `games/` and `pinball/`.
- Default mode is Drawn, like every market. Flyers are Midway/Atari/Namco marketing art: same legal question as the other real pictures before public display.

**Checks:** syntax, `err.py` / `err_light.py` `ERR []` (both now also visit arcade, arcade-all, armakers, argenres, arc-pacman, admin-arcade), `jump.py` **40** (now also arc-pacman and arc-sf2 at all four widths), and `tools/arcade/tests/func.py` 33 of 33 (Reviews switch moves nothing above the board on Pac-Man, Street Fighter II and Metal Slug; Board only changes the figures; finder → post sheet; watchlist; basket; search; admin; Live markets; every browse page), `err_sweep.py --all` clean in desktop/phone × dark/light.
- **New: `tools/check/local.py`** runs any check without a server: `python3 tools/check/local.py tools/check/jump.py`. It answers http://localhost:8765 from the repo folder inside the browser. Use it when `srv.sh` can't start its background server (that was refused in this chat).
- Known: board height still changes between This market and Reviews on every item page (Pinball and NES too); nothing above the board moves. Market-home sections below the board are hidden by the docking, same as Pinball and Pokémon (open item).

## Dec 10 — Folding groups on browse pages (live 1796928039-f493)
- JD: every grouped section on the browse pages folds, all closed to start, with Expand all / Collapse all.
- `cgEnhance()` (block "FOLDING GROUPS", before `viewMtgSets`) runs from a MutationObserver on `#app`, so it covers every `section.mgrp` without touching the views: arcade, pinball and modern-games genres, arcade and pinball eras, car decades, consoles by maker (`conGroups`, retro and modern), and anything new built with `.mgrp`/`.mgh`.
  - The header row (`.mgh`) toggles (links in it still navigate) and gets a round chevron button (`.cgt`, aria-expanded); everything after it moves into `.cgb`. Closed cards show only the header.
  - One `.cgbar` with a `.slall` button above each grid (`.cggrid`, `align-items:start`).
  - Open groups are remembered for the page during the visit (`CGO`, by hash). While the consoles find field (`#conq`) has text, every group is open.
- Set and series lists (`setLists`: Pokémon and Magic sets, arcade series) now start all closed too (they opened the first two).
- Light mode: the chevron buttons are white like other tappables.
- Checks: err / err_light `ERR []`, jump 40.

## Dec 10 — Watchlist groups as white cards in light mode (live 1796928268-cf1e)
- JD: the open watchlist group went from a grey header straight into white rows. Light mode now matches the home sections (option C): each market group (`.wlg`) is one white card with the hairline edge and soft shadow; the header sits on white; the rows are transparent on it, separated by the rows' own top border in the hairline colour (`.wlr` border-top #181A1D pre-flip), none above the first row, plus a hairline under the open header (`.wlgb` inset). Dark mode unchanged.

## Dec 10 — View counter on item market pages (live 1796928720-b5b1)
- JD: each market page shows how often it was viewed, near the title. Every item page (`itemPage`) now has a quiet line under the title with an eye icon: "Viewed once" / "Viewed 23 times" (`.vwc`, its height kept while loading so nothing moves).
- Counts are real and shared: db doc `views/<item id>` = `{n}` (item id = `o.id`, e.g. `arcpacman`, `pm2684`, `pkmnbase1-4`; non-alphanumerics become `_`). Declared rule (1796928466-3c3a): `{path:"views",read:"view",write:"interact"}`. The platform does not let view-only people write shared data at all, so on a shared copy viewers see the count but only Contributors and up (and the owner) add to it.
- What counts: opening an item's market (`vwOn(id)` at the top of `itemPage`). This market / Reviews, chips and other redraws of the same page don't count; leaving the item and coming back does (`VW.base`, reset on `ck:routed` when the page has no counter). Reads then writes n+1 (no atomic increment; two people at the same second can lose one). Skips the write when the read came from cache and found nothing.
- Without the shared db (GitHub Pages, or db unavailable) it counts in localStorage `ck-views` and reads "Viewed 3 times on this device".
- Market home pages (category boards) have no counter yet.
- Checks: err / err_light `ERR []`, jump 40; counter tested with and without a db.

## Dec 10 — Views once per person per day; counters on market pages; makers fold (live 1796929552-5679)
- **Repeat visits (JD: same user spoiling counts):** each person counts at most once per item per 24 hours (`VWDAY`). A private note in their own account, db `data/users/<id>/view_<key>` = `{t}` (private even from the owner; id from the `user` capability, `vwMe()`), says when they were last counted, so reloading, coming back or another device the same day adds nothing. The browser keeps the same note (`ck-viewlast`, trimmed after a day), which also covers GitHub Pages and anyone the app can't identify. Tested: same person again, same person on a fresh device: no change; second person: +1; same person after 24 h: +1.
  - Limits: on GitHub Pages (device count) clearing site data counts again. Anyone with write access could in principle write the shared number directly. A tamper-proof count (unique accounts, IP rate limits) belongs on the Stage 2 server.
- **Category market pages:** `mountBand()` now calls `vwMarket(cfg.mk)`, which puts the same counter under the page title (`.vwc.vwm`, keyed `mk-<category slug>`): Arcade, Pinball, games, Funko, cards, cars, jobs, member markets, and every other page that mounts a board with a category. Tab switches on the board don't count.
- **Makers pages fold:** `cgEnhance()` also takes `section.azsec` (A to Z letters on pinball, arcade and games makers pages): the letter row is the header, with the number of makers and the chevron, all closed to start, Expand all / Collapse all above. Tapping a letter in the jump bar opens that letter first. Any find field with text on the page opens every group (makers search re-renders, so all matches show).
- Checks: err / err_light `ERR []`, jump 40.

## Dec 10 — Combine / filter Markets as an 80% pop-up (live 1796930004-0e4d)
- JD: the AggreGator filter sheet (`openAggFilter`, now `.sheet.wide.aggf`) is a pop-up 80% of the screen tall over a blurred page. Phones: a bottom sheet of exactly 80dvh (was about 92%); wider screens: at most 80dvh. The list scrolls inside, the footer (Add all / Remove all, Filter my Markets) stays pinned. The backdrop (`#intm:has(>.sheet.aggf)`) blurs 10px with a light navy veil (was 4px). Only this sheet; other sheets unchanged.

## Dec 10 — Filter pop-up 90% (live 1796930337-c755)
- JD: Combine / filter Markets is now 90% of the screen tall (phones exactly 90dvh, wider screens at most 90dvh), same blurred backdrop.

## Dec 10 — AggreGator field white in light mode (live 1796931983-a92c)
- JD: the AggreGator pick field (`.mtabw.aggline`, the box with "AggreGator combines the buy and sell markets you pick" and the filter icon) is white in light mode like the other tappable fields; its cyan-tinted outline stays. Dark mode unchanged.

## Dec 10 — Phones market (live 1796934077-53c7)
- JD asked for a phone market in Electronics with real, drawn and generic pictures. `LIVE['cell-phones']='phones'`.
- Routes: `#phones` (home with board), `#phones-all` (search with brand / era / type / system filters), `#phones-brands`, `#phones-brand-<slug>`, `#phones-years`, `#phones-types`, `#phone-<id>` (+ `-market` / `-reviews`), `#admin-phones`. Refs `phn:<id>`, item ids `phn<id>`.
- Data: `data/phones.json`, 9,808 phones from 117 brands (tablets, watches and cancelled phones left out). Built by `tools/art/build_phones.py` from github.com/ilyasozkurt/mobilephone-brands-and-models (mined from GSMArena Sept 2021, GPL-3.0; facts only) plus about 90 phones in `tools/art/phones/added.json` (late 2021 to 2026, and DynaTAC / MicroTAC / IBM Simon). Licence check needed before launch.
- Item page: storage is the edition (when a phone came in 2+ sizes), conditions Sealed / Like new / Good / Fair / For parts. Fair value = launch-price tier × age depreciation; hand-set values for collected phones (`PNFAME`); sealed vintage phones carry a large premium.
- Pictures: generic `phnObjD` (plain phone tinted by brand), drawn `phnDraw` (its own shape: slab with the bezel / notch / Dynamic Island / hole of its era, keypad bar, flip, slider, keyboard, foldable, flip foldable, brick; body from the first colour name, purples become slate), real `<CK_IMG.base>/phones/<id>.webp` with the Commons credit under the title (`pnCredit`). Admin → Market images → Phones.
- Hooked like arcade: Electronics board and reviews in the AggreGator (`elecBand`, `tabRated`), site search (k 'h'), watchlist, baskets, market picker, finder, listings ('Storage'), photo labels, Messages market links.
- Photos: `tools/art/phone_commons.py` (famous phones first; `PHMAX` limits a run). Wikipedia answered 429 most of the session, so only part of the famous phones are matched; finish with `match info out` then `dl N out` somewhere less throttled, and host the webp files.
- Checks: err / err_light include the phone pages; jump.py now prints 48.
- Photos (live 1796935821-2f71): 67 phones have a free Commons photo with credit in `data/art/phones.json` / `phones-manifest.csv` (iPhone 3G to 4S, DynaTAC, IBM Simon, RAZR V3, Nokia 8110 / 8800 / N95 / N-Gage / 9000, Nexus One, HTC Dream, Sidekick, Treo, Galaxy S22 to S26 and Z Fold / Flip 4 to 6, Xperia 1 IV to VI and more). Galaxy S models share their series' article photo. Not downloaded here (upload.wikimedia.org allowed about 4 files in 9 minutes): run `python3 tools/art/phone_commons.py dl 100` elsewhere and host the files at `<CK_IMG.base>/phones/<id>.webp`. Matching stopped at 320 of the famous-first queue.

## Dec 10 — L2 accordion fold (live 1796938287-accd)
- JD: on the item page (L2), scrolling up should fold everything from the condition bar up, accordion style, as a cool effect.
- Code block "L2 ACCORDION (JD, Dec 10)" just before the watchlist block: `LF`, `lfMeasure()`, `lfApply()`. Phones only (≤760px), off with reduced motion, not in the full-screen board sheet (#l2m).
- Scroll-linked: f = scrollY / S, where S = the page scroll at which the board docks under the app header. Every box above the board (crumb, picture, title block, price figures, This market / Reviews, edition and condition pills; `display:contents` wrappers expanded) gets `translateY(D·f) perspective() rotateX(±acos(1−f))` around its bottom edge, where D is its distance to the board. So the stack compresses toward the board and stays pinned between the header and the board until flat. Rows alternate tilt like pleats: the tallest row (the picture) tips away (perspective 1000px), its neighbours tip toward you (1800px, so they don't grow over the title). Away rows fade more (opacity 1−0.5f vs 1−0.1f), and everything fades out over the last 18%. Pointer events are off past half-folded. Transforms and opacity only.
- Touch: a drag that starts upward on a board column (`#app .book.gbk .lvcol`) while the board isn't docked moves the page first; the rest of the drag, and its fling, go to the column (both moved once per frame). Pulling back down uses the existing pull-to-page (list at its top).
- Settle: when scrolling stops part-way (150 ms, no finger down, no fling), it eases (280 ms) shut if past 40%, else open.
- Re-measured on route, resize and re-render (MutationObserver on #app; ignores rows added inside the columns).
- Test helper (not in repo): drags simulated with CDP `Input.dispatchTouchEvent`. A held touch stops the settle for screenshots.
- Fix (live 1796938713-5d0e), after JD: "Doesn't work? iPhone?". Fixes made without an iPhone test (the WebKit engine can't be downloaded here):
  - The page and column moves now use `scrollTo(0,y)` instead of `scrollTo({behavior:'instant'})`, which older Safari rejects. That would have frozen the drag, because the handler cancels the native scroll first.
  - The flush is wrapped in try/catch and lets go of the gesture on failure.
  - It re-measures on window load, fonts ready, picture loads, and the first scroll if it never measured.
  - Reduce Motion now gets a flat fold (`scaleY`, no 3D tilt) instead of none.
  - If it still does nothing on JD's iPhone, ask him: Reduce Motion? Where does the swipe start? Does the header area (dragging the page itself) fold?

## Dec 10 — L2 sheet replaces the accordion (live 1796940206-9f3d)
- JD: the fold was smooth, but the crushed rows looked bad. He asked for an alternative.
- Same block, now headed "L2 SHEET". Same `LF` mechanics (scroll-linked f, drag-to-dock on the columns, settle at 40%, re-measure triggers), but a new look:
  - The rows above the board drift up at 40% of the scroll (`translateY(0.6·f·S)`), shrink to 92% around one shared origin (the top centre of the header area, set per box with a px `transform-origin`), and dim to 30% opacity.
  - The board (opaque, page colour, after them in the DOM, so it paints on top) slides over them like a card, with a soft top shadow that peaks early and fades as it docks. In light mode the shadow is written light, so it shows dark after the page inversion.
- No 3D and no reduced-motion branch any more (the motion is gentle and follows the finger).
- The receding picture shows through the glass app header as a blur near the end. That's the header's normal glass look.

## Dec 10 — L2 sheet review: performance and hardening (live 1796941077-a54a)
- JD: "make sure it's optimal / bullet proof and always performant – it will be used a lot".
- **Browser-driven where possible:** if `CSS.supports('animation-timeline: scroll()')` (Chrome, newer Safari), each header box gets `animation: lfk linear both; animation-timeline: scroll(root block); animation-range: 0px <S>px` with `--lfy` = 0.6·S. The browser moves them in step with the scroll, no script per frame. Otherwise `lfApply` runs inside the scroll event itself (no extra frame of lag), and right after the script's own `scrollTo` calls. `localStorage ck-lfjs=1` forces the script path for testing. Pointer events (off past half) are toggled by script only when the threshold is crossed.
- **Shadow:** a fixed box-shadow on `<i class="lfsh">` (last child of `.book.gbk`, absolute top), fading by opacity (`@keyframes lfs` / `lfShade`, same curve). Previously the board's own box-shadow was repainted every frame. Light mode colour comes from CSS.
- **Layers:** `.lfx` keeps `will-change:transform,opacity` while the page is open, so no layer churn at the start of each gesture.
- **Measuring:** uses layout offsets (`lfPos`, offsetTop chain), so it never undoes the transforms or restarts animations, and only writes values that changed (`el.__lf`). Re-measure triggers (`lfRe`, 80 ms debounce, postponed during a drag, fling or settle):
  - a re-render of the header or board (MutationObserver that ignores rows loading in the columns and acts only on the header / board parent);
  - size changes (ResizeObserver on the header boxes and the page column: pictures, fonts, wrapping, details opening);
  - a width change only (iPhone toolbars change the height), or any resize when the dock is clamped;
  - a route change, which also stops a fling and a settle and clears the touch count.
- The dock distance is clamped to the page's max scroll. Settling follows your direction: moving up docks past 20%, moving down opens below 80%, and the duration scales with the distance.
- Flings use a native-like slow-down (0.998/ms). Velocity comes from touch timestamps. A fling stops on any touch, a route change, the page being hidden, or its column leaving the page.
- Not changed: every page already has a non-passive window touch listener (the edge-swipe Back gesture), so scoping these listeners to the board wouldn't let the browser scroll any earlier. Their early exits are one property check.
- Tests in `tools/check/l2sheet/` (Playwright, needs `CKROOT` and Chrome; CDP touch drags; add `js` for the script path):
  - `fold_test.py`: settle, drag to dock, fling handoff, pull back.
  - `fold_edge.py`: re-render, desktop and phone widths, height change, frame timing at 4× CPU throttle (median 16.7 ms, p95 16.8 ms on both paths), scroll handler cost.
  - `fold_shots.py`: screenshots at 25/50/75/92%.

## Dec 10 — Market page replaces the market component (pinball first; live 1796952088-9a44)
- JD: the market component (Markets / Listings / Reviews board on a market's home) competes with the item page board (L2), which is the core of Cobra Kind. A market's home should report on the whole market, like a newspaper, and send people into item markets. Designed in chat through four mockups. Decisions:
  - tight rows, no podium;
  - only the app's two accents (gold for wants, blue for offers);
  - our own structure, not a copy of Pinside;
  - scores out of 100, whole numbers;
  - a review of the week;
  - in Top 100 rows, the score opens the reviews and the price opens the market;
  - the Markets tab's sorts become a scrolling bar of vitals;
  - empty states everywhere that ask people to post or review.
- **Header (every market):** the Browse tile is now **Market** (pulse icon) and the Search label is **Explore** (compass icon). Same links as before.
- **Pinball home** (`viewPinball`): header, then `<div id="band">` mounted by `mpMount('pinball')`, then the note with the preview switch. The old Eras, Makers and "Browse every machine" sections are gone (Explore has By era, By maker and All machines).
- **Block "MARKET PAGE (JD, Dec 10)"** (before the watchlist block). `MPCFG[key]` holds:
  - `mk`, `finder`;
  - nouns;
  - `band()`, the market rows, as for the old board;
  - `items()`, the reviewable items with `r` (ratings), `M()` (market), `f` (filter values) and `th`;
  - `fil`.

  Tabs (state in `st.mp[key]`):
  - **This week:** week number and the date of last Sunday, next update; buyers, for sale, deals and new reviews against last week (each opens its tab); review of the week; Top 100 moves (New / ▲ / ▼); market moves (most wanted, best deal, nobody selling).
  - **Top 100:** score = `mpScore` (Wilson 95% lower bound of % recommend, 0–100). 50 reviews to rank. Versions with the same title are pooled into one entry ("2 versions"). Weekly moves are seeded by the week. Filters: era, decade and maker selects with counts. Each row has a rank, picture, name and sub line with move, a score box (white; opens `-reviews`) and a price box (blue lowest ask / gold top want / dashed "No posts yet"; opens `-market`). 25 rows at a time.
  - **Market statistics:** scrolling `.mpvt` bar of vitals, `MPVIT`: the old Markets tab sorts plus Best deals, Nobody selling and Nobody buying. Rows are the Markets tab's own `.hrow` markup; empty-side boxes post first via `st.autoPost` as before.
  - **Reviews:** latest reviews (sample, seeded by the week), with a Write a review button.

  Supporting pieces:
  - **Empty states:** `st.mpEmpty` is toggled by "See this page as a brand-new market" in the page note. Their buttons run the finder, then the review or post form (`data-mpgo` rate / want / sell).
  - **Styling:** the section mounts as `#band` with `BAND=null`, so the board's row styles, card colours and light mode apply while the old board code leaves it alone. `--mka` / `--mkb` come from `mkColors`. Score colour uses the `:is(...,#zzmp#zzmp#zzmp)` specificity trick, like the brand-price rule.
- **Empty item pages:** `emptySide` now also returns `'ab'` (about 4% of sample markets have nothing posted). Every band filter uses `.includes('a'|'b')`, and so do `emptyM` and `hotGroups`.
  - On the item board, the first-post buttons gain a reason ("You set the price. Sellers come to you" / "No competition. You set the price").
  - A **"Help grow this market"** card (`mpGrowL2`, wrapping `itemPage`) appears under the board when a side is empty, with Write a review and Share (the page's own share sheet).
- **L2 sheet fix:** the sheet effect turns off when the board is shorter than 90% of the header it would cover (empty markets). Otherwise the receding header showed below the board.
- **To roll out next:** add an `MPCFG` entry and swap `mountBand` for `mpMount` on arcade, phones, games, Funko, Pokémon, Magic and cars (the old board code can go once every market has moved).
- Follow-up (live 1796960076-b0c4), JD: the grow card must sit inside the item board, below the posting boxes, with the text centred.
  - `mpGrowL2` now inserts `.bkgrow` inside `.book.gbk`, right after `.lvls`, with a hairline above, centred, `z-index:2` above the drag strip (`.lvgrab`).
  - The buttons read "Write a review for this market" and "Share this market with someone".
  - The old `.mpcard.mpgrow` card styles are removed.
- Follow-up (live 1796960409-176c), JD:
  - The "Help grow this market" section in the item board is now a white panel in light mode (pre-flip `#000`, rounded) and a raised card (`--ckd-bg`) in dark mode.
  - "Collectors who own this" now starts collapsed (`details.cown` without `open`).
- Follow-up (live 1796960801-4e8d), JD: "it's hard to tell what's selected" in the Market / Explore row. The selected Market tile or Explore card (`.brbrowse.on`, `.brquick a.on`) is now filled with ink: `--bone` background with dark text. Pre-flip, so light mode shows a black tile with white text and dark mode a light tile with dark text, like the Map button. This is the last CSS rule, using `:is(...,#zzbr#zzbr#zzbr)` to beat the older quiet-outline rules.
- Follow-up (live 1796961176-2ced), JD: "tone that down and use standard select colour, a little darker". The selected Market / Explore tile is now the standard selected style, a little stronger: `rgba(255,255,255,.16)` fill and a 1.5px `rgba(255,255,255,.6)` inset outline, white text. Light mode shows a mid-grey tile with a darker outline.

## Dec 10 (late) — Market page rework after JD's review (live 1796964084-11b3)
- JD's notes:
  - tone the selected states down to the app standard;
  - rows must open the item page at the top;
  - vary the empty-market wording (10 or more variations);
  - reviews up to about 500 words, with cards truncated and opening the whole review;
  - Reviews tab cards like the item board, without wide empty cards on desktop;
  - drop This week for Activity with a time frame, and more graphs;
  - stat cards jumped to another tab: use a pop-up instead;
  - the Market stats tab bar was a mess; rename it Market stats;
  - too much white space on desktop;
  - Good Stuff was blue (wrong);
  - fonts too big;
  - look at what market apps do.
- Research used: StockX (sales graph filtered by date; stats in time buckets: average, sales, volatility, high, low), Coinbase (list by % change over a chosen period, default 24h; top gainers and losers), Discogs (low / median / high of the last 30 sales; have / want as a demand signal).
- **Block "MARKET PAGE (JD, Dec 10; reworked …)"**, styles "MARKET PAGE (Dec 10, reworked)" at the end of the style sheet.
- **Tabs:** Activity (default; `st.mp[key].t` 'act', and old 'wk' maps to it), Top 100, Market stats, Reviews.
- **Activity:**
  - Time frame `MPTF`: 1D / 1W / 1M / 3M / 1Y (`S.tf`, default 7d).
  - Six tiles (`mpActData`, sample series via `mpSeries`, seeded by market, time frame and week): market index (average fair value of the top 50), buyers, for sale, deals done (bars), average deal, demand (buyers ÷ listings). Each has a trend line (`mpSpark`). Tapping a tile opens `openDetail` with a bigger chart (`mpChart`) plus now / start / high / low / change, and one explicit action button (for example "See the most wanted", which switches tab). Tiles never switch tab on their own.
  - Below the tiles, two-up on desktop: a market index chart; a buyers against sellers chart; top gainers and losers (fair value over the time frame); the top review (opens `openReview`); Top 100 moves.
- **Top 100:** as before, with a desktop grid of `28px 46px 1fr 120px 140px`.
- **Market stats:** the vitals bar uses standard small pills (30px, with a soft fade at the edges); the time frame uses the same style.
- **Reviews:** a `.book.mprvb` inside `.w.hotw.rt` (so the columns run full height). Two columns at once, Good Stuff (`--like`, green) and the market's negative word (`--dislike`, red), using the item board's own card markup (`.lvl > .l|.r` with `.who`, `.tx`, `.txt`, `.agree`). The machine name gets its own grid row (`nm` area added to the card's grid). 12 per side, then Show more. A card opens `openReview` with the whole text (`revText`).
- **Rows open the item page at the top:** every item link is a plain item address plus `data-mpmode="market|ratings"`. One click listener (`el._mpck`) sets `st.mode` before the hash changes, so the route doesn't jump to the board (only `-reviews` addresses jump).
- **Empty states:** `MPMSG` pools, picked at random on every draw (`mpPick`):
  - `market` (12 headline + line pairs; Activity and Market stats);
  - `review` (10; Top 100 and Reviews);
  - `item` (10; empty item board);
  - `nobuy` / `nosell` (3 each; one-sided boards).
- **Reviews up to 500 words:** `RVMAXW=500`, `rvWords`. The review form box is "Your review" (6 rows) with a word counter, and it trims typing past 500 words. Board cards still clamp and open the whole review.
- **Type sizes:** panel 13px, meta 12px, section titles 13px, tile values 18px, list rows 13px.
- **Desktop:** the frame is centred at max 1000px; tiles 3-up; charts, lists and review cards 2-up.
- **Selected Market / Explore tile:** standard selected colour, `rgba(255,255,255,.1)` with a 1px `.6` outline.

## Dec 11 — Board grab strip; Funko listing pictures centred (live 1796996480-7ec7)
- JD: a very thin strip with a grab pill along the top of the item board (like the map sheet's handle).
  - `mpGrip()` runs in the same `itemPage` wrapper as `mpGrowL2` and inserts `<button class="bkgrip">` as the board's first child.
  - It shows on phones only (≤760px, where the board slides): 14px strip, 34×4 pill. The board's top padding grows to 20px, and the header (`.bkh`) and drag layer (`.lvgrab`) move down 12px.
  - Dragging the strip moves the page like any drag outside the lists (so the sheet effect runs). A tap slides the board up to dock (`LF.S`), or back to the top if it's already docked (smooth scroll; the sheet's settle leaves end positions alone).
- JD: Funko pictures were off-centre (clipped on the right) in the market component's listing cards. The scaled frame `.rthi` was 200px wide (68px after zoom) in a 50px slot. For Funko boxes it's now 150px wide (= the box), so the box fills the slot, centred.
- Follow-up (live 1796996985-ca62), JD on the Explore list pages (for example All machines): smaller drop-downs and filter chips, and less space between the intro line and the fields.
  - Drop-down labels (`.ssv`) are 12.5px. The real select stays 16px underneath, so iPhones don't zoom on tap.
  - `.agbar.nos select` is 13px, and 36px tall on phones.
  - Filter chips (`.pchips.agdec .pill`) are 12px, 30px tall.
  - On phones: the intro line no longer reserves a second line (`.bhd .lede{min-height:0}`), `.bhd` padding-bottom is 4px, and the search field has a 4px top margin.

## Dec 11 — Explore lists decluttered (1796997647-adc4)
- `exTidy()` (MutationObserver on #app) runs on every page with `.agbar.nos` (pinball/arcade/phones/cars/funko -all). It MOVES the existing controls (ids and handlers unchanged): a `.extool` row (Filters button with count + the aria-label "Sort" select), a `.expanel` holding the other selects + `.pchips.agdec` (hidden by default; open state in `st.exOpen[hash]`), and `.exact` removable chips for set filters + "Clear all" (when 2+).
- Column headings `.aghc` are now plain uppercase text headings; tapping still sorts. The last sort touched wins: `bindCols` stamps `f.cks=f.sort`, `colSort` drops the heading sort if the Sort box changed after. While a heading sort is on, the Sort box label reads e.g. "Year ↑" (`exSortLabel`).

## Dec 11 — L2 board clicks to the dock (1796998385-5815)
- JD: "no matter how hard or soft the user scrolls up, the panel clicks to the top, never over-scrolls or keeps going unless they scroll again".
- While not docked (scrollY < LF.S-1), any vertical-up drag starting inside #app (header or board; not inputs) is run by script: the page follows the finger and is capped at LF.S; nothing carries into the columns or the page below in that gesture (the old page-then-column carry and its physics fling are gone). Release: up velocity > .05 px/ms glides to LF.S, down glides to 0, both ease-out cubic timed to the finger's speed (140–420 ms); slower releases settle (up now docks past 6%, was 20%).
- Once docked, swipes are native as before (columns scroll, pull-to-page).
- Test: tools/check/l2sheet/dock_test.py (hard/soft/long swipes on header and column must end at the dock with peak = dock and column 0; the next swipe scrolls the column). Run with `js` for the script path.

## Dec 11 — tight dock, empty-side notes, test examples (1796999117-44b9)
- Dock: S = board top − header bottom **+ 2** (the board tucks 2px under the header; JD saw a sliver of the receding page between them). The header is also observed by the ResizeObserver.
- MPMSG now has 20 lines each: `item` (both sides empty, help-grow panel), `nobuy` (no wants), `nosell` (nothing for sale), `boxa`/`boxb` (the short line in the first-post box, `.bkwhy`). The panel no longer appends "Know an owner? Send them this page."; each line stands alone and is side-specific.
- An empty side's first-post box sits centred in its column, text centred: `.lvcol:has(.bkfirst):not(:has(.l2p))` (no nested :has, which is invalid CSS).
- Test links: `mpExamples` fills `[data-mpex]` in the pinball page note with the top-ranked machine for each empty state (today: The Addams Family = both empty, Elvira and the Party Monsters = no wants, Theatre of Magic = nothing for sale).

## Dec 11 — A–Z lists don't fold; column headings padded (1796999858-4d63)
- `cgEnhance` now folds only `section.mgrp:not(.azsec)`: A to Z letter sections (makers, brands, etc.) are always open, no Expand all bar; the letter bar does the jumping. Group pages (eras, genres, decades) still fold.
- `.aghead` gets 10px side padding so MACHINE / MAKER / ERA / YEAR line up with the row text.

## Dec 11 — Help-grow panel sits in the empty side (1797000314-1724)
- One side empty: the dotted first-post box is back in the top row of that column; `mpGrowL2` appends the `.bkgrow` panel into the empty column (`.lvcol.ca` / `.lvcol.cb`), where it is centred in the space below the box (column becomes flex, panel `margin:auto 0`). Compact type, stacked buttons.
- Both sides empty: the panel stays below the two columns, as before.

## Dec 11 — change colours, watched/viewed, review and board tidy (1797001623-b514)
- Up/down everywhere is the review board's green/red: `--upc`/`--dnc` (#4ADE80/#FB7185 dark, #55BD7C/#FF92A9 light pre-flip), applied with !important to .hwk, .lch, .figs .lpx, .mpspk, .mpch, #band i.up/dn, .dtsheet, i.wup/wdn. Side colours (buyers yellow, for sale cyan) stay.
- Help-grow panel: only when BOTH sides are empty (one side empty shows just the dotted box). Its buttons, and the empty-market card buttons, are grey (rgba white .08, border .1) in both modes.
- No stars after names on reviews (L2 reviews mode `sm`, openReview meta in L2 and the market page, market page review cards).
- L2 middle divider: `placeGrab` starts it at the board header's bottom line and ends at the columns' bottom (the 12px grip offset removed).
- Market page: thin line under the tabs; cards' border .15; list titles regular weight; Activity order is tiles, charts, gainers/losers, **Most watched / Most viewed** (mpWV: sample counts, watchers ~ reviews, views scale with the period, your own watchlist adds 1), Top 100 moves, Top review last.

## Dec 11 — softer selected outlines (1797002129-c6de)
- All selected states (pills, tabs, chips, segmented buttons, the Market / Explore tiles, dropdown chips, filter button) now outline at rgba(255,255,255,.26) pre-flip: grey in dark, grey in light. One override block at the end of the styles, `:is(...,#zzsel×4)` so it beats every earlier selected rule. Fill and text unchanged.

## Dec 11 — no view line on market pages (1797002467-2e2e)
- `vwMarket` now only counts (vwOn('mk-<slug>')); it no longer inserts the "Viewed …" line under a category market's title (`.vwc.vwm` also hidden). Item pages keep their line.

## Dec 11 — Explore back behaviour, equal dotted boxes (1797003055-860b)
- Back stack: a tap in a market's Market / Explore row (`.brbar`) from the market page (Market tile on) is a normal step (exBase remembers where you were). From an Explore page, a sibling tap replaces the top of the stack (`exSib` consumed in route); tapping Market pops back to it if it's the entry below. Desktop: sibling taps use location.replace, Market tile does history.back() when it came from there. Tested: market → All → By era → By genre → By maker, back → market, back → Collectibles.
- Both sides empty: `bkFirstEq` makes the two dotted boxes the same height (on render, resize, fonts ready); the columns close with a straight line under the boxes (`.lvls` border-bottom), where the middle line ends; the help panel sits below.

## Dec 11 — market page panel is a sheet too (1797003719-9415)
- `lfMeasure` takes the item board (`.book.gbk`) or, if none, the market page panel (`#band.mpband .hotb.mpb`). The receding boxes are the siblings before the anchor (`bk` for the board, `#band` for the market page): crumb, hero with the Market / Explore row and title. Same dock click, settle, shadow and grip (mpGrip also runs in mpMount; panel padding-top 18px with the grip). Once docked, the page scrolls natively through the panel.
- dock_test.py accepts a page (`dock_test.py pinball`) and works with either sheet.

## Dec 11 — Market stats renamed Trends; underline picker (1797006263-e2e9)
- Market page tab `st` is labelled **Trends** (tablist aria-label too).
- The vitals row (`.mpvt`: Most wanted, Hottest, Best deals…) is now text tabs on a hairline: muted text, the chosen one bright and semibold with a 2px bar under it (scales in), faded edges, sideways scroll. Overrides the pill styles in both modes.
- Pending JD's answer: light-mode page grey #D9DAE0 (Apple Music) = pre-flip #24252A; mockups sent (home and Pinball). Not applied yet; if yes, also the bottom bars.

## Dec 11 — Trends bar locked; market groups tidy (1797006698-6869)
- `.mpvt` overflow-y hidden (its underline sat 1px outside and the row could drag vertically); the bar is now inside the row.
- Markets page group cards (`.gpanel`): a line under each group title (`.gname`); market names regular weight live or not; the live dot (`a.cat.on::before`) is the app's green (`--upc`).

## Dec 11 — Trends bar centred (1797007903-6daf)
- `.mptabs+.mppanel>.mpvt` margin-top -10px: the labels sit midway between the tab row's line and the bar's own hairline (20px / 19px).

## Dec 11 — Trends bar more room (1797009103-83cc)
- `.mpvt .pill` min-height 46px (still centred: 25 / 24 px); caption under it 12px above and below.

## Dec 11 — Views tile, centred tabs, Top 100 facts (1797010632-5090)
- Activity tiles: the Market index tile is hidden (`hide:1`, still used by the big chart, found by key); a **Views** tile leads (sample opens of the market and its machines, own seed `mpview…` so other numbers don't move). mpAct finds ix/bu/se by key now.
- Market page tab row: full panel width (`max-width:none`), centred; desktop pills fixed width (min 128px).
- Top 100 on desktop: a facts line under each title (`.mpx`): era · theme · players · designer · number made · N want · N for sale (items carry `ex`). Hidden on phones.
- Reviews tab caption: "What collectors are saying across the markets, newest first. Tap a review to read all of it."

## Dec 11 — market page on every market (1797011550-3407)
- MPCFG now has retro, modern, arcade, phones, funko, pokemon, mtg, cars and one `fx-<key>` per FXT Funko line, built with `mpI(k,t,sub,f,r,M,th,ex)`. Each reuses the market's own band (gameBand, arcBand, phnBand, fkBand, pkmnBand, mtgBand, fxBand); cars has no band builder, so `mpBandOf(items)` makes rows from items. `pool:false` (funko, pokemon, mtg, fx) keeps same-named items apart in Top 100.
- Views: viewGames, viewFunko, viewFx, viewArcade, viewPhones, viewPokemon, viewMtg call `mpMount(key)` instead of mountBand (the listings/reviews toggle before #band is gone); viewCars got a `#band` after the hero. mpMount adds the page-note preview switch + empty-state links to any market's last `.note`.
- Not moved (different kinds of board): jobs (Looking for work / Hiring) and the AggreGator multi-market board still use mountBand. Games lost the old Consoles / Accessories / Baskets scopes on the market page (hardware is still under Explore).
- Activity tile notes use the market's own noun (C.n2).
- Test: tools/check/l2sheet/mp_all_markets.py loads each market page, all four tabs, the first Top 100 link.

## Dec 11 — quiet deal buttons in chat, steady bell (1797012008-c56c)
- Chat deal proposal: only the newest open proposal (`lastDp`) shows actions; earlier ones are plain messages. Actions are a 28px green-tinted "✓ Confirm $X" pill (--upc) and a text "Not yet" (`.dok` / `.dno`).
- Red bell (`.abell`): glyph is a centred block and no longer swings (bellRing off); the soft pulse ring stays.
- Test seed for a chat with two proposals: tools/check/l2sheet/seed_deal_chat.js (pass as the harness init script).

## Dec 11 — first-post buttons open the ticket in place (1797012385-6d31)
- `mpCtx(h)` builds an item's post context from its address (pm, g, arc, phone, pkmn, mtgc, fk, fxi, car) with the existing itemCtx / arcCtx / pnCtx / pkmnCtx / mtgCtx / fkCtx / fxCtx / carCtx. `mpPostHere(h,side,fallback)` opens `openPost` right there; if no context, falls back to the old route + autoPost.
- Used by `[data-hpost]` ("Be first to sell" / "Post a want") on the market page Trends lists and on the old market component (aggregator).

## Dec 11 — logo heroes on phones, market pictures, grey underbar (1797013112-54c1)
- Profile tabs (`.pnav a.on`): grey underbar (`--smoke`), icon in bone.
- Phones: Home (`.hmtop`, new `.hmmark` = a copy of the header's ckmark) and Markets hub (`.hubhd.hasmark`, hubmark now shown on phones) put the title (34–42px) beside the cobra mark (104–128px); ledes 15px. Desktop unchanged (`.hmmark` hidden there).
- Market main pages on phones: the market picture (`.heroart`, was hidden) sits beside the title, 112×96, text size unchanged (the hero's first div is display:contents, grid of title | picture, Explore row and lede full width).
- Screens: tools/check/l2sheet/hero_shots.py welcome,m-items,pinball…

## Dec 11 — drawn scenes for every market (1797014035-6af6)
- New SVG scenes in the pinSvg / tvScene kit (DEFS gradients, gold/jade order book via `obook(x,y,w,h,n)`, glow + floor shadow `SCGLOW`): `arcScene` (upright cabinet), `phoneScene` (smartphone + flip phone), `figScene` (big-headed vinyl figure in a window box; Funko and every FXT line), `cardScene('pokemon'|'mtg')` (raw card + graded slab, light vs dark frames), `carScene` (coupe + price sign). Generic objects only: no products, characters, logos or real card frames.
- Heroes for arcade, phones, funko, fx, pokemon, mtg and cars now use them (were catalog objects, arcade was a stock photo). Light mode inverts them with the page; the figure's face/hair/body use classes (`.fgh/.fge/.fgw/.fgr/.fgb/.fga`) with pre-flip light values so it keeps a light face in both modes.
- Desktop market heroes: the Market / Explore row runs full width; title + lede left, scene right (250px tall). Needed `.heroart.heroart.heroart.heroart` to beat an older 7-class rule.

## Dec 11 — standard sizes pass (1797015223-c4cf)
- STANDARD SIZES block at the end of the styles: every action button (.pbtn except .sm/.icob/chat .dok/.dno, .pgo, .hmbtn, .btn, .bkbtn, .clfbtn, .slall, .bsc, .cmo, .addph, sheet-footer .fclear) is 38px, 13px/600 Inter, pill ends, at every width. `:is(...,#zzstd×3)` so it beats the older rules. The Map pill and chips/steppers/icon buttons keep their sizes.
- Regular weight for listed content: search and Explore rows (`.aglist>a>b`), maker/brand/series tiles (`.mkcard b`), set tiles (`.stile b`), group contents (`section.mgrp` rows, `.erad`, console cards). Section/group headers stay bold.
- Pop-ups: sheet titles 18px, join lead 14px, option cards 14.5/12.5px with less padding, item title 15px, close 32px; footer Cancel is a bordered standard button beside the main one.
- "AggreGator" is "Aggregator" everywhere; the alligator icon is replaced by a merge icon (`svg.aggic`: three lines joining into one arrow).
- Audits: tools/check/l2sheet/button_audit.py (all buttons on ~25 routes + a deal) and sheet_audit.py (pop-up text/buttons).

## Board footer always shown (1797015979-03a8)
- itemPage: `p.lvmore` now renders on every L2 board (was only n>7), so short and empty boards close with the same line and counts ("0 wants, 1 offer"; singular/plural handled).
- mpGrowL2: help panel only when both sides are visibly empty (`.l2p` basket listings count); it now goes after `.lvmore`.

## Bell centred, back stack never bounces (1797017022-4fef)
- Bell in the Messages group header: `.thg summary svg{margin-left:auto}` (the chevron rule) also hit the bell glyph and pushed it right; now `margin:0` on every `.abell svg`.
- Chat's Back arrow and archive-in-chat used `NAV.h='messages'` (a new step), so edge-swipe went back into the chat. New `backTo(h)`: real step back when h is the page before, else swaps the current page.
- route(): landing on the page just before (crumb, tab, link) pops the stack instead of pushing, so A↔B hops never ping-pong.
- Member page Back was `javascript:history.back()` (dead on phones, history is replaced): now `[data-goback]`, handled by goBack / history.back.
- Test: tools/check/l2sheet/swipe_test.py (taps real links, pulls from the left edge, prints the hashes).

## Card header strips, steadier back pull (1797017992-8f25)
- Market cards (Activity + Trends): `#band .mpcard>h3.mph2:first-child` sits on a soft strip (white .05 pre-flip, hairline .10 under it, edge to edge). JD picked option B from a side-by-side mock.
- Back pull flicker on Messages: the underlay is now built hidden right after an edge touch lands (setTimeout 0), so it's already there when the page starts moving; dropped if the touch turns out vertical or a tap. Animations are off in `.ckunder` and paused on the whole screen during `body.ckback` (the pulsing bell sat right at the seam).

## Market lists, review pop-up, Funko names (1797018824-d346)
- Market page lists (`#band.mpband`): row gap 4px; `.hti` align-self:end + `.hwk` align-self:start so byline and "31 new ▲" sit together under the title; "Be first" b 10.5px / small 9.5px.
- Dock room moved from `.hlist` padding to `.mppanel` padding-bottom (dock + 16px): "Show 25 more" now follows the list, centred (fit-content), and Top review clears the Join dock.
- Review pop-up (`.rvsheet`): quote 14.5px/1.45, name 14px, meta 12px, item 12.5px.
- data/funko.json, funko_more.json: HTML entities decoded (774 `&amp;`, 3 were double-escaped), so titles read "Hat & ..." not "Hat &amp;".
- Be first to sell already opens the ticket in place on every market (checked with real taps); JD's screenshot predated the publish.

## Maker cards (1797019653-add2)
- `.mkcard` (Makers, Brands, Makes, Publishers, Series, Designers on every market): name semibold again (removed `.mkgrid>a.mkcard>b` from the weight-400 list; new #zzmk rule), gap 2px, padding 9/10px, chips 6px below the byline.
- Logo row-lines mock sent (logo_row_lines.png: white / black title + white body / black / grey). Awaiting JD's pick; suggested white lines in dark, black in light.

## Sort label, chat name link, sticky hover (1797020177-6534)
- colHead(): first heading wrapped in `.aghw` with a "Sort:" label (`.aghl`), so it lines up with the rows' text; nth-child selectors unchanged.
- Chat room header: avatar + name are one link (`.rmwhol`) to `#u-<uslug>`.
- Profile tab row showed two highlighted tabs on iPhone: sticky :hover on the tab that re-centred under the finger. `@media (hover:none)` now clears hover backgrounds on .pnav/.mtabs/.ptabs/.stabs/nav links.
- Logo row-lines mock v2 sent (title lines shortened to 6.5 units). Still awaiting JD's pick.

## Logo row lines (1797020509-864b)
- JD picked D (grey) for dark and A (white) for light. Each of the logo's 10 market rows gets a short title line (6.5 wide, 1.45 tall, opacity .93) and a body line (14.5 wide, .95 tall, opacity .58), starting at x 7.4 (left rows) / 40.4 (right rows), inside the row's rotate group so they tilt with it and sit under the snake's front coil.
- Colour `--lgln`: #AEB6BF dark, #000000 light (pre-flip, shows white). The header/home/hub copies are cloned from the one source SVG, so all carry it.

## Home hero (1797021110-d2b5)
- `.hmlede` 14px/1.5 on phones (was 15), 16.5px on desktop (was 18); equal space above and below it (20px phone, 24px desktop; `.hmtop` margin-bottom 0).
- Sample board `.hmbook` zoom .94 (463 → 418px tall on phone).

## Add your review dock (1797021562-30af)
- `.joinrow.rt`: title in var(--cobra) at 800, + circle filled var(--cobra) with a dark plus. Market "Join this market" dock unchanged.

## Add your review, light mode (1797021969-3d3d)
- Light mode: `#app .joinrow.rt` background pre-flip #3D2D08 (shows as a warm marigold tint) with a gold hairline on top (pre-flip #8A5F0E). Dark mode unchanged.

## Profile tabs are one stop (1797022379-5042)
- `isProf(h)` = #me or #me-<sec>. route(): moving from one profile page to another replaces the stack top, so the edge pull goes back to the page before the profile. Desktop: clicks in `.pnav` between profile pages use location.replace, so browser Back does the same.
- swipe_test.py now has two profile-tab flows.

## Condition dropdown under the board (1797022849-c91e)
- Item page Condition / Edition / Decade dropdowns (`.chipdd`) opened, but `.gp.pills.lfx` has a transform (it moves with the board sheet), so the menu was trapped in a layer under the board. Now `:is(.gp,.ctlrow):has(.chipddb[aria-expanded=true])` gets position:relative z-index 60, and the menu is solid (`background:var(--pg)`), since its glass blur doesn't reach through that layer.
- Checked: Donkey Kong Bananza (#g-switch2-86), Street Fighter II Turbo, Ford Mustang (2 dropdowns), light and dark; choosing an option still takes.

## Market panel pins; scroll lock behind sheets (1797023778-2e4e)
- Market page panel (`#band.mpband .hotb.mpb`, phones): lfMeasure adds `.mppin` and `--mpcut` (header bottom - 2 + whatever follows the panel), so the panel is `100dvh - --mpcut` tall and the page ends exactly at the dock (max scroll = S). Its `.mppanel` scrolls inside; the tabs and grip stay put. Pulling down at the top of the content chains to the page and lowers the panel.
- Anything after #band (Pinball's data-sources note) is cloned to the end of `.mppanel` as `.mpnotec` on phones (original `.mpnoteh` hidden); buttons in the copy press the original's. Desktop unchanged.
- Scroll lock: while any `.modal:not([hidden])`, `.shov`, `.dsbg`, `.celebg`, `.zbox` or the phone drawer is open, vertical touchmove / wheel is cancelled unless it lands in a list inside that panel that still has room that way. Sideways drags, range inputs and the map are left alone.
- Test note: when dragging in tests, start above y≈690 on phones; the Join dock sits at the bottom and isn't scrollable.

## Join market, Find markets to join (1797024257-6ceb)
- Every market page (hubs, fx-* lines, jobs-*, cat-*, member boards) gets a Join market / Joined pill under its h1 (`addJoinBtn` on ck:routed; `mkSlugOf` reverses LIVE). It toggles `st.interests` like My markets; for Cars it covers both car categories. Item pages don't get it.
- My markets (#me-favorites): text now says joined markets show in the Choose a market drop-down and the side menu; "Browse by market" card removed; new "Find markets to join" button opens `openMarketFinder()`: #intm sheet (90% tall), a section row (TABS) that jumps the list and follows the scroll, every market with Join/Joined (196 rows), names link to the market. Closing re-renders the page so the chips update.

## Market list titles (1797024559-6def)
- `#band.mpband .mppanel .hrow .hti>b`: 13px on phones (was 14), 14.5px on desktop (was 15.5). Covers Top 100 and every Trends list on all markets.

## Market list rows centred (1797025007-5e87)
- Phones, `#band.mpband .hlist>.hrow`: grid areas "rk . a b" / "rk ti a b" / "rk wk a b" / "rk . a b" with rows 1fr auto auto 1fr, so the title + byline (+ "24 new ▲" line on Trends) sit together, centred top to bottom. Equal space above and below (6px Trends, 11px Top 100). Desktop rows unchanged (one line).

## Filtered Top 100, Trends locked (1797026303-b7dc)
- mpTop: a filter ranks its own field, capped at 100, numbered 1–100 among them, with a heading ("Top 100 Stern machines", "Top 100 1980s games") and hint ("161 Stern machines ranked, top 100 shown"). Week-on-week ▲/▼ arrows only show unfiltered (they're for the whole market's ranking).
- Pinball rank pool: every machine (was pr ≥ 2000 or famous), 4,840 ranked. Ranking weight `x.w` (famous or pr ≥ 2000 or 1990+ = 1, 1975+ = .75, 1960+ = .45, older = .25) scales n in mpScore, so 1930s woodrails don't jump modern machines but still rank under a 1930s filter. Review counts shown are unchanged.
- Trends: pinned `.mppanel` overflow-x hidden (the tab bar made it 2px wide, so it slid sideways); `.mpvt` overscroll-behavior-x contain.

## Markets page panel; deal next step (1797026964-f351)
- Markets / home pages (isTop) on phones: `hubPanel()` (on ck:routed and at the start of lfMeasure) wraps the section tabs (`.w>.shw`), the Aggregator / Start a market row and the lists into `.hubpanel` (grab bar + tabs, lists in `.hubpbody`). lfMeasure takes it as a sheet (anc = the panel), so it slides over the hero, pins (`.mppin`, --mpcut) with the tabs in place, and the lists scroll inside. `main:has(>.hubpanel)` bottom padding 14px (was 110) so the pinned panel reaches the tab bar. Desktop: the wrapper is display:contents.
- Deal page: each step's main action (`.admact>[data-ds]` except cancel / problem) is filled var(--cobra), 46px, 700, full width with a soft pulse (off for reduced motion); Message <name> sits beside it at the same height.

## Markets drag bar removed; housekeeping (1797030193-4390)
- The Markets page pull-up panel (hubPanel, .hubpanel CSS, lfMeasure hooks, tab-row border) is gone entirely, at JD's request. The deal-step button styling from the same commit stays.
- Housekeeping, checked against 215 baseline screenshots (phone dark, phone light, desktop; 38 pages, tabs, finder, review pop-up, condition menu): no visual change. index.html 1,882 KB → 1,801 KB (CSS 644 → 587 KB, JS 1,170 → 1,148 KB).
  - CSS: 365 rules and 401 selector parts for classes that appear nowhere; 738 declarations always overridden by the same selector later in the same context; 7 duplicate rules; 157 rules and 20 @media blocks left empty; 4 dead :is() entries; 6 unused custom properties (--snake, --tongue, --cobra-dim, --kind-dim, --ad, --glass).
  - JS: 36 declarations nothing used (old band builders, openInterests, pinArt, openTabSettings, glyph tables, MKHUES/hslHex…); unreachable code after returns (old favourites menu in openFav, mkDefault); the two itemPage wrappers merged into one hook.
  - Header: the always-hidden Markets menu (#mk/#mkm), Watchlist star (#fav/#favm, updFav, openFav), header search (#sf/#q) and Messages bubble (#msgb) removed with their handlers, route toggles and CSS.
- tools/check/housekeeping/: csstool.py (CSS passes: dead, isargs, dupes, over, empty; keeps leaflet-* and runtime-built names), jsdead.js + jsprune.py (unused declarations, repeat until none), jsunreach.js, jsdup.js, shoot.py + cmp.py (visual regression; the pulsing bell is masked). Paths inside point at /home/claude; adjust if moved.

## Market page hero and panel width (1797030918-4e32)
- Desktop/tablet (min-width 761): `#band.mpband .hotb.mpb` max-width none, no side margins, so the panel spans the page content (menu icon to avatar, 74–1206 at 1280).
- `.w.hero` with a picture and Join: grid rows auto 1fr auto auto auto 1fr; h1 row 3, `.lede` row 4 (max-width none, so it runs to the picture), `.mjrow` row 5 right-aligned under the text with 14px above; `.heroart` rows 2–7. Title, text and Join stay together, centred beside the picture. Phones unchanged.

## 1797087564-f4e8: Back keeps your place inside market lists
- `INNER` ('#band .mppanel,.book .lvcol') is the list of panels that scroll on their own. `snapPut` stores their scrollTop as `iv`. Both are also in `SCRL`, so the swipe preview shows the same spot.
- `restoreInner(h)` runs on back navigation, from route's `backY` branch. It puts each panel back to its saved spot and keeps re-applying it for about 1.8 s while the panels redraw. It stops as soon as you touch, scroll the wheel or press a key. SNAP keys have no '#'.
- Test: /tmp/bk.py (market → tab → dock → scroll panel → tap a card that is on screen → edge swipe). The inner scroll now matches on funko/st, pinball/act and games/top; before this change it was 0.
- Test note: tapping a link with Playwright's locator.tap() scrolls it into view first, which resets the panel scroll. Tap screen coordinates instead.

## 1797089111-271d: Back returns to exactly how you left it; filter menus sorted A–Z
- Top 100 filter menus (makers, eras, decades, brands…) are sorted A–Z, with numbers in numeric order, in `mpTop`.
- **No flash on the way back.**
  - `addJoinBtn` now runs (awaited) inside `route` before the page scrolls. Before, it ran from a setTimeout after ck:routed, which added 54px after the dock was measured, so the page landed at 339 and slid to 393.
  - The edge pull's `clean` calls `settleNow(sn,want)`. In one frame it pins the panel at once (`lfMeasure`, skipping the 80ms wait), scrolls (with `lfApply`), and restores the SCRL rows and INNER lists.
  - Result: the first frame shows the page as it was (tools/check/l2sheet/back_frames.py).
- **In-page stops.**
  - `ckStop({run,after})` (phones) saves the page as it is under 'page~n' (SNAP plus `STOPS`) and adds it to the back stack.
  - `goBack` checks for a stop first. If the stop is on the current page, it runs `run` and then fires 'ck:local', which the edge pull's clean also listens for; then `after`. If the stop is on another page, it goes there and then runs the stop.
  - Used by the Activity chart pop-up buttons ("See the most for sale" and others): `go(t,k)` makes a stop, so Back returns to Activity with that chart pop-up open again.
  - Test: tools/check/l2sheet/back_stop.py.
- SNAP keeps 8 pages now (was 6).

## 1797091586-c7e4: Trades, one buy button, series console picker, bold system cards
- **System cards.** On the By maker and By console pages (`.ccard`), the year and system name are now weight 700. They were taken out of the "list items are regular weight" rule.
- **Series pages.** `viewFranchise` has a `.syspick` row of consoles, in the order the series reached them, each with its count. The choice is held in `st.frSys`, keyed per series.
- **Listing buttons.**
  - Message, then Offer a trade (`.pa.tr`, `data-pa=trade`, `TRADE_I` icon), then Request to buy (at $X when priced) or "I have one, offer to sell". Bid for it is gone.
  - Phone: Message and Offer a trade sit side by side; the dock is one full-width button.
  - The Request to buy sheet shows the asking price and lets you edit it (open price: empty, placeholder 0). Sending at the asking price is a buy; any other price is sent as an offer.
  - Green and red buttons have `border-color:transparent`, which fixes the white strip in light mode.
  - The light-mode dock button had gone page-grey and was invisible; it now keeps its colour.
- **Renamed.** Open to price / Open to offers is now "Open to price or trade" on both sides (`OPEN_TXT`). Old saved posts are rewritten when loaded.
- **Trades (the TRADES block, before reqState).**
  - Storage: `st.trades` via `TRS()`, saved as ck-trades. Each trade is kept from my side: `give`, `get`, and `cash` (above 0 means I add it). Statuses: pending, counter, accepted, deal, declined, withdrawn. `trTurn` says whose move it is.
  - Builder (`openTrade`/`trBuilder`, draft in `st.trDraft`): You get and You give sides; From your baskets (`trPickBaskets`: single items or whole baskets); Find an item (`trFindItem`, which reuses the basket add flow through a temporary coll with `onAdd`; `openAddStage` calls `coll.onAdd`, and suggestions are off); on a want, Ask for something of theirs (`trTheirs`, picked from COMMC refs); a cash segment with stepper; a give-vs-get meter; an "Even it out" link.
  - Replies (`trAnswer`): the other side accepts when the gap is within 3%, counters with cash when it is within 30%, and declines otherwise.
  - Incoming (`trSeed`): one offer per listing of yours for sale, made on ck:routed for me-, messages, trade- and home.
  - Trade page `#trade-<id>` (`viewTrade`): totals, meter, actions by status and direction (accept, counter via `trCounter`, decline, change, withdraw, confirm, accept the counter), a carousel for each side (scroll-snap, arrows, dots), the note and a history.
  - Chat: `trBubble` inside messages that have `m.trade`. `needsAction` returns 'trade'.
  - Deals: a "Trade offers" card (`trRow`) and a "Trades" card for deals with role 'trade'. The deal page has trade copy (Swapped instead of Paid, a Value line, a link to the trade).
- Tests: tools/check/trade/trade_flow.py [light] [desktop] and trade_more.py (Find an item, withdraw, series picker).

## 1797093519-1a62: pull down at the top of a docked list lowers the panel; softer dropdown labels
- **Pulling the docked panel back down.** The dock's touchstart now also runs while docked (scrollY within 1px of LF.S; if the page is scrolled past the dock it does nothing).
  - `lfScroller` finds the list under the finger. If that list is scrolled, the list scrolls natively. If it is at its top (or there is no list), a downward pull moves the page and the panel comes down.
  - On release: a short tug (under 48px, no flick) springs back to docked; otherwise the usual glide/settle.
  - This replaces the iOS stretch of the panel's list away from its top.
  - No refresh. If markets ever get live data, a refresh could take the first pull.
- **Labels.** The label inside the item-page dropdowns (Condition, Decade, Era, Mileage…) is weight 400 at 72% opacity, so it reads as a label, not a button.
- Test: tools/check/l2sheet/pull_down.py

## 1797094418-33e2: the listing's bottom button
- The `.ppdock>.btn` button is one line of text: 44px tall, 12px corners like Message / Offer a trade above it, with the bold action and the lighter price on the same baseline (block plus line-height, not flex).
- It needs the `:is(...,#zzstd×4)` selector to beat the global button standard (38px, 19px radius, #zzstd×3).

## 1797106889-76d0: basket pieces are listings; the request sheet holds still
- **Request to buy sheet.** Typing a price no longer redraws the sheet. `upd()` updates the note under the price (`#ctpn`, one line, always present), the send button and, until you edit the message yourself (`f.msgEd`), the message (`buyMsg`: at your price / would you take $X / what would you take). The steppers update in place too.
- **Basket pieces are listings** (JD: "the basket items aren't items from markets, they are listings"):
  - Every live piece of a basket on the market (sale, or a posted want basket) is a listing at a stable key, `bkPKey(c,k)` = `bk<basketid>x<k>`. `bkBuildIdx` (cached as `bkIdxP()`, cleared by `saveColls`) builds `st.bkIdx` and registers POSTREG entries with `bkPostEntry` (`bk` holds id, name, owner, whole, ask, total, n, want, key). `viewPost` resolves `bk` keys on a fresh load.
  - Piece price: whole-only gives none; a have basket gives the single-piece price (`x.ask`); a want basket gives its share of the bid.
  - Listing page: a "Part of basket" card (`.ppbk2`, cyan, or marigold for wants) with the name, item count, whole price, rule and "See the basket ›".
    - Whole-only pieces show the basket's price ("The whole basket of 13"), and their main buttons ("Buy the whole basket" / "Offer the whole lot", top and dock) open the basket.
    - Your own pieces show "Manage it in your basket".
    - Pieces with no seller photo show one catalogue drawing, captioned as such.
  - Basket page: a listed piece's picture and title open its listing. Other people's pieces show "See the listing ›" in place of Ask about this piece; yours get a Listing button among Photos / Sold it / Remove. Private and showcase baskets are unchanged (catalogue items with a details sheet).
  - Item boards: want-basket pieces now show on the wants side too. The row's Listing opens the piece's stable listing. Whole-only rows have no made-up price. The tag text is "Part of basket: Name".
  - Aggregator: basket pieces are rows tagged `.bkpart` "Part of basket", up to 4 a basket (`bkAggRows`; `regPost` honours `x.pkey`).
  - My listings (#me-posts): an "In your baskets" card lists your pieces, each with its basket.
- Fixed: hardware drawings in basket item cards ran over the title (`.clit .clart` now clips).
- Test: tools/check/baskets/pieces.py [light] [desktop]

## 1797108496-3c1b: private (staged) listings; scroll smoothness on phones
- **Private listings.** The things in your own private baskets and showcases are listings too, private to you. `bkBuildIdx` now includes your have baskets of any visibility; entries off the market carry `priv` (`bk.staged`, `bk.priv`, `bk.vis`, `bk.k`).
  - Their price is the item's own (`mi.ask`, else fair value).
  - Their listing page reads "Private listing / Your price when it goes public" with a Make it public button.
  - My listings has a "Private listings" card (lock icon, basket name, Make public).
  - The basket page shows "Private listing ›" plus Make public / Make private on each of your pieces. Trades already offer them (From your baskets).
  - `bkPubSheet` (one delegated button, `data-pubkey`): set a price, then the item is public (`mi.pub=true`, `mi.ask`). It shows on its item board and in the Aggregator, still part of its basket. Tap again to make it private.
  - Public lists (`bkListings`, `bkAggRows`) skip private entries.
- **Scroll smoothness** (profiled with tools/check/l2sheet/scroll_perf.py: 60fps steady even at 4x CPU slowdown in Chrome; the iPhone-specific costs were):
  - Phone header was live glass (backdrop blur over the moving page and panel), re-blurred every frame. It is now solid `var(--pg)` on phones, which looks the same as before apart from the faint smudges. `.totop` is solid too.
  - The scroll lock looked up open overlays with a whole-page query on every touchmove (a non-passive listener, so iOS waited on it). Now it looks once per touch (`O` at touchstart).
  - The boxes that shrink and fade while a board or market panel docks get `.lfel` (will-change transform/opacity) while the dock is on, so their art isn't repainted every frame.
  - `#band .mppanel` and `.book .lvcol` have `overscroll-behavior:contain` on phones.
- pull_down.py: the short tug is now slow (14 steps), because bunched CDP events read as a flick (which is meant to open the panel).
- Test: tools/check/baskets/private.py

## 1797113250-0cb9 — Browse menu stacking, card photo, square dock bar, map labels
- LF dock boxes get `.lfel` (will-change) only while moving (`LF.mv` in lfApply); an open `.menu` lifts its `.lfx/.lfel` box to z-index 40 so Browse sits over the price row.
- Card art (`.tcob`) in a listing photo keeps its 63:88 shape, centred (no tall black column).
- Phone listing dock: Request to buy / Sell is an edge-to-edge square 48px bar (no padding, no rounding).
- Item map filters read All / Wants / Sellers; subtitle "Wants and sellers near you".

## 1797115450-0dde — the deal layer in a chat
- Texts are plain bubbles. Offers, counters, deal proposals, trades and deals render as event cards (`.evt`: icon, uppercase label, one sentence, status tag; "Your move" tag flashes the card below). No buttons in the history.
- `flowOf(th)` → one place for what to do next, `flowHTML` renders it between `#msgs` and `#compose`: `.flow.now` (marigold "Your move" card with the action buttons; keeps the old data-acc / data-cnt / data-dec / data-cdeal / data-ndeal handlers, adds data-trx="action:tradeId"), `.flow.slim` for wait / none / deal / done.
- Deal button in the composer only once a deal is open; it opens the deal. "How deals work" sheet replaced by `flowSheet` (trade or price steps, "You are here").
- `#msgs` height subtracts `--flh` (flow card height). Per-message "You, 5m ago" replaced by time lines after 1h gaps; swipe left reveals each time (`.mts`, mine slide, theirs' times slide in).
- Swipe-back flicker: no backdrop-filter on `.thpane` or bubbles.
- Tests: tools/check/chat/flow_shots.py [light] [desktop], flow_actions.py.

## 1797116367-4140 — one ticket for cash or trade
- `kindSw(cur,want)` switch ("Buy/Sell for cash" | "Offer a trade") at the top of the request sheet (`openContact`, when the listing is in POSTREG) and the trade builder (not when editing). Switching keeps the original mode via `D.o.pm` / `D.o.fc`.
- Phones: the in-page Offer a trade button is hidden; the bottom dock is the one button ("$X asking · or trade", want side "Cash or trade"). Desktop keeps both buttons.
- Chat "No offer yet" line has one button now (Make an offer); trade is in its switch.
- trade_flow.py on phones goes dock → switch. Remember to export CKROOT before running tests (otherwise an old build is served).

## 1797117078-0028 — the guidance box owns the workflow (JD rule)
- RULE (JD, Dec 12): the message list shows only what the two people wrote (text/photos). No event cards, no system lines. Everything workflow (offers, counters, trades, deal steps, baskets) lives in the guidance box.
- Guidance box (`flowOf` + `flowHTML(F,th)`, class `flow f-<k>`): same look at every step — progress line (Offer · Agree · Handoff · Paid/Swapped · Done), eyebrow (Your move / Waiting on X / Next step / Done) + what it is, title, sentence, buttons, History (`flowHist`: every offer, counter, trade change and deal step with date and time; `st.flHist`), ? (flowSheet).
- Deal steps right from chat: data-fds="meet" / "pay"; rating opens the deal page. Composer Deal button removed.
- Deal page: the five step boxes sit inside the How deals work box (`.dhowbox`).

## 1797117658-eb7c — ticket switch colours and in-place swap
- `.kindsw` is a sliding pill (`::before`, `data-on`): buy green (--upc), sell red (--dnc, `.wside`), trade --cobra (have side) / --kind (want side). Send buttons match (solid green / red / trade colour).
- `kindSwap(box,go,to)`: renders the other sheet, keeps the switch where it was then slides it, animates the panel height from old to new, fades the body in (`.kswapin`). openTrade now returns trBuilder's promise.
- Price field also listens to change / keyup.
- Test: tools/check/trade/ticket_switch.py [light].

## 1797128727-07f1 — cash/trade panel steady
- Sheets with `.kindsw` are flex columns of one fixed height (phones 92dvh, desktop min(86vh,800px)); footer pinned with margin-top:auto; grabber `::before` flex:none (it was collapsing to 0 in the trade sheet, shifting the header 5px).
- Buy/sell sheets redefine --cobra as green/red, so the switch's trade side uses `--ckm` (fixed marigold, light #EF9753). Each side keeps its colour picked or not.

## 1797129913-7b53 — muted deal colours; lighter market picker
- `--mbuy / --msell / --mtrd / --mwant` = the deal colour mixed 55% with --pg (dark); light mode mixes 62% toward white before the flip so it lands deeper. Used on the ticket switch pill, the send buttons, the listing dock button and the desktop listing buttons. Text #0B0A08.
- Market picker (`.mkpm`): section labels 700 10.5px; market names, categories and footer links regular 13.5 / 11.5 / 12.5px.
- Test: tools/check/trade/muted_colours.py [light].

## 1797131270-6017 — guidance box folds; calmer trade panel
- Guidance box header (`.flhd`, data-fltog) = progress line + summary (lead + title) + chevron; body (`.flbody`) = what it is, History, ?, sentence, buttons, history list. Folded by default, choice remembered (`ck-flopen`). Chat tests set ck-flopen=1 to reach the buttons (flow_shots.py takes `open`).
- Trade builder: You get / You give borders neutral (--gline); balance bar neutral track, --mtrd fill.
- Listing Message button 34px. Market hero (phones): title aligned to the bottom of its grid row, Join button 6px margin → 16px gaps above and below (tools/check/hero_gap.py).

## 1797138535-6aeb — phone chat layout (JD's four sections)
- Phones: `.w.inroom` is a flex column sized by `--roomh` (tab bar top minus the room's top, set in viewMessages and on resize); body and #app bottom padding off in a room, so the page does not scroll.
- Header: crumb = back, Messages / their name (link to #u-…) + stars (`.crwho`, `.crst`); `.rmline` = item title bold 14.5px + "· listing, price" on one line. `.roomhd` hidden on phones (still used on desktop).
- Pane edge to edge (inbox bleeds the 16px), order: #msgs (flex 1), #compose, guidance `.flow`; quick replies hidden on phones.
- Guidance box (all widths): never folds; step bar, row (dot, lead, title, History, ?), sentence clamped to 2 lines, 30px buttons in muted deal colours. History opens `flowHistSheet`. Sentences shortened to fit.
- Test: tools/check/chat/room_layout.py.

## 1797138947-9980
- Phone chat card keeps its 16px inset, border and rounded corners (no edge-to-edge bleed), 8px above the tab bar.

## 1797139235-f47e
- Dark mode guidance box: raised neutral panel (--pg 90% + white) with a marigold top edge; the see-through marigold wash over navy read as muddy olive. Light mode keeps the cream wash.

## 1797140085-78f7
- All `.pa.a` / `.pa.b` action buttons (not .ghost) use the muted fills --mbuy / --msell with dark text (member Follow / Message, basket and set buttons, listing buy/sell). tools/check/bright_buttons.py sweeps pages for any button still in bright green or red (only Cancel deal, a danger outline, left as is).

## 1797140487-c3d3 — keyboard bug in phone chat
- Cause: message box was 15px, so iOS zoomed the page in on focus and the room was re-measured mid-keyboard. Now: viewport maximum-scale=1, message box 16px on phones.
- Room height = calc(100dvh - (room top + tab bar height)), measured once at render (not while typing); resize only re-measures on width change; page scrolled back to top when the keyboard closes (focusout / visualViewport). Test: tools/check/chat/keyboard.py.

## 1797173515-4615 — who buys, who sells (JD, Dec 13)
- Role: `B` (you are buying) = about.mine ? side==='want' : side!=='want'. `about.mine` set on threads about your own listing (trSeed via trThread {mine:1}). Cross-match threads use side 'offer' (buying) / 'want' (selling).
- Guidance titles: "Dana counters: you buy at $27", "Dana agreed: you sell at $26", "Offer to buy at $180 sent", "Buying from Ana for $150", "You're buying from Sam"; sentences say "you're buying/selling it for $X"; buttons "Buy for $27", "Confirm: sell for $26", "Make an offer to buy". Title wraps to 2 lines rather than being cut. History lines say will sell / will buy.
- Inbox rows: "Buying · item" / "Selling · item".
- Deal page: the step's action card (rating, arrange, paid) sits right under "Your turn"; How deals work is folded (closed) under the step boxes.

## 1797174781-5ebf — finished deals say so
- Deal page header: "✓ Deal done · You bought / You sold / You traded" in green (canceled: "Purchase/Sale/Trade canceled"); all five step boxes ticked once done. Chat guidance (done): "You rated Kim 4 of 5", Open the deal as a normal button. Test: tools/check/chat/deal_done.py.

## 1797175869-74ed
- Deal page Done card has an X (data-dhide): sets d.doneHid, card stays gone. Open question to JD: cap counteroffers (proposed 3 counters each, last one marked final, 48h expiry).

## 1797176671-f013 — counter cap, expiry, keeping guidance and chat in step
- Negotiation rounds count from the last fresh start (`m.reset`: withdraw, decline, not yet, their decline, deal canceled; `markReset`). Three counters each: their 3rd counter is `final` (Accept / Decline only); after your 3rd counter the Counter button goes and their answer is yes or no (`simReply`, shared by the ticket and "make it official").
- Offers lapse after 48h (`OFFER_TTL`); guidance shows time left ("Counteroffer · 2 days left.") and "Offer expired" afterwards. Their decline shows "Offer declined".
- Mismatch recovery: `chatPrice(M,since)` finds the last price named in the texts after the offer on the table ("$25", "do 25", "how about 21"…). If it differs: "You said $21 in the chat, but the offer is $27. Make it official?" + data-mism (sends it as your offer). In a deal (before paid): "The chat says $140, but the deal is $150…" + data-chg (asks them) → their yes (`m.chg`) → Confirm (data-chgok, logs the change, updates the deal) / Keep (data-chgno).
- Guidance sentence now leads with the stage in bold (`F.eb`).
- Tests: tools/check/chat/counter_cap.py, offer_expiry.py.

## 1797178435-fd77 — tick sizes (JD, Dec 13)
- Every category in data/markets.json has `tk` (price step): games/cards $1, consoles $5, sneakers $10, watches $50, arcade/pinball/jukebox $100, cars $500, classic cars/RVs/homes $1,000, commercial property/aircraft $5,000, rents $25–100, services $5–25. Member markets set it on Start a market ("Price step", `b.tk`, carried by bCat). `tickOf(x)` reads it (via mktOf → TICK_SLUG for catalog items), else `tickGuess(price)`.
- Request ticket: +/− move on the tick (snapping to it), a small Step button cycles steps from tick/10 to tick×10 (TICKS list). Post ticket's increment starts at the tick too.
- Counter (data-cnt passes their price as x.cnt): ticket titled "Counter Luis's $10,300", starts two ticks toward you (buying: their price − 2 ticks; selling: + 2 ticks), note "$200 under Luis's $10,300", message follows the price. The other side's counters land on the tick (`tickRound`).
- Test: tools/check/chat/tick_counter.py.

## 1797179179-3646 — items leave the market (JD, Dec 13)
- `dealSettle(d,phase)`: made (createDeal) → listing key (thread.about.href #post-KEY) marked `pending` in `ck-gone`; done (Finish and post rating) → `sold`; canceled → cleared. Done also: your own post ends ("Sold"/"Traded", endPost), a basket-piece listing (bk<id>x<k>) and every basket piece you gave in a trade (`give[].src` "cid:k", kept by trClean now) get `sold:{ts,how}` via `bkTakeOut` — out of the basket's items and value; sold pieces hidden in basket grids (`.clit.sold`).
- Lists: ladder rows and band map skip sold keys (pending rows faded `.gpend`); item-page books filter sold via `postKeyOf` (same key formula as regPost). Listing page: "Sale pending…" / "Sold. This item is off the market." banner, no buy/trade dock or buttons (Message stays).
- Tests: tools/check/chat/listing_gone.py, tools/check/trade/trade_takes_out.py.

## All my stuff (1797181558-b6af)
- Every member has a default basket `mystuff` ("All my stuff", `all:1`, private, have side). `myStuff()` makes it in `loadColls`, seeded once from the member's have baskets. It is listed first and can't be deleted or renamed.
- Adding to any have basket also adds to All my stuff (one copy per ref). Custom baskets hold copies: "Split into a basket" on All my stuff (`stuffPick(null)` → `openNewColl` with `opts.items`), and "From All my stuff" on other have baskets (`stuffPick(target)`).
- Trades: "You give" pulls only from All my stuff (`trPickBaskets`). "Add something new" (`trFindItem`) adds the item to All my stuff first and sets `src`, so every given piece is tracked.
- Deal done (`dealSettle`): what you gave or sold is marked sold in every have basket holding it (`takeOutEverywhere`). Trade `get` items and bought items (via `refFromHref(d.item.href)`, which strips -market/-reviews) go into All my stuff with a note.
- Nudges: `.stcall` on Baskets (My baskets tab, or any tab while empty) under 3 items; `.stnudge` in the trade builder while it's empty.
- Test: tools/check/baskets/all_my_stuff.py [light]; listing_gone.py now prints the bought item landing in All my stuff.

## Getting started wizard (1797184648-dbfc)
- `#start` → `viewStart(step)`, 4 steps: Account (name, username, ZIP → st.prof; empty for a member with no saved ck-profile), Interests (chips from ONB_KINDS → st.interests), All my stuff (why it matters, 0-of-5 meter, "Add something I own" opens `openCollAddItem(myStuff())`, items listed), Done (next-step cards).
- First visit to #home or #welcome without `ck-onb` goes to #start (history.replaceState). Finish sets ck-onb 'done', Skip sets 'skip'; `ck-onb-step` resumes. `#start-stuff` opens the All my stuff step (the Baskets callout links there while All my stuff is empty).
- `body.onbon` hides the tab bar during the wizard. The drawer has "All my stuff" (Yours) and "Getting started" (Account).
- All my stuff add-sheet suggestions now come from the member's interests (catsFlat names), not the basket name.
- Copying into All my stuff moved to the save points: basket session save (#ssave), item-page add to basket, set checklist, catalog request. The add step no longer copies (that duplicated items).
- Tests: both harness copies (/home/claude/work/arcade/tests/harness.py and tools/check/l2sheet/harness.py) set ck-onb='skip' unless extra_init mentions ck-onb. err.py/err_light.py start at home (so they see the wizard) and include start-stuff. New test: tools/check/onboarding/wizard.py [light] [desktop].

## Basket button beside watchlist stars (1797185095-7a89)
- Search rows (the only list rows with the `.srstar` watchlist star) now have `.srbk` (ICO_COLL, 30px like the star) before the star: `data-bref` (ref), `data-bhref`, `data-bt`. A capture-phase click/keydown handler calls `srBkAdd`: `mpCtx(href)` gives title, sub, conditions and thumb, then `openAddColl`, which now starts on All my stuff (`it.coll || myStuff().id`). `after` flips every matching `.srbk` to `.on` (tick icon, --cobra). `inBk(ref)` = in any have basket.
- Test: tools/check/search_basket.py [light] [desktop].

## Copy or move; All my stuff always holds everything (1797186636-7a20)
- `stuffSync()` runs on every load: anything unsold in a have basket is in All my stuff. Things leave All my stuff only when sold or traded (`takeOutEverywhere`, now also from a basket's Mark sold / Sold the whole basket) or when removed from All my stuff itself (`stuffRemove`, asks first, takes it out of every have basket). Removing from another basket leaves it in All my stuff.
- One button per have basket, `data-bkcm` → `bkCopyMove(src)`: Copy/Move switch (All my stuff shows "Copy to a basket" and only copies), target chips (your other have baskets + New basket), pick items, then "Move 1 item to Best two". New basket → openNewColl with the items (a move takes them out after it's created).
- "From All my stuff" is now a row in the Add an item sheet (`data-stfrom` → stuffPick(target)). The "Split into a basket" wording is gone everywhere.
- The blotter's private basket pieces leave out All my stuff.

## Basket page: its own look, binder and shelf (1797187725-be93)
- viewColl renders `.w.bkx.bkx-binder` when bkVis(c)==='private' (All my stuff, private baskets, private wish lists), otherwise `.bkx-shelf`. The old listing-style hero (.ppg, price block, facts, slideshow) is gone from this page.
- Binder: `.bxhd` with a 2x2 collage of the first items, a kind line (Everything you own / Basket / Wish list · lock · status), h1, one meta line (things · about $ · markets · sold), description, then `.bxbar` (＋ Add, Copy or move / Copy to a basket, share, ⋯ with Rename/Delete or Report). Items are grouped by market (`grpOf` = grp||kind), with a header showing count · value. `.bxr` rows: 46px art, title, condition, value, ⋯ menu (`details.bxm`) holding the old per-item actions.
- Shelf: `.bxsh2` with owner (avatar, "Your basket"/"Maya P.'s basket", city or deals), status chip (`.bxchip.show/.sale/.want`), h1, description, meta, a price box with Make an offer for open baskets (how-it-works text under it), the bar, votes for visitors. Then highlights `.bxhi` (cover photo slideshow if there are basket photos, plus the first items; the first spans full width) and a wall of `.bxtile` (2 columns on phone).
- Rows no longer use `.clit` (too much old CSS); the data-itd detail handler looks in `.clit,.bxr,.bxtile`. A piece only shows "Listed" or links to its listing when it is public (open basket or mi.pub).
- Owner settings (basket photos + How this basket is used + price controls) sit in `details.bxset` "Basket settings" below the items, open when the basket is for sale.
- Tests: tools/check/baskets/new_look.py [light] [desktop]. private.py, pieces.py, trade_takes_out.py and all_my_stuff.py were updated for .bxr/.bxtile and the ⋯ menu.

## Basket items panel (1797188600-3970)
- Binder items sit in `.bxitems`, a lifted rounded panel (dark: pg 86% + white; light: #060606 pre-flip, so near white). Group headers and rows sit inside it, and the last row in each group has no rule.
- myStuff() rewrites the old "split it into baskets" description saved in existing All my stuff baskets.

## Basket portfolio page, the model for every basket of yours (1797195546-83e9)
- When `mineC` is set, viewColl renders `PFPAGE` (`.w.pfw`); visitors still get the shelf (`.bkx-shelf`). It is the same page for All my stuff, have baskets and wish lists (W).
- Band `.pfb` (marigold tint: color-mix ckm 15% over pg; light mode follows from the page flip):
  - back link and gear (`data-pfset` toggles `#pfset`);
  - kind line, name, total fair value, change over the range in $ and %, and a "Paid … · gain" line when items have `paid`;
  - sparkline right-aligned with range buttons 1W/1M/3M/1Y/All (`st.pfRange`);
  - Basket state dropdown (`data-pfstate`, `.pfmenu` of bkVOpts; All my stuff has no For sale). Picking one asks first through `ckAsk({list})`, which now renders a bullet list, then calls the existing `setVis`;
  - for sale or wanted: the old price controls (`saleH`, same ids and handlers) in `.pfsale`;
  - action icons `.pfa`: Add, Copy or move, Photos (opens settings and the photo picker), Board (scrolls to #cboard), Share. Wish lists get Add, Board, Share.
- `#pfset` settings panel: Rename or the All my stuff note, stock photos, basket photos manager, Delete.
- Holdings `.pfh`:
  - sort select (`st.pfSort`: value, change, market, name, added) and Gaining/Falling chips (`st.pfFil`);
  - `.pflist` scrolls (max 64dvh). Each row `.pfr` has art, title, market · condition, value with change % (plus gain vs paid);
  - ⋯ (`details.pfm`) holds actsOf(x), What I paid (`data-pfpaid`, kept in step with All my stuff) and Sell this one (`mpPostHere`);
  - swipe left (touch handlers) reveals `.pfra`: Copy (bkCopyMove with that item preselected, via the new 3rd arg), Sell / Sold it / Found it, Remove (clicks the hidden data-rmit).
- Value history is simulated: `pfWalk(ref,fair)` is a seeded 3-year daily walk ending at today's fair value; `pfAt`, `pfChg`, `pfSpark`. The page note says so.
- `paid` is set automatically on things bought (`d.price`) or traded for (the give value `g.v`) through stuffAdd.
- Test: tools/check/baskets/portfolio.py [light] [desktop]; new_look.py now checks the visitor shelf only; the other basket tests use `.pfr`.

## Holdings pull-up sheet (1797196658-3669)
- On phones, `.pfh` starts with a centered marigold `.l2pull.pfpull` tab (top 3px; the card's padding-top is 17px). It reuses the L2 sheet: `l2Board` maps a pull inside `.pfh` to the holdings card, and `l2Title` uses the basket name.
- Drag up to follow your finger and settle past a quarter (or flick); tap opens; drag the sheet down, tap the tab or × to close. The holdings card itself moves into the sheet, so sort, filters, swipe and ⋯ all keep working.
- In the sheet, `.pflist` fills the height, and rows and their parents inherit the sheet's background so swipe actions stay hidden.
- viewColl remembers whether the sheet was open (`l2was`, plus the list's scroll position) and reopens it after its own re-renders (sort, filter, range, item actions).
- Test: tools/check/baskets/portfolio_sheet.py [light] (synthetic touch drag).

## Holdings tab bolder; the title pulls too (1797196962-8284)
- The `.pfh` tab is now a 44×5 solid marigold bar in a 120×22 hit area. The "Holdings N" title (`h2.pfgrab`) is also a handle: the L2 touchstart and click handlers and SHEET_HANDLES accept `.l2pull,.pfgrab`. In the sheet, a tap on the title does nothing; only the tab or × closes it.
- JD's 15:20 screenshot showed no tab at all. It was most likely the cached page from before 1797196658, so reload.

## Holdings dock replaces the L2 sheet for baskets; smooth row swipe (1797197964-3b0e)
- Holdings no longer use the generic L2 sheet: its swapped-in title bar and different padding made the docking jump. They now use their own dock (`PFD`, `pfDock`, `pfDockTo`, `pfUndock`, `pfDockBind`):
  - the card itself moves into a fixed `#pfdock` (z-index 15: above the tab bar, below toasts and modals), keeping its exact left, width, radius and padding; its top is the app header's bottom + 6;
  - a `.pfhold` placeholder keeps its height and margins on the page, so nothing shifts and it sinks back to the exact spot;
  - it moves with translate3d only, painted once per frame with rAF; it settles past a quarter of the way or on a flick (0.35 px/ms), with a .3s ease;
  - the backdrop dims with `--pf`;
  - handles: the tab `.pfpull` and the title `.pfgrab` (touch-action none). Drag down or tap either, tap the chevron `.pfundock` (shown only when docked), or tap the backdrop to put it back;
  - a hash change or a resize past 760 undocks at once. viewColl undocks before rendering and re-docks in a microtask after every handler is bound.
- Row swipe: horizontal lock at 8px (1.2:1), preventDefault only once locked; one rAF paint per frame with translate3d; rubber-bands past either end; settles with velocity (±0.4 px/ms) or the halfway point, with a .26s ease; opening one closes the others with the same ease. `.pfrf` has touch-action pan-y.
- `data-itd` details find their row via `.pfr` too; Remove looks up its hidden button document-wide (the card can be in the dock).
- Test: tools/check/baskets/portfolio_sheet.py [light] (synthetic touches frame by frame: card top and row left per frame, jumps, sink-back with no overshoot, same look docked, sort while docked, swipe open and closed, after a page scroll).

## Holdings: pull down from the top like L2; action sheet; lighter layers (1797198828-a292)
- Docked: `pfDockDrag(host)` mirrors sheetDrag. A downward drag anywhere on the card moves it down: in the header area always, in the list only once it is scrolled to its top. It claims the gesture after 3px down (preventDefault) and locks at 8px; upward or sideways lets go. Release past 30% of the way or on a flick (v>.4 and dy>40) puts it back on the page, otherwise it glides up again. The click that follows the drag is eaten.
- On the page: `#app .pfh .pflist` joined the market lists' SEL, so a list at its top hands a downward pull to the page.
- Phones: a holding's ⋯ opens `pfMenu` as a bottom sheet (#intm `.pfms`, titled with the item). The `.bxmenu` node moves in and back, so the handlers stay; a capture listener puts it back before a button's own handler runs. Desktop keeps the dropdown.
- Lighter: the backdrop fades by opacity on `#pfdock::before`; rows only get will-change while moving; `.pfr` has content-visibility:auto (contain-intrinsic-size 64px), visible again when its menu is open.
- Tests: portfolio_sheet.py adds the list-top pull (not at top: card stays; short pull settles back; long pull undocks with no jumps) and the action sheet (its last button reachable, What I paid opens). portfolio.py and all_my_stuff.py accept either the dropdown or the sheet.

## Holdings ride the same L2 sheet as the item board and the market panel (1797200075-7077)
- JD: the separate dock felt off: the tab bar vanished under it, the chevron popped in and out. The custom dock (PFD, pfDock, pfDockDrag, #pfdock, .pfundock) is gone.
- `lfMeasure` now also takes `.pfw>.pfh` as the sheet (anc = the card itself) and treats it like the market panel: the `mppin` class plus `--mpcut`.
  - Everything above it in `.pfw` (the band, open settings, set checklist) recedes with the same scroll-linked shrink, dim and drift.
  - The card docks (clicks) under the header, and the tab bar stays where it is.
  - The card's own `.pfscroll` scrolls. A pull down at its top brings the card back, and a small tug springs back.
  - Driven by the same LF touch, settle and glide code, so it behaves exactly like the market and item pages.
- Template: `.pfscroll` wraps the list, sold, price history, board and note, so `.pfh` is the last thing on the page; `#app` padding-bottom drops to 14px while pinned. The docked card spans 63→766 with the tab bar at 789, the same as the pinball market panel.
- The tab `.pfpull` uses the board grip's look (34×4 pill, white 30%, 14px strip, card padding-top 18px). A tap glides to the dock or back (`pfTabTap`, smooth scroll).
- viewColl keeps `.pfscroll`'s scroll position across its own re-renders. Row swipe and the ⋯ action sheet are unchanged.
- Test: tools/check/baskets/portfolio_sheet.py [light] now drives real touches through CDP, like l2sheet/pull_down.py. It covers: drag frames with no jumps, dock at 63, band receding, the inner list scrolling, pull-down at the top, small pull spring-back, sort keeping it docked, row swipe frames, the action sheet, tab taps, and the tab bar staying.

## Drag cards sweep (1797201131-c44c)
- Map list card (`#mplist`):
  - It moved by animating `height`, a layout per frame under a backdrop blur. It now moves by transform: for a drag or a slide it is made as tall as it will get (`tall`), pushed down to where it shows, moved with translate3d (one rAF paint per frame), and takes its real height once at rest (`settleH`), so its list scrolls and lines up as before.
  - `.mlmv` turns the blur off while it moves. Grab taps and goTo use the same path, and a slide can be caught mid-way.
  - The resize listener now removes itself once the card is gone (it used to pile up one per map open).
  - Test: tools/check/map_card.py [light] (real touches: up frames, settle, list scroll, pull down at the list top, grab taps, close from half).
- Bottom sheets (`sheetDrag`): the drag-down paints once per frame (rAF, translate3d) and is rebased at the 8px lock, so it no longer jumps by the slop. Test: tools/check/sheet_drag.py (short drag springs back, long closes).
- Holdings rows: one delegated set of listeners on `.pfscroll` (`pfSwipe`) instead of four per row. It settles on the last few points' speed, and a tap on an open row closes it.
- Checked unchanged and passing: LF (item board, market panel, holdings) via pull_down.py, dock_test.py, back_frames.py, swipe_test.py and portfolio_sheet.py.
- Left as is on purpose: the document-level non-passive touchmove listeners (LF, edge swipe, overlay scroll lock) return at once when idle. Making them register per gesture risks iOS not honouring preventDefault on the first moves.

## Stencil headline experiment (1797202653-8fa7)
- The home and Markets headline ("EVERY MARKET, BOTH SIDES.", `.hmtop>h1` and `.hubhd h1`) is set in Big Shoulders Stencil Display 800, after JD's "Strike first" dojo wall image: uppercase, .03em tracking, 38–48px on phones, 56–84px on desktop.
- The font is served with the page: `fonts/stencil-800.woff2` (Latin, 14KB) and `fonts/stencil-OFL.txt` (SIL OFL). It is preloaded, so there is no layout jump (jump 48, err clean).
- To undo, delete the "EXPERIMENT (JD, Dec 13)" CSS block and the preload link. Other candidates tried: Saira Stencil One (wide and heavy), Stardos Stencil (serif), Allerta Stencil (light and wide); all are on npm via @fontsource.

## Wizard Interests: every market, in the Markets page's tabs (1797203854-eba6)
- Step 1 of #start now has a `.ptabs.onbtabs` row: Popular (ONB_KINDS) plus every TABS entry except Jobs and Community, each with a count of picks (`data-onbtc`). scrollHints adds the ‹ › arrows, and the current tab centres.
- Each tab shows its groups (`.onbg`, from tabDoms, member boards included) as toggle chips. Picks go straight to st.interests; "N picked" and Clear (category picks only) sit above. `st.onbTab` remembers the tab.
- Test: onboarding/wizard.py switches tabs (Vehicles groups, Collectibles 13 groups / 95 chips), picks Classic and collector cars, and checks the count and badge. Its add step searches "snes" when the suggestions don't list it.

## Stencil reverted; settings card close; cards line up; Sort by (1797204514-9daf)
- JD reverted the stencil headline: the CSS block, the preload and fonts/ are gone, from the repo and from the artifact.
- Basket settings card: a header row `.pfseth` with a marigold round × (`data-pfsetx`) at the top right, which closes it the same way the gear does (focus goes back to the gear).
- Cards no longer overlap: `.pfh` margin 3px, radius 20 all round, no upward shadow; `.pfset` margin 3px, radius 20. Band, settings and holdings sit 3px apart, open or closed. LF docking is unchanged (63→766).
- The sort select has a faint "Sort by" label (`.pfsortl`).

## Explore strip fit; A–Z lists open on desktop; filter Select all (1797206266-1dce)
- Desktop Explore strip (`.brgrp>.brquick`): the cards sat in a scrolling row a little wider than the panel, so the first card hid under the panel's left edge and long subtitles spilled out. They are now a grid of equal columns (grid-auto-flow column) with no scrolling, and subtitles end in an ellipsis.
- `setLists`: A to Z lists (every group key one character: arcade series and the like) open every letter the first time on desktop (`st[stKey+'_i']`). The phone keeps them closed.
- Search filter sheets (`openFacet`): a top row `[data-selall]` toggles Select all / Unselect all for the values listed (with "shown" when the find field narrows them), shows a dash when only some are ticked (aria-pressed mixed), and keeps the list's scroll position.
- Test: tools/check/facet_selectall.py.
- Next up, per JD: a Baskets page overhaul (JD asked for Sets to be explained first).

## Sets parked; basket page crumb (1797208079-0d82)
- SETS ARE PARKED (JD, Dec 13): `SETS_ON=false` hides the Sets button on Baskets, the "Part of a set" chips on item pages, the Sets card on Home, and the set checklist on set baskets; #sets and #set-… go to Baskets. All the code stays.
- JD's view, for when Sets come back: a set is mostly a filter on a market (Pokémon set code, Funko series, "1997 Topps"). Plan: "Start a basket from a filter or a list" in basket creation (tick what you have, see what's missing and its value); "complete" rules on the filter (base set only, licensed only); factory sets as catalog items with their own market; hand-collated sets as a basket listed as a lot; hand-picked lists (Power Nine) as published lists.
- Basket portfolio page: the standard crumb "Baskets / name" with the back button sits above the band; the gear moved beside the name.
- NEXT (JD): Baskets browsing overhaul. Flaw: a buyer looking for an "Atari 2600 bundle" must go to Baskets, not to the Atari 2600 market. Mockups proposed: bundles live in markets, and the Baskets tab becomes "your collection" (portfolio).

## Staged / Live and lots (1797210568-6d1f)
- Simplified model (JD asked "too complicated?"): every basket is **Staged** (private; Show on my profile is a settings switch) or **Live**. One tap each way.
- Portfolio page: the Basket state dropdown is gone; `.pflive` bar shows Staged/Live with **Go live** (sell = --msell, want = --mbuy) or **Pull back**. All my stuff never goes live: its bar says Private with **Sell some** (copy or move).
- `openGoLive(mc,c,cc,done)`: review sheet. How it goes out: Each piece / One lot (lot only when `bkMkts(cc.live)` is one market; defaults to lot at 5+ pieces). Prices: My prices / Fair value / 5% / 10% under (wants 10% / 20%). Lists every item with its market and price, total, button says what happens ("Post 6 listings", "Post the lot, $720"). An item can be live in one place at a time: `bkLiveElsewhere` warns and offers Pull back of the other basket; Post is disabled until then.
- Data: `sale.mode` 'pieces'|'lot' (`bkMode`, legacy = lot), `sale.lotName` (`lotAuto`: "Lot of Atari 2600 games"), `sale.prev` (staged vis to return to), `sale.off`. Lot panel lost "Sell single pieces too".
- `bkPullBack` (ckAsk) → `bkPull`. Deals under way carry on.
- Baskets tab "My baskets": `bkMine` — All my stuff row, **Selling** (＋ Sell a basket, sell colour) and **Wish lists** (＋ Post a wish list, buy colour); rows show Staged/Live with Go live / Pull back. Old 1-2-3 flow removed; lede is the value line.
- Markets: `marketLots(mkt,refOk)` + `lotCard`; platform pages get **Featured lots** (horizontal) and a **Lots** tab (`#p-<key>-lots`). Sample lots l1–l4 (Atari 2600 x3, NES) in COMMC.
- Test: tools/check/baskets/stage_live.py [light] [desktop].
- Not yet: lots on pinball/Funko/other markets, "In 3 lots from $95" on item pages, Blotter "from <basket>" tag, live stats.

## Hero centering, tab title, meet-up text (1797211242-d34c)
- Market heroes (all markets): phone widths centre the title on the picture (an old `:is(...#zzmw x3)` rule pinned h1 to the row bottom; overridden with 4 ids). 761px up: picture column is `min(460px,40%)` so the title isn't squeezed at 761–900. Desktop centres the picture on the title + description + Join block.
- Page/tab title and artifact title: "Cobrakind Classifieds".
- Deal step 1 text: "Agree in chat with the seller / the buyer / <name for trades> on where to meet up to trade, then mark it arranged."

## Handoff refresh (Dec 13, night)
- NEW_CHAT.md rewritten for Dec 13 (baskets model, Staged/Live, lots, rules, tests, open items).
- 38 test scripts pointed at the repo's own helper (`/home/claude/cobrakind/tools/check/l2sheet/harness.py`) instead of a workspace copy; harness default root is now /home/claude/cobrakind.

## Baskets are yours; lots live in the markets (1797220013-3fda)
- JD (Dec 13): the Baskets tab was "a mess" and buyers couldn't find lots in the markets. Mockup canvas "Baskets and lots mockup" (Design artifact f14b4dee-14c3-45ae-88ac-6b717f9065ed, dark and light rows) then built with JD's changes.
- **Baskets tab** (`viewCollections`, rewritten): only your own things. Lede "Bundle up what you own and track its value, create your own for sale lots and wishlists." All my stuff card (`.bkall2`: value, change this month from `pfSpark` 30 days, sparkline, Sell some = `bkCopyMove(All my stuff)`, ＋ Add what I own = `openCollAddItem`). Selling (＋ New For Sale Lot) and Wish lists (＋ New Wish list), smaller 12px links (`.bknew2`). Rows `bkRow2` (`.bkr2`): status chip Staged / Live / Live lot; an empty basket shows Add items › (`data-bkadd`) instead of a dead Go live. Go live / Pull back live inside the basket page now. Lines to `#baskets-following` (`viewBkFollow`, followed members' baskets as rows) and `#baskets-done` ("Basket done deals", `viewBkDone`, the archive table). "Shopping for a lot?" card with chips to joined markets that open on their Lots tab (`data-lotsgo`). Gone from the tab: For sale / Showcases / Wanted / Following tabs, kind tabs, search, Markets filter, sort, Active/Archived, the stuff callout. `bkMine` removed.
- **Lots tab on every market page** (`mpMount` tabs Activity · Top 100 · Trends · Lots · Reviews). `mpLots(key)` (refs filtered by `MPLOT[key]`, fx lines by kind) → `mpLotsTab`: For sale / Wanted switch (`S.ls`), group chips (console / maker / line…, `S.lg`, `MPLOTG` labels), sort (`S.lsort`), rows `lotRow` (`.lotr`, 2-up on desktop), Show 10 more, empty states with Start a for sale lot / Post a wish list. Sample lots added: l5 Bally trio (Noah P.), l6 wanted Williams (Ana R.), l7 Spider-Man Pops (Kim S.).
- **Item pages** (`itemLots`, run from the itemPage hook): board footer "· Also in N lots, from $X ›" (scrolls to the strip) and an "In N lots" strip of `lotCard`s under the board, with "All lots in this market ›". Market mode only. The old "In baskets for sale" / "Wanted in baskets" sections are taken off (`fillBkHold` removes `#bkhold`).
- **Member pages**: the Baskets tab is "Lots": Live lots and Showcases sections (`bkAnyRow`); stats show Lots. Listings tab unchanged.
- **Done Deals**: the Archived switch reads Done Deals on Blotter, Deals, Listings and Baskets (`arcSw`; Messages keeps Archived).
- **Market hero** (`heroJoin`): title, then the intro line, then Join, its right edge measured to the end of the title's longest line, at every width (divides out the dock scale). Re-run on resize, fonts and route.
- Tests updated: baskets/stage_live.py (new tab, market page Lots, item lots), new_look.py (visitor via a market lot), all_my_stuff.py. err/err_light clean, jump 48.

## Basket page header no longer floats (1797220378-cd49)
- JD: on someone else's basket page the top block (owner, name, bid, buttons) stuck to the top of the screen as a see-through blurred layer over the header and the items. It was a `<header>` element, so the app header's own rule (`header{position:sticky;top:0;z-index:10;backdrop-filter:blur}`) applied to it. It is now `<section class="bxsh2" aria-label="About this basket">` and scrolls away with the page. Don't use `<header>` inside pages.

## Market hero: one two-half layout everywhere (1797221564-e342)
- JD: the title / intro / Join / picture block on market pages kept breaking on smaller screens; asked for two halves. Rather than patch the many old per-width rules, `heroFix()` (MutationObserver on #app childList, so it runs before paint) regroups any `.w.hero:not(.solo)` with a `.heroart`: the Market / Explore bar first, then `.mhero` = `.mhl` (h1, intro, anything else, Join last via order) + `.mhr` (the picture). The hero gets `.mhx`; old rules that matched `.w.hero:has(>.heroart)` or `.w.hero>div` stop applying.
- CSS block "MARKET HERO, one layout": `:is(…,#zzhx×5)` beats the old rules. Phones: columns 1.3fr / 1fr; 761px up: equal halves. Left half centred top to bottom; title `clamp(22px, 14px + 2.2vw, 42px)` balanced wrap; intro 13–15.5px; Join on the left half's right edge, last row (`heroJoin` now skips `.mhl`). Picture scales to its half (`max-height: clamp(110px, 22vw, 290px)`), no panel, shown on phones too. Under 560px the `<br>` in the games titles is ignored so the title flows.
- Fixed markup isn't changed; `fitHeroArt` no longer matches (left in, inert). Hub (`.hubhd`) and Jobs (`.jobhero`) heroes are `.solo` and untouched.
- New test `tools/check/hero_sweep.py [light]`: 11 markets × 10 widths (340–1440); checks Join on the half's right edge, picture ≥70px in the right half, no overlap, nothing off screen, title not clipped; contact sheets `/tmp/ks/hero_<d|l>_<market>.png`. 0 fails dark and light. err/err_light clean, jump 48, dock_test pinball ok.

## Market hero 60/40, smaller Join (1797222318-174e)
- JD: more room for the title. Halves are now 60% text / 40% picture at every width (`3fr 2fr`), gap clamp(10px, 2.5vw, 48px). Join in the hero is 30px tall, 12px/600, 11px icon. The games titles had `game,<br>1972`, which ran together as "game,1972" once the `<br>` is hidden on phones; now `game, <br>`. hero_sweep.py also covers 393 and 430px; 0 fails dark and light.

## Initials, Collection header, Wishlist, folding board and suggestions (1797254904-748d)
- **Initials**: the avatar showed the first two letters of the name ("Jonathan …" → JO). `iniOf(n)` (first letters of the first and last word; one word → its first two letters) and `myIni()` now feed the header (`updMe`, settings save), byOf / meRow / job posts / chat, the profile pages and the basket board.
- **Wishlist is one word** everywhere in the app (Wishlists, ＋ New Wishlist, Post a wishlist…).
- **Baskets tab**: lede now ends "…for sale lots and wishlists, and post them to the market all at once." All my stuff sits under a **Collection** header (count, ＋ Add to collection), styled like Selling and Wishlists; the card keeps only Sell some.
- **Basket board folds** (`boardHTML`, `cbOpen`, `bindBoard`): closed by default on every basket page (yours and visitors'), header "Board N ›" toggles it, the Board action at the top opens it and scrolls to it; open state per basket in `st.cbOpen` (this session).
- **Add sheet** (`openCollAddItem`): one column; All markets first, "Suggested for this basket N" is a folded `<details class="mkpane sg mksg">` under it.
- JD says a major basket revamp is coming next.

## Basket settings card: readable, no ghosting (1797256142-6b42)
- JD: with Basket settings open, the card couldn't be read in full (any scroll snapped to the dock and the holdings sheet slid over it), and when docked the band's buttons showed through, faded, over the header and the sheet.
- Ghosting: the rule that lifts a docking box when a menu in it is open (`:is(.lfx,.lfel):has(.menu:not([hidden]),[aria-expanded="true"])`, z-index 40) also matched the settings gear (aria-expanded=true), so the whole band sat above the header and the sheet. The gear (`aria-controls="pfset"`) is now left out.
- Scrolling: `lfMeasure` turns the sheet effect off while `.pfw>#pfset` is open (lfOff, `.pfh` loses `mppin`), so the page scrolls normally through the card and the holdings follow it; the settings toggle re-runs `lfMeasure`, and closing docks again.
- Test: tools/check/baskets/settings_scroll.py [light].

## Holdings rows always drawn (1797257082-3caf)
- JD (iPhone): with basket settings open, the first holdings rows showed only their divider lines. `.pfr` had `content-visibility:auto` (phones); iPhone Safari kept rows it had skipped as blank after the sheet switched between pinned and plain scrolling. Removed (a basket's rows are few). Chrome never showed it, so check this kind of thing on the phone. Avoid content-visibility:auto in anything that moves between scroll containers.

## Someone else's basket, laid out like a listing; no ratings on baskets (1797258343-045a)
- JD: no rankings or reviews on baskets, just a board with comments; items as cards; Posted by was broken; order things like a listing (section header, then content).
- Visitor page (`viewColl`, shelf mode, not yours): wrapper gets `.ppw` (the listing page's class, so `.ppc` sections and the Posted by card use the listing styles). Order: crumb, basket photos (only if the owner added some, `PHOTOS`), header (owner, name, count/value line, price panel, note, buttons), **About this basket** (`.ppc.ppdesc.bxabout`, the description moved out of the header), **In this basket N** (`.ppc.bxsec` holding `.bxwall`, every item a card: `html body .bkx.ppw .bxtile` overrides the old `background:none!important`), **Posted by** (same card as listings, now lays out right), Board (folded), dock.
- The three big hero tiles (HI) are gone for visitors; every item is in the card grid.
- Ratings removed: the Good Stuff / Not Great chips under the basket header and on basket cards (`bkVote` no longer called; `bkVote`/`bkVoteN` left in, unused), and the per-post Good Stuff / Not Great on board posts (and in the post's detail sheet). Board posts keep Reply / Report / Delete.

## First-load animation (1797259094-9959)
- The static "Loading the catalog" text in `#app` is now `.ckload` (role=status): a marigold dot (`--cobra`) and a cyan dot (`--kind`) slide together in the screen's centre, pulse as they touch and part, 1.4s loop (CSS keyframes `ckldm`/`ckldc`), with "Loading the catalog" small underneath. Fixed and centred on the whole screen; light mode gets the light colours through the tokens; reduced motion shows the two dots still. Gone as soon as the first page renders. JD picked this ("meet in the middle") from three options.

## Board post box (1797259791-f017)
- JD: the hint text in the board's post box was too big. The box stays 16px for typing (iPhone zooms into smaller boxes) but its placeholder is 13.5px in the mist colour, like the board's other text; the box is a bit shorter; Post sits at the right at its own width (it had stretched across the row), the 0 of 500 counter at the left.

## Empty baskets have no price (1797261319-2df6)
JD: "How can a basket with zero items have a price?" Rules now:
- New baskets start Staged. `openNewColl` offers only Private / Showcase (sale and want are filtered out).
- `bkTidy()` runs at the start of `saveColls` and from `stuffSync` on load. Any basket that is not "all", is live as sale or want, has no items and has no `sale.done` goes back to `sale.prev` or 'private', and `sale` is reset to `{}`.
- `openGoLive` on an empty basket toasts "Add something first, then go live" (wishlist: "Add what you're after first"). The Go live button is disabled while the basket is empty.
- Staged bar on an empty basket: "Only you see it. Add what's in it, then go live and set the price."
- An empty basket hides `.pfv` (the $0 value, change line and range chips) and shows `.pfempty0` instead.
- The price is set only in the Go live sheet, which adds up the items (My prices / Fair value / 5% / 10% under).
- Test: /home/claude/work/t/empty.py (scratch).

## Add to basket searches items with the Search tab's rules (1797261972-7285)
JD searched "Madness": 91 items in Search, but "No market matches" in the Add to basket sheet, because that sheet only searched market names.
- Both now use the same global helpers: `srQOn(it,W)` (every word in the name, maker or platform; a year matches its year) and `srBest(X,q)` (best-match sort). `viewSearch` uses them too.
- `openCollAddItem` searches `srIndex()` items first, which gives the same counts and order as Search. The items show as "N items for …" with a kind tag, 30 at a time plus a Show more button. Tapping one runs `mpCtx`, then `openAddStage`. Matching markets show below the items. Cars are left out, as they are in Search's basket button.
- The input is debounced 160ms. Placeholder: "Search items or markets".
- Search rows (and the sheet) no longer repeat the year when the sub already has it ("Atari Games 1984, 1984").
- Test: tools/check/baskets/add_search.py [light]. Madness, "zelda 1991" and stern give the same counts and top 5 in both places, and adding the first result saves it.

## Go to market on new baskets (1797262862-2a58)
JD wanted a "Go to market" choice in New basket so a basket posts right away. Because an empty basket has no price, it posts as soon as it can:
- `openNewColl` gives a third option, `mkt`, labelled "Go to market". Have: "Post it for sale as soon as it has things in it." Want: "Post one bid for the lot as soon as you add what you want."
  - Old callers that pass vis 'sale' or 'want' (`data-newbk`) now preselect it.
  - The button says "Create and add items", or "Create and set price" when items came from Copy or move.
  - The grid is 3 across; on phones ≤480px it is 2 across with Go to market full width (`#ncvis.three`).
- The basket is created staged as 'private' with `goMkt:1`.
- The basket view (mine): while `goMkt` is set and the basket is not on the market:
  - Empty: it opens `openCollAddItem` once per session (`st.goMktAsk`).
  - Has items: it deletes `goMkt` and opens `openGoLive` (price summed); Post puts it live.
  - Not yet leaves it Staged with the normal Go live button.
- Test: tools/check/baskets/go_market.py [light]. It runs have and want end to end: create → Add sheet → add Marble Madness → Go live sheet → Post → vis sale/want, and the sheet does not reopen afterwards.

## How it is used: one row on phones (1797265142-d5c1)
- New basket: on phones (≤760px) Private / Showcase / Go to market (wishlist: Wishlist / Shared / Go to market) now sit in one row as titles only (`#ncvis.three`).
- The picked option's description moves to the start of the note line under the row (`.ncvd`, bold bone colour, hidden above 760px).
- Checked at 390 and 340px in dark and light: one row, no overflow.

## No stock photos on baskets; Add sheet 95% tall (1797265910-2905)
- Stock photos are gone from have baskets.
  - `bkStock=c=>bkWant(c)`.
  - The "Use stock photos" switch is removed from New basket and from the basket settings panel (`stockH=''`).
  - New baskets save `stock:false`. Your own photos still work; an item without one shows its drawing. Wishlists keep catalogue pictures.
- The Add to a basket sheet on phones is `height:95dvh`, a flex column. `#mkright` is the one scroll (its `.mklist`s are uncapped), and Suggested stays below, capped at 28vh.
- PENDING, mock sent to JD and not built yet: basket card colours by kind. All my stuff green (`--upc`), selling baskets cyan (`--kind`), wishlists marigold (`--ckm`, as now).
  - The plan is an accent `--pfac` on `.pfb` that drives `--pfbg`/`--pfb2`, the Add circle and the gear-on state.
  - It needs an `isall` class on `.pfw` for All my stuff.
  - Mock script: tools/check/baskets/card_colors_mock.py now|new (injects the CSS).

## Basket card colours by kind (1797266358-14ce), BUILT (was pending above)
- The basket page card `.pfb` gets an accent `--pfac`:
  - All my stuff: green `--upc`. `.pfw` now has the `isall` class.
  - Have baskets: cyan `--kind`.
  - Wishlists: marigold `--ckm`.
- `--pfac` drives `--pfbg` (15%) and `--pfb2` (30%), which colour the card, the Staged/Live bar, the round buttons and the 1M chip. It also colours the solid Add circle and the open gear.
- Light mode uses each token's light value.
- The sparkline stays marigold. Go live stays maroon for selling and green for wishlists, unchanged.
- Check script: tools/check/baskets/card_colors_mock.py now (shots /tmp/ks/m2_now_*).

## Baskets tab: Collections / Want Lists, green All my stuff card (1797267914-142b)
- Baskets tab headers: "Collections" (was Collection), and "Want Lists" with "＋ New Want List" (was Wishlists / ＋ New Wishlist).
- Everywhere else still says "wishlist"; the rename was not asked for.
- The `.bkall2` card is tinted green (`--upc` 15% fill, 30% border) to match the All my stuff basket page.

## Colours swapped, basket kind labels (1797269335-db55)
- JD swapped the card colours. All my stuff is now marigold `--ckm` (basket page `.pfw.isall` and the Baskets tab `.bkall2`). Wishlists are green `--upc`. Selling stays cyan `--kind`.
- The basket page kicker (`.pfk`) now reads "My collection · N things" for All my stuff, "Basket of Sell items · …" for have baskets and "Basket of Want list items · …" for want baskets.

## "Things" renamed to "items" (1797271084-c562)
JD: "Rename things to items."
- Every count says items. `trN(...,'thing')` became 'item', and `meta` plus the lots `n2` default changed too.
- New basket and Add to a basket now say "Items I want" and "Items I have".
- Changed in the app's own text:
  - Empty states
  - Onboarding
  - All my stuff blurbs
  - Trade sheet ("’s items to trade", "Put your items up against")
  - Private listings
  - Payment ("items you win")
  - Member Showcases
  - Item lots line
  - Go to market note
- Left alone: "Nothing/Something/Everything", and sample review text.

## Want list cards in slate (1797271652-a15a)
- JD didn't like the green, so wishlist basket cards are now slate. The new token is `--wlc`: #94A3B8 dark, #7F8EA6 light (pre-flip).
- The current scheme:
  - All my stuff: marigold
  - Selling: cyan
  - Want lists: slate
- Options shown to JD:
  - First set: violet, rose, indigo, coral.
  - Second set: graphite, slate, stone, silver, mauve grey, plum.
  - Silver is unreadable in dark mode (white + on a light circle).
- Script: tools/check/baskets/wl_color_mock.py; edit OPTS to try others.

## All my stuff stone with marigold, want lists marigold (1797272331-e158)
- Current colour scheme:
  - All my stuff (basket page `.pfw.isall` and Baskets tab `.bkall2`): `--stc = color-mix(--stn 70%, --ckm)`. `--stn` is stone, #B5ADA3 in dark and #9E968C in light (pre-flip).
  - Selling baskets: cyan `--kind`.
  - Want lists: marigold `--ckm`.
- `--wlc` (slate) is still defined but unused.

## All my stuff pale green with a hint of marigold (1797272800-9de0)
- JD found stone too close to the marigold tile.
- `--stn` is now pale green: #9FC9A0 dark, #8AB38A light (pre-flip).
- `--stc` is `color-mix(--stn 85%, --ckm)`, a sage with a touch of gold.
- Selling stays cyan and want lists marigold.
- Tried and rejected so far: bright green (`--upc`), slate, stone with marigold.

## FINAL basket card colours (1797273223-f36b)
JD rejected pale green, went back to stone with marigold, and swapped it with the wants marigold. Current scheme:
- All my stuff: marigold `--ckm` (basket page `.pfw.isall` and Baskets tab `.bkall2`).
- Selling baskets: cyan `--kind`.
- Want lists: stone with marigold, `--stc = color-mix(--stn 70%, --ckm)`. `--stn` is #B5ADA3 dark / #9E968C light.
- `--wlc` (slate) is defined but unused.
- JD said he'll "live with it"; don't revisit unless he asks.

## Go live sheet redesign (1797276494-6204)
`openGoLive` was rewritten from JD's brief.
- **Title.** Have baskets: "Go live with the <name>". `theName()` skips adding "the" when the name already starts with the/my/a/an/our/your. Wants keep "Post <name>".
- **"Post this basket as:"** One row of two choices (`.glmode.gl2`, titles only, they wrap):
  - "List each item to that item’s market" (`data-glm=pieces`)
  - "Sell all together as a lot" (`data-glm=lot`)
  - Wants say "Post a want in each item’s market" / "Bid on it all together as a lot".
  - If items span several markets, the lot choice is disabled and `.glhint` names the markets.
- **"Prices":** one row, "Open to price or trade" (`data-glpr=open`) or "Set a price" / "Set a bid" (`data-glpr=set`).
- **Set a price, pieces:**
  - "Set them all to" is one row of 5 chips (`.glpct.sm`, `data-glo` -0.1/-0.05/0/0.05/0.1).
  - Each item has its own price input (`data-glpi`, `.glpin`). Enter moves to the next input, and the total, % vs fair value and chip state update live.
  - Defaults: `mi.ask`, else 5% under (wants 10% under).
- **Set a price, lot:**
  - The lot-price step (`view='lot'`, `drawLot`) shows the fair value total, 5 chips with $ amounts, a ±$5 stepper and input, and the relative % with Use $X / Back.
  - It opens when Set a price is picked on a lot, the first time lot is picked, or from the "Change" button under the lot total (`data-gllot`).
- **Saved data:** `sale.price` is 'open' or 'set' and `sale.off=-1`. Pieces write `it.ask`; a lot writes `sale.ask`.
- **OPEN PRICING across the app:**
  - `bkCalc` returns `open` (live and `sale.price` is 'open') and sets `x.open` on items; `save` is 0 when open.
  - `askT(cc)` gives `OPEN_TXT` or `money(cc.ask)`, and replaced every `money(cc.ask)`. Special wording in the Baskets tab row sub, the sold-all text and the visitor Make an offer button.
  - Piece listings (`bkPostEntry`) show pt=`OPEN_TXT`, open=1, and `bk.open`; `bk.total` is null. `mergeMine2` puts open pieces in the open rows.
  - The listing page's `BK.total` null shows "open to price or trade" and the whole-basket button has no price.
- **Not done:** the basket settings lot price stepper (`bkask`) still shows a number for open lots.
- **Tests:**
  - New: tools/check/baskets/go_live2.py [light].
  - stage_live.py updated for the lot step.

## Go live fixes (1797277579-7d5f)
- **% chips light up for the one tapped.** Before, a cheap item ($12) rounds the same at 5% and 10% over, so matching by value failed.
  - The sheet now remembers the chip tapped (`allP` for pieces, `lotPct` for the lot).
  - Any hand edit, or the lot ± stepper, clears it.
  - It starts on 5% under (wants 10% under) when nothing had a price.
- **Wording.** The pieces total reads "Total across listings" (wants: "Total across your wants").
- **The lot hint** is "**A lot needs everything in one market.** **This one spans N markets** - <markets>." The second bold part is red (`.glred`, `--dnc`).
- **Test:** tools/check/baskets/go_live_chips.py (every chip, pieces and lot).

## Go live renamed Sell These (1797278177-aa6d)
- **Sell baskets:** the staged bar's button (`data-bkgo`) now reads "Sell These".
- **Staged hint:** "Get it ready, then tap Sell These." The empty version reads "…then tap Sell These and set the price."
- **Want lists:** still say Go live.
- **Unchanged:** the sheet title ("Go live with the …").

## Clear sell / want wording everywhere (1797278902-bd71)
JD: "be as clear as we can, check all spots".

**Sell baskets**
- The staged button reads "Sell These".
- The sheet title is "Sell the <name>" (`theName`).
- The live button reads "Cancel Market Listings".

**Want lists**
- The staged button reads "Post Want Listings".
- The sheet title is "Post want listings for the <name>".
- The live button reads "Cancel Want Listings".

**Shared wording**
- The staged hint is "Private. Only you see it." or "On your profile, not on the markets.", then "Get it ready, then tap Sell These / Post Want Listings."
- The cancel confirm reads "Cancel the market/want listings for the <name>?" with the buttons "Cancel listings" / "Keep them listed". Its toast is "Market/Want listings cancelled…".
- The sheet note reads "Cancel the market/want listings anytime with one tap."
- In the sheet's conflict warning, the button reads "Cancel <name>’s listings".
- The other "go live" texts are reworded too: the empty toast, the New basket note, and the lots blurbs in a market's Lots tab and the Baskets tab. They now say "sell it as one lot" or "post one bid for the lot".

**Settings toggle**
- It is renamed and inverted to "Private - Only I can see these items" (checked = private; unchecked = on your profile).
- It sits in `#bkshow`; the `onchange` handler is flipped to match.

**Action row**
- Add is now the LAST icon (`.pfa.pfadd`, accent colour).
- The CSS moved from `:first-child` to `.pfadd`.

**Tests**
- New: tools/check/baskets/sell_wording.py.
- stage_live.py now uses "Cancel listings".

## Front page market tabs: no half tab at the left (1797279945-baad)
- On phones `.ptabs` uses scroll-snap (start).
- `tabAlign(el,cur)` scrolls so a whole tab starts at the left edge and the picked tab is fully visible, as near the middle as whole tabs allow. It replaced the old centring in `viewHub` and `scrollHints`.
- `tabStep` makes the arrows move one whole tab.
- `tabPad` adds room after the last tab (`--tabpad` on `::after`) so the end also starts on a whole tab.
- While more tabs are to the right, the right edge fades out (`.fadeR` mask).
- Test: tools/check/hub_tabs.py [light]. It checks every tab and the arrows at 340/375/393/430; 0 fails.

## Holdings: grey panel, white item cards (1797280317-8d98)
- The holdings panel `.pfh` (with its header: title, sort, chips) is grey.
  - Light: pre-flip #1D1E22, shows about #E3E3E6.
  - Dark: pg 90% + white.
- Every `.pfr` row is its own card: 14px radius, 6px gap, no divider. Background white in light (pre-flip #000) and a lighter grey in dark (pg 78% + white).
- The `.pfrf` foreground matches the card so swipe actions still slide under it.
- The pull bar is slightly darker (alpha .45 dark, .5 light).
- Check: tools/check/baskets/holdings_look.py (shots /tmp/ks/hold_*).

## Board renamed Basket Message Board (1797280733-afb5)
- Renamed to "Basket Message Board" in three places:
  - The basket's board section header (`.cbt`).
  - The action-row button (`.pfa.pfbd`; it wraps to three lines).
  - The screen-reader label on the post box.
- The action-row labels can now wrap (`.pfacts .pfa` white-space normal, `flex:1 1 0`). At 340px "Copy or move" used to run into "Photos".
- Test: tools/check/baskets/board_name.py.

## Holdings panel in the basket's colour; optional labels; green Add another (1797281219-dfb6)
- `--pfac` is now also set on `.pfw` (stone-marigold by default, marigold for All my stuff, cyan for selling). This replaces the grey from 1797280317-8d98.
- The holdings panel `.pfh` uses `color-mix(--pfac 15%, --pg)`, the same tint as the top card, in both themes. Item cards stay white in light and grey in dark.
- Add sheets (`openAddStage` and `openAddColl`): "(optional)" on Photos of yours, Description and Note is now a faint grey "optional" (`.popt`).
- The session sheet's "＋ Add another" now reads "＋ Add another item" (`.bkmore.go`): green `--upc` text with a green border and tint, 50px tall.
- Test: tools/check/baskets/holdings_tint.py.

## Holdings panel: grey again, thin border in the basket colour, raised (1797281656-52c8)
- JD reverted the tinted panel from 1797281219-dfb6.
- `.pfh` is the grey again (dark: pg 90% + white; light: pre-flip #1D1E22).
- It now has a 1.5px border in the top card's colour: `color-mix(--pfac 45%, --pg)`, using the `--pfac` set on `.pfw`.
- It is lifted with a soft shadow above and below. Light mode uses white rgba shadows because the page is inverted.
- Item cards are unchanged.
- Check: tools/check/baskets/holdings_raised.py.

## Holdings: off-white panel, flush when docked (1797282019-6a38)
- In light mode the holdings panel is now off-white, a few shades from white (pre-flip #0D0D10). The item cards are pure white.
- When pulled up and docked under the top bar (`.pfh.mppin`), the panel sits flush:
  - no top border
  - square top corners
  - no top margin
  - shadow only below
- Check: tools/check/baskets/holdings_dock.py (docked shots /tmp/ks/dock_*).

## Holdings panel: rounded while it moves, square only at the top bar (1797283589-8a08)
- **Bug in 1797282019-6a38.** The flush/square/no-border rule keyed off `.mppin`. But `.mppin` is on whenever the panel is in pinned mode, including mid-lift over the top card, so the panel lost its rounded, bordered top mid-screen.
- **Fix.** A small rAF scroll watcher adds `.attop` only when `.pfh.mppin` has actually reached the header bottom (±2px). The square/flush styles now key off `.pfh.mppin.attop`.
- **At rest** the panel sits flush against the top card (`margin-top:0`, gap 0) with its rounded corners and thin coloured border.
- **Card corner sliver.** Item cards: `.pfrf` radius 0, inside `.pfr`, which clips with `overflow:hidden` and radius 14. The swipe actions `.pfra` stay hidden while a row is closed and not being dragged (`:has(.pfrf[style*=translate])`), so no coloured sliver shows at the card corner.
- **Checks:**
  - tools/check/baskets/holdings_dock.py: rest/mid/dock/back at 393/340 in dark and light, 3 baskets. Rest is always gap 0 and radius 20; docked is always `.attop` with border 0.
  - tools/check/baskets/holdings_mid.py: steps through scroll positions.

## THE THREE SHEETS dock and look the same (1797285228-7fb2)
JD: "precise alignment". The three sheets are:
- the basket holdings (`.pfw>.pfh`)
- an item's Wants/Offers board (L2, `.book.gbk`)
- a market panel (`#band.mpband .hotb.mpb`)

**Docking (`lfMeasure`)**
- The 2px tuck under the header is gone. `S = ceil(top - headerBottom)`, and pinned sheets use `--mpcut = floor(hb0 + after) - 1`.
- Every sheet now docks between 0 and 1px under the header bottom. The header covers that fraction, so no page sliver ever shows.
- Measured docked tops (header bottom 65): basket 64.86, L2 64.19, market 64.44.

**Square when docked**
- The `.attop` watcher (rAF on scroll, plus a 400ms tick) now covers all three, on phones only. A sheet counts as docked when its top is at or above the header bottom + 1px.
- `.attop`: square top, no top ring, ring down the sides and along the bottom, still raised. The `.lfsh` rising shadow is hidden.

**At rest**
- All three have a thin grey ring (inset 1px rgba(255,255,255,.18)) and are slightly raised (0 6px 18px shadow; light mode uses the inverted white rgba).
- The holdings sheet touches the top card (gap 0).

**Holdings colours**
- JD: "go back to white full, thin grey border". The coloured border is removed.
- Light: sheet white (pre-flip #000), item cards white, each with a thin grey ring (`.pfr::after`).
- Dark: sheet pg 94% + white, cards pg 86% + white.

**No jump on Gaining/Falling, sort or range**
- Each redraw rebuilt `.pfh` without `.mppin`, so for a frame it was unpinned: 60px taller, rounded, and the rows jumped.
- The new markup now carries the old `mppin`/`attop` classes and `--mpcut` when it is the same basket (`.pfw[data-bk]`).
- Measured: 0px change in scroll, top or height, at rest and docked.

**Tests**
- tools/check/sheets_dock.py `l|k`: rest and dock of all three.
- tools/check/baskets/filter_nojump.py.
- The l2sheet pull_down and dock_test behave the same as before, 2px lower.

## Sheets: smooth square-off, exact dock, no bounce (1797286659-e974)
JD reported: "when it docks to top rounded corners flip to square then it kind of docks under slightly". Fixed for the holdings, L2 and market sheets.

**Smooth square-off**
- The watcher sets `--sq` (0..1) on the sheet over the last 28px before the header.
- On phones the top radius is `calc(var(--r) * var(--sq))` (`--r` 20px for holdings, 12px for the others), and the top ring fades with it.
- `.attop` still marks docked (top ≤ header + 0.5).

**Exact dock**
- For pinned sheets (holdings, market panel), the page now ends exactly where the sheet docks. `pinCut()` sets the height (`--mpcut`), reads back the docked top at max scroll and nudges it by whole px until the top sits within the header's last pixel (never a gap, never more than 1px under).
- It runs inside `lfMeasure` (so it is right before you get there) and again from the watcher at the end of the page.
- The old -1 made the page 1px too long: once docked you could scroll 1 more px and the sheet went under the header. That is gone; max scroll now equals the dock in every case tested.
- L2: S = `ceil(top - header)`.
- Measured at DPR 2 and 3, light and dark: basket 64.86, L2 64.19, #games 64.44, #pinball 64.81 (header 65), with max scroll equal to the dock.

**No bounce**
- `overscroll-behavior-y:none` on html/body while a pinned sheet is on the page. iOS rubber-band at the end of the page had slid the sheet under the header.

**Layering**
- The sheets are `position:relative; z-index:3; isolation:isolate`, so they always paint over the receding page layers.
- JD's screenshot showed a white stripe across the note text in the docked basket. It may have been an iOS layer artifact; not reproduced here.

**Tests**
- tools/check/sheets_dock_px.py `<dpr> <l|k>`: approach radii and docked/end positions for 5 pages.
- l2sheet/dock_test.py: S updated to the new formula.

## Rising, chip spacing, message headers, Done Deals in Messages (1797287331-5786)
- Holdings chips: "Gaining" is renamed "Rising". There is now a 14px gap between the chips row and the list.
- Messages:
  - Each market group header (`.thg>summary`) is grey like a market card header: rgba .05 fill with a .10 line under it. The conversations stay white.
  - The Active / Archived switch now reads "Done Deals" here too (`arcSw` now uses Done Deals everywhere). Empty-state texts were updated to match.
- PENDING: JD asked for mock-ups of a grey-outlined holdings sheet with white content (his earlier tries "didn't work"). Four options were sent (/tmp/ks/holdings_options.png, script tools/check/baskets/holdings_options_mock.py):
  - A: grey tray, white cards float on it
  - B: white sheet, list in a grey well
  - C: pale grey sheet, white table with dividers
  - D: grey frame, one white rounded inner card with dividers
  - Awaiting his pick.

## Holdings option A built: grey tray, white cards (1797288487-73e0)
- JD picked option A.
- `.pfh` is grey: light pre-flip #1D1E22, dark pg 93% + white. It keeps the thin ring, the raise and the smooth square-off.
- Item cards `.pfr` are white (light #000 pre-flip, dark pg 84% + white), 14px radius, 8px gap, soft 0 1px 3px shadow. The `::after` ring is off.
- Rounded corners ("not working" on JD's iPhone):
  - `.pfrf` now carries the 14px radius itself, so cards look rounded even where iOS doesn't clip composited children to the parent's radius.
  - The docked sheet's own scrollers (`.pfh.mppin>.pfscroll`, `.hotb.mpb.mppin>.mppanel`) have bottom radii, so content scrolling past the bottom corners is clipped by them.
- No WebKit is available in this sandbox (the Playwright download is blocked), so this is unverified on real Safari.
- Check: tools/check/baskets/holdings_A.py.

## Docked sheets: nothing peeks above, list fades (1797289299-ba9e)
JD sent "😳😞" with a docked basket screenshot. On his iPhone, beige bits of the receding top card showed in a sliver between the top bar and the sheet. The header there is about 61px, a different height from our 65.

**Fixes**
- `.attop` now applies within header + 2.5px. Docked sheets add a `0 -3px 0 var(--hdbg)` shadow, a 3px strip in the top bar's own colour that covers any sub-pixel gap. `--hdbg` is read from the header by the watcher; `.pfh.mppin` has `overflow:hidden`, so a pseudo-element would be clipped.
- While a sheet is docked, the receding page pieces (`.lfx`) are `opacity:0 !important`, so nothing of it can show.
- The docked holdings list (`.pfh.mppin>.pfscroll`) fades out over its last 30px instead of cutting a card. Once scrolled (`.scd`, set by the watcher), it also fades in over its first 16px under the chips.

**Not verified**
- There is no WebKit here, so the device-specific gap is covered rather than reproduced.
- JD hasn't said exactly what upset him; asked him to point at it.

## Sheets keep their shape and stop just below the top bar (1797290340-f107)
This is the docking model now; it replaces the square-off attempts. JD's screenshots showed corners squaring as the sheet neared the top and then, on release, the sheet "goes under the header": a square, borderless top merges with the bar and reads as tucked under it.

**New model, for the holdings, L2 and market sheets**
- The sheet NEVER changes shape: rounded corners and the thin ring all round, at rest and docked. `--sq` is pinned to 1.
- The `.attop` square styles and the 3px top strip are removed.
- It docks with its top edge inside the first pixel BELOW the header: `top ∈ [hb, hb+1)`, never under it.
  - L2: `S = floor(top - hb)`.
  - Pinned sheets: `pinCut` targets `[hb, hb+1)`, and the page ends exactly there.
- `.attop` (top ≤ hb + 1.5) now only hides the receding page (`.lfx` opacity 0), so the rounded corners show the plain page.
- Kept: overscroll none, and the docked list fading in and out.

**Measured at DPR 3, light and dark** (header bottom 65): basket 65.86, L2 65.19, #games 65.44, #pinball 65.81, with max scroll equal to the dock.

**Touch dock_test:** every swipe lands exactly on the dock (480), and the next swipe scrolls the column without moving the page.

**Tests:** `dock_test` S and `sheets_dock_px` thresholds updated.

## Desktop Baskets: full width, summary, three columns, Build a basket workbench; plum dark card (1797293973-2231)
- JD Dec 14: desktop Baskets felt sparse. Mocks A (builder rail), B (workbench), C (own/sell/want verbs) in /home/claude/work/bkd; built **B** with **Plum** for dark.
- `viewCollections` rewritten: `.bkw3` (1180 wide on ≥761px), `.bkstat` header tiles (Collection / Selling / Want lists), `.bkrow3` with `.bkcol` sections (Collections | Selling | Want Lists). Empty Selling/Want show `.bksteps` + `.bkcta` on desktop only. Footer lines in `.bkfoot2` (NOT .bkmore, that class exists). Collections count is now the number of collections, not items.
- `bkBench(el,rer)` (desktop only, mounted when matchMedia ≥761px): search with srIndex/srQOn/srBest (items only, kinds in BKIK, kind chips), 12 at a time; ＋ adds to the target basket (cond = item's default cond, want lists no cond), have baskets also go into All my stuff; tick/× removes (All my stuff asks if in other baskets, like the basket page). Targets = All my stuff + staged baskets; live baskets are left out with a note. Tabs + ＋ For sale lot / ＋ Want list (openNewColl, then targets it). Condition select loads via mpCtx. Footer: value, "+$ just now", Open basket, Sell These / Post Want Listings (sets goMkt, opens basket). State in st.bkwb (q,t,k,lim,nw), info cache st.bkwbI, results cache st.bkwbF.
- Plum dark: `.bkall2` and `.pfw.isall .pfb` (--pfbg/--pfb2) use color-mix(#A8517A 19%/32%, pg). Light unchanged.
- Phones unchanged (bench not built, stats/steps hidden).
- Test: tools/check/baskets/bench.py (--shots). Next idea JD liked: performance dashboard and holdings table with market data (mock: work/bkd/perf.js).

## Performance and market data on your baskets (1797295064-5757)
- JD: "Where are the market metrics?" Built from the mock (work/bkd/perf.js).
- `collInfo` now keeps each item's market object as `mkt` (wants/offers/prints) and its Cobra Kind market slug as `ms` (games via GMK[gmOf(p)].cat; fx via fxs).
- `bkPerf(c,cc,rk,W,only)`: six tiles (have: value, gain on paid, sell-now value = top bids, buyers wanting yours, demand = wants/offers, sold lately; want: would cost, buy-now cost = lowest asks, sellers, other buyers, demand, sold lately); You vs your markets chart (basket indexed vs value-weighted market idx from mpData+mpActData, resampled with pfRs); Where your value is (by grp); Rising/Falling most; Your markets (index, buyers, for sale, demand from each market's Activity). Range follows the header chips (PFTK maps to MPTF; All uses 1y for markets).
- Basket page: ≥1100px `.pfw.pfwide` grid with `aside.pfperf` (cached in st.pfpC); narrower and phones get "Performance and market data ›" (`.pfpl`) opening `openPfPerf` sheet. Holdings rows add `.pfmx`: "Top bid · wants · sold" (want lists: "Lowest ask · sellers").
- Desktop Baskets tab: `.bkperf` six tiles for All my stuff (only='tiles') with a link to the full page.
- Test: tools/check/baskets/perf.py (--shots). Dock tests unchanged.

## Board label on phones (1797301919-05b7)
- JD: the action says just "Board" on phones (≤760px) so labels stay on one line; desktop keeps "Basket Message Board". `.pfbdx` wraps "Basket Message "; the button keeps aria-label "Basket Message Board".

## Dec 14 batch (1797306307-aae5)
- Desktop Baskets: Want Lists | Collections | Selling (CSS order on .bkc3/.bkc1/.bkc2; 761–1060 Collections full row first); header tiles Want lists | Collection | Selling; empty Selling/Want panels lose the coloured top line. Step 3: "Sell These · as one lot or singles, all at once"; want "Post · your list, and sellers come to you".
- Basket page action is "Board" at every width (aria-label keeps Basket Message Board).
- Someone else's basket: "Offer to fill it" → "I have these items" everywhere (bid box, dock "Offer some or all of them", sheet title, pieces button); item cards no longer have "See the listing".
- Posted by / Sold by (≥761): grid avatar | info | buttons, buttons right and centred inside the card.
- Listing page photo: `ppAl()` puts `.ppR.ppfit` top at the h1 top and bottom at the .ppfacts bottom when side by side; the 800×600 `.cv` scales with k=min(w/800,h/600) and centres via --ox/--oy. Phones unchanged.
- Market hero: `.mjpost.a/.b` (Post a want / Place a sell, green/rose like the dock) go just left of Join in .mjrow (wraps on phones); they click the page's own deal buttons. Docked footer (.hotb>.bdock, not the phone .bjoin) hidden on Lots and Reviews.
- Lots tab desktop: lot cards bigger (art 120px, 140px ≥1200).
- Empty baskets show no stock basket icon: bkCol returns '' with no items; the basket page collage is omitted when empty.
- Test: tools/check/dec14_batch.py (--shots).

## Explore baskets, Performance sheet, cobra placeholder, basket page fill (1797308991-4aea)
- Basket page: performance aside from 761px (was 1100), aside width clamp(280px,34vw,400px), no "Performance / past month" header in the aside so tile tops meet .pfb; 761–980 tiles one column.
- Holdings ⋯ (desktop >760): `.pfm` menu floats (position fixed, placed under/over the button, corrected for any containing block), closes on outside click and scroll. Phones keep the bottom sheet (pfMenu).
- `CKCOBRA` SVG: marigold cobra (hood, spectacle marks, tongue) in a teal basket; `bkCol` uses it (`.bkmrc.bkcob`) for empty baskets, and the basket page collage when empty. Light mode eyes/marks pre-flipped.
- Baskets tab: performance tiles row removed. All my stuff card has a marigold `.bka2p` Performance button (beside Sell some) → `openPfPerf` sheet: 90dvh from the bottom, page blurred (#intm:has(.pfpsh)), desktop 2-column layout with 6 tiles across.
- Build a basket folds: `.bkwbtg` Hide/Open, saved in localStorage 'ck-bkwb' ('0' = shut).
- `bkExplore(el)` → `#bkex` (desktop and phones): filter pills Everything / For sale / Wanted / Collections (st.bkex.k); one shelf per market (primary market by value from x.ms), header with fanned thumbnails, counts and "Lots in this market ›" (data-lotsgo); `.bkexsc` snap scroller of `.bkexc` cards (collage, kind ribbon cyan/stone/marigold, price or bid or worth, owner, pieces, age), arrows on desktop hover devices, edge fades. The old "Shopping for a lot?" box is gone (shelves link to Lots).
- Tests: tools/check/dec14b.py (--shots); perf.py updated for the button.

## Empty baskets use the CK mark (1797309479-91ba)
- JD disliked the drawn cobra-in-basket. `ckMarkSm()` clones the real logo mark from `#hamb svg.ckmark` (like the home page hero), with its clipPath ids renamed per copy (ckb<n>), into `.bkmrc.bkcob` / the empty collage. The CKCOBRA drawing is gone.

## CK basket icon; collection centre and equal heights (1797310792-bc5f)
- Empty baskets show the CK basket (`CKBASKET`, see brand/ck-basket/): logo rows as a basket with handle, the logo snake rising out, body behind the handle, head in front on the blue rim. JD loved it.
- Desktop Baskets row: columns 1fr | 1.5fr | 1fr (≥1061) so All my stuff is widest in the middle; all three stretch to the same height. Want Lists and Selling sit in a grey tray (`.bkcb`, like Holdings) with white basket cards and a dashed `.bkghost` "+ New …" filling the rest (desktop only). The collection card's chart grows into the extra height.

## CK basket handle under the neck (1797311099-9e67)
- JD: the handle goes through the gap under the snake's neck. Handle is drawn behind the whole snake and lower (control points rimY-15), so it shows on the left, through the gap under the neck, and behind the head on the right. Head unchanged, on the blue rim. brand/ck-basket updated.

## CK basket: neck behind the handle (1797311418-f77a)
- Layers now: snake (cut at the rim) → handle (low, rimY-15) → head again on top (CLIPh polygon along the back of the head). So the handle crosses in front of the neck, through the gap, and behind the head. Head unchanged.

## CK basket: mouth on the rim (1797311787-576e)
- Snake (and the head clip polygon) lowered 1 unit so the mouth touches the top of the blue rim. `gen.py 15 1`.

## Dec 15 — phone header, A–Z, Optional, no fade (1797343361-9807)
- Phone header (≤760): flex row; wordmark Inter 700 19px; picker fills to avatar (38px, Inter 600 15px); badge inside the hamburger. Font URL loads Inter 400–700.
- Add-to-basket picker: every list A–Z (AZ comparator). Kinds A–Z; grouped lists sort groups and rows A–Z; 'Biggest makers/lines' = top 30 by count then A–Z. 'Suggested for this basket' stays in relevance order.
- Description (#asnote) / Note (#acnote): label has no 'optional'; placeholder just 'Optional'; nothing prefilled.
- Explore shelves: edge fade mask removed (.bkexr .bkexsc mask none).
- Tests: tools/check/dec15.py; tools/check/gfonts.py serves Google Fonts locally from @fontsource (fonts.googleapis blocked in sandbox).

## Dec 15b — A–Z everywhere, risers/fallers, hero buttons, quieter header, scroll safety (1797346808-081d)
- A–Z by default: every "All ..." page (games retro/modern, pinball, phones, arcade, Pokémon, cars, Funko, MTG) and the set checklists (Pokémon, MTG) open A to Z, with A to Z first in the Sort menu. Group pages default A to Z with the A to Z / Most first toggle: Makers, Every console (makers and consoles inside), Series (retro and modern), Publishers, Designers. Genres (modern, pinball, arcade) and phone Types are A to Z.
- Filter menus that are name lists sort A to Z via azSel() in litSel (AZSEL ids: agpub, pag, aramk, arabrd, pnaform, pnaos, pkaty, mtaty, fax, favar); first option and All/Any/Not/Regular only stay on top, <unknown> last. Left in natural order: eras, decades, number made, rarity, MTG colours (WUBRG), Pokémon series/sets (newest first), regions, players.
- Kept on purpose: market Top 100 and movers (ranked), Lots (deal order), watchlist and basket holdings (user's own sort), maker detail pages (by year), MTG sets by year.
- azKey comparisons are numeric (7 before 187).
- Add sheet: makers/brands/lines list shows every one big enough to browse (phones ≥10 models, arcade/pinball ≥8), A to Z, headed Brands/Makers/Lines/Makes. Apple was missing because only the top 30 by model count showed (Apple has 52 models, 48th).
- Market Activity: "Top gainers/losers" → "Top risers/fallers".
- Phone market hero: .mhl is display:contents on ≤760; Post a want / Place a sell / Join sit on one full-width row (grid row 5); heroFit() steps --mjfs from 14px down to 11px until they fit. A lone Join stays its own size at the right.
- Phone header quieter: 54px, menu 34px/20px icon, wordmark Inter 500 17px, picker 34px Inter 500 14px, avatar 30px.
- Scroll safety (JD: "cannot scroll up", "lost bottom toolbar" on iPhone; not reproducible in Chrome): lfS() = min(LF.S, real page end) for the dock check, move clamp and glides; docked also when the panel has .attop. The .attop watcher no longer re-cuts (pinCut) while touching or within 450ms of any scroll, and at most every 1.5s. A heal() watchdog undoes a frozen page (app fixed/transformed, body.ckback/ckdraw, tabbar/header transform) once nothing has moved for 2.5s, and at once on visibilitychange/pageshow (not while the drawer is open).
- Tests: tools/check/dec15b.py (--shots). dec15.py A–Z compare no longer strips dots.

## Dec 15c — hero buttons (1797347216-3541)
- Market hero Post a want / Place a sell use the app's muted fills (--mbuy / --msell, dark text) at every width (ratings markets keep their like/dislike colours).
- Phones: 32px high, 13px type (heroFit starts at 13 when the post buttons are there), order Post a want | Join | Place a sell.
- dec15b.py checks order, 32px height and the muted fills.

## Dec 15d — Popular lists A–Z, filter row spacing (1797348389-22cf)
- Find sheets (Post a want / Place a sell in every market): the starting "Popular" list (and Magic's "Most valuable") keeps its picks but runs A to Z via popAZ() (string t, else n, else make+model; numeric compare). Typed searches still rank best match first.
- `.w>.extool` (Filters / Sort row) has 14px above it, so it no longer touches the search box.
- Test: tools/check/dec15d.py.

## Dec 15e — basket card cleanup, quiet cards (1797350706-3fd7)
- Basket page card (.pfw>.pfb), every kind: dark mode uses the selling cyan (--kind), light mode the All my stuff colour (--ckm).
- Upper right, by the gear: .pfkind chip — Selling (.ks, --kind), Want list (.kw, --stc), Collection (.ka, plain white; light mode #000 pre-flip so it shows white).
- The status box (.pflive) is gone. Its status is the kicker line (.pfstat: dot, then Private / Staged · Private|On your profile / Live · listings or lot and ask). PFSTAT and PFCTA consts sit next to PFLIVE (PFLIVE is no longer used).
- Action row: ⋯ (details.pfmore, menu .pfmenu opening upward: Copy (or move), Photos, Board, Share; closes on a pick or a tap elsewhere), then the action (Sell some / Sell These / Post Want Listings / Cancel ...), then + Add (pill in the card's accent).
- Quiet cards: MPQ sayings (mk for markets, bk for baskets whose markets are quiet, bk0 for empty baskets) + mpQuiet(what,pool), picked at random each draw; the first is "Brand new market, brand new day! Once there’s more activity in this market, this panel will show {what}."
  - Market Activity: in brand-new mode (E, "See this page as a brand-new market") every card draws with a saying, then the grow card. In sparse markets, flat charts, empty or zero lists, no Top 100 moves and no top review get a saying.
  - Basket performance: empty basket → the four cards with bk0 sayings (desktop aside now shows for empty baskets too); no live market for its items → You vs your markets and Your markets get bk sayings; no movers → one Rising and falling saying.
- Older tests updated for the new card (.pfb .pfk instead of .pflive; Board via the ⋯ menu; phone hero fits on the full-width row).
- Test: tools/check/dec15e.py (--shots).

## Dec 15f — Baskets page calmer (1797353796-7e2e)
- Selling and Want list baskets (bkRow2 → .bkr2) are cards like All my stuff's, about half its height (76px vs 172px on a phone): collage, name, "N items · M markets" (lot ask when live as a lot), and on the right the value (.bkr2v) over the status chip. Neutral ground (dark: pg 90% + white; light: white), 1px border in the side's colour (selling --kind, want --stc), radius 20.
- All my stuff (.bkall2) tighter: 12/14 padding, 44px collage, 24px value, 36px buttons, smaller sparkline on phones.
- Section headers are .bkfold buttons with a chevron. Phones: tap to fold, remembered in localStorage ck-bkfold {c1,c2,c3}; folded shows only the header. Desktop (≥761): never folds (chevron hidden, no clicks), columns stay equal height; the grey tray behind the cards is gone there, the ghost "＋ New" fills the rest.
- Test: tools/check/dec15f.py.

## Dec 15g — In this basket split, lot items unpriced, empty basket Add (1797354916-a3b2)
- Someone's basket page (MODE shelf), "In this basket": .bxsplit with .bxsp grid 50/50 (min(72vh,620px) high). Left .bxsl rows (.bxli: 40px art, name, condition); right .bxsv scroll-snap previews (.bxpv: square art, name, condition · sub, "Worth about $fair", .bxpvgo "See the listing ›" to #post-… or "See the details", plus the page's per-item actions). bxSplitBind(): a row tap scrolls its preview to the top and lights the row; scrolling the previews moves the highlight. Replaces the .bxtile card wall (bxTile kept, unused there).
- Item listing (#post-…) that sells only inside a lot (BKW, not private): no price line. Instead a "Part of a lot" chip (want: "On a want list") and "No price on its own. The price covers all N together". The basket box and the buy bar still carry the lot price. Piece listings keep their own price.
- Own basket card, empty: no Sell some / Sell These / Post Want Listings; .pfacts.pfnone makes Add fill the row in the muted green (--mbuy), labelled "Add items" (want: "Add what you’re after").
- Tests: tools/check/dec15g.py; dec14_batch now checks no .bxtile cards instead of no "See the listing".

## Dec 15h — the split, refined (1797355879-36fe)
- In this basket: a 1px line (.bxsvw border-left) between the list and the previews. The previews sit in .bxsvw with ::before/::after 22% spacers and snap to centre, so the chosen one sits mid-pane with its neighbours peeking. Round ↑ / ↓ buttons (.bxnav) over the pane step to the previous / next item and hide at either end. A row tap centres its preview; the highlight follows whichever preview is nearest the middle.
- Per-item action buttons in a preview wrap instead of overflowing.
- Own basket kicker: a live basket sold as separate listings reads just "Live · N listings in M markets" (no duplicate "· items · markets" that could disagree).
- dec15g.py checks centring, both arrows, the last-item arrow hiding and the divider.

## Dec 15i — neighbouring previews step back (1797356375-9351)
- In this basket: the chosen preview gets .cur (set in bxSplitBind's mark). The others are opacity .42, grayscale .7, scale .95, with their Listed tag hidden; a .25s ease between (off with reduced motion).
- dec15g.py checks only the chosen one is full strength.

## Dec 15j — slot-machine wheel (1797357280-122d)
- In this basket previews: wheel() in bxSplitBind runs on every scroll frame. For each preview, d = distance of its centre from the pane's middle in half-pane units; k = min(1,|d|). It sets rotateX(-d·32°, clamped ±1.4), scale 1-0.2k, opacity 1-0.6k and grayscale 0.8k. .bxsv has perspective 900px. With reduced motion: scale and fade only, no tilt. Cards beyond 1.4 are left as they were (no style churn).
- Each article sits in a plain .bxpvs holder that carries scroll-snap-align:center, so a tilted card never shifts its rest point (snapping used the transformed box before).
- The Dec 15i class-based fade is replaced by this; .cur still hides the Listed tag on the others.

## Dec 15k — wheel neighbours smaller, rating hint (1797358459-4dcd)
- Wheel: k = min(1,|d|/0.55), so the neighbours reach full step-back at their resting place. Scale is 1-0.25k (neighbours 75%), opacity 1-0.7k (30%), tilt 28°. The same scale applies with reduced motion (no tilt).
- Deal rating comment (#dnote): placeholder "Optional comments" in grey (was "Like: Smooth deal, exactly as described").
- dec15g.py checks neighbours ≤0.31 opacity and 75% width.

## Dec 15l — no purple (1797359546-e088)
- Baskets page All my stuff card (.bkall2), dark mode: the selling cyan (--kind 15% on pg, 30% border), the same as every basket's own card. The plum (#A8517A) is gone everywhere, including the old .pfw.isall override. Light mode is unchanged.

## Dec 15m — Holdings Preview | List (1797360419-2b15)
- Holdings chips row has a .pfview switch: Preview (default) | List, remembered in localStorage ck-pfview.
- Preview: .pfscroll.pfspv holds pfSplit(HL), a .bxsp.pfsplit (NOT .pfsp: that class is the card's sparkline). Same list + wheel previews as other people's baskets (bxSplitBind drives both), following Sort and All / Rising / Falling.
  - Rows: art, name, "$value · condition". The highlight is cyan in dark mode and the card accent in light.
  - Previews: name, group · condition, "Worth about" ("Would cost about" for want lists) + change, the Top bid / Lowest ask line, then Details or See the listing and a ⋯ (.pfm; on phones it opens pfMenu, whose title now also reads from .bxpvb>b). The ⋯ holds the item actions + What I paid + Sell this one + Copy or move.
  - Docked, the split fills the sheet (pinned .pfscroll.pfspv is a column flex, no fade mask). .bxsp has grid-template-rows minmax(0,1fr) so its panes never grow past it.
- List: the old rows with swipe actions, unchanged.
- Tests: tools/check/dec15m.py (--shots). baskets/perf.py and baskets/portfolio.py now start in List.


## Dec 15 (1797363772-83cd): pull-up sheets on Blotter, Watchlist, Baskets; What I paid; photo zoom
- puSheet()/puTile(): phones only. Blotter: P&L vs fair value today, Sold, Bought, Open now (blotterPL()). Watchlist: Watching, Worth, Rising most, Falling most; sort/Edit in the sheet header. Baskets: All my stuff / Selling / Want lists tiles. Desktop unchanged. Test tools/check/dec15n.py.
- What I paid: first in every ⋯ menu ("Please set" in marigold dashed until set). openPaid(): −/+ price control, inputmode=decimal (number pad), last market price (pfRef: last print, else fair value) as placeholder and a Use it chip, live gain vs fair value. Preview cards show a What I paid box (Please set + "Last market price $X for now"); list rows show "Paid? Set". setPaid(k,after) syncs All my stuff and other have-baskets.
- Details card (openDetail now takes bind(box,draw)): wider (680 desktop, 94dvh phones), dtGal() big swipe gallery with every photo plus the drawing, counter/dots, Add photos (opens openItemPhotos, up to ITMAXPH=6) and What I paid / Last market price rows.
- ckZoom(S,i,name): full-screen viewer, swipe between, tap to zoom 2.5x at the point, pinch to 5x, drag to pan, arrows/Esc on desktop. Test tools/check/dec15p.py.


## Dec 15 (1797365503-e7f2): preview cards fit; slim message board
- bxSplitBind fit(): each preview card fits the pane between the arrows (room = pane − 90px). The picture shrinks first, kept square and centred (.bxfit, min 64px). On short panes .bxtight drops the card's second line. A ResizeObserver refits and recentres on dock/undock.
- Phone card text: "Worth $X +%" / "Would cost $X" (no "about"), one-line ellipses, Top bid line hidden on phones, the paid box guide reads "Last sold $X".
- Holdings sheet on phones: message board one 46px row, footnote hidden; desktop keeps the footnote. Test tools/check/dec15q.py (4 phone sizes, both themes).


## Dec 15 (1797366228-aa26): red reminder
- pfLi: unpriced, unsold holdings (not want lists) get <i class="bxpdr">Set price paid</i> in --dnc red under price · condition on the left of the Holdings preview; it goes once a price is set. Checked in dec15p.py.


## Dec 15 (1797366918-a8ba): Baskets sheet header and spacing
- puSheet takes icon: Baskets passes ckMarkSm() (the CK basket, unique clip ids) shown 30px before "Your baskets".
- Phones, .pubk sheet: section heads 34px tall (14px above, 6px below; first 2px), cards 8px apart, header 4px below, Explore 20px above.


## Dec 15 (1797369262-22a7): framed split, single-item sell, closer queue
- .bxsp (both splits) has a hairline top and bottom joining the list/preview divider; .bxsl gets 8px top/bottom padding (no padding on the preview side, so centring is unchanged).
- bkCopyMove (Sell some / Copy to a basket / Copy or move): exactly one pick on a have-side source shows a "Sell this item ›" pill (muted sell red) at the right of the "1 item picked" row. It opens the sell sheet via mpPostHere(collInfo href,'b'). Two or more picks hide it and show "Two or more go in a basket…". Test dec15r.py.
- Wheel: neighbours at 60% size (sc=1-.4k), translated toward the focus card by ((1-sc*cos(tilt))*h/2+6)*min(1,a), giving a gap of about 10px on phones. dec15g checks 60% and gap ≤16px.


## Dec 15 (1797370942-54c9): listing photos, keyboard Done, padding, divider
- BUG FIXED: listing photos had been missing on phones since acb62e2 (Dec 14 "listing photo fit"). ppAl() measured the stacked .ppL/.ppR (display:contents, no box) as side by side, set .ppfit with height 0, and .ppcarw went to 0px. It now skips the fit when either column is display:contents or R has no width. Desktop keeps the fit. Test dec15s.py.
- #kbdone: coarse-pointer only. A "Done" pill appears on focus of any text field, sits 10px above the keyboard (visualViewport), blurs on tap, and hides on focusout.
- .bxsp>.bxsl padding-top 14px (!important to beat the base 2px rule) so the first card clears the split's top line.
- .bkex: border-top hairline centred in the gap (24/24; 16/16 in the phone Baskets sheet).
- dec14b menu check now scrolls the preview ⋯ into view first (it sat just below the fold at 1000px tall).


## Dec 15 (1797371519-53d4): Sell in the picked row
- bkCopyMove: with exactly one pick (have side), that row is wrapped in .trpkw with a sibling "Sell ›" button (.cmsell, data-cmsell=k) absolutely placed where the price was. The price is hidden there and moves under the name ("… · $1,670"). The header pill was removed. dec15r updated; baskets/portfolio now uses the #pdin/#pdgo paid control.


## Dec 15 (1797373761-e037): picked count stands out
- bkCopyMove: "N items picked" is .plab.cmn, bold 16px in --ckm, with the number in a filled --ckm round badge (aria-live polite). It matches the ticked checkboxes. dec15r checks it.


## Dec 15 (1797374883-6415): Card colour lab removed
- Removed: the admin "Card colours (lab)" ☰ menu item and its handler; the whole CARD COLOUR LAB JS (CKC*, ckPre, ckApply, ckWatch, cardLab, ckMini, ckMatrix, ckHex2Hsv/ckHsv2Hex, ckDragPanel, ckPlace, ckSaveLocal; the db settings/cards listener); the ckApply() call on theme switch; the .cklab/.cklabpill CSS; and the html.ckol/html.cksh outline and shadow overrides. -141 lines.
- Kept: the board card colours as fixed CSS (:root --ckd-bg #112233, --ckl-bg #000000 pre-flip = white) and the rules that apply them. These equal the lab's defaults. Any colour saved "for everyone" in db settings/cards is no longer read. localStorage ck.cards / ck.labfull / ck.labpos are unused now.


## Dec 15 (1797376330-0aa8): visitor basket sheet and small fixes
- Someone else's basket, want list or collection (not binder), on phones: before bxSplitBind, .bxsec.bxsplit becomes a puSheet ('pubx', title In this basket / On the list, item count). Body: the split, the board, and the note (note hidden). Posted by, sold items (bkxsold) and past deals (bkhist) move above the sheet. The scroll area is pfspv, so the split flexes to fill when docked. The bottom padding of .w and #app is trimmed when pinned, so the sheet ends about 24px above the Make an offer bar. Desktop is unchanged. Test dec15t.py.
- Market board Condition label (.ghead .gp .gpl): 70% --smoke, weight 400.
- Desktop header: wordmark and market picker at weight 500 (phones already were).
- Home .hmlede: JD's exact three lines, separated by <br>.


## Dec 15 (1797378771-b21a): pull-up sheets on desktop too
- JD chose "Full pull-up" on desktop. Width gates removed from lfMeasure, puSheet, the Blotter/Baskets/visitor wraps, the LF MutationObserver and the attop/pinCut watcher (ph=true). The phone-only sheet CSS (31 rules with mppin/attop/lfsh/pfspv/.pug/.gbk/.mpb/pfpull/pubx) is copied into an @media(min-width:761px) block ("PULL-UP SHEETS ON DESKTOP TOO"). pubk spacing stays phone-only.
- Wheel/trackpad: a non-passive wheel listener in the LF IIFE. Until docked it scrolls the page, even over the sheet's lists. Docked, lists scroll natively. Wheel up at a list's top lowers the sheet. It works when LF is off too: a pinned sheet far down the page, like desktop Holdings, still ends the page at its dock. After 180ms it settles when LF is on.
- Desktop Holdings: .pfw.pfwide>.pfh spans both columns in row 7 under the card and the performance column (pfperf rows 2/7).
- Desktop Blotter keeps its side menu: puSheet goes into .pbody (parent pb, no top), and pbody is not removed.
- bxSplitBind fit(): one() now removes .bxfit before measuring (it was measuring the collapsed width on refits, which undid the fit).
- Item board header and home sample: "Offers" is now "Sellers" (.lvl>.r.kb label, aria-label, .hmhd .b).
- Home on phones: hero padding-bottom 20px, stats margin-top 0 (was 48px to the line).
- Tests: dec15u.py (desktop wheel on 6 pages, both themes). dec15n/t now expect the sheet on desktop.


## Dec 15 (1797380476-40d4): desktop pull-up cards reverted to a switch, off
- JD: revert the desktop cards but leave a switch; off, phones only. deskCards() reads localStorage ck-deskcards==='1'. sheetsOn() = innerWidth<=760 || deskCards(). html.deskcards is set at start and toggled by the switch.
- Gated by sheetsOn(): lfMeasure (also drops mppin/attop when off), puSheet, the Blotter and visitor wraps, the LF MutationObserver, the attop watcher (ph) and the wheel handler. Desktop Baskets wraps only with !wide||deskCards().
- The desktop sheet CSS block and the Holdings full-width rule are scoped to html.deskcards.
- ☰ menu (drawer): a "Pull-up cards on desktop" switch (.dkdesk, data-deskcards-sw) under Light mode. It is hidden on phones. Toggling sets the class and calls route(). Kept from the desktop work: the bxfit measuring fix.
- Tests: dec15v.py (switch). dec15u.py sets ck-deskcards=1. dec15n/t expect no desktop sheet by default.


## Dec 16 — the home card's style across the app (live 1797385335-7ba7)
- **Level 2** (`l2Depth(o)`, run from the itemPage wrapper): the item board drawn like the home sample market. Old board stays in
  the DOM hidden (`.book.dpon` hides `.bkh/.lvls/.lvmore/.lvgrab/.bkgrow`); new rows (`[data-dpk]`) click the old `[data-lk]` rows.
  Real depth bars, ten rows then "Show all", footer = last deal + real recent-deals spark (dealPrints + M.prints) + fair value.
  Grow-in once per item (`ck-l2seen`). `itemLots` writes "Also in N lots" into `.dpb .dpmore`. Off switch: `const L2DEPTH`.
- **Reviews** (`l2Reviews(o)`): same ladder in green/rose; bars = agree counts; ▲ clicks the old `[data-ag]`; row opens review.
- **Deals** (`dealLadder/dealStrip/dealCard`): strip You/Spread/Them in the deal box (`section.flow`); History opens
  "How the price moved" with the real buttons cloned (`.thpane.ngbtnw` wrapper) and "Every step" list under it. Buyer always
  marigold left. Deal rows only from a real deal record (st.deals). Trades/jobs keep the plain history. Sheet closes on hashchange.
- **Watchlist** phones: `.wsx` mini market replaces `.wq` boxes (desktop keeps columns).
- **Listing strip** (`ppSpread`, wraps viewPost): best price on the other side, spread, place in its side; uses `wlData([{ref,c,e}])`
  (wlData now takes a list; wlCalc returns `bids`/`asks`). Prices are rounded before ranking.
- Tests: tools/check/dec16/{l2live,deal,more}.py. dec14_batch now clicks `[data-dpk]`.

### Dec 16 follow-ups (live 1797386426-08d7)
- The board card is the sheet: `.book.gbk.dpon` has no frame/glass/padding, radius 22 matches the card; `.bkgrip` sits inside the card's top.
- Listing strip class renamed `.lpx` → `.lpsx` (the info bar's Last price cell is `.lpx`; the clash broke it).
- Reviews: Ugh pill right-aligned. White (light mode) basket filters `.bkexh .pill` and price boxes `.glpin`. Deal step `.admact` rows centred.
- Tests: dec16/frame.py, dec16/dealbtn.py; go_live2 accepts the new board.
- (live 1797387139-a10a) Lot cards `a.lotc` and listing cards (`.ppfacts`, `.lpsx`, `.ppc.ppdesc`, `.ppc.ppwho`) are white raised cards in
  light, navy in dark. Listing strip now sits under the info box (`.lpsx.under`, order:5 for the phone's display:contents layout).
- Mock (not shipped): tools/mock/mpband.css/.py — market panel as a white card; A soft tiles, B tinted tiles, C open hairlines.
- (live 1797388009-1f19) Market panel `#band .hotb.mpb` = white/navy card with gradient edge; `.mpst` tiles tinted by own colour (B).
  Dark-mode lift: `.srpage :is(label.favsrch,.srres,.aglist)` #18223a (page #0e1524), dark only.
- (live 1797388734-f426) Level 2 type now Inter (`.dppx` 600 16/17px, names 500). Market Reviews tab (`mpRev`) renders the ladder
  (`.mprvb2`, rows keep `[data-mprv]`). Top 100 rows `.mptrb` carry a green bar (`--sc` scaled to the list's own score range), top 3
  outlined. `.mpli`/`.hti` titles bold, facts regular. `.ppfacts` back to plain (no white card).
- (live 1797390280-257c) Item header "tuck" (JD picked option 2): `.w:has(>.book.gbk) .ghead` white/navy, radius 22px top, no border,
  padding-bottom 46px with margin-bottom -26px so the board overlaps ~16-18px; board card casts an upward shadow. Figures under one
  hairline; switch + conditions boxless at the foot. Mocks: tools/mock/ghead*.css. Test: tools/check/dec16/tuck.py.
- (live 1797391210-0c47) DARK MODE RISE: whatever is white in light mode is #18223a in dark (page #0e1524). Mirrors the big light-mode
  `:is(a.cat,...)` white list, plus item header, `.dpb.hmbook` and market panel (gradient edge kept), lot/listing cards, basket filters,
  price boxes. Map list `.maprows .maprow` rows are white/risen cards. The home page's sample card keeps its own navy. Test: dec16/rise.py.
- (live 1797391708-9238) `.pbody .pcard` (My wants, My haves and other profile cards) get a visible grey 1px edge.
- (live 1797391756-e00b) Home hero `.hmcta` buttons centred under the text.
- (live 1797391872-5c5b) Market panel `.mpcard`: content white (light) / #18223a (dark); `.mph2` header strip grey (light) / #0e1524 (dark).
- (live 1797391937-42e6) Market Lots tab: each `#band .lotr` is a slightly raised card (white light / #1c2742 dark, hairline + soft shadow, hover lift).
- (live 1797392113-9644) Home hero, 761-1000px (sample card dropped under): `.hmht` is fit-content so the buttons centre under the text.
- (live 1797392198-c969) Market `.mpcard` outlined 1.5px in its header colour (dark #0e1524, light grey).
- (live 1797392419-0c95) `.bkexc` and `a.lotc`: picture block clip-path rounded to the card's top corners (Safari let hover-scaled tiles escape), and the edge line moved to an ::after drawn above the pictures.
- (live 1797392735-2e1c) Phones: Level 2 prices 14.5px (top row 15.5px). Mock (not shipped): tools/mock/l2lines.css — middle line / middle + top/bottom.
- (live 1797393890-0f0a) Level 2 + item Reviews ladders: all rows (CAP 1e9, no Show all) scrolling inside `.dpob` (phones min(62vh,560px),
  desktop 640px), thin line top and bottom of the rows and one down the middle (background, attachment local). LF pull-up: a `.ghead`
  with its own background is held/receded as one element (was: its children only, so the white card rode up). Tests: dec16/l2scroll.py,
  dec16/tuckpull.py.
- (live 1797394718-d15f) L2 no inner scroll (all rows, lines kept). Swipe-back/drawer: `freeze()` captures each `.lfx` element's opacity
  and transform into --fzo/--fzt and `body:is(.ckback,.ckdraw) #app .lfx` holds them (iPhone scroll-linked anim jumped to its end, header
  vanished). Home one-column (761-1000px): hero buttons left-aligned.
- (live 1797395738-6abc) BUG FIX: your own rows on Level 2 used class `.me`, which is the app's 36px avatar button style, so your posts
  collapsed to marigold circles. Renamed `.dpme`. Trade rows (`trRow`): "You're buying/selling" (trBuying: on your post you are its side,
  on theirs the opposite) and the price in the other side's colour (buying = cyan, selling = marigold). Following `.rlist` and Done Deals
  `.arct` on white/risen with grey/dark header strip. Review sheet: count under the review ("▲ 99 people agree"), button "Click to agree" /
  "Click to disagree". Review ladders (item + market) get the top/bottom/middle lines. Tests: dec16/mine.py, tradepx.py, rvsheet.py.
- (live 1797397893-d453) SWIPE BACK: `freeze()` now calls `lfOff()` (pull-up effect fully off: no .lfx layers/animation while the page is a
  frozen picture) and `lfMeasure()` returns early during body.ckback/ckdraw; `unfreeze()` rebuilds via lfMeasure on the next frame.
  (The earlier --fzo/--fzt hold did not fix the blank header on iPhone and was removed.) Test: dec16/swipeback.py (queries body>#app; the
  underlay has its own #app copy).
- (live 1797397977-ad14) Listing carousel `.ppcar .cvbox` white (light) / #18223a (dark); `.ppcap` caption is a small dark pill.
- (live 1797425581-de02) Swipe back / drawer: `freeze()` now pins `.joinrow` (the fixed Join this market / Add your review bar) with the docks; it landed mid-page when the board was docked. dec16/swipeback.py checks the bar's bottom stays put.
- (live 1797435698-bb33) WANT/SELL COLOURS = THE BOARD'S everywhere: `--buy:#F5B82E` (marigold), `--sell:#67E8F9` (cyan) in both themes
  (was green/rose); new `--up/--dn` keep green/rose for trades (give/get, done). Deal-fill tokens: `--mbuy` marigold mix, `--msell` cyan
  mix, `--mtrd`/`--mwant` (trade buttons) a quiet slate #A5B4C8 so trades stay apart. Join sheet keeps green/rose in review mode (`.jrt`).
  Reviews (Good Stuff / Ugh) untouched. Blotter rows `.pbody .mypost` white (light) / #18223a (dark). Test: dec16/colors.py.
- (live 1797435776-522c) Trade page: the item the trade is about (`i.lock`) links "See the listing" to `t.post.href`. The other side's offered pieces (trTheirs: from their collection, never listed) still link to the item market; JD to decide what they should open.

- Dec 16 (1797436724-9e83): trade page pieces that aren't listings open a Details card (openDetail: art zoom, condition, value, what happens in the trade, owner, Its market); the listing's own piece keeps See the listing. Trade page .trtot/.trcar/.trmsg/.trhist on white (risen #18223a in dark). Trade offer rows: first column is trStage(t) — Your turn/Waiting/Confirm/Declined/Withdrawn/Traded over who/what (Offer received, You countered, By Sam…); closed rows dimmed; .dlst dropped from trRow. Test: tools/check/dec16/trstage.py.

- Dec 16 (1797438108-043c): white rows now also in the phone pull-up sheet (.pug) — the .pbody rlist/arct/mypost rules became :is(.pbody,.pug). Join sheet choices pop: tinted fill, coloured edge, 6px side bar via --tv (light mode gets its own vivid sources #B36900/#1BA4C5, review #2E9A57/#E0607C). Own post: Edit / Cancel / See all on one nowrap row (fits at 360px), Cancel is .pacan shaded rose, Edit white like See all. Tests: dec16/joinpop.py, dec16/mybtns.py.

- Dec 16 (1797438921-6057): Blotter/Deals section cards (details.pcard.pcol in .pbody and .pug) white / risen navy; rows inside get a thin grey ring. Own-post Cancel is now white like Edit/See all, red text only.

- Dec 16 (1797439731-782f): a want with no photo now shows its item's catalogue picture (CAT via hrefRef+collInfo in viewPost, caption 'Catalog picture', no price tag on it); with no item it shows a quiet 'No photo yet' frame (.ppwant.nophoto; own posts add 'Edit the post to add one'). The old price card in the frame is gone. Open-price text under the title smaller: 22px phone, 28px desktop. Test: dec16/wantart.py.

- Dec 16 (1797441421-b36c): light mode only — Level 2 prices (.dpb .dppx) regular weight 400; dark stays 600.

- Dec 16 (1797443393-bbd2): light-mode bold Level 2 prices put back. Light mode .hmbook now has the dark-mode sheen: ::before glows (marigold top-left, cyan bottom-right) and the marigold→cyan 140deg edge, using invert-safe sources #B36900/#1BA4C5. Covers every .hmbook (item Level 2, home sample, market reviews, deal ladder).

- Dec 16 (1797443607-d360): light-mode board glow toned down — corner glows 7%/6% over a 50%x40% spread (was 16%/14%, 60%x50%), edge 50% (was 70%).

- Dec 16 (1797446433-bdb8): #kbdone now placed by top = visualViewport.offsetTop+height-h-10 (iOS shrinks innerHeight with the keyboard, so the old bottom-based spot sat under the keyboard); re-placed at 60-600ms after focus and on scroll. Member page (.mpage) stat tiles, .mlist, .rlist white/risen. Phones, light mode: L2 marigold glow 3% and edge 32%. Tests: dec16/kbdone.py, dec16/member.py.

- Dec 16 (1797446802-f080): phones, light mode L2 marigold glow 5% (48%x38%), edge 42%. Desktop light stays 7%/50%.

- Dec 16 (1797449139-8fae): light mode .hmbook switched to option 4 'light strip' (mock: tools/mock/l2glow.py): 4px marigold→cyan bar on the top edge (#7E4100→#007390) fading into a 64px wash, plain hairline edge, no corner glows (phone and desktop). Light-mode depth bars quieter: a 19%/3%, b 17%/3%. Dark untouched. Test: dec16/strip.py.

- Dec 16 (1797450026-2b41): light mode, the board's upward shadow onto the item header toned down (0 -8px 20px -14px, .13; was 0 -12px 28px -16px, .28). Pending JD: header options mocked in tools/mock/l2head.py / l2head45.py — he is looking at 4 (header wash) + 5 (figures band); not built yet.

- Dec 16 (1797450478-b217): built header 4 + 5 in light mode: .ghead gets two radial washes (amber top-left, cyan top-right, 7%) over #000; .ghead>.figs sits on a marigold→cyan band (8%/3%), radius 14, no top line. Board strip stays (glow toning from the mock — thinner 3px strip, 6% wash, softer Map halo — NOT applied yet). Test: dec16/headtint.py.

- Dec 16 (1797450615-eade): light-mode glow toned down as mocked: board strip 3px at 75% with a 6% wash over 56px; Map button halo softer (35%, -7px spread).

- Dec 16 (1797451279-f57d): light figures band — height:auto + 10px padding so the ▲/▼ change sits inside (the .figs.f4 rule fixes 52/56px height); band colours 5.5%/2%; board's upward shadow .08 (0 -6px 16px -12px).

- Dec 16 (1797452995-504a): page push transitions (JD wants to work on page transitions next). A capture-phase click sets pushNext for (a) any #app hash link clicked on #home/#welcome/#markets, (b) a Level 2 row [data-dpk]. The hashchange listener then runs route() inside document.startViewTransition with html.ckpush: new root slides in from the right (.36s), old drifts -26% and dims; header named ckhdr (static); #tabbar named cktab only when body lacks .hasdock (a docked tab bar is taller and showed a black band), old cktab image stays visible. Falls back to a plain route() without the API, with reduced motion, or during ckback/ckdraw. Swipe back unchanged. Light board strip softer: bar #B36900/#1BA4C5 at 55%, wash 4%. Test: dec16/push.py (slows animations with CDP Animation.setPlaybackRate).

- Dec 16 (1797453955-184e): View Transitions did not run on JD's phone, so the push is now hand-made (routePush): clone #app into fixed #ckpushu at its viewport spot, body.ckpushing (lfMeasure skips), await route(), then WAAPI: clone -> translateX(-26%) + brightness(.82), #app from translateX(100%); cleanup on finish / timeout. Known: fixed docks inside #app (join row, post dock) ride with #app's transform during the 360ms and appear when it ends. Light board strip now 2px at 28%, wash 3%.

- Dec 16 (1797455508-2ace): push now fires for any #app link to a detail page (PUSH_TO: g|p|pm|pmk|arc|phone|car|fk|pkmn|mtgc|hw|post|set|u|deal|trade|job|fs|c|bk|basket|coll), not to the same item's own tabs, plus any link from home/welcome/markets, plus Level 2 rows. No longer skipped for Reduce Motion (the likely reason it never showed on JD's phone, with the narrow trigger). Light board ::before is 120px tall and adds two 7% radial corner tints (amber top-left, cyan top-right) under the 2px strip. Note phones use TOUCHNAV (location.replace) for links.

- Dec 16 (1797455749-2028): light L2 corner tints 7% -> 5%.

- Dec 16 (1797455949-0526): light depth bars softer: a 15%/2.5%, b 13.5%/2.5% (dark keeps 26/24).

- Dec 16 (1797457005-c41d): routePush now slides two pictures: old (#ckpushu, z4) and new (#ckpushn, z10, taken two frames after route so docks are in), each a copy of #app (keeps id=app + .ulapp, inner ids stripped) in a viewport-sized .ckpushl layer, so fixed bars inside ride along correctly; the new one is clip-path'd between the header bottom and the tab icons / dock bottom. The real #app is opacity 0 (body.ckpushing>#app) until it lands. Swipe back landing: body.cklanding hides #app .joinrow until the page is let go, then it fades in (it sat ~60px low for ~300ms and jumped); dockDeal is called before endPull and the underlay is removed a frame later. Light post photo frame (.ppcar .cvbox) gets 5% amber/cyan top-corner tints.

- Dec 16 (1797458538-d90d): light .hmbook strip is now the card's own top border (border 2px 1px 1px; border-box layers: a top-down fade to the #2a2b2e hairline over a marigold→cyan mix), so it bends round the corners; the ::before keeps only the corner tints and a 3% wash, faded by a mask over 120px (the old hard 56px wash edge is gone), radius 21px.

- Dec 16 (1797458888-4a1f): market panel (#band .hotb.mpb.hasdock) join-dock ::before now matches the card: #000 light / #18223a dark (was var(--pg), a grey band at the rounded bottom).

- Dec 16: slide pictures keep all ids (#band etc. styles apply). Swipe back: underlay() pins the picture's .joinrow[data-join=item] at the page's own --tbh (SNAP stores tbh), and clean() pins the real one while frozen then frees it; cklanding removed. Pop-up cards: #intm gets .ckopen when it opens (MutationObserver on hidden) -> .sheet rises (ckshup .34s) on phones, lifts on desktop; .dsbg>.dsheet same. Pinned market card: #app:has(#band .hotb.mpb.mppin) padding-bottom 0, margin-bottom -5px (4px above the tab bar). Tests: dec16/sheetup.py.

- Dec 16 (1797460355-2771): item pick rows in pop-up cards (.sheet .trpk: copy to a basket, trade picks) are white / risen rows with a ring. Holdings card mock in tools/mock/holdings.py (1 grey + lines to the edge, 2 white, 3 grey top + white list) — waiting on JD.

- Dec 16 (1797461753-c690): Holdings card (mock A) on every basket: .pfw>.pfh white (#000 light / #18223a dark); preview column .pfsplit>.bxsvw grey (#16171b light / #0e1524 dark) reaching the right edge; .pfsplit runs edge to edge (-14px margins). Test: dec16/holdA.py.

- Dec 16: Messages list -> conversation pushes (to messages-* from a non-conversation page). Any page's back arrow (#app .crumb .back, incl. data-toinbox) sets popNext -> routePush(true): the old picture (z10, .ckpop) slides off to the right while the previous page's picture (.ckunderp) comes back from -26% and brightens. Test: dec16/msgslide.py (seeds ck-threads).

- Dec 16: back arrow (#app .crumb .back) plays the swipe glide (window.ckBackGlide: freeze + underlay + tween 420ms + shared land(u)), falling back to the pop slide when there is no snapshot. Blotter/Deals section cards: summary is a grey band edge to edge (#16171b light / #0e1524 dark). Desktop post photo: top at the first child of .ppL (For sale label), bottom at .lpsx.under (best want strip). Tests: dec16/sechead.py.

- Dec 16: slides are phone-only (PHONE_L, max-width 760); desktop Messages fades the conversation into .thpane (html.ckpanefade); links inside tab navs (nav:not(.thl), .ptabs, .stabs, .bdtabs, .seg, [role=tablist]) never slide; m-* tabs from home don't slide. Tool bar (#tabbar, #dtabs) and the market chooser (header .mkpw, #mkpm) set fadeNext -> routeFade (120ms out, render, 220ms in). Basket browser (section.bxsec.bxsplit) uses the Holdings A look. Tests: dec16/fades.py.

- Dec 16: QUANTITY. Post form has a Quantity stepper (f.qty, 1-99; .pqty .qstep). On save, a post of yours with the same side, item/title, condition, edition and price (or both open) is not created again: the existing post's qty grows by the new qty (editing into a duplicate merges too), with a toast. qty shows as 'You ×N' on Level 2 (meRow n -> book row by -> l2Depth nm), a ×N tag first in the Blotter row (.qtyb), and a Quantity fact on your post page. Test: dec16/qty.py.

- Dec 16 (1797464841-1d72): desktop Level 2 rows show each listing's title after the name (.dpttl, read from the book row .l2t minus the You tag; hidden on phones). Profile cards (.pbody section.pcard>h3, .gpanel>h3.gname) get the grey header band. Add-to-basket #asgo is filled green. Dark: the basket preview card (.bxsvw .bxpv) is #18223a, picture well #1f2b47.

- Dec 16 (late): transition standard, second pass. Phones: forward taps slide in, Back/crumb slide out, everything else (bottom bar,
  market chooser, in-page tabs, programmatic changes, reduced motion) swaps at once with the old page held until the new one is drawn
  (routeHold, no fade: the fade left a blank screen while pages loaded). Desktop: every page change cross-fades (routeXfade) and
  in-page tabs cross-fade (tabXfade). Hold-at-edge blank-top bug: page-level :has() rules (.lfx opacity 0 when a panel is attop,
  overscroll, join-row padding) matched the hidden copy of the previous page; all now scoped to body>#app. Copies are baked (ckBake:
  pull-up parts drawn where they are, passing styles dropped). $ skips copies (CKCOPY), $real for lists. Swipe with no picture of the
  page before goes back with the standard slide. Join bar pinned by measure-and-correct (pinAt) on the tab bar's top edge; snapshots
  store tbt. Slide pictures clip at #tabbar's top edge. Shade layers (not brightness) dim the page underneath; white shade in light
  mode. -webkit-touch-callout:none everywhere but text boxes (no long-press link previews). Tab bar ResizeObserver keeps --tbh fresh.
  Tests: dec16/holdedge.py (new), fades.py updated to the new standard.

- Dec 16 (evening): swipe back with no saved picture of the page before (app reloaded by the phone, or opened on that page) jumped
  back at once. Now it follows the finger: a picture of this page (#cklive, with .cklivesh shade) rides on top while goBack() draws
  the real page underneath (body.ckpushing hides it until ck:routed), then glides off at swipe pace (420-900ms) or slides back and
  re-opens the page if let go early. The touch's element leaves the page when the page is redrawn, so the finger is also heard on
  that element (window stops hearing it). Back slide (routePush back) 480ms with a gentle ease; back arrow glide 480ms; swipe glide
  420-900ms. Test: dec16/liveback.py.

- Dec 16 (late evening): JD's iPhone has Reduce Motion ON. Page/card movement must IGNORE it (decided Dec 15, commit 1e9c87d).
  The new transition code had brought the checks back (phone slides became plain swaps; tween() made swipe glides 1ms). Now:
  RMO()=>false in the transition block, tween() has no reduce check, pop-up open/close/drawer ignore it. Decorative pulses still
  respect it. NEVER add a prefers-reduced-motion check to page movement again. Test: dec16/rmo.py (emulates reduce).
  Also: stuck-transition guard (pushing resets after 8s, pushT); no scroll bars anywhere (html,html *{scrollbar-width:none} +
  ::-webkit-scrollbar none; test dec16/noscroll.py); every .bxsvw (basket flip control preview side) grey, edge to edge in pull-ups.

- Dec 16 (late): swipe-back shadow was a wide white glow in light mode (black shadow inverted). Now a small plain shadow
  -4px 0 12px (dark rgba(0,0,0,.28); light written in white .14) on the swiped page and #cklive. Swipe finish after letting go:
  200-380ms ease-out (a flick > .5px/ms also completes); back arrow glide 380ms; back slide 400ms.

- Dec 16 (late): one pace, 420ms: page slides forward and back (routePush D=420), back arrow glide 420, phone side menu
  (drawerTo tms 240-420, was up to 700). Menu dim (.ckscrim) in light mode is written in white (.22) so it shows as a dark dim,
  not a white glow. Swipe finish after letting go stays 200-380ms (JD asked for it quicker).

- Dec 16 (night) batch: freeze() adds a spacer (.ckfrzsp) when the frozen window can't scroll as far as the page (body bottom
  padding), so a pinned market panel stays put during a swipe (test pinswipe.py). Snapshots record every fixed bottom bar (FXB
  '.dock,.joinrow': top/left/width as sn.fx); the picture underneath and the landing page pin them there (a listing's price bar no
  longer pops in). Docked L2 board: if the page rests 0.5-48px past LF.S it eases back to the dock (dockback.py). A locked swipe's
  touchend is preventDefault'd (no emulated press / stuck :hover on the row under the finger). Picture viewer (openZoom): swipe
  right from the left edge, or anywhere on the first photo, slides it away. Drag-to-close sheets set box.ckDragShut so the closing
  copy doesn't replay the drop (stutter). Game/pinball tiles show the title (.it>.t). Markets without a want/sell bar (Pinball) get
  Post a want / Place a sell beside Join (openPost/openRate with cat). No price tag over post pictures (.ppwtag hidden). Dark side menu
  uses the same cards as light (#18223a on #0e1524).

- Dec 16 (night 2): basket listing hero = mock option 2 (tools/mock/bxhead.*) for visitors: .bxsh2.bxhero holds seller (avatar,
  name, deals, chip), title, description (the separate About card is gone for visitors), meta, a fan of 3 item pictures (.bxfan),
  price block and Save/Share/More; Message <name> removed from the top (it stays in Posted by). Own baskets unchanged. Market stat
  tiles all on the Views background/edge (figure colours kept). Add to a basket: rows and item card white (dark #18223a), green Add
  (#acgo like #asgo). Snapshots also restore .pfh>.pfscroll, .bkexf, .bkexsc (Baskets sheet and card rows) (test bkback.py).

- Dec 16 (late night): listings: Posted by/Sold by card moved above Listing title, tighter on phones (one-line details); the top
  Message button reads "Message about this listing". Basket listings (visitors): Title and Description cards after Posted by (moved up
  with it in the visitor layout), the hero no longer repeats the description; Save row spaced from the "how" line. Basket message
  board opens on visit (st.cbShut remembers a close). Listing hero mockups in tools/mock/lsthead.*; JD picked 1.

- Dec 17: listing hero = mock option 1. .pphead.pphero is a tinted card (same look as the basket hero): seller row (.pphsel: avatar,
  name, stars, deals/since, the For sale / Wanted label inline) then title, price, Message about this listing, Save/Share/Report.
  The Sold by card stays below. Phone and desktop (desktop: the card is the left column beside the photo).

- Dec 17 (morning): docked L2 board stops shGap px below the header (its upward shadow's reach, 4-8px; light ~6, dark ~8); tests
  dockback.py expect 3-9. Photo viewer: swipe up/down closes from any photo (follows the finger, fades); right from the edge / first
  photo still slides it away. Top 100 rows: score bar and top-3 ring fill the row exactly (no inset). Copy to a basket: Sell button
  inside the row (right 12px, centred); + New basket goes straight to making the basket. Basket pull-up cards (.pfw>.pfh) rest 12px
  below the header card. Pop-ups being dragged/dropped lose the backdrop blur (plain dim) and move as one layer (map drag smoother).

- Dec 17: JD found the 8px shadow gap too much: the docked L2 board now sits flush, top edge 1px under the header line (shGap=1).
  dockback.py expects 0.5-2.5px.

- Dec 17: docked L2 board 2px under the header (DOCKGAP=2), measured from the real header bottom on any screen; the rest guard
  measures the board's real top and corrects LF.S (dockback.py runs 5 sizes). Touch screens (hover:none) strip every :hover
  selector from the style sheets at start and for later sheets, so tapped rows never stay highlighted (nohover.py). Preview card
  button (.bxpvgo) one line, the ... menu wraps under it if narrow. Recent deals rows padded and rounded (#app-level rule). Basket
  list keeps min(64vh,560px) height when the message board is open (it collapsed to 2px).

- Dec 17: every pop-up opens at its top (MutationObserver on #intm resets #intm/.sheet scrollTop on open or content swap); phone search sheets no longer auto-focus (the keyboard pushed lists to the end), desktop focuses with preventScroll. Fixed Join / Add your review bar (.w>.joinrow) has a faint top shadow (light written in white).
- Dec 17: General chats. "Message <name>" on seller cards (listing data-pa=dm, basket data-bkdm) and on profiles (data-mmsg) call openDM(who) → openContact(GENX()) with no prefill; one thread per member, about.gen=1 (t 'General chat', href #u-<slug>). isGenTh(th): no deal flow, own quick replies, inbox row reads "General chat", own room header. "Message about this listing" keeps the item prefill. Listing hero Save/Share/Report centred (.pphead .ppmini). Mock: tools/mock/acthead.{css,py} — market Activity header, 4 options sent to JD.
- Dec 17: Market tabs (.mptabs) are underline text tabs and the time range (.mptf) is one grey track with a raised thumb (JD picked mock option 1, regular text with the open tab/range bold). Rules scoped `html body :is(#app#app,#band#band)`; desktop centres the tabs with 28px gaps. .mpvt (Trends sub-views) unchanged.
- Dec 17: Lots controls (JD picked mock 3): For sale / Wanted grey track on its own line (phone) / 340px (desktop, same row); console (or maker) filter is now a select (data-mplg, onchange) and sort a select, both shown as text + caret (.mplv) with the real select laid invisibly over it (iOS has no field-sizing). Chip row .mplg removed from markup.
- Dec 17 speed pass. Style recalculation was the bottleneck (script time is tiny). Rules written `html body :is(A, B, #zz#zz)` have no id/class/tag on their rightmost compound, so browsers tried them on every element. tools/perf/cssbucket.py rewrites each into `... :where(K):is(A, Z)` per argument (K = A's own id/class/tag, adds no specificity; Z = never-matching `#zz.../.zz.../zz` carrying the original list's specificity), so matches and cascade are unchanged. It skips lists that contain :hover (touch screens drop whole selectors with :hover). WRITE NEW RULES IN THIS FORM, or run cssbucket.py on index.html before publishing (it is idempotent: already-split selectors are left alone). Results (phone, 4x CPU throttle): load 1.8s -> 1.0s, page changes total 50s -> 29s; basket style 1.67s -> 0.57s unthrottled. tools/perf/deadcss.py removed 119 rules for 42 classes nothing produces; tools/perf/deadjs.py removed unused routeFade, dealSheet, trBubble, openCollMarkets, bxTile, PFLIVE, FL_I and small helpers (counts `...name` spreads as uses). Benchmark: tools/perf/bench.py <tag>. Whole-app screenshot regression: tools/check/shots/shots.py <dir> [phone|desk] then cmp.py <a> <b> (168 shots; only the "next ranks in …h" countdown differs over time).
- Dec 17 (1797531701-fd10): phone market panel: swipe left/right (start >48px from the edge, not on the range track/menus/side scrollers) moves between Activity/Top 100/Trends/Lots/Reviews. Top 100: no "Show 25 more"; first 25 draw, the rest are made up front (MPTOPREST) and appended 25 at a time by an IntersectionObserver on .mpsent (900px ahead); full 100 at once was ~3x slower to open. Side menu: tap open/close = 420ms on the page slides' curves (EFWD/EBACK via BZ cubic-bezier); finger release = 200-380ms EOUT like a released swipe back. routePush: route() raced with 2.5s and twoFrames with 160ms; ckUnstick() clears a slide still marked running after 3.6s (on ck:routed/pageshow/focus/visibility/touchstart) — for JD's iPhone listing with no price bar and nothing below the hero (could not reproduce in Chrome). Light Map pill: dark mode's bright #F5B82E→#67E8F9 2px edge + glow. Listing spread card (.lpsx) is a div, no longer a link to the market. Basket card to Holdings gap 1px. Lots For sale/Wanted keeps scroll (panel min-height held). Own-listing buttons in the hero (Manage/See all/Edit/Cancel): one row, translucent with hairline, #app#app#app specificity. cssbucket.py filler Z fixed for type weight ('zz .zz' not '.zzzz').
- Dec 17 (1797534185-0add): FOUND the listing price-bar pop-in: ckPic clips the slide picture at the tab bar's top, but on a page with a bottom dock the tab bar grows up behind the dock (107px), and the dock exception in ckPic had its test reversed (innerHeight-q.bottom>b), so the dock was always cut out and appeared on landing. Fixed to <b (clip at the dock's bottom). Market tab drag: the underline (.mptind, absolute in .mptabs, .mptdrag hides the .on box-shadow) follows the finger toward the neighbour tab; release at >=90% (or a flick past 25%) changes tab, else springs back (180ms). Showcase basket (JD picked mock 2): SHOWC=!W&&bkVis(c)==='show' → hero .bxshowc framed (violet inner frame), .bxplac placard "Showcase · view only / not for sale" replaces the chip (and its dot), meta "valued at about", list/pull-up title "On display". Light Map pill: grey #C4C6CA (switcher selected #D3D4D6, a step darker), dark text, 1.5px marigold→cyan edge, soft glow.
- Dec 17 (1797535237-9126): New basket sheet (openNewColl), and the [data-bi=t] / [data-cf=title] sheets no longer focus a text box on phones (keyboard scrolled the sheet to its end); desktop focuses with preventScroll. Market panel tab change (re in mpMount): before redraw the panel gets min-height so the page can stay at the same scrollY (a shorter tab under a docked board made it jump; e.g. Arcade Lots). Light L2 board card (.hmbook.dpb): even 1px grey border all round (#33322f pre-flip), replacing the marigold→cyan top strip fading into near-invisible sides.
- Dec 17 (1797535596-e7fb): reverted the all-grey L2 board border (JD: not what he meant). Light L2 board (.hmbook.dpb) keeps its marigold→cyan top strip; the side/bottom hairline is now #45464b pre-flip (was #2a2b2e, too pale on the page grey) so straight side lines join the top strip to the bottom edge.
- Dec 17 (1797535825-5d26): what JD meant: the L2 price lists (.dpob, item boards and #band .mprvb2) had grey lines only top and bottom; now also left and right in the same rgba(255,255,255,.16), with 6px inner padding, so the lists sit in a closed box. The darker board-edge hairline is reverted (board .hmbook edge back to original).
- Dec 17 (1797536075-90a9): JD asked to revert the L2 price-list box too. The L2 board and its lists are back exactly as before the border work.
- Dec 17 (1797538058-50e4): light mode only, a very faint 1px line between L2 rows (.dpob>.hmr:not(:last-child)::after, rgba(255,255,255,.07) pre-flip, centred in the 4px row gap, full width across both columns).
- Dec 17 (1797538131-1b5a): L2 row lines lighter (rgba(255,255,255,.04) pre-flip).
- Dec 17 (1797538284-e4ec): light-mode L2 depth bars a touch softer: want 15%→12.5%, sell 13.5%→11.5%, faded ends 2.5%→2%.
- Dec 17 (1797538478-400b): L2 row prices (.dpob>.hmr .dppx) one step smaller: phone 14.5 (best row)/13.5px, desktop 17/16px. Light depth bar colours restored to 15%/13.5% (JD: maybe not the colour).
- Dec 17 (1797539501-70fc): listing hero (.ppw .ppg .pphead.pphero) in its side's colour. Dark: pill tint color-mix(#B36900 / #1BA4C5 16%, #16181d), edge = same colour (no ring). Light: wash, want #2c2214→#211d19→#1c1b1c / sell #12262c→#181f22→#1c1b1c pre-flip with a .16 marigold/cyan hairline. Mocks: tools/mock/wanthero.*, sellhero.*.
- Dec 17 (1797540282-3f5e): listing hero now 'top fade' for both sides and both themes (side colour .34→.12→.04 over #19191c, 2px top line in the side colour at .45). Replaces the dark pill / light wash split.
- Dec 17 (1797540487-5f11): listing hero = even side tint color-mix(side 16%, #16181d), no top line, neutral .05 hairline, plus a soft radial sheen of the opposite side colour (.10) from the top-right. Both themes.
- Dec 17 (1797541045-de3f): listing hero tint per theme: light 12.5% side colour (lighter), dark 15% over #111318 (darker); same colours and sheen.
- Dec 17 (1797541751-8ffe): dark mode, listing hero Message button softer: text color-mix(side colour 74%, #16181d), border alpha .55→.32 (cyan on wants, marigold on sells).
- Dec 17 (1797542541-8662): Join bar floating up the page at the bottom of L2 (iPhone): the swipe-back landing pins .joinrow/.dock with position:absolute and freeJ() ran after endPull/settleNow, so a throw left it pinned (rides with the page). Now try/finally always frees; plus a safety net frees any absolute-pinned joinrow/dock on scroll (120ms), touchend and ck:routed whenever no page move (pushing/ckback/cklanding/ckpushing/ckdraw) is running.
- Dec 17 (1797545748-8615): dark Map pill glow toned down to a faint halo (.22 alpha, 10px blur, -7px spread).
- Dec 17 (1797546679-08a8): #intm observer now tells a new pop-up (top) from the same pop-up redrawn (key = sheet aria-labelledby + h2 text): a redraw restores the #intm and .sheet scroll it had (tracked by a capturing scroll listener, snapshot at mutation time). Fixes post ticket chips (condition, delivery, keep-it-up) jumping to the top.
- Dec 17 (1797548328-b464): side menu: Account group now first (under the profile card), then Yours, Explore. "Pull-up cards on desktop" switch and mode REMOVED: deskCards() returns false, ck-deskcards cleared from storage, 33 html.deskcards CSS rules and the .dkdesk rule deleted (old tests dec15u/v reference it). Light Map count badge dark (#141A26 on rgba(20,26,38,.12)). Desktop header always solid rgb(18,19,22) pre-flip, no glass blur when scrolled. Wishlist step 1: "Search what you're after in bulk".

- 2026-12-17: crossed-price pop-up title ("Your price to sell is lower than N existing buyers" / buy side mirrored, "at or below" when a match is equal); "Go to this market" link at the right of the deal box button row (.flmk); price tiles say "Top want price" and "Lowest seller price". Live 1797552743-ddd9.
- 2026-12-17: red diagonal corner ribbon on the listing hero card (.pprib): "I want this!" on wants, "I’m selling this" on sells; hidden on sold/pending; light mode turns it back with invert+hue-rotate so it stays red/white. Seller row gets padding-right:34px. Live 1797553530-a931.
- 2026-12-17: Activity tab gets a centred Recent | Statistics switch (.mpav, S.av, default Statistics) under the 1D–1Y track. Recent (mpRecent) = Explore-baskets-style shelves of seller and want listings posted in the time frame (band rows, x.age in hours), newest 24, cards with Listing / Market buttons; mpMount fetches C.band() into S._rb. Tab swipe ignores .mpav and .mprec .bkexr. Ribbon phrases vary per listing (RIBW/RIBS, {i} = poster initials, hash of key), .lg/.xl smaller type for 16/17 chars. Live 1797554912-d7d7.
- 2026-12-17: market tabs now Recent | Stats | Top 100 | Trends | Lots | Reviews (S.t rec/act; default still act=Stats), 14px tab type (13px under 380px); the Recent/Statistics switch is gone. mpRecent(key,D,S,A,E): ten shelves (seller, want, price drops, best deals, closest to a deal, near you <=40mi, watchlist, new lots, recently sold, open to offers); drops/sold/open are seeded samples (rng) and sold/open come off the live shelves; empty shelves hidden except seller/want/watchlist hint. Cards bordered, faint line between sections; Market links carry data-mpmode=market. Open question to JD: Top 100 tap goes to reviews (not reproduced); Top 100 row counts use x.M() while the item page uses mergeMine (deepen+openSamples), so counts differ. Live 1797570507-189b.
- 2026-12-17: Recent tab crashed in markets with lots (ini() is local to Explore baskets) - initials now worked out inline; tested all 7 markets. Top 100 is ratings only (JD): no price/post column, title and score both open reviews (data-mpmode=ratings), grid now 28/46/1fr/120 desktop and 20/1fr/84 phone; hint "Tap a {n1} to see its reviews". Live 1797571732-e871.
- 2026-12-18: item page tighter (JD, picture size kept). Info bar: Last price | Change | Fair value | Volume (change in its own column, spread lives on the board); bar 44px phone / 58px desktop in both modes. Phone ghead bottom padding 46->32 (#app .w:has(>.book.gbk) .ghead) so the board rests 22px higher. Board card (l2Depth): .dpact buttons row first, then Wants · Spread · Sellers; dphFit() centres Wants/Sellers over their columns, kept 8px clear of the Spread pill. Live 1797602885-2585.
- 2026-12-18: ribbons say "For Sale" / "They Want This", centred on the corner diagonal. Markets open on Recent (mpSt t:rec); tabs Recent, Stats, Trends, Lots, Reviews, Top 100. Recent never holds up a page move: data loads in idle moments (mpRecWarm/mpIdle/mpRecLoad, 5 min reuse; placeholder only on a first visit), 12 cards a shelf, art for 3 a shelf then lazy (IntersectionObserver), content-visibility on shelves/cards (a swipe back lays out a picture of the page: was 1.4s, now ~0.35s). Whole Recent card opens the market. Sheet drag-close (sheetDrag) now a WAAPI drop from the finger, closes on finish (map double jump). Phones: board buttons/Map 38px, ghead top 16px, crumb tighter, no line between info bar and switch. Reviews board like the market board (buttons first, equal 136px). Tests push/panel_dark/fades/sheetup now open Stats first. Open question to JD: "No space between Spread button ... and the $price". Live 1797610733-8099.
- 2026-12-18 late morning: board side headings flush left/right (dphFit now a no-op), .rvb header auto/1fr/auto so the pill never overlaps; Spread<b class="sp0"> (no space); phone switch midway (gsegrow pad 2, margin 0); pinned market card panel fades its last 26px (mask) with 26px bottom padding. Map list card: rubber band past half-way (max 14px), drag-close from it marks box.ckDragShut and closes on WAAPI finish; both drag-closes start their WAAPI clock on a drawn frame (pause + 2 rAF + play). Recent: a tab or time-frame tap loads first then swaps (S._now), warm loader starts at 0.9s. Live 1797612516-f9c5.
- 2026-12-18: Recent cards draw art for the first 5 a shelf (later ones fade in, IO margin 640px); card-level content-visibility removed (shelves keep it). Review board headings read "Positive N" / "N Negative" on every review board (buttons stay Good Stuff / Ugh). Live 1797613120-d02b.
- 2026-12-18: cover flicker: SVG defs ids were duplicated (page pictures via ckPic/snapPut, imgShow overlay, cached drawings reused as thumbnails). ckUniq() renames defs ids (SVGDEF: gradients/clip/pattern/mask/filter/symbol/marker) in each picture (called in ckBake), imgShow overlay ids get o_ prefix, and a body MutationObserver uniquifies every added drawing (skips .ckpushl/.ckunder/.ulapp/.ckclosing). Duplicates now 0 at rest and during slides. Pinned market/basket cards use --ckvh (measured innerHeight/visualViewport) instead of 100dvh, which came out ~half height in the Claude iPhone viewer. Live 1797615260-70af.
- 2026-12-18: covers no longer change after a page shows: d2get registers its layout-group load in D2WAIT, route() awaits those (max 600ms) before dispatching ck:routed, so the first drawing is the real layout (was synth then d2redraw). "I have it" buttons now "Sell Mine" (board, deal, dock). Live 1797616308-8e5d.

### Dec 18 (b)
- Drawings: ids made unique in the text (svgU in imgShow); the live MutationObserver that renamed ids was removed (Safari left drawings blank).
- Pinned market card floor: max(--ckvh − --mpcut, --ckvh − --ckhd − --tbh − 4px), so it always reaches the tab bar.
- New-listing pop-up: when posted from that item's own market, "Stay in this market" (closes) replaces "Go to the market", and "Stay here" is gone.
- Review sheet opened from a market's Reviews tab: "Go to this market's review board" (opens the item in ratings mode).
- Keyboard Done button: when the web view doesn't shrink for the keyboard (Claude app viewer), it sits just above the field being typed in.

### Dec 18 (c)
- Blank lot pictures on iPhone: every reused art string (`${x.art}` etc., 32 places) and every d2redraw output now go through svgU, so no two drawings on a page share defs ids (Safari resolved them to a hidden copy). Dup scan: 0 on market tabs, item page, baskets.
- Deal box (messages): last row always two halves — "View <first name>'s profile" (left, .flpf) and "Go to this market" (right, .flmk).
- Swipe-back/tap-back/live underlay dim lowered: ckSH() = .2 dark / .1 light (was .55 swipe, .3/.16 tap).
- Request to buy (.pa.a) brighter in dark mode; "They Want This" ribbon (.pprib.a) now blue #2E8BF2→#1563CC, true colours both modes.

### Dec 18 (d)
- Chat profile/market links moved out of the deal box (thLinks(th)). Desktop: in the first time row of #msgs (.tstop grid: profile left, time centred, market right). Phone: .thout row of two 44px buttons under the .inbox card (flex:none in .w.inroom, 12px gap).

### Dec 18 (e) — speed pass (tools/bench/*: bench.py old-vs-new at 4x CPU, agg.py cpuprofile summary, count.py per-function counts via an instrumented copy)
- ROOT CAUSE of most lag: pinCut never converged after the pinned-card height floor (max(...)) was added — --mpcut stopped changing anything, so it laid the page out 4x (~150–390ms each) on every market open and every 1.5s idle check at the bottom. Now: ±0.5px tolerance, stops when a cut changes nothing, chk skips repeat values.
- ckPic: scroll offsets read before the picture joins the page (one clean pass); ckBake empties Recent shelves well off screen in pictures (exact height kept) and gives every copied shelf its exact containIntrinsicSize (the ~37px "picture shift" on slides/swipe-back on iPhone: copied shelves took the 417px stand-in).
- Recent: inline art for first 3 cards per shelf (was 5); the rest only when the shelf is within 500px of the panel's view (IO root .mppanel, started after 450ms) and the card within 360px horizontally (was: every shelf filled at mount, root:sc counted everything as visible). Scroll-arrow upd batched (one read pass, writes on change).
- sheetsOn() uses matchMedia (innerWidth read in the MutationObserver forced layouts). glassBook checks "already done" before offsetHeight.
- Results (4x CPU, 420px phone): open market routed 3.2–4.5s → 1.4–1.8s, longest freeze 1.3–1.7s → 0.7–1.0s, pinCut during scroll 907ms → 0. Tap Market → item ~1.9s → ~1.85s: the item page itself costs ~1.3s even from #home (itemPage, glassBook, l2Depth, layout) — next target if wanted.
- Back-swipe dim: ckSH .32 dark / .16 light.

### Dec 18 (f) — arcade backfill against Wikipedia's "List of arcade video games" (0–9, A–Z; tools/arcade/wiki/*)
- Front Line (frontlin, Taito 1982) was always there; search missed "frontline". ARSRCH now also holds the title run together, so run-together queries match (arcade-all, finder, site search).
- build.py's BAD regex matched inside words ("hack" in Chack'n Pop / Shackled, "pirate" in Pirate Ship Higemaru): now whole words / "(pirate)". +7 MAME games: chaknpop, shackled, breywood, higemaru, piratetr, piratpet, nunchaku.
- +45 games not in MAME (2000–2022: Tekken 6/7, SSFIV AE, Castlevania The Arcade, maimai, Sega Rally 3, Luigi's Mansion Arcade, DJMax Technika 1–3, …) from tools/arcade/extra_wikipedia.json, set ids `x_<slug>`, flag 8 (`m.nm`), item page shows "Not in MAME, from Wikipedia's list" instead of the MAME set. write_data.py reads the extra file and writes to data/arcade.json (ARC_OUT to override). Total 4,791 (was 4,739).
- Wikipedia vs ours: 4,614 wiki rows; 1,157 unmatched by title → 57 ours under another name, 588 in MAME but excluded (284 catver "Mature", 170 gambling/mahjong/tabletop, 53 non-arcade, 38 MultiGame, 15 mechanical, 8 bootleg, 3 pinball, rest fixed above), 512 not in MAME (most are alternate names of games we have; pre-2000 ones NOT auto-added — too many false "new"). Details: tools/arcade/wiki/mame_not_ours_by_reason.json.
- Open decision for JD: catver "Mature" games (Gals Panic, Gun Dealer, Canvas Croquis, Goori Goori, Gumbo, Glass …) are excluded by the original "no adult titles" rule.
- Maker pages (viewArcMaker): cards name the game (title over "year, value"); ≤8 games → one "All N games, oldest first" grid; bigger makers → Best known + "All N games, oldest first" list (was an unlabelled list repeating the shelf).

### Dec 18 (g) — SETS AND SEALED PRODUCTS (Pokémon first; JD greenlit after mockups in tools/mock/sets_mock*, discover_mock*)
- Model: a set has three parts. Cards (#pkmn-<card>), Sealed products (#pkse-<TCGplayer productId>), Complete set (#pkse-set-<set>). Sealed products are items with their own market; they are not baskets. Products with no set (Trainer Kits, Battle Academy, promo lines, Miscellaneous) sit under "Other products" by line.
- Data: data/pokemon_sealed.json (2,992 products, 77 KB gz) from tools/tcg/build_pk_sealed.py; inputs fetched by tools/tcg/fetch_tcgcsv.py from tcgcsv.com (JD allowed that host; TCGplayer catalog mirror). Group→set map tools/tcg/pk_tcgcsv_map.json (code+date, name, date; SM Base Set→Sun & Moon). Row [productId, setId|'', lineIdx|-1, name (set prefix trimmed), kind#, TCGplayer market price, date, inside "n|thing|detail;…"]. Kinds: Booster box, Elite Trainer Box, Booster bundle, Booster pack, Premium collection, Collection, Tin, Deck, Blister, Case, Other.
- App: pkSealed() loader; pkseFair/pkseMarket (sealed conds PKSCL Factory sealed / Damaged box / Opened complete / Opened incomplete; complete set PKCSCL), pkseRatings, pkBox (drawn by kind, no logos/photos; re-inverted in light mode), viewPkse via itemPage (What's inside button after the lede → pkseInside sheet), refs pkse:<id> in hrefRef/collInfo/wlCalc/mpCtx/HREFCAT/market-of-hash.
- Set page (viewPkmnSet): stats row (cards, sealed, complete set, booster pack) + tabs Cards | Sealed | Complete set (st.pset.tab). Sealed grouped by kind (factory cases last).
- #pokemon-sealed (viewPkSealedAll): newest sets first (shelves, See all → set Sealed tab), kind chips (one scrolling row on phone), search, Other products lines.
- Explore switch (generic): XSCOPE[market]={item,box,all} words; xsSw/xsQuick render the switch and the links per scope (delegated click on [data-xs]); Pokémon: Cards | Sealed | All on home, Sealed, All cards and Sets pages. Other markets get it when they get a sealed catalog (Magic next).
- Search: Pokémon sets and sealed products are indexed; new facet "Cards or sealed" (what: Cards/Sealed/Sets) shown with the Pokémon market filter.
- Checks: tools/check/sealed/func.py (watchlist, search, want sheet, switch, ETB link) FAILS 0; shots.py for the 9 views × phone/desk × dark/light; err/errL ERR []; swipeback, push, mptabs, l2live, wantart, rvsheet, dockback, sheetup FAILS 0.
- Not yet: sealed listings in the market's Recent/Stats shelves; Magic sealed; baseball (same model: set, cards, sealed wax/factory sets, complete set; extra By player / By team).

### Dec 18 (h)
- Explore row (.brbar: Market button + quick links, every market) is in TABSEL: taps swap the page in place, no forward slide.
- Cards / Sealed / All switch (.xsw): bold yellow labels, chosen one filled yellow (dark); re-inverted in light mode to bold red, chosen filled red.

### 2026-12-18 (late): Explore switch everywhere, Magic sealed (1797631634-79b0)
- One sealed engine for card games: TCGS config (pokemon, mtg) in index.html; tcSealed/viewTcse/viewTcSealedAll/tcSealedTab. Old pk* names kept as aliases.
- Magic sealed: data/mtg_sealed.json (3,858 products, 2,555 in sets) from tools/tcg/build_pk_sealed.py <work/> <out> mtg (MTG kinds: booster/collector boxes, bundles, packs, Commander decks, decks, Secret Lair, prerelease kits, gift boxes, cases). Routes #mtg-sealed, #mtse-<id>; ref mtse:<id> in hrefRef/collInfo/wlCalc/mpCtx/HREFCAT/market-of-hash/search. Magic set pages have Cards | Sealed tabs and a stats row.
- Explore switch is generic: XSCOPE[key] {item, box, home, links()} and xsBar(key, sub). Links may carry a preset (data-xpre "state:field:value"). All = every link of both and is the default.
  Pokémon/Magic: Cards | Sets | All. Retro/modern games: Games | Hardware | All (Consoles, Accessories open All games with that kind). Funko: Pops | Other lines | All (six biggest lines).
- More than six links: class bw, wraps to two rows on desktop (--bwn columns); phone still scrolls.
- Checks: tools/check/sealed/func2.py (switch on 5 markets, presets, MTG sealed, watchlist, search) FAILS 0; err/errL clean; sealed func, swipeback, push, mptabs, l2live, sheetup, liveback FAILS 0.

### 2026-12-18 (later): arcade Mature games added (1797632353-f9b2)
- JD said add them. build.py no longer drops catver "* Mature *" games in the kept genres; write_data.py sets flag 16. +194 games, 4,985 in all.
- App: arcData reads mat; the item page facts show "Content: Mature, adults only". New games have no pictures yet (drawn fallback), like the Wikipedia extras.
- Checks: tools/arcade/tests/func.py 33/33, err/errL clean.

### 2026-12-18 (later): Magic "What's inside", glass stripes (1797633276-d113)
- Magic products keep contents in OracleText, not CardText: build_pk_sealed.py now reads either. 2,415 of 3,858 Magic products have contents. Magic-only clean-up: brand/set names removed mid-line, ranges kept (1–4), "Includes 5 …" counted. Lines with ';' no longer break the n|thing|detail;… format (Pokémon too). Sentences without a count show as lighter notes (.pkinnote), cut at a word with "…".
- Safari stripes on the desktop Market button: glassKick(bar) drops backdrop-filter for two frames after the Explore switch changes the row count and 350ms after each route.
- Open: JD asked for ideas on the desktop Top 100 rows (lots of empty space).

### 2026-12-18 (later): hero fix + desktop Top 100 (1797633899-537f, 1797634427-a343)
- FIX: swapping the games/Funko Explore bars for xsBar left a stray </div> that closed the hero's text column early (heading full width, buttons broken, mostly visible on phone). Removed. Lesson: when replacing the brbar markup, it ends in three </div> (brquick, brgrp, brbar).
- Desktop Top 100 (JD picked mock 1+2): mpTop renders, when !SHMQ.matches, a podium of the top three (.mkpc p1/p2/p3: gold/silver/bronze, score ring, recommend bar from x.r.like, review count, first like/dislike from x.r.likes/x.r.dis) and rows .mkr in .hlist.mkls (recommend bar in the middle). From 1200px the rows go two columns (bar under the title). Phone unchanged (.mptrb). Lazy loading of rows 26-100 still uses MPTOPREST into .hlist.
- The board's #band .rth rule names grid-area th, so every child of .mkpc/.mkr is placed with explicit grid-area.
- Checks: mptabs.py now counts .mkpc/.mkr on desktop (FAILS 0); tools/check/sealed/top100_func.py (filter re-renders podium, podium opens the item) FAILS 0; top100_shots.py; err/errL, l2live, swipeback clean.

### 2026-12-18 (evening): handoff
- NEW_CHAT.md rewritten in full (current to 1797634427-a343). New IMAGES.md: every picture we have by market (counts from data/art), sources and licences, zips sent to JD (the only copy now), upload paths under CK_IMG.base, repo images (img/, brand/), rebuild scripts and open picture items. tools/tcg/mtg_tcgcsv_map.json saved (Magic group → set map).

### 2026-12-18 (evening): Top 100 one centred column (1797637056-914f)
- JD: on a full screen he wants the podium with rows below in one centred column; two columns removed. .mkpod and .hlist.mkls max-width 1040px, centred.
- JD saw the desktop podium squeezed in a narrowed window: the tab was drawn wide, then the window went under 760px. Now SHMQ 'change' redraws the page (route()) when a Top 100 is showing (listener sits right after `const SHMQ`; earlier in the script it would hit the TDZ). Under 761px the podium also stacks as a fallback.
- Checks: tools/check/sealed/top100_resize.py (narrow → phone rows, widen → podium), mptabs, top100_func, err/errL, swipeback clean.

### Dec 18 (evening): phone header wordmark back in the brand font (1797641110-22a3)
- JD: the header font felt out of place. At 760px and under the wordmark had drifted to Inter 500 17px; the logo files and desktop header use Space Grotesk Bold, -0.03em. Mocked four options (`tools/mock/wordmark.py` / `.css`); JD picked D.
- Now (≤760px): wordmark Space Grotesk 700 17px, -0.03em (`html body header .hd>.logo:is(#zz,a)`); market picker text 13px (`#mkpl.mkpl`) so the wordmark leads. Desktop unchanged.
- Fixed a stray `}` left at the end of the stylesheet by the Top 100 one-column change (d26d0a7; its `@media (min-width:1200px){` opener was removed, the closer wasn't). It made the browser drop the next rule after it.
- Still there, older: an unmatched `}` after `html body .deal.aggdeal{margin:10px 0 12px}\n}` (about char 240k of the style block) swallows the `.gp…` rule that follows. Not touched; check what that rule was meant to do before fixing.

### Dec 19: item info bar keeps one height in This market / Reviews; listing "Spread $x" spacing (1797688487-27f6)
- JD: switching This market ↔ Reviews changed the height of the info bar (Last price / Change / Fair value / Volume). Cause: on desktop the Dec 18 `height:58px!important` lost to the Dec 16 light-mode band rule (`html[data-theme=light] body #app .w:has(>.book.gbk) .ghead>.figs{height:auto!important}`), so the bar sized to its content and the Reviews notes ("94% of reviews" …) added 17px, moving the switch and the board down.
- Fix (≥761px): `html body #app .w .ghead>.figs.f4{min-height:78px!important;align-content:center!important}`. Both views are 78px in light and dark; market figures sit centred. Measured on SNES F-Zero (#g-snes-431), pinball (#pm-20), Pokémon sealed (#pkse-704190): bar, switch and board top identical in both views. Phones were already equal (notes hidden there), unchanged.
- JD: the listing page price strip (`.lpsx`, "Want 2 of 10 · Spread · Lowest ask") gets a space: `html body .lpsx>.hmsp>b.sp0{margin-left:.3em!important}`. The board's centre pill keeps "Spread$83" tight (Dec 18 rule, `b.sp0{margin-left:1px!important}`), as JD wants.
- Checks: err, err_light (ERR []), dec16 l2live, rvsheet, deal (FAILS 0).

### Dec 19 (morning, 2): tighter info bar, "Your Want" ribbon, desktop wordmark 19px, keyboard height hold (1797689756-4051)
- Desktop info bar (≥761px, `.ghead>.figs.f4:is(#zz,div)`): padding 6px, `height:auto` + `min-height:62px` (fits the Reviews notes in both themes; dark's old fixed 58px squeezed them), figures 16px/19px (verdict 14px), labels and notes 11px/13px. Was 78px with 20px figures; now in step with the facts beside the picture (11.5 / 13.5).
- Listing ribbon (`.pprib`): your own post says "Your Want" / "Your For Sale" (adds class `mine`); others' unchanged. Check: `dec19/ribbon.py` (uses viewPost's `ck-lastpost` fallback to open each kind).
- Desktop wordmark 19px (was 21px); phone stays 17px.
- "What did you pay?" sheet sometimes blank on iPhone with the keyboard up. Best guess (can't run WebKit here): the keyboard shrank `--ckvh` (visualViewport), the pinned card behind resized, and Safari kept a stale blurred backdrop over the sheet. Now `--ckvh` holds while a text field has focus (re-measured 350ms after focusout, or on a width change), and a visualViewport resize drops the blur on `#intm` and its `.sheet` for two frames (same idea as glassKick). Check: `dec19/kbhold.py`. Waiting on JD's iPhone.
- Checks: err, err_light, dec16 kbdone/swipeback/push/sheetup/l2live/rvsheet, chat/keyboard, dec19 ribbon/kbhold.

### Dec 19 (morning, 3): baskets button colours, dark watchlist group border, smaller blotter rows (1797690164-9d28)
- Baskets: "+ New For Sale Lot" (`.bkc2.sl .bknew2`, `.bkghost`) in `--kind` (cyan / teal) and "+ New Want List" (`.bkc3.wt`) in `--cobra` (marigold / brown), the board headings' colours.
- Watchlist market groups (`section.wlg`), dark: the outline was an inset box-shadow, which the rows' backgrounds covered below the header. Now a real `1px solid rgba(255,255,255,.18)` border, no shadow. Light unchanged.
- Blotter rows (`.mypost`), phones: title 13, condition 11.5, price 14, side tag 10 (were 14 / 12 / 15 / 10.5).
- Checks: err, err_light, dec16/sheetup.
- Open: JD reports swipe back from All accessories (after switching from Consoles) goes back to the selection instead of the prior page. Not reproduced: #games → Consoles (Explore link or the Games/Consoles/Accessories tabs, also via All games) → Accessories → edge swipe lands on #games in every path. Asked JD for his exact route.

### Dec 19 (morning, 4): swipe back shows the page as it was (1797691496-3b97)
- JD's recording: Retro games, Hardware, scroll the Explore row, tap Accessories, swipe back. The page under the swipe showed the Explore row scrolled with Accessories marked, then the landed page jumped.
- Causes: (1) the tap marks the link `on` before `snapPut` copies the page; (2) the "remember sideways scroll" block (SEL / saved / restore, near prevHash) re-applied the current page's row scroll to every matching row in the document, the swipe picture included, and also learned from scroll events inside slide pictures (ckPic copies have id=app too), so the row came back at 122px.
- Fix: snapPut drops `on` from Explore links whose href isn't the saved page and leaves `.brquick` out of the saved scrolls; the scroll memory only listens to and restores rows inside the real #app (`document.getElementById('app')`), and forgets a page's Explore row position when you leave the page (redraws on the same page still keep it).
- Check: dec19/xsback.py (FAILS 0); also dec16 swipeback/push/liveback/rmo/fades/holdedge/pinswipe/dockback, sealed/func2, dec19/kbhold, err, err_light.

### Dec 19 (morning, 5): edit in place, views, pinned cards, Spread pill, review weight, lot headers (1797692868-3c97)
- Board centre Spread pill on phones (`.hmobh>.hmsp`): label 10.5px, amount 12.5px, padding 3px 10px (22px tall). Desktop 12/14.
- Pinned Watchlist / Blotter / Baskets cards on phones (`.pfw>.pfh.mppin`): height `max(ckvh - mpcut, ckvh - ckhd - tbh - 8px)` like the market card, so a docked card ends 8px above the tab bar (was 63px short on Watchlist).
- Baskets "+ New For Sale Lot" / "+ New Want List" bold (600) as well as coloured.
- Editing a post (Blotter Edit, listing Edit) opens the item's post sheet in place via `mpCtx(p.href)` (the same context Baskets' Sell this one uses), so saving keeps you on the Blotter; only an item mpCtx can't build still goes to its market (`editPost.go` guard). Check: dec19/editstay.py.
- View counter: reads "Viewed N times" (no "on this device") and bold (`.vwc` 600). frDb() now keeps the platform promise (`frDb.u`) instead of a timed-out null, and vwOn, after falling back to the device count, switches to the shared count (`vwDb`) when the db answers late. The db's views/ collection does hold counts from other sessions (checked with db_list); JD's iPhone session had fallen back after the 8s wait.
- Review text not bold: market Reviews tab `.rvc .rvq` 400 (was 500); item board `.rvopen b.txt` already 400.
- Basket page list header: "In this want list" (want lists), "In this lot" (selling lots), "Holdings" (All my stuff).
- Mocks sent: tools/mock/minepost.py (own post on the board: JD chose B, spotlight, both sides in the side colour) and tools/mock/wlhead.py (watchlist group headers: JD chose C, band + wash).
- Checks: err, err_light, dec16 sheetup/tuck/dockback/swipeback/push/l2live/rvsheet/deal, dec19 editstay/ribbon. baskets/portfolio_sheet.py fails at the row ⋯ tap on the previous version too (stale check, not this batch).

### Dec 19 (morning, 6): your own posts spotlighted on boards; watchlist headers band + wash (1797693237-7553)
- Own post on an item board (`.hmob .hmc.dpme`, the visible L2 board; the older `.lvl>div.mine` rows are hidden): 2px inset ring + 20% tint in the side colour (`.a` `--cobra`, `.b` `--kind`), and on phones "You" (`.dpst small>b`) as a filled pill in that colour. Desktop keeps "You – title" text (its own element), ring + tint only. JD chose option B of tools/mock/minepost.py. Check: dec19/mineshow.py.
- Watchlist group headers (`section.wlg>.wlgh`, normal and edit views): Blotter band (#0E1524 dark, rgb(22,23,27) light pre-flip) with a marigold→cyan wash, 10px top/bottom padding. JD chose option C of tools/mock/wlhead.py.
- Checks: err, err_light, dec16 l2live/deal/sheetup, dec19/mineshow.

### Dec 19 (morning, 7): desktop price box, posted pop-up buttons, listing buttons (1797694760-e6cb)
- Every price box (`.pprice>input`, 11 places: post, offer, counter, trade cash, What did you pay, basket and lot asks) on desktop 18px (was 40px), its $ 15px (was 26px); market figures beside it are 16px. Phones keep 16px (iOS zoom).
- Posted pop-up: "Stay in this market" (`button.celgo.celhere`, missed by the link styling) now matches "See your listing": 36px, 600 13.5px, 9px radius, marigold text and border.
- Listing page on desktop, someone else's post (`.ppacts:has(>[data-pa=trade])`): two-column grid, Message and Offer a trade side by side at equal width, the buy / sell button (third) across both; all 40px, 600 13.5px.
- Mock sent: tools/mock/boardfont.py (desktop board card text: A +1, B +2 with bigger avatar, C name and price lead). Heading sizes in the mock didn't take (set elsewhere); left as is.
- Checks: err, err_light, dec16 deal/wantart.

### Dec 19 (morning, 8): desktop board cards, name and price lead (1797695159-2080)
- Desktop only (≥761px), JD chose option C of tools/mock/boardfont.py: card name `.dpn>b` 15px/600, note `.dpttl` 13px/400 at .85 opacity, distance line `.dpn>small` 13px, price `.dppx` 21px (needs `:is(#zz#zz#zz,div)>.dppx:is(#zz,b)` to win); Wants / Sellers headings `.hmbook>.hmobh>span.a/.b` 14.5px (was 13), their counts 12.5px; Spread pill 13px / amount 15.5px (was 12 / 14). Phones unchanged.
- Checks: err, err_light, dec16 l2live/mptabs, dec19/mineshow.

### Dec 19 (morning, 9): phone board buttons one size in both views (1797695495-4077)
- Phones (≤760px): `.hmbook .dpact .bkd.a/.b` (I want this / Sell Mine, Good Stuff / Ugh) all 108px wide, 34px tall, 12.5px, padding 0 10px, so flipping This market / Reviews doesn't move them (were 114/107 vs 136/136, 38px); Map 34px, 12.5px.
- Phones: item info bar `.ghead>.figs.f4` min-height 57px, centred, height auto (Reviews was 57, market 53), so the switch, the pills and the board start at the same place in both views (board top 481 both).
- Checks: err, err_light, dec16 l2live/rvsheet/sheetup, dec19/mineshow.

### Dec 19 (morning, 10): Recent shelves hold their place on swipe back; Collapse all / Expand all; desktop board price 17px (1797696674-1b11)
- JD's recordings: swiping back to a market's Recent tab (docked, scrolled) landed, then the list shifted ~12px. Likely cause on Safari: Recent shelves use `content-visibility:auto; contain-intrinsic-size:auto 417px`, and freshly drawn shelves above the screen count as 417px until drawn. Now snapPut records each `.mprecm` height (`sn.rh`), and `shelfHold(sn)` gives the redrawn shelves `contain-intrinsic-size:auto <h>px` in the swipe landing and in every tick of restoreInner's hold. Chrome never showed the jump; check dec19/recback.py (shelf title at the same y before, under the swipe and after landing). Waiting on JD's iPhone.
- Collapse all / Expand all at the right of the Active | Done Deals row (Blotter and Messages): an IIFE at the end of the main script wraps `.seg.arcsw` in `.xarow` and adds `button.xall` when the page has 2+ `details.pcol` / `details.thg`; it reads "Collapse all" while any is open; groups keep their own toggle persistence (st.pcolClosed / st.thgClosed). Note: `app` is not the page element at the end of the script; use document.getElementById('app') there. Check: dec19/xall.py.
- Desktop board price `.dppx` 17px (was 21 from option C; JD: a step over the 15px name).
- Checks: err, err_light, dec16 swipeback/push/liveback/dockback/mptabs, dec19 xsback/recback/xall, chat keyboard/room_layout.

### Dec 19 (midday, 11): simpler pages, JD's ideas 2–11 from the simplify audit (1797707710-1ac9)
- Audit and mocks: tools/mock/simplify.py (Now | Simpler, phone light), probes simp_probe.py / simp_run.py; before/after shots of the built version: tools/check/dec19/simplify_look.py (OUT= dir; CKROOT= a folder holding the old index.html gives the before). JD skipped idea 1 (market page Join bar stays as it was).
- 2 Item page: no "Join this market" bar (`joinrow[data-join=item]` only rendered in Reviews mode, "Add your review"): the board's I want this / Sell Mine do it. Code that pins it copes with it missing.
- 3 Someone's listing: Sold by / Posted by row is `a.ppwhor.ppwhol` to #u-<name> with a › (`.ppwgo`); no Message <name> / View profile buttons (`.ppwhob` gone; "Message about this listing" stays). Basket listings' seller card unchanged.
- 4 Your own listing: "Edit post" + `button.pa.pamore` (⋯, data-pa=more) opening `div.pamenu` (position:fixed under the button; the card clips): Cancel this post (`.pmcan`, red), See all my posts, Share. Closes on outside click, scroll, hashchange, or after picking. No Save on your own post (ppmini only for own basket pieces, Share only), no Edit profile.
- 5 Post sheet (`openPost`): the long "You name the most…" line and the `.pside` want/sell switch are gone; `.pexp` = bold line + `button.pswap` ("Selling instead?" / "Buying instead?", data-side swaps). Item posts: Listing title + Note to sellers render after the price as `.pxtra` once `f.more` (or a note, or editing), else `button.paddx[data-pxtra]` "+ Add a title or note · Optional". Posts without an item (category wants) unchanged. Review sheet's own `.pside` (Good Stuff / Ugh) untouched.
- 6 Watchlist (phone sheet): no `.pusum` tiles; `.wlhd p.small` becomes "N items in M markets, worth $X ▲ y%. A rising most, B falling most."
- 7 Baskets: no summary tiles (phone `.pusum`, desktop `.bkstat`); intro "Track what you own, and build lots and want lists to post to the market."
- 8 Inside a basket: no All / Rising / Falling chips (filK fixed 'all'); Sort menu Value, Rising first (change), Falling first (new 'fall'), Market, Name, Recently added; Preview | List sits in `.pfhh` beside Sort; phones hide "Sort by". Your private basket (`bkVis(c)==='private'`) has no Basket Message Board.
- 9 byMkt: an item's own market (`m.k` starts '#') with one row renders `.mkg.mkg1` with just the row (no "Mega Man 2 · 1 · Go to market" header). Applies to Blotter, Deals and Listings.
- 10 Chat: `LK=null`, no View <name>'s profile / Go to this market (phone `.thout`, desktop `.tstop` links); the crumb name and the item title already link.
- 11 One Deals tab: bottom bar / desktop tabs lose Blotter (5 tabs on phones, `#tabbar` grid repeat(5)); Messages tab labelled Deals and current for messages, deal-, trade-, me-posts, me-deals. `dlHub(cur,h1)` (beside arcSw): `.dlhub` > `nav.dltabs` Chats (#messages) · My posts (#me-posts) · Bought & sold (#me-deals), counts = open threads / posts / open deals. Messages list heading "Deals" (crumb gone). Profile pages posts/deals get `.w.dlpg` and the hub at the top of `.pbody` (h2 after it hidden); phones hide the profile header and sideways menu there and show `h1.dlh1` Deals; the phone Blotter sheet takes the hub as a top piece. "Blotter" is called "My posts" everywhere (sheet title, PSECS, drawer). Done stays inside each page (Active | Done Deals), since done means different things in each.
- Checks updated: dec16/mybtns.py (Edit post + ⋯ on one row, menu items and red Cancel), dec16/holdedge.py (no Join bar on items is right). Pass: err, err_light, dec16 swipeback/push/dockback/mptabs/sheetup/holdedge/liveback/tuck/mybtns/sechead/mine/qty/colors, dec19 all, chat keyboard/room_layout/flow_actions, baskets/private. baskets/pieces.py fails on the old version too (stale, `.ppside` null).
- Next (JD): mockups only of the size fixes from the first button/text audit (tools/audit/buttons.py, analyse.py), each on phone and desktop, before changing anything.
- Font / size mocks sent (no app change): tools/mock/fontfix.py writes /tmp/simp/font/Font 1–9.png, close-ups Now | New on phone and desktop for the first audit's items (1 chat list tabs desktop, 2 Reviews info bar labels phone, 3 price box + Step/Increment + white box behind the number in light mode, 4 chat deal buttons, 5 Baskets Explore chips, 6 basket range chips (+ "Market data ›" on phones), 7 All games Back to Browse + switch, 8 Games/Hardware/All switch, 9 desktop item header buttons and chips). Audit item 3 (own listing buttons wrapping) went away with change 4; item 10 is part of Font 3. Waiting on JD's picks.

### Dec 19 (afternoon, 12): font fixes, desktop sell side aligned, rating hint, lapsed offers (1797710251-b09b)
- JD took all nine font mocks (tools/mock/fontfix.py): the CSS of Font 1-9 is in one block "(JD, Dec 19) font and size fixes"; words: Reviews info bar label `Don't<span class="frl"> recommend</span>` (phones hide `.frl`), basket chart link `.frl` Performance and market data / `.frs` Market data (phones), browse back link BKMK says "Browse" (plain link look for every `a.btmk`).
- Desktop board, sell side (`.hmc.b.dpc`): price min-width 4.4em so names / notes / distance start in one column, all left-aligned; picture stays right.
- Deal page, rate step: `.rrow` holds the stars and `span.rhint` "Tap a star to rate <first>" until a star is picked (marigold dark, `--dn` red light).
- JD stuck: a chat whose offers lapsed showed "Make an offer to buy" but the tap said "Your request is still open". reqState now ignores my requests older than OFFER_TTL (48h). Check: dec19/lapsed.py (also checks the rating hint).
- Checks: err, err_light, dec16 l2live/mptabs/swipeback/deal/dealbtn, dec19 mineshow/lapsed, chat keyboard/flow_actions/offer_expiry/counter_cap/deal_done.

### Dec 19 (afternoon, 13): remove chats, member listing details, List default in baskets, basket card buttons (1797711020-a69c)
- Remove a chat: each conversation row (`a.thr`) has `button.thmore[data-thmore]` (⋯) opening `.pamenu.thmenu` "Remove chat"; the Messages switch has a third tab Removed (`arcSw(k,nA,nX,nR)` adds it when nR is given, `.arc3`; arcMode returns 'act' | 'arc' | 'rm'). Removed rows show `button.thrs[data-threst]` Restore. Store: `st.thRm` {id: ts} in ck-thrm; `thRmd(t)` is true while the chat's last activity (t.ts) is not newer than the removal, so a new message brings it back. unread(), actionCount(), the Deals hub Chats count and the "N conversations" line skip removed chats. The click handler sits beside arcSw (inside the main block: `st` is not reachable at the very end of the script). Check: dec19/rmchat.py.
- Member page Listings (`#u-<name>`): price `.mp` 14.5px/600 like the title; desktop adds `span.mdet` (Fair value, Their bid / Their ask N% under / over, Posted) in the row's middle and hides ", posted Nd ago" (`.mdph`); phones unchanged.
- Your own baskets open in List by default: the view choice moved to a new key ck-pfview2 (default 'list') so earlier Preview picks don't carry over. Visitors' basket split view unchanged (no switch there).
- Basket card on desktop: the main button (`.pfacts>.pflb`: Sell These / Sell some / Post Want Listings) no longer stretches; own width (min 150px, 0 28px), pushed right beside Add. Phones unchanged.
- Checks: err, err_light, dec19 rmchat/lapsed/xall/editstay, dec16 swipeback/sechead, chat keyboard/room_layout, baskets private/portfolio (portfolio.py updated: Falling first via the Sort menu, ck-pfview2).

### Dec 19 (afternoon, 14): basket card actions, bought member basket, unread in Active, ⋯ column, List on member baskets, Explore bar size, deal title, next-step red (1797712490-5e86)
- JD flagged quality: every change now gets a look at his desktop width (~1150–1210px), 1280 and phone, light and dark, before it goes into the artifact.
- Basket card (your own) on desktop: no ⋯; `.pfico.n<count>` buttons tap the hidden menu's own buttons (`data-pftw` → `.pfmenu [data-<k>]`): Copy or move, Photos, Board (not on a private basket, which has no board), Share. Icons only, with words when they fit (container queries on `.pfacts`: n1 ≥420, n2 ≥540, n3 ≥640, n4 ≥745px). Sell These / Add on the right. Phones keep ⋯.
- Member basket bought whole: `commBought()` reads your finished buyer deals on `#basket-<id>`; `commBaskets()` gives that basket `sale.done {p,ts,me,deal}` (items stay as they were). The page shows chip "Sold to you", "You bought this basket for $X, <ago>. See the deal", no offer button; its pieces leave the market (bkIdx skips done). New deals also add what was left in it to All my stuff (price shared out by fair value).
- Messages: a chat with an unread message stays under Active until read (and while you have it open), then returns to Done Deals; the Deals hub Chats count matches. Each row's ⋯ (and Restore) is its own grid column, centred top to bottom; the bell sits under the time. Checks: dec19/unreadfind.py (1150/1280/phone, light/dark), rmchat.py.
- Other members' baskets: Preview | List (`.bxvw`, `data-bxview`, ck-bxview, List default). List rows `.bxll>a.bxlr`: picture, name, condition · line, Listed / Worth about $X, open the listing or item. Phones: the switch rides in the pull-up sheet's header. Check: dec19/bxlist.py.
- Explore bar on browse pages (`.brbar.brsub`, All games / By series / By console / By year…) was capped at 780px; now fit-content like the market page (899px, 190px cards) on desktop.
- Deal page title `.dealhd h1`: 30px desktop / 22px phones (was 48 / 30), up to two lines.
- Chat deal box: "Deal made." then "Next up: agree in chat with the seller on where to meet up to trade, then mark it arranged."; on your move (`.f-now`, `.f-deal`) the step text `.flsx` is red (`--dn`).
- Checks: err, err_light, dec19 rmchat/unreadfind/lapsed/bxlist/xall, dec16 swipeback/push/deal, chat flow_actions/keyboard, baskets new_look/private/portfolio.

### Dec 19 (afternoon, 15): Explore bar no jump, review card room, member listings without over/under, Deals bar in colour (1797826995-8935)
- Desktop: the market page's hero wrapper adds 14px top padding, the browse pages' `.w>.brbar.brsub` didn't, so the Explore bar jumped 16px between them; brsub margin-top 24px (collapses with the crumb's 8px) → bar top 134px on both at 1208. Phones were already equal (118).
- Review sheet: `.rvby` (who wrote it) is a light card, 12px 14px padding, 14px above; `.rvcount` 14px above.
- Member Listings (desktop): the Their bid / Their ask over/under column is gone (JD doesn't want to draw attention to people's prices); Fair value and Posted stay.
- Deals hub `.dltabs`: a marigold-tinted bar (12% fill, 40% edge, 14px radius) with the current tab filled `--cobra` and dark text; phones spread the three across. Third tab renamed "Deals" (was Bought & sold).
- Open with JD: how chats should be cleared away (Remove / Removed tab). Proposal in chat; nothing changed yet.
- Checks: err, err_light, dec19 rmchat/unreadfind/editstay/xall, dec16 sechead/rvsheet/swipeback.

### Dec 19 (afternoon, 16) — version 1797826995-8935
- Explore bar: one rule for every bar outside the market header (`#app .w:not(.hero)>.brbar`): fit-content, 24px top (14px phone), capped 960 (.b5) / 1100 (.b6), so browse pages match the market page on Retro, Pokémon, Magic, Arcade… Check tools/check/dec19/explore_shift.py (only phone quick-row scroll differences remain, expected). Market tile stripe in Safari: `glassKick` now runs on every `ck:routed` (rAF, 350ms, 1.2s).
- Chats: ⋯ menu Archive chat / Delete chat (confirm; kept in ck-threads with `deleted`), tabs Active | Done Deals | Archived; a new message brings either back. Checks dec19/rmchat, unreadfind.
- Reviews: names `b.rvnm` 600, 14px on desktop; board names 14px desktop (note 13px).
- Basket link renamed "Collections performance".
- Your basket: `pfPosted(x)` chip "Posted in market" (your sell post, or want post on want lists, matched by href) in list rows (grey line on desktop, own line on phones), preview list and cards.
- Your basket Preview: `bxSplitBind()` now runs for your own basket too (rows and cards stay in step).
- Market picker: Markets | Listings switch at the bottom (MKP.tab), Listings = recently viewed items (`ihPush(o)` in itemPage, ck-ihist, 12 kept, 8 shown), "Clear market/listing history" under the switch, All markets › on the Markets side; phones keep the menu inside the screen.
- Board sell side: price min-width 3.6em, name padding 6px (gap ~32px).
- Member basket Preview | List styled as a pill switch.
- Cancel this post: goes back (app goBack, same scroll) instead of My posts; PREVH tracks the previous hash. Check dec19/cancelstay.py.
- New checks: dec19/batch20.py, cancelstay.py.

### Dec 19 (afternoon, 17) — version 1797826995-8935
- JD: "Bring back messages". The tab reads Messages again (phone bar and desktop header, which copies it); the page is titled Messages with no Chats / My posts / Deals strip. My posts (#me-posts) and Deals (#me-deals) are ordinary profile pages again (sidebar on desktop, header on phones), reachable from the profile and the drawer; the Messages tab lights for messages-, deal-, trade- only. `dlHub()` and its CSS are left in place, unused. Phone tab bar stays at five. Check dec19/msgback.py.

### Dec 19 (evening, 18) — version 1797826995-8935
- Blotter tab back (sixth on phones, also in the desktop header; data-tab="me-posts", lights on ^me-posts). The page, phone sheet, profile menu and drawer say Blotter again. The 5-column tab bar override is gone. Check dec19/blotterback.py.
- Market tile stripe (Safari): the hero Market button no longer uses backdrop-filter (`.hero .brbar.brtop .brbrowse` none); the Explore box keeps its blur and glassKick.
- Explore pages and their market are one page (JD: "swipe back to same page markets should never be allowed"): every `.brbar` tap swaps the page in place (exSib on phones, location.replace on desktop), so Back/swipe leaves for the page before the market. exBase is no longer used. Checks dec19/exswipe.py, xsback.py (updated).
- No view-only baskets: BKV = Private / Sell a Lot, BKVW = My Wishlist / Post my Wants; New basket mkt choice "Sell a Lot" / "Post my Wants" (#ncvis.two). Own 'show' baskets load as private (loadColls), bkVis maps show→private, commBaskets keeps only sale/want (or bought by you), Explore baskets lost the Collections pill. Check dec19/nobshow.py.
- Phones: Explore fade (.brgrp::after) starts at 50px under the Games/Hardware/All switch; In this lot / Holdings row padding 4px 2px 12px, gap 10px.

### Dec 19 (evening, 19) — version 1797826995-8935
- Phones, market Reviews tab: one list. `.mprvsw` Positive / Negative buttons (S.rvs 'g'|'u', data-mprvs) on top, Write a review + "Recommend N%" under them, `.mprv1` cards (data-mprv still opens the review). Desktop keeps the two-column ladder. Checks dec19/rvone.py, dec16/mptabs.py (updated).
- Chat list beside an open chat: `.thl .thlsw>.xarow` wraps; tabs keep their width; Collapse all drops to its own line.
- Member baskets: `.bxsp[hidden]` really hidden in List (a display rule beat [hidden]); bxlist.py now covers #basket-l1 too. Phones: the Basket Message Board (.cboard) is a card above the contents sheet (puSheet top), not in it. A member basket that's no longer on the market (old showcase) shows "That basket isn't on the market".
- Copy or move sheet: label "Copy to this basket:" / "Move to this basket:"; your baskets in the have colour (--kind), picked one filled.
- Your basket list: a row's ⋯ menu sits above the rows under it (.pfr:has(details[open]) z-index 40); "Posted in market" chip on its own line under the name everywhere.
- Chat flow next step (.flsx) red text is bold. Baskets page: no count after "Collections".
- Phones, watchlist: want | spread | ask in fixed columns (62/56/62px), prices 15px, labels 11px.
- Messages: coming back from another page, or tapping the Messages tab, opens on Active (route + capture click). Check dec19/msgactive.py.

### Dec 19 (evening, 20) — version 1797826995-8935
- Market picker: a flex column (`.mkpbd` scrolls); max-height set on open so it ends above the phone tab bar (or the window bottom); the Markets | Listings switch and Clear history always show.
- Archived chats: rows with Restore (`.thr:has(>.thrs)`) greyed (grayscale, .55) but still open.
- MKT(): groups by the main market (category, else the market of the item's page via MKP_SEC), never by the item, so Blotter / deals / saved listings read Retro video games, Pokémon TCG… `ltClean()` keeps the first copy of a repeated "Wanted: X" title (on save, in Blotter rows and on the board). Blotter titles end with … before the price.
- Watchlist 561–760px: desktop columns, their header and the spread column hidden (phone row only).
- Era/genre/decade cards (.eratop): long names wrap, maker/year stays inside (max 48%, right aligned).
- Help grow this market: heading green (--like), "… takes a minute. Or:". New basket: Post my Wants / Sell a Lot descriptions per JD. Profile Baskets: Sets button removed.
- Pending: JD's collections refactor (profile "what they own" card by market, Public/Private per item in All my stuff, board, remove old basket/collection code) — questions asked first.

### Dec 19 (evening, 21) — version 1797826995-8935 — COLLECTIONS REFACTOR (JD)
JD's direction: collections belong to profiles; baskets are only lots for sale and want lists, always public; no community on baskets.
- Baskets: New basket has no use choice (#ncvis hidden, f.vis always 'mkt': Add → price → post). Old private baskets load as drafts labelled "Not posted yet". Basket settings lost "How this basket is used" radios and the Private switch. Pull back text: "comes off the market and waits here".
- Removed: Copy to a basket / Copy or move everywhere (card menu, desktop icons, acts, bxbar, swipe Copy, row menu). `bkCopyMove` now only serves All my stuff's **Sell some** (title Sell some, "Put them in:" your lots + "＋ New lot", Add N to X). Per-basket Message Boards (boardHTML no longer rendered on baskets). Likes were already not rendered. Old Sets pages (viewSet/viewSets, #sets/#set- routes → Baskets) and set links on Pokémon/Magic pages.
- Saves: saved baskets (st.bkSaved) show as a "Saved baskets" card on #me-saved (Listings), remove with ×.
- Collections on profiles: each All my stuff item has `priv` (absent = Public). `.pfpub` Public/Private pill on list rows (right column) and preview cards. `collOf(who)` (null = me: public items of All my stuff, For sale if posted/in a live lot; members: every ref in their have-side COMMC baskets via `commAll()`), `collCardHTML(who)` = `.pccard` grouped with byMkt/MKT, no prices, + `boardHTML(collBoardC(who))` (board labels now come from the object: bt, bmine, bother, bph, bnote). My profile: new section `mycoll` "My collection" (#me-mycoll). Member page tab 'colls' is "Collection" (+ "Lots on the market" below). All my stuff kicker "N of M on your profile"; Baskets page card "N on your profile".
- `commAll()` = all member baskets mapped; `commBaskets()` = those on the market or bought by you.
- How baskets work: `bkHow3()` on #baskets (under the title) and the home page (#welcome, before the trust row, with Go to Baskets).
- Checks: dec19/refactor.py (new), nobshow.py and baskets/portfolio.py updated; baskets/all_my_stuff.py retired to tools/check/retired/ (it tested Copy/Move).

### Dec 19 (evening, 22) — version 1797826995-8935
- byMkt groups (Blotter, deals, saved, collections): header is `.mkgh` div with `button.mkgt[data-mkgt]` (chevron + market name in blue #8FB4FF dark / dark blue light + count) and `a.mkgo` Go to market. Tapping the name folds the group (`.mkg.shut`), remembered per page in st.mkgShut (hash|market). One delegated click handler beside byMkt.
- All my stuff Public/Private pill: a small track-and-knob switch drawn with ::before (green when Public), 8px above it from Paid? Set.

### Dec 19 (late, 23) — version 1797826995-8935
- New basket: "Sell a Lot / Post my Wants" summary full width at the top (#ncsum); text "Manage them together in the basket you created."
  Button "Next: add items". A basket made without items is `pending` (not in st.colls) until its first items are saved (bkCommit).
  New baskets carry `fresh`; closing the Go live sheet on a fresh unposted basket asks to delete it. loadColls drops fresh unposted ones;
  bkTidy deletes any empty non-All basket (no empty or staged baskets; All my stuff is the only staged one).
- Add to <basket>: From All my stuff sits under the search, bold in --kind with a line under it; #mkright "All markets" header darker.
  addBackWatch(): MutationObserver on #intm puts a back button (.addbk) on any sheet opened forward from Add (finders, stuff pick) while st.addBack is set.
- Adding to a lot (Save, From All my stuff, Sell some into an existing lot) sets st.glAsk; the basket page then opens its Sell / Post sheet.
- Cancel this basket (data-bkpull) = delete it, listings off the market; Delete basket says so when live; removing the last item deletes the basket
  (no "keep empty"); the Go live "busy" button cancels the other basket outright.
- ⋯ menu: mItem() rows with icons (class .mnu; .mrow was taken on phones): Edit Paid Price: ($445) / Set Paid Price, Draft listing ›,
  Sell this one / Take off the market (data-pubkey), Photos, separator, Remove. Phone sheet uses the same rows.
- Draft listing (was Private listing): label, ribbon "Your Draft" (yellow), price "Your price when you sell it", yellow .ppbk2.drft note,
  buttons Edit draft (openDraftEdit: condition, listing title mi.ltitle, description, photos) / Sell it (filled --kind) / Manage in All my stuff.
  bkPubSheet is now "Sell <item>"; taking it down asks first. Swipe Sell on All my stuff uses it; Posted in market chip shows for mi.pub.
  Note: light mode can't show a bright yellow (page invert filter caps saturation); the gold used is the brightest that reads as yellow.
- Checks: dec19b/addback.py, dec19b/draft.py (new); dec19/nobshow.py, baskets/stage_live.py updated; baskets/go_market.py, bench.py retired.

### Dec 19 (late, 24) — version 1797826995-8935
- Baskets page: How baskets work removed; lede now "Track market performance for what you own, bundle up your items for sale in one lot,
  or build wish lists and get what you want in bulk." Home keeps bkHow3: titles end in a colon, step 3 is "Price it and Post: Set one price
  for your bundle, post them to the market all at once and track them together in one place. Selling lots of items has never been easier."
  Each number is centred on its title line (26px line), the text below lines up with the title.
- Add sheet: From All my stuff is its own card, light marigold (--ckm 15% over --pg, like the All my stuff card) with a marigold border.
- dec19/refactor.py now expects no bkhow3 on #baskets.

### Dec 19 (late, 25) — version 1797826995-8935
- Someone's want lot: "All the Want items price together:" (was Bid for the lot); button / dock "I have All of these items". The offer
  sheet lists every item and has a must-tick "Yes, I have all N of these items" (#bohave, f.all) before Send.
- A piece opened from any lot is its own listing (BKW=false on the listing page): bkPiecePrice gives whole-only pieces their share of the
  lot price, normal buttons (I have one / Request to buy). Part of basket card stays, framed and darker (inset accent bar), text
  "N items, all together $X. This one can be offered / bought on its own too."
- Menu row "Edit Listing (Draft)"; draft note ends "…when you are ready to sell."
- Sell some / Add to a basket pickers skip finished baskets (bkEnd) and empty ones (the stuck "Popeye Buys, 0 items" was a sold-out lot).
  Add to a basket (item page) makes new lots fresh+goMkt and sends you to the lot's Sell sheet.
- Baskets rows: chip "Live" (lot) / "Live in Each Market" (pieces), 13px; long names wrap to 2 lines.

### Dec 19 (late, 26) — version 1797826995-8935
- New basket, Sell a Lot box: example line (.ncex): "For example: a video game console with a few games and controllers, or a card set with a few of the same characters or abilities."

### Dec 19 (late, 27) — version 1797826995-8935
- A lot needs one MAIN market (bkMain/bkMainOf: games split Retro / Modern video games by gmOf, else kind). Used by bkIsLot, openGoLive,
  lotAuto ("Lot of retro video games" for mixed consoles), basket row/hero market counts; console-page lots match bkMkts().includes(console).
- Live lot: inline price panel removed; "Edit lot" / "Edit want list" button (data-bkedit) opens openGoLive, which on a live basket is titled
  "Edit your lot" with "Save, $X" / "Save changes" and Cancel. Sold the whole lot moved to ⚙ settings ("Mark it"). Phones wrap the actions.
- Baskets rows: "Live as a Lot" / "Live in Each Market". Column header New Want List / New For Sale Lot / Add to collection are pill buttons.
- Want lists: Found (openBkSold on a want list) = ckAsk "Mark as Found / Remove my Listing": the item is removed (no price, no history);
  the last one removes the list. loadColls strips found items and bid history from want lists (old ones vanish if all found).
- Performance sheet: two stacking columns (.pfpcol: You vs markets + Rising/Falling | Where your value is + Your markets); sheet height fits content.
- My collection: "What members see on your profile." bold in --like green.

### Dec 19 (late, 28) — version 1797826995-8935
- Add builder (openCollAddItem, class .adb): search + markets on the left (.adbl), what you've added on the right (.adbr tray; under the
  search on phones, Hide/Show). The search is kept (st.addQ). Picking an item opens the set-it sheet (openAddStage); Add returns to the
  builder. From All my stuff picks into the tray too. Footer: Cancel (asks if items) / "Save and set the price (n)" / "Save and post wants"
  / "Save" → bkSessSave (shared with the old openBkSession list). Trade offers (coll.onAdd) keep the single-pane picker.
- Page headers: Baskets / Messages / Watchlist share one header: same container, 30px top space, 40px title (30 phone), 15px intro;
  Baskets intro on one line (wraps under 1100px) and the cobra basket mark (.bkhdic, ckMarkSm) on the right under the JD avatar (desktop).
- Bench renamed "Build All my Stuff Collection"; its New lot / Want list buttons are gone (only All my stuff).
- Sell some: ＋ New lot is a filled --kind button that pulses once items are picked; hint names it.
- Checks: dec19b/addback.py and baskets/add_search.py updated for the builder.

### Dec 19 (late, 29) — version 1797826995-8935
- Chat Next step after a trade is declined / withdrawn / expired (and nothing new since its closing message): "You passed on Ben's trade"
  (or the other side's wording), "Nothing is on the table now. No items or cash are owed…", See the trade. k:'none' (no "Waiting on").
- chatPrice() ignores trade messages (m.trade / m.tr) and any text that mentions trade / swap, so "$25" said about a trade is never
  offered as a cash price ("Send $25 as your offer" was wrong and risky).

### Dec 19 (late, 30) — version 1797826995-8935
- Fix: the Baskets page went full width on wide screens (max-width:none). It now matches .w exactly (1240px, 1180px from 1240px up),
  so its title lines up with Messages / Watchlist and the basket mark sits under the JD avatar at any width (checked 1227 and 2576).
- Empty Want Lists / Selling cards: no more "price it in private"; steps Pick / Price / Post.
- Lesson: check wide screens (2576) as well as 1227 when changing page containers.

### Dec 19 (late, 31) — version 1797826995-8935
- Builder tray: header "N Items Added to Basket" (or "Nothing added yet") in marigold on a marigold band with a line under it; items as
  white cards; tray framed in marigold. The search is kept only while building; a fresh Add starts empty (st.addQ cleared unless fromSess).
- Baskets column header buttons smaller (padding 4px 11px, 13.5px).
- Header mocks A–D (app tile / banner with stats / watermark + colour bar / lockup + stats) in tools/mock/dec19hdr (variants.js, mock.py);
  sent to JD, waiting for a pick.

### Dec 19 (late, 32) — version 1797826995-8935
- Baskets header = mock B (JD picked it): .clhead.bkhd.bkhero card, marigold→teal gradient, eyebrow "Your baskets", title, intro, chips
  (Collection value → All my stuff, Selling n in --kind, Want lists n in --cobra), cobra basket (ckMarkSm) 150px tilted on the right;
  phones: mark 56px in the top-right corner. Old .bkhdic is gone.
- List / Preview switches now read List first, then Preview (own baskets and member baskets).
- Offered: the same banner on Messages and Watchlist with their own icons (not started).

### Dec 19 (late, 33) — version 1797826995-8935
- Baskets header: eyebrow removed, title 46px (34 phone), tighter card, colour wash toned way down (6% / 5%).
- Column headers: New Want List / New For Sale Lot hidden on desktop (the dashed card in each column does it); Add to collection smaller
  (3px 9px, 12.5px); header rows 32px so they line up. Phones keep the header buttons (sections fold there).
- Selling / Want list cards (.bkr2) are a grid: art | name (2 lines max) + value on line 1, counts on line 2, status chip on line 3.
- Build All my Stuff Collection bench removed from the page (#bkwb removed; bkBench no longer called).
- Explore baskets: a thin line between each market, even spacing (.bkexm padding 22/24).

### Dec 19 (late, 34) — version 1797826995-8935
- Pages laid out for phones (≤760) now redraw when the window crosses 760px (resize listener after deskCards → route()); a page opened
  narrow and then widened was keeping the phone sheet ("Your baskets") with desktop columns — JD's "really broken" screenshot.
- Basket cards: the grid row gap was the old gap:12px!important; now row-gap 3px / column-gap 12px (!important); art 52px; rows
  min-content min-content 1fr, so phone cards are compact.
- Explore: no line under the filter buttons (first market has no top border).
- LEGACY SWEEP (basket): removed From people you follow / Basket done deals rows and their pages (#baskets-following / -done now go
  to #baskets); bkBench + BKW* icons; openBkSession (builder replaced it); salePanel (.bkuse); old visibility switch (setVis, data-vis,
  VO/VIC, bkVOpts, BKV, BKVW); set helpers (setChecklist, setMarket, setRatings, setArt; SETS_ON stays false); bkForSale; bkFlow
  (welcome page's Track / Showcase / Sell flows → the new How baskets work there). CSS for .bkwb*, .bkfoot2, .bklines, .hmflows, .hmfl,
  .bkuse* removed (~75 rules). Add to a basket picker: no Private / Showcase choice; rows say "your collection / want list / lot for
  sale, live". Tools: /tmp/fnrange.js approach (acorn) — note JS string offsets are UTF-16, so cut with node, not Python.
- Still in the code on purpose: renderBaskets (market board baskets), 'Draft listings' card for old unposted lots, bkHow3, emp() steps.

### Dec 19 (late, 35) — version 1797826995-8935
- Baskets header now matches the Markets page hero: no card; tagline "Bundle up, / Buttercup." (54px desktop, 34–42px phone), intro,
  stat chips; the cobra basket large and tilted (-8deg) on the right (desktop: own column, centred; phone: beside the tagline, ~124px).
  Class .clhead.bkhd.bkhub (clhead kept so the phone sheet still lifts it out). Old .bkhero styles no longer apply.

### Dec 19→20 (late, 36) — version 1797826995-8935
- "Bundle up, buttercup." (lower-case b). Title starts exactly where Watchlist / Messages do (desktop top 95px, left 24; phone top 69,
  left 16; 40px / 30px). The basket mark comes first in the markup: desktop grid puts it right, tops lined up (150px, tilted);
  phones float it right (92px, shape-outside circle) so the title and intro wrap round it; chips clear below.

### Dec 20 — market groups get a band (option A)
- Every market group (`.mkg` / `.mkgh`: profile Collection, My collection, Blotter bids/sells/deals/saved) now has a shaded band header: name in bold white Space Grotesk 16.5px (16 phone), count in a pill, no blue. In `.pccard` the band bleeds edge to edge with hairlines; inside Blotter `.pcb` it's a rounded inset band, 15px (14.5 phone), and on phones "Go to market" reads "Market".
- Mocks A–D in tools/mock/dec20mkg (variants.js + mock.py). Version 1797826995-8935.

### Dec 20 (2) — white collection cards, All my stuff first, What did you pay
- `.pccard` content is white in light (#000 source) / #18223a dark, like member stat boxes; grey market bands stay.
- Add to a basket (openAddColl) lists All my stuff first.
- What did you pay (openPaid): price field 200px between the steppers (centred), "Use it" is now a green pill button "Use Reference Price".
- Baskets mocks (tools/mock/dec20bk): L1 cap+See all, L2 collection on top, L3 manager panel; hero like Markets; header pill buttons; spectrum banner on Baskets + Markets. Waiting on JD. Version 1797826995-8935.

### Dec 20 (3) — one header system, toolbar order, Totals + Performance
- Top tabs share a spectrum banner (`.hban`, `--hbg` cobra→kind 16/15%, phones 9/8%, radius 24 / 18 phone). Markets: `.w.hero.hubhd.hasmark.hban` draws it with ::before inside the .w padding (logo placement unchanged, placeHubMark). Baskets: `.clhead.hhero.hban.bkhero` (tagline; mark `.hmk` centred 75% across like Markets; ≤1060 right-aligned; phones float right 96px). Watchlist `.wlhd.hban` and Messages `.brhd.hban.msghd`: title + chips (`.hchips`), no mark. Watchlist chips: Worth, Watching, Markets, Your bids/asks, Rising; Messages: Unread, Your turn, Active, Done deals.
- Chips: one row on desktop; phones fill the row (flex 1), 4 chips go 2×2; Baskets chips always one row on phones.
- Watchlist market headers lost their spectrum (plain band).
- Toolbar: phone Markets/Search/Baskets/Watchlist/Messages/Blotter; desktop Home first (dtabs copies tabbar).
- Basket page desktop (`pfLay`): aside = Totals (tiles + You vs your markets), new `.pfbelow` Performance section under the list (Rising/Falling, Where your value is, Your markets, auto-fit 3 across). Card titles Markets-style (hairline, note right). Rows ≥1150px: `.pfrv` grid columns (value `.pfrvv`, Paid, Public) + menu, smaller; below that the old stacked layout.
- What did you pay sheet: 480px wide on desktop.
- Search spectrum: mocked only (/tmp, not kept), waiting on JD. Version 1797826995-8935.

### Dec 20 (4) — Search spectrum; basket manager mocks
- Search: `.srpage>.srbox` gets the spectrum banner (16/15%, phones 9/8%), radius 24/18.
- Basket manager mocks in tools/mock/dec20mgr (A collection on top + full-width manager table, B sticky sidebar with Needs you + filters, C totals tiles + list scrolls inside). Waiting on JD. Version 1797826995-8935.

### Dec 20 (5) — Baskets manager (desktop)
- viewCollections: desktop renders `bkMgrShell` (`.bkrow3.bkmgrw`): left Collections (All my stuff card + `.bmcards` view cards: My collection, For sale, Want lists, Live, Not posted, Done), right Your baskets (same `.bkmh2` header, aligned) with `#bkmgr` panel drawn by `bkMgr`. Phones still get the old three-column markup in the pull-up sheet.
- State `st.bkM` {v,f,q,s}; `st.bkSel` picked item indexes. Panel: title + count, sort select (Value/Newest/Name), search (keeps focus), filter chips per view, column head, rows (`.bmr`). Collection view lists items with checkboxes; picked bar: Sell together → `bkCopyMove(MS(),rer,[ks])` (now accepts an array), Make private/public. New button follows the view (`[data-mgrnew]`). Status classes are `zl/zn/zs/zp/zv` (avoid global `.lv`).
- 761–1060: stacked, cards 3 across, Markets/Paid column hidden.
- New check tools/check/dec20/mgr.py; refactor/addback/nobshow use `[data-newcoll],[data-mgrnew]`. Version 1797826995-8935.

### Dec 20 (6) — Watchlist chips overlap
- Chip labels and % never shrink; the name shrinks with … (`.hchips>*>b{flex:0 1 auto;min-width:0}`). Phones: Rising chip takes its own full row, last. Markets chip removed (low value, made rows uneven). Version 1797826995-8935.

### Dec 20 (7) — Messages pull-up sheet; one look for grouped lists
- Messages on phones: the chats go in a puSheet (`.pumsg`, title "Chats N") under the banner, like Watchlist/Baskets. The Collapse all sync (the IIFE near the end) puts `.xall` in the sheet header (`.pug .pfhh`) when there is one; the Active/Done/Archived switch gets the full row.
- Group counts read "2 chats" (Messages) and "2 items" (Watchlist).
- Watchlist groups now look like Messages: one card (`.wllist`), flat header rows (Inter 600 15px, rgba .05 band, hairlines), no per-group cards; phones show "Market ›". Messages' fold chevron moved to the left like Watchlist and Blotter. Version 1797826995-8935.

### Dec 20 (8) — chips filter, keyboard, Done Deals, watchlist columns
- Header chips are buttons (`[data-hcf="wl:bid|ask|up|all"]`, `msg:unread|turn|act|arc`, `bk:coll|sale|want` desktop) handled by one document click listener (before BASKETS MANAGER). Watchlist filter `st.wlF` (not while editing); Messages `st.msgF` on Active; Baskets sets `st.bkM.v`. Picked chip outlined (`.on`). Check tools/check/dec20/chips.py.
- Phones: keyboard closes on its Search/Go/Done key (inputs in sheets or type=search) and when a finger scrolls away from the field (not textareas). Check tools/check/dec20/kbclose.py.
- Messages Done Deals uses the same grouped chat list (arcTable branch disabled); in the phone sheet the switch is always full width and the header keeps its height.
- Phone watchlist rows: want | spread | ask in 58/48/58 columns flush right, ask right-aligned. Version 1797826995-8935.

### Dec 20 (9) — sheet bottom, Funko covers, chat group rows
- Phones: `.w` holding a pull-up sheet has no bottom padding (Watchlist had 40px more grey than Baskets when scrolled to the end).
- Basket cover cells with drawn objects (`.bkexa>span>.clfk`): fixed 48px (96px for 1–2 up) object centred on a grey cell, no percentage heights. JD saw grey cells on iPhone; could not reproduce in Chromium — ask if it persists.
- Messages group summary: "Pinball · 9 chats · 1 unread" (unread in cobra, no black dot), bell pushed to the right end. Version 1797826995-8935.

### Dec 20 (10) — Baskets phone groups, Search first
- Phones, Your baskets sheet (`.pubk .bkrow3`): one card with flat fold rows like Watchlist/Messages: chevron left, "Collections · 4 items", "Selling · 1 lot", "Want lists · 1 list" (Inter 600 14.5px), pill buttons smaller; Add to collection reads "＋ Add" there.
- Toolbar: phone Search, Markets, Baskets, Watchlist, Messages, Blotter; desktop Home, then the same. Version 1797826995-8935.

### Dec 20 (11) — chat rows, delete from Archived only, star gap (1797826995-8935)
- Chat rows: time, ⋯ and bell stack in one right column, flush with the group row's bell (all right edges equal, phone + desktop).
- Active chat ⋯ menu = Archive only. Archived chat ⋯ menu = Restore chat + Delete chat (Restore pill removed). Check: tools/check/dec20/chatmenu.py.
- Finish the deal: 22px between rating stars and Optional comments.

### Dec 20 (12) — desktop Messages: chat opens in the centre pane (1797826995-8935)
- hashchange: #messages ↔ #messages-<id> on desktop calls route() directly (no xfade), keeps scroll.
- viewMessages: desktop thread (DK) keeps the Messages hero (MHERO) + Active/Done/Archived switch above; no crumb/roomhd; pane shows .thhd (who + what). `.w.inroom.dkm`. Phones unchanged.
- Mocks in tools/mock/dec20lots: lots.js (Lots vs Individual listings cards), homecm.js (Home "Your collection, managed."), phone.js.

### Dec 20 (13) — Lots vs Individual listings; Home "Your collection, managed." (1797826995-8935)
- Model: a LOT = basket posted as one listing (bkMode!=='pieces', or not on market). INDIVIDUAL LISTING = one item, one price: items of a live "each market" basket (bkMode 'pieces') + st.posts (side sell/bid). `bkLst(SL,WL,CC,I)` → {PS,PW} rows {key,t,art,href,p,open,from(basket|null),mk,w}. `bkRefOf(href)` → catalog ref (for post art via collInfo; viewCollections adds post refs to its collInfo call).
- Desktop manager (bkMgrShell/bkMgr): left = All my stuff (header `bkAllHd`: "Click here ›"; clicking the card shows My collection on the right, `.bkall2.on`) + `.bmlab` LOTS (lsale "For sale lots", lwant "Want list lots") + INDIVIDUAL LISTINGS (isell "Selling", iwant "Wanting") + `.bmdone` Done pill. Views: coll, lsale, lwant, isell, iwant, done (old saved views mapped). Right title `.bmrt` = Your lots / Your listings / My collection / Done. "＋ New sell" + "＋ New want" always (`.bmnew`, data-newcoll/newwant). Listing views: filters All / From a basket (grouped `.bmg/.bmgh`: name · N listings · Live in Each Market, total, Open basket ›, ⋯ menu `.bmgmenu`: Open basket, Add items, Cancel basket→bkPullBack) / Single. Want lots say "Wanted as a Lot" (also bkRow2).
- Hero chips: Collection / Lots / Listings (bk:coll, bk:lsale, bk:isell). Phone: same labels.
- Phone sheet folds: Collections (Click here), Lots (For sale lots / Want list lots sublabels, bkRow2), Individual listings (`.bkli` rows with From tag), Done (if any). Sheet header right: `.bkpunw` "＋ Sell" "＋ Want".
- "Not posted" card gone (filter chip only shows when a legacy private basket exists).
- Home (#welcome): `.hmcm` section replaces bkHow3('hmhow3') + Go to Baskets: "BASKET MANAGEMENT SYSTEM / Your collection, managed.", 3 steps, Open my baskets + Start a want list ([data-hmwant] global listener), sample panel `.hmcmp` (desktop only, height = text column). Hero button "Manage your collection".
- Checks updated: dec20/mgr.py, dec20/chips.py, dec19/refactor.py.

### Dec 20 (14) — Home marketplace label; New Sell Lot / New Want Lot (1797826995-8935)
- Home: `.hmkick` "First of its Kind Two Sided Marketplace" over From want to deal (same style as the BMS label).
- Baskets buttons: desktop "＋ New Sell Lot" / "＋ New Want Lot"; phone sheet "＋ Sell Lot" / "＋ Want Lot".

### Dec 20 (15) — One lot, one price / Piece it out (1797826995-8935)
- Rule: a LOT is one basket at one price and sells only whole. "Piece it out" = each item its own listing in its own market.
- Go live sheet: "How do you want to sell it?" → Piece it out / One lot, one price, each with a `.glms` line; notes "Pieced out." / "One lot, one price."; lot total "Lot price · one price for all N".
- Community baskets (commAll): sale.pieces forced false; no seeded sold pieces on live lots (sold seeds only for ended ones). Member lot page: "Lot price · everything in it", "x% under fair value · one lot, one price", how-text "One lot, one price. You buy everything…", items tagged "In the lot" (`LOTW`), "In this lot".
- Lot cards/rows: "Lot · N pieces · one price"; market Lots tab `.mplrule` strip. New basket sheet `.ncrule` strip; Items I have = "One lot, one price. Or piece it out". Own lot status "Live · One lot, one price: $X" / "Live · Pieced out · N listings in M markets". Manager LOTS label "one lot, one price". Home step 3 + sample row.

### Dec 20 (16) — add-items stays put; My collection In basket / Showing (1797798346-f1a4, 1797826995-8935)
- openCollAddItem(coll,done,fromSess,back): st.addView {id,view,y} keeps the market list (e.g. Arcade machines) and scroll; after Add you land there with the item in the tray. Finder picks save st.addRet {kind,q,y,ry}; Back from the item stage reopens that finder with its search and scroll (go(kind,q,ret)). Fresh open clears both. Check: tools/check/dec20/addstay.py.
- Manager My collection: Status split into "In basket" (basket name chip or "Not in a basket") and "Showing" (Public/Private). Filters "In a basket" / "Not in a basket". `.bmr.it` / `.bmhead.it` own grid (8 cols; 900px hides Paid).
- Mock: collection view light mode toned down (tools/mock/dec20lots/collview.js).

### Dec 20 (17) — collection view, Markets filter, tags and sub-collections (1797798941-1d33, 1797826995-8935)
- Manager empty states: 13.5px text, pill button; column header hidden when empty.
- Collection view (coll): `.bmright.cvon` / `.bkmgrw.cvon` quiet tint (light: #000 97.5% + #c8743a; dark: kind 9%); column "Each item". No EACH ITEM band (JD removed it).
- Markets filter: `.bmmk` button → `.bmmkpop` (search, chips with counts, Clear, Show N); state M.mk[], M.mkOpen, M.mkq; picked markets as removable `.bmmkon` chips. Market = mktOf(x.href).n.
- Tags: on All my stuff items (`items[k].tags`), extra tags list `ck-tags`, sub-collections `ck-subs` {tag:{pub,photos,desc,made}}. Helpers bkSubs/bkTagL/bkSubsSave/bkItTags/bkTagsAll/bkTagAdd/bkAskTag/bkTagPop/openSubColl. Row `.bmtgs` chips + "＋ tag" pop-up; `.bmtags` row filters (M.tag); `.bmsub` bar: Make a sub-collection / Open sub-collection. Sub-collection sheet: Showing Private/Public, About, Photos (5, phSlots key 'scp'), In it, Message board (st.collPosts['sub-'+slug]), Remove (tag stays). Check: tools/check/dec20/tags.py.

### Dec 20 (18) — explore/market Collections, collage, Part of, paid only in collection (1797826995-8935)
- Profile Collection tab: `.pccol` swipe collage (groups of 3: big + 2 small, arrows [data-pccs], art filled with preserveAspectRatio slice).
- Baskets explore: "Explore baskets and collections"; chip Collections; member collections per market (kd 'coll', from commAll by owner, ≥2 pieces) → card links #u-slug with [data-ucoll] (sets st.memTabNext='colls'; viewMember reads it).
- Market Lots tab: third segment Collections (mpColls(key,ok) on mpLots result `.colls`; mpCollsTab).
- Manager: card labels "Your lots" / "Your individual listings"; "Wants"; listings column "Part of" = plain "<name> lot" (bkLotNm) or "Single listing"; filter "Part of a lot". Removed "Click here". Collection chips: In basket / No basket / Needs Paid Price, one row (search 140px, `#bkmgr .bmbar` nowrap); markets pop-up moved out of the bar. Picked bar: 1 → Sell (bkPubSheet) + Add to basket; 2+ → Add to basket.
- Toasts: "Marked Private. Now it doesn’t show to the community" / "Marked Public. It shows to the community".
- New basket sheet: ncrule strip removed.
- What you paid: only set in All my stuff (chip "What price did you pay?", menus). Baskets read it (bkPaidOf: own mi.paid or All my stuff's for that ref) for totals/rows/details; details in a basket say "set in My collection".

### Dec 20 (19) — My collection columns, tag sheet (1797826995-8935)
- Manager coll rows: Each item | In basket | Tags (`.bmtgc` [data-bmtg], 2 chips + "+N", or "＋ Tag") | Showing (`.bmpub` switch [data-bmpub], toggles items[k].priv) | Price you paid (`.bmpaid` [data-bmpaid] → openPaid, syncs to baskets) | Value. Picked bar: no bulk Make private.
- bkTagPop(anchor|title,mc,k,redraw) is now a sheet (#intm `.tagsh`): tags on it (× to remove), search/make input (Enter adds; "＋ Make “x” and add it"), your tags as toggle chips, Done.
- All my stuff page rows: `.pftw` wraps the title block + `.pftgl` "TAGS" line with pfTagB ([data-pftg]). Wide pfrv grid 78/100/84.

### Dec 20 (20) — Filters / Tags drop-downs (1797826995-8935)
Manager My collection bar: search takes the room; two drop-downs after it, Filters first (Show chips + Markets chips, Clear all, "Show N items"), then Tags (tag chips, ◆ = sub-collection, ＋ New tag, Make/Open sub-collection line, Show all tags, Done). Button shows count / "Tag: x". Active filters show as × chips under the bar. Pop sits in `.bmddw` (height 0 wrapper) under the bar, right-aligned. Checks dec20/tags.py and mgr.py open the drop-downs first.

### Dec 20 (21) — My Stuff hub, sub-collection carousel, Holdings table (1797826995-8935)
- Baskets page (desktop): bkMgrShell now renders `.bkmys` "My Stuff" (grey `.bkhubg`: wings `[data-wing=l|r]` filled by bkHubFill from bkPerf tiles — value, sell-now, gain | buyers, demand, sold — plus a slim You vs your markets `.bkhvb`; centre card `.bkhc[data-hcgo]` opens #basket-<all>). Then `.bkll` "Your Baskets (Lots) and Listings": cards left, manager right. Hero chip Collection now navigates to the collection page.
- Manager: collection view gone (lots and listings only). Sort select replaced by sortable headers `[data-bmhs]` (M.s/M.d, bmSort). `.bmlist` caps at 8 rows then scrolls.
- All my stuff (desktop, PW2): `.pfall2` grid — card left, `.pfcar` carousel right (one `.pfcc` per tag, `[data-pfcar]` sets st.pfTag; ＋ New tag card; `.pfcarsel` strip with Open its board / Make it a sub-collection). Picked tag filters the Holdings table, Totals and Performance (bkPerf(cS,ccS)).
- Holdings = table (`.pftbl`, rows `.pftrow`): Item | Market | In basket | Tags | Showing | Price you paid | Value | ⋯; sortable `[data-pfts]` (st.pfT), search `[data-pftq]`, Filters pop `[data-pftdd]` (show + markets), pick `[data-pftsel]` → Sell / Add to basket. 12 rows then scroll. Totals 6 across, then Performance.
- Fonts: figures are Inter 600 (pfpt, pfpmg, bmc, bkexp, pfpav, pts). Classes renamed to avoid collisions (pftr/pft2/bkhub existed).
- Checks rewritten: dec20/mgr.py (hub + manager), dec20/tags.py (carousel + table). Mocks: tools/mock/dec20hub.

### Dec 20 (22) — subtler type; manager always 8 rows (1797826995-8935)
- Smaller, quieter type on My Stuff wings/card (figures 15.5px, hero value 24px), carousel, Holdings table, Totals tiles (16px), the collection card (value 24px, 38px buttons).
- Manager now speaks Explore's type: section headings My Stuff / Your Baskets (Lots) and Listings / Explore all Space Grotesk 700 20px; rows Inter 500 13.5 / 400 12; Part of + Market regular 12.5; cards 16px figures.
- #bkmgr .bmlist is a fixed 8 rows (8×63px = 504px) full or empty; header row always shows; empty message centred in the box. dec20/mgr.py checks height 504px.

### Dec 20 (23) — titles match Explore's font (1797826995-8935)
- JD saw the new titles in a different font from Explore. Cause: font stacks `'Space Grotesk',sans-serif` vs Explore's `'Space Grotesk',Inter,sans-serif`; in JD's browser Space Grotesk apparently doesn't load, so the former fell to the system font and the latter to Inter. All Dec 20 eve CSS (hub, manager, carousel, table, totals/performance heads, bmh h3, pfn, Holdings) now uses `'Space Grotesk',Inter,sans-serif`. RULE: never write a Space Grotesk stack without Inter as the fallback. 142 older rules still lack it (hero h1s and others); a global pass would make the whole app consistent.

### Dec 20 (24) — tidy My Stuff + My Baskets and Listings (1797826995-8935)
- Hub card: photo strip removed; card content centred.
- Holdings table: In basket is plain words (no chip).
- Section heads (My Stuff / My Baskets and Listings): title and button centred on one line, 18px under, more space between sections. Renamed "Your Baskets (Lots) and Listings" → "My Baskets and Listings".
- Cards beside the manager: labels "Lots" / "Individual listings" (no "Your", sentence case, 13.5px), cards 132px tall with 18px padding, 380px column.

### Dec 20 (25) — FONT GUARD; tighter My Baskets and Listings (1797826995-8935)
- JD does NOT want Space Grotesk on Baskets / All my stuff / basket pages ("bad fonts"). Dec 20 eve CSS now uses Inter only, and a FONT GUARD rule (keep it the LAST rule before </style>) forces Inter on everything inside .bkw2 / .pfw / .bkx (and the sub-collection / tag / performance sheets), except cover art (.hasdrw, svg) and the hero banner h1 (.clhead h1).
- New check tools/check/dec20/fonts.py: fails if any non-art, non-hero text on #baskets, #basket-mystuff or a member basket computes to Space Grotesk (desk + phone, light + dark). Run it after every change to these pages.
- Spacing tightened (section 26px/22px, heads 12px under, cards 104px); the Lots label starts level with the top of the manager box.

### Dec 20 (26) — hosted images switched on (1797826995-8935)
- index.html line 7: `window.CK_IMG={base:'https://cobrakind-img.nyc3.cdn.digitaloceanspaces.com'}`. Bucket holds games/ (50,540), pinball/ (3,954), pokemon/ (19,774), mtg/ (113,597 incl. 2,650 back faces), ~12 GB. Arcade not uploaded (zip not on JD's Mac; can be rebuilt from the app's records).
- Next for JD: once the site has this version, Admin → Market images → set Games, Pinball, Pokémon, Magic to Real; check on iPhone. The sandbox can't reach the bucket, so loading is unverified here; failed loads fall back to the drawings (err checks clean).

### Dec 20 (27) — tag field, one menu highlight; real images confirmed (1797826995-8935)
- Tags sheet: #tgq input had its own black/white background inside the rounded field; now transparent, one box.
- Side menu: Baskets row regex skips basket-/coll-mystuff, so on All my stuff only "All my stuff" is highlighted.
- JD confirmed hosted box art shows on the live site (Recent seller / want listings with real covers). JD has more to discuss next.

### Dec 20 (28) — real pictures display; USA box fix (1797826995-8935)
- Real pictures (`img.rimg` over `.hasdrw`): no dark fill (was #141311 → black bars round Boxing etc.); on load the img adds `.rok` to its wrapper, which hides the drawing and the wrapper's own fill. Pictures sit at the TOP of their frame (object-position 50% 0) so they line up with the title beside them (JD); the item viewer keeps them centred.
- Item viewer (dtGal): small stand-ins (phones, Pops, cards, cabinets inside .clfk) now fill the stage height instead of their 56px list size.
- Wrong-region box art: games were matched by the DAT's first release name (e.g. Zelda ALttP → "(Canada) (Fr)", which libretro's scan is the German PAL box). tools/art/usafix/find.py re-checks every libretro row against the libretro file lists: 311 had a USA or World scan available and now use it ("Image - Games USA box fixes.zip" sent to JD: games/<key>/<i>.webp at the same paths, + replaced-usa-boxes.csv; manifests updated). ~22.5k other non-USA scans have no USA scan under the same title (mostly Japan/Europe-only games). Drawn-mode colours (data/art/games.json) still come from the old scans. TheGamesDB rows not checked.
- Testing real pictures locally: tools/check harness serves http://ck.test/; put files in testimg/ (gitignored) and in INIT `Object.defineProperty(window,'CK_IMG',{value:{base:'http://ck.test/testimg'},writable:false})` + ck-imgp modes.

### Dec 20 (29) — item page picture bigger (1797826995-8935)
- Item page hero (.ghead): picture column 300px on desktop. Once a real picture loads (.rok), the frame takes the picture's own shape, fills the column (max 300 wide, 380 tall), centred in it, top level with the title, rounded with a soft shadow. Drawings keep their stand-in frame.

### Dec 20 (30) — one picture stage for every market (1797826995-8935)
- Replaces (29). Every real picture (`.hasdrw.rok > img.rimg`) is object-fit contain, centred both ways, on a soft neutral stage (dark: bone 7% over pg; light: #EDEFF3 — the wrapper is double-inverted in light, so its real colour shows). Item page hero: a 300px square stage, radius 18, picture inset 18px with a soft drop shadow, top level with the title. The item viewer keeps a transparent stage. Same rule everywhere, so tall boxes, wide SNES boxes, backglasses and cards all sit the same.

### Dec 20 (31) — phone item picture like the Chase cards (1797826995-8935)
- Phones (max-width 760): when a real picture loads (.ghead:has(>.hasdrw.rok)), the art column is 47% of the card and the picture takes its own shape (8px stage, max 340px tall), text on the right; the round action buttons (.gicons) wrap. Desktop keeps the 300px square stage. Mock of the three options: tools/mock/dec20phimg.

### Dec 20 (32) — no picture flash (1797826995-8935)
- JD's screen recording: going back to a market page, every card flashed its drawing before the real picture. Now imgShow adds `rld` (loading) to a real-picture wrapper: the drawing is hidden, the stage shows, the img fades in (opacity .18s) and onload swaps rld→rok. URLs that loaded are kept in `window.__ckok`; a picture already seen renders straight as `rok` (decoding sync), and a MutationObserver (next to gameSrc) upgrades rld→rok before paint for re-inserted cached HTML. Failed loads drop rld so the drawing shows. All Dec 20 eve CSS uses `.hasdrw:is(.rok,.rld)`.

### Dec 20 (33) — no blank flash for pictures that fail (1797826995-8935)
- (32) hid the drawing while a picture loaded, so items whose real picture fails (JD's phone recording: Mole Mania, Pit-Fighter, Lolo 2 show drawings) flashed blank on every re-render. Now `rld` only keeps the img invisible on top of the VISIBLE drawing; `rok` (loaded) hides the drawing and reshapes the frame. Failed URLs go in `window.__ckbad` and imgShow skips the img for them, so their drawing shows at once with no request. Loaded URLs (`__ckok`) still render as rok at first paint.
- Open question: why those items' real pictures fail on JD's phone (viewer blocking outside images, or files missing in the bucket). Check one URL directly, e.g. <base>/games/snes/<i>.webp.

### Dec 20 (34) — Real by default; img.cobrakind.com (1797826995-8935)
- `imgMode`: markets with pictures in the bucket (IMGREAL: retro, modern, pinball, pokemon, magic) default to Real when CK_IMG.base is set; any mode an admin saved (settings/images / ck-imgp) still wins. Others stay Drawn (no hosted pictures yet).
- `CK_IMG.base` is now `https://img.cobrakind.com` (CNAME → cobrakind-img.nyc3.cdn.digitaloceanspaces.com, Let's Encrypt cert); the old CDN address still works.

### Dec 20 (35–36) — flashes, resets, message field (1797818207-38e4, 1797826995-8935)
JD's iPhone recordings (19:48, 19:52):
- **Tap flash:** the slide copy of the page (ckPic / snapPut: app.cloneNode) made new <img>s with decoding="async", blank for a frame on iPhone. ckBake now sets decoding="sync" (and drops loading=lazy) on copies of pictures already loaded (`__ckok`); the MutationObserver does the same for every re-inserted img.rimg. iOS grey tap highlight off everywhere.
- **Recent shelves:** cards past the first 3 drew 450ms later with a fade (mpartIn) on EVERY render; a card drawn once (`window.__ckart` by href) now draws at once.
- **Random resets** (black frame → white → "Loading the catalog" = iOS killing the tab for memory): SNAP kept 8 full page copies; now 3.
- **Swipe back:** the market sheet slid back up after the page came back. `ckRest()` (unfreeze and back-route) adds body.ckrest for 600ms: sheet/panel transitions and animations off, so it lands in place; lfMeasure runs right after the back scroll.
- **Messages (phone):** focusing #cmsg scrolls the compose bar into the visible viewport once the keyboard is up (120/320/600ms + visualViewport resize) and the thread to its newest message.
- Not verifiable here (no iPhone): memory and the sheet slide; ask JD for a new recording.

### Dec 20 (37) — picture address fallback (1797826995-8935)
- After switching CK_IMG.base to img.cobrakind.com JD saw only drawings (likely the custom domain's certificate not live yet). CK_IMG now {base, b0:'https://img.cobrakind.com', alt:'https://cobrakind-img.nyc3.cdn.digitaloceanspaces.com'}: a picture that fails at b0 retries at alt once, and CK_IMG.base switches to alt for the rest of the visit. Only then is a URL marked bad (__ckbad). Once img.cobrakind.com serves over HTTPS, nothing needs changing.

### Dec 20 (38) — rows keep their sideways place in slide pictures; no gold line when the market sheet docks
- JD video: tapping a card in a shelf scrolled sideways (Closest to a deal → The Getaway) made the row jump back to its first cards just before the item page slid in. Cause: ckBake empties shelves off the screen in the copy, which shifted element positions, so ckPic's index-based scroll restore hit the wrong boxes (same in snapPut's swipe-back picture). Fix: scrolled boxes are marked (data-cksc / data-cksi) before cloning and found by mark in the copy. Check: tools/check/dec20/rowkeep.py (old code: 0 in both pictures; now 424).
- JD video: "yellow line at the top": the market sheet's gold→cyan gradient edge showed under the header when the sheet docked (.attop). Docked, the edge is now a plain rgba(255,255,255,.08) line (dark and light).
- Artifact: real pictures can't show inside the Claude artifact at all (its rules allow only the artifact's own files and data:/blob: images); they load on the real site.

### Dec 20 (39) — item picture opens in the photo viewer; listing/basket slide pictures fill their frame; resets = iOS memory
- Tap the item page picture (`.ghead>.hasdrw`): opens openZoom with a raw slide at the picture's own shape (`raw`, `ar`, `mw` added to openZoom items; old callers unchanged). Real picture if loaded (start size capped at 1.5× its pixels), else the drawing's svg. Pinch / double-tap zoom, swipe up or down to close (existing viewer). Light mode: svg double-inverted (`.zraw>svg`). Check: tools/check/dec20/lightbox.py.
- Listing/basket slides ("Catalog picture"): `.ppart > :not(.pm) img{width:auto!important…}` held real pictures at natural size top-left. Override for `.ppart .hasdrw>img.rimg`: fill, centred; `.hasdrw.rok` fills the ppart (no .9 scale, no stage), ppart padding 26/26/104 so the "Catalog picture" pill clears it.
- JD video 20:38: reset = black frame, white frame, "Loading the catalog" → Safari's tab-process memory crash + reload (no location.reload in the app). Happened idle on the Magic market after a swipe back. Scryfall 'normal' scans are 488×680 (~1.3 MB each decoded). Proposed fix: small thumbnails (thumbs/ path) for cards/shelves, full size only on the item page and viewer — needs JD to generate + upload.

### Dec 20 (40) — small picture copies for cards (iPhone memory resets)
- App: `TH` set of folders with small copies, probed each visit at `<base>/thumbs/<folder>/_ok.webp` (cached in localStorage ck-thumbs). `thumbUrl()` in imgShow gives cards `thumbs/…` with `data-full`; onerror falls back thumb → full → alt host. The image observer swaps `.ghead>.hasdrw`, `.ppart`, `.dtgart` pictures to the full one (at once if cached, else after a preload, so no blank). Viewer opens data-full. No thumbs uploaded = exactly as before.
- `tools/art/thumbs.py` for JD's Mac: reads the picture zips, fits each in 360×420, writes ~/cobrakind-thumbs/thumbs/…, `--upload` syncs with aws (public-read, image/webp, endpoint nyc3), marker last. Default folders mtg, pokemon, pinball (games box art is only 400 wide, little gain).
- Check: tools/check/dec20/thumbs.py (needs testimg/thumbs, made from testimg with the script).

### Dec 20 (41) — rows load pictures ahead; zoom reuses the loaded picture
- JD video: cards scrolled into a row showed the drawing, then popped in the picture. Market shelves drew cards only within 360px sideways (now 1000px, ~5 cards), and native lazy loading never looks sideways in a scroller. Image observer: `ahead()` — pictures in `.mprec` rows load at once when drawn (rows are drawn only when near); other scrollers (`.bkexsc,.lvcol,.lotrow,.bxsl,.bxsv,.pfscroll,.hlist,.lvls`) load all their pictures (max 30) when within 120% of a screen; page pictures start 120% early. Check: tools/check/dec20/ahead.py; scroll_perf unchanged (noise-level long tasks were there before).
- JD: listing zoom showed the drawing on his iPhone. `zoomReal(it,box)`: listing slides (`[data-zoom]`) and basket stage slides open the picture that actually loaded on the page (data-full, else currentSrc) as a raw slide at its own shape. Hero viewer uses currentSrc too.
- thumbs.py: JD's Mac made 137,325 copies; `aws` would not install (Homebrew wants Xcode Command Line Tools on Ventura). Script now uploads itself with boto3 (pip3 install boto3): saved aws keys or prompts for the Spaces key + secret (getpass), lists what is in the bucket and skips it, 24 threads, public-read + image/webp + 1y cache, marker last per folder. Tested against a moto S3 server.

### Dec 20 (42) — Inter everywhere; no keyboard Done button in Messages (live 1797826995-8935)
- JD: convert the remaining Space Grotesk stacks. Every CSS rule that named `'Space Grotesk',sans-serif` or `'Space Grotesk',Inter,sans-serif` (162) is now `Inter,sans-serif`, hero banners and `.d` figures included. Kept on purpose: the wordmark (`.logo` rules, brand font, JD Dec 18) and the drawn cover art SVG text in the script (cartridge labels, sealed stand-ins). The Google Fonts link still loads Space Grotesk for those.
- JD (screenshot of the chat with the keyboard open): no "Done ⌨" button in Messages. `#kbdone` stays hidden when the focused field is the chat box `#cmsg` (or anything in `.cbar`); every other field still shows it.
- Checks: err, err_light, dec20/fonts, dec20/kbclose, new dec20/kbmsg (hidden in chat, shown on Search). Screenshots phone dark / desktop light of welcome, home, pinball, mtg, pokemon, baskets.
- Harness note: `harness.py` reads `/home/claude/files.json` (the artifact's file list from list_files); write it at the start of a chat (`[]` also works).

### Dec 20 (43) — back-swipe "flash" fixed at the source; keyboard keeper for every field (live 1797830457-d9d1)
**Back swipe (JD video 22:28, "the flash still happens, every time on back swipe").** Frame-by-frame: no colour flash; the page stood still
for several frames after the finger landed, then leapt 85–177px in one frame, so the page underneath popped in. Measured in Chrome
(`dec20/swipestart.py`, 4× CPU): first move 1,266ms after touch. Causes and fixes:
1. **One CSS rule made every style change in the app cost ~17ms** (0.5ms without it): `.pfr:not(.open):not(:has(>.pfrf[style*="translate"])) .pfra`.
   A `:has()` that reads the `style` attribute makes Blink re-check the page on every inline style change anywhere. Now `.pfr.pfmv`,
   set by `pfSwipe`'s `set()` while a row moves. **Never put an attribute selector on `style` inside `:has()`.** Swipe frames went from
   40–50ms to 17ms.
2. `body.ckback *{animation-play-state:paused}` restyled all ~5,600 nodes at the first frame: removed; `freeze('ckback')` pauses
   `document.getAnimations()` (outside `.ckunder`) and `unfreeze` plays them.
3. The underlay (picture of the page before) is built ahead in idle time (`idleMake`, 700ms after `ck:routed`), kept at opacity 0
   (`idleU`, valid while `SNAP.get(prevHash())===idleU.__sn`), its first screen of pictures pre-decoded; a swipe or the back arrow
   (`ckBackGlide`) shows it by opacity. Visibility flips restyled the whole copy.
4. Catch-up: the first moved frame glides to the finger over 130ms (`cuGo`/`cuStep`) instead of jumping.
Result at 1×: first move 70ms (was ~345ms), biggest one-frame move 12px. At 4× still ~300ms wait (left: `lfOff()`/`lfMeasure()` in
`freeze` cost 30–50ms of style each, caused by the many `:has()` rules on big containers like `.w:has(> .book.gbk) .ghead`; converting
those to classes set at render is the next lever).
**Keyboard (JD: "any click to keyboard fields anywhere ... front and center above keyboard with room to spare"; ticket closed while he
scrolled to its price).** KEYBOARD KEEPER (after the `#kbdone` block): on phones, every text field except the chat box, on focus and on
keyboard resize: a pop-up (`.modal`, `.dsbg`) is fitted to the visible area (`.ckkb`, inline top/height, `--kbvh`; follows iOS's screen
shift on `visualViewport` scroll) and scrolled so the field sits centred; a page scrolls (room added under a short page, `#ckkbpad`).
Comfortable = top ≥ visible top + 16, first ~96px ≤ keyboard top − max(28, 12%) (− 40 with the Done pill). If the web view does not report
the keyboard, the lower 46% is assumed. Swipe-to-close (`sheetDrag`) never while typing (`ckTyping()`), and on sheets with text fields
(`CKFORMF`) only from the grab bar / title row. Scroll-closes-keyboard only for search boxes (`isS`). Done pill hides when its field is
gone/hidden (it showed on the item page after a ticket closed). Checks: `dec20/kbkeep.py` (crawler with a fake iPhone keyboard, KBOFF
for the screen shift), `dec20/ticketkb.py` (JD's case), `dec20/swipestart.py`. testimg/ recreated with stand-in pictures (gitignored).
- Keyboard audit totals: 3 crawler passes + direct calls. Pass 1 (37 routes): 68 field/context pairs, 2 fails (Start a market Item 2/3 at the page end → fixed with `#ckkbpad`). Pass 2 (follows links): 43, 0 fails. Pass 3 (chats, boards, settings, jobs): 39, 0 fails. Direct: `ckAsk` prompt and What you paid pad pass. Not reached by the crawler (same code path, not individually verified): trade sheet, deal note, job posting fields, admin catalog fields, tag/sub-collection sheets, lot price, listing editor.

### Dec 21 (1) — the real "flash" after a swipe back: the returning page drew over its own picture (live 1797859154-a880)
JD video 06:53 "Still flashes". Frames: ~20 frames after a back swipe lands, the market sheet gains an outline and shifts ~1px, then
settles. Found with `dec21/swapdiff.py` (holds the swipe picture, screenshots it, then the real page; reports changed pixels):
1. **The market sheet (`#band.mpband .hotb.mpb`, position relative, z-index 3) drew OVER the swipe picture** (`.ckunder`, z-index 1):
   `#app` is static, so its z-indexed children join the root stacking context. While the page coming back was still settling (not
   docked yet, at its mid-page spot, no `attop`), it showed through the picture, then jumped. Now `land()` adds `body.ckland`
   (`#app{isolation:isolate;z-index:0}`) until the picture is removed (`landEnd`), with 2.6s/4s safety releases.
2. `attop` (docked, squared sheet) was only set by `chk()` on scroll/resize/400ms timer: now `window.ckSheetChk()` runs on `ck:routed`
   and in `land()` before the picture goes.
3. Drawn cover art was seeded with the render's element id (`field()`: `hsh(id+grid)`, id = a render counter), so every render drew
   different facets and a returning page's drawings changed under the picture. Now seeded by `grid|cols x rows`: same card, same
   drawing, every time (existing drawings changed shape once).
4. Pictures keep what animations show now (`ckAnimKeep` in `snapPut` and `ckPic`): scroll-linked `.lfsh`/`.lfx` and fade-ins are copied
   as inline opacity/transform (copies have animations off).
Result: picture vs real page = 0 changed pixels docked, 5–16 (grab handle antialiasing) un-docked, dark and light. Checks: dec21/swapdiff
(L=light, IMG=1, V=1 for detail), swipeback, push, liveback, exswipe, rowkeep, dockback, recback, wantart, ticketkb, lightbox, err,
err_light, swipestart (1×: first move 89ms, biggest step 12px).
**Gotcha:** anything inside #app with its own z-index can draw over page pictures (`.ckunder`, `.ckpushl`); keep `.ckland` in mind.

### Dec 21 (2) — no shift after a swipe back; wide pictures on phones; home and chip order (live 1797862319-d445)
- **Shift** (JD video 07:46: a docked list jumped ~52px ~0.65s after landing). `restoreInner` held each inner list at its saved scrollTop
  every 60ms for 1.8s; anything above the view that changed height in that time (Safari has no scroll anchoring) moved what you see.
  Now the number is set once (when the list is long enough), then an element in view is held in place every frame for 3s
  (`pick` by layout, not elementFromPoint: the swipe picture covers the page). `ckAnchor` does the same for the window and other lists
  after the picture goes (`landEnd`), stops at first touch/wheel and on any tug-of-war. Check `dec21/backshift.py` (Safari-like:
  overflow-anchor none; INJECT=<ms> inserts 52px above the view; IMG=1 serves stand-in pictures; TRAP=1 logs who sets scrollTop;
  measures after paint). Old code moves 52px, new 0.
- **Wide item pictures on phones** (JD: Playboy backglass small with space under it): `.ghead>.hasdrw.wide` (set on load when
  naturalWidth > 1.12× height) spans the card: grid areas "art" "info" "figs" "seg" "gp", max-height 300. Tall art unchanged.
- **Home:** hero title 60px desktop / 38px phone; Basket Management steps use the From want to deal style (`.hmsteps.hmsteps3`,
  outlined numbers, cards, arrows, one column), "Post it" text fixed. Intro text: 4 shorter options sent to JD, waiting for a pick.
- **Chips:** Watchlist header Watching first; Messages header Active, Unread / Your turn, Done deals.

### Dec 21 (3) — bad-language check on every form; simpler logo options (live 1797862795-90d8)
- Item 21 of the open list was out of date: chat (`#cmsg`), new market (`#nmname`…) and catalog additions (`#acn`, `#ncn`) already
  called `langBlock` (27 call sites). JD: "just add it everywhere": LANG NET (before KEYBOARD KEEPER) runs `langBlock` on every filled
  text field of the form/sheet before any button whose words post/send/save (ACT list; cancel/close/delete/search… excluded) and on
  Enter in one-line fields. Skips search, number/price, email, phone, url fields and page copies; allows words of the page's/sheet's
  own titles. Check `dec21/langnet.py` (chat, sign-up name, rename prompt, new market blocked; search not). Chat/deal flows pass.
- Logo (item 22): four simplified marks for the header/tab mocked at real sizes in `tools/mock/mark21/` (index.html + mock.png).
  Waiting for JD's pick; the phone header shows the menu icon + wordmark, the mark is used on desktop, the favicon and home.

### Dec 21 (4) — full-width item picture reverted (live 1797862953-1044)
JD: "No, not what we want. Keep image to left of text and use the area to the left for the image in full. Revert that change: other
markets looked good, now they look bad" (N64-style wide boxes were caught too). The `.wide` layout (CSS + ckWide script) is removed.
Options mocked in `tools/mock/bg21/` (mock.png, shot.py injects CSS): A left panel stretched to the text's height, picture centred;
B 60/40 wider column for wide pictures + stretched; C picture covers the stretched panel (crops the sides). Waiting for a pick.

### Dec 21 (5) — pinball item page shows the machine; titles a step smaller (live 1797864151-3cf2)
- JD: "scrape again for images other than backglass, like the machine itself". We already hold cabinet renders for 847 of the 1,239
  machines with pictures (`pinball/<ipdb>-cab.webp`, flagged `c` in `data/art/pinball.json` field 5). `pinObj(m,true)` (the item page
  hero) now loads `-cab` when there is one; cards keep the backglass. The other ~5,000 machines still need a source: OPDB API token
  (free sign-up; images include cabinet/backglass/playfield; check its image terms) or IPDB permission. The workspace can't reach
  either; a script on JD's Mac like thumbs.py would fetch them.
- JD: "title / game font doesn't need to be that big, a step or two down everywhere": item page title 19→17 (desktop 24), card names
  15→14, Watchlist names 14→13.5 and prices 15→14, chat names 14.5→13.5, page banners 37→32, market hero 22.6→20, shelf heads 17→15.5,
  sheet titles 17→16, Pokémon top 17→15.5. Also `-webkit-text-size-adjust:100%` (the page didn't stop iPhone enlarging text; JD's
  screenshots read ~15-20% bigger than Chrome's).
- Checks: err, err_light, fonts, mgr (flaky sort once, passes on rerun); hero_sweep fails 66 on the old version too (pre-existing).

### Dec 21 (6) — small mark A2 in the browser tab and home-screen icon; intro text A (live 1797865626-c613)
- JD picked A2 (board only, 3 rows a side with the big logo's light text lines, 4° tilt, no snake). Files in `brand/simple/`
  (README in `brand/` updated). index.html line 11: favicon = `brand/simple/favicon.svg` embedded; new
  `<link rel="apple-touch-icon" href="brand/simple/favicon-180.png">` (file also uploaded to the artifact; on JD's site it comes from the
  repo). The header shows ☰ since Dec 9; its hidden `#hamb svg.ckmark` (the big X2 mark) is kept because the home hero and Markets hub
  copy it.
- Home intro (option A): "What people want and what people have, side by side. Post a want or a sell, watch the spread close, and
  deal when you both agree."

### Dec 21 (7) — home intro text restored (live 1797865756-6c13)
JD: "Revert, you did it in the wrong place." The hero lede (`.hmlede`) is back to the original three lines. Option A was meant for a
different text block; asked JD which one.

### Dec 21 (8) — home opens with the Markets page block (live 1797866118-a441)
JD (screenshot of the Markets page top): the home page's "Every market, both sides." should be exactly that block. Home now renders
`div.w.hero.solo.hubhd.hmhub.hasmark.hban` (same markup as `hubHead`, mark clip ids prefixed `ckw`) above `.w.hm`; the old `.hmtop`
title/mark and `.hmlede` are gone; `.hmhero` keeps the buttons and the sample market (top-aligned, 14px under the block). Text (JD):
"See what people want and what people have, side by side.<br>Post a want or place a sell, watch the spread close, and make the deal
when you both agree, using tried and tested tools straight from the stock market." The Markets page keeps its own line.
Checks: err, err_light, fonts; screenshots phone dark/light, desktop.

### Dec 21 (9) — Markets page line (live 1797867681-7b59)
JD: the Markets page block now reads "Go to it! For what you want or what you have, find your Market. Each market shows what people want
on the left and what they have on the right." (`hubHead`, non-aggregator tab; full stop added at the end).

### Dec 21 (10) — home block first line centred on phones (live 1797867773-e85a)
`.hmhub .lede>.hmc1` (block; centred at ≤760px) holds "See what people want…side by side."; the second line stays left-aligned.

### Dec 21 (11) — no loading line under the header (live 1797868058-5849)
JD video: a yellow line under the header for ~0.3s when opening a market the first time after launch. It was the ckbusy bar
(`html.ckbusy body::after`, shown when a page takes >120ms); with Reduce Motion (JD has it on) it was a solid gold line. Now
`content:none` for it; the ckbusy class logic is untouched. JD's recording still showed the old Markets text, so his phone may have been
on an older copy when he recorded it.

### Dec 21 (12) Blotter its own page; Watchlist sides; Blotter rows edge to edge — version 1797870405-87e4
- #me-posts: no profile name/tabs/tiles. A Messages-style card (`.brhd.hban.msghd.blhd`, h1 "Blotter", chips P&L / Open now / Sold / Bought from `blotterPL()`), then the list. Phones: list in the pull-up sheet titled "My posts"; desktop: profile side menu removed (`.prof.blone`), list full width. Page wrapper gets `.blpg`.
- Watchlist: `.wllist` outline was an inset box-shadow painted under the rows' backgrounds, so only the market header showed side lines. Now drawn by `.wllist::after` on top (pointer-events none).
- Blotter groups (`.blpg details.pcard`): no padding; section header, market headers (`.mkgh`) and rows (`.mypost`) run edge to edge with hairlines, like the Watchlist.
- dec15n/dec15u fail the same before and after (stale expectations, P&L tiles were intentionally removed).

### Dec 21 (13) Pictures fill their boxes; Join button one size — version 1797871524-3a1d
- Trade page (`.trbig`): a loaded picture (`.hasdrw.rok`) now fills the whole picture box (inset 8px, contain), no grey frame; card/phone/arcade/funko stand-ins in `.clfk` keep their own shape at full box height; `.trbig` added to BIG so it loads the full-size copy, not the thumb.
- Market listing cards whose picture arrives as you scroll (`.bkexa>span>.mpartf>…`) were sized to the small stand-in; now sized like `.bkexa>span>*`.
- New audit `tools/check/dec21/picfill.py` (env PH=0 desktop): serves a stand-in for every testimg picture, seeds two trades (#trade-501/502), crawls ~30 pages and lists pictures that fill neither the width nor height of their box. Left as-is on purpose: multi-picture fans (`.lotart.n3`, `.bkexfan.n4`) and the Twilight Zone photo frame (0.83).
- `.mjoin` (Join market / Joined): both labels stacked in one grid cell (`.mjw>.mjy/.mjn`), one hidden, so the button keeps the "Join market" width; row positions identical before/after tapping (phone dark/light, desktop).

### Dec 21 (14) — version 1797871928-d271
- #me-saved retitled "My Watched Listings" (profile tab, side menu, page heading); its empty card is "Watched listings".
- Markets page lede: dropped "Go to it!" (now "For what you want or what you have, find your Market. …").

### Dec 21 (15) Board pictures; listing photos actually saved — version 1797872685-63cf
- Item board (`l2Depth`): seller side shows only a photo the seller posted (`.l2ph.up`); no photo → their initials (`.hmav`), same as wants.
- Post sheet photos were `URL.createObjectURL` (gone on reload) and the post saved only `photos:<count>`. Now each pick goes through `shrinkImage(fl,900)` (data URL), the post saves `photos:[…]` (max 5), editing restores them, your own board rows carry `photo:photos[0]`, and your listing page slideshow shows them ("Your photo k of n"). Older posts with a number still work.
- `savePosts()` falls back if storage is full: keep all → archived without photos → main photo only → none (toast once).

### Dec 21 (16) Baskets grouped list (option C) + Holdings true list — version 1797875653-24ab
- Mock: `tools/mock/bx21/` (mock.png, common.css, B.css, C.css, shot.py). JD picked C ("start with c and go from there").
- Phones only (≤760px), `.pubk .bkrow3`: sections stacked with 18px gaps; section title (`.bkmh2`, tap to fold) sits above its own outlined box; inside, `.bkr2` (lots/want lots) and `.bkli` (listings) are flush rows with hairlines; `.bklab` labels padded 16px; outlines drawn by `::after` on top.
- Holdings `.pflist` (any basket's item list): one outlined list, rows flush with hairlines, `.pfrf` radius 0. Touch swipe on a row still opens Sell/Remove (checked with CDP touch).
- dec15f and portfolio_sheet row-swipe line fail/print the same before and after (stale expectations / mouse drag).

### Dec 21 (17) Baskets switched to option B — version 1797876524-9a9d
- JD: "go with B instead and make sure to border between items". Each `.pubk .bkrow3>.bkcol` is its own rounded box (#18223a, outline via ::after, 14px gaps), header band `.bkmh2` inside the top with a line under it; rows `.bkr2`/`.bkli` flush with a 1px rgba(255,255,255,.14) line between each (and above each later `.bklab`). Holdings lines raised to .14, outline .2. Fold, reload-fold and row swipe checked.

### Dec 21 (18) All my stuff card colour — version 1797877186-9e7f
- Mock of 12 dark colours: `tools/mock/col21/` (mock.png, shot.py). JD picked 8: dark mode `section.bkall2` = linear-gradient(160deg,#16402f,#0f2620). Light mode unchanged.
- (19) version 1797877273-1b47: JD switched to colour 10, black glass: dark `section.bkall2` background #0c1018.
- (20) version 1797877746-27f3: JD switched to colour 11, steel blue (linear-gradient(160deg,#2b4460,#1a2a3d)), dark mode only, on both `section.bkall2` (Your baskets) and the All my stuff page top card `.pfw.isall>section.pfb` (phone + desktop). Other baskets' top cards unchanged.
- (21) version 1797877863-d1e8: JD switched to colour 12, warm bronze (linear-gradient(160deg,#3d2f1c,#221a10)) on the same two cards, dark mode only.
- (22) version 1797878426-9869: Blotter (`.blpg details.pcard`): border/box-shadow off, one outline drawn by ::after on top (header band no longer hides it), line under the header and between every row/market; row area graphite #262a33, market headers #323743 (dark); light mode #0d0f14 / #1b1e25.
- (23) version 1797881474-badb: JD dropped the row-colour hunt ("forget this"). Blotter sheet: no "My posts" title (`.publ .pfhh>h2.pfgrab` hidden); the Active | Done Deals switch (`.xarow`/`.seg.arcsw`) is moved into the sheet head by JS after puSheet, Expand/Collapse all on the right. Section boxes keep their dark header band (fold per section); markets inside styled like the Watchlist (band rgba(255,255,255,.05), rows on the sheet colour, .1 lines). Outline on both Blotter boxes and `.wllist` raised to .26. Watchlist sheet: "Watching N" title hidden, sort list left, Edit right. dec19/blotterback fails identically before/after (expects the old title).
- (24) version 1797882124-1826: JD: "Watchlist border is still wrong. Blotter is exactly the same as before." Outline was rgba white, so it read bolder over the market bands than over rows (measured 120–136 vs 83 grey); now solid #737a8a (light #4a4f5a) on `.wllist::after` and the Blotter boxes — even all the way round. Blotter: each section (`.blpg details.pcard`) is now a plain heading (17px title, count, its own `.secx` Collapse all / Expand all for the market groups in it — clicks each group's [data-mkgt], so st.mkgShut is kept; chevron/summary tap still folds the whole section) over its own Watchlist-style box (`.pcb` outlined, radius 16). Sheet-level `.xall` hidden in Blotter. New IIFE at the end of the last script keeps `.secx` labels in sync (MutationObserver + rAF). Swipe timing same as before (env gap ~250ms both).
- (25) version 1797883287-21f8: header chips (`.hban .hchips`, every page card) on phones are a 2-column grid of equal halves (`.hcn`/odd last chip spans both); the chip area's wrapper (`.hban>div:has(>.hchips)`) now spans the card — it was content-wide, which is why Blotter/Messages chips stopped short. Desktop chips min-width 150px. All my stuff cards (Your baskets + page top card) → cyan glow (mock colour 6). Box outline lighter: #475066 (light #2c3038). Blotter section titles 15px (count 14px); on phones the market list under each title runs the sheet's full width (margin 0 -14px, lines above/below, no box/outline).
- (26) version 1797883663-d6e5: JD: Blotter lists bordered again (full-width phone rules removed; outlined `.pcb` box as in (24)). All my stuff cards → colour 7, gold to cyan: linear-gradient(120deg, gold 18% → #18223a 50% → cyan 18%), dark mode.
- (27) version 1797883869-a0fc: dark mode, All my stuff page card's Add / Add items (`.pfw.isall>section.pfb .pfadd`): green #4ADE80 text and plus, see-through white background (.1), 1.5px white border (.85). Light mode unchanged.
- (28) version 1797884031-6333: the All my stuff Add / Add items button: transparent background (not white), green #4ADE80 text and plus, white border, both themes (light mode's colour flip turns them into dark green + dark border, so no separate light values — a light override got flipped to pale). Phones: the empty card's Add items is half width at the right (`.pfb:has(.pfempty0) .pfadd`).
- (29) version 1797884231-0298: that Add button's border toned down to a soft grey, 1px rgba(255,255,255,.3) (flips to a soft grey in light mode).
- (30) version 1797884493-5a61: phones: intro text (`p.lede`) under the Baskets header (`.bkhero`) and the Markets "Every market, both sides." block (`.hubhd`, home's copy too) 15px → 13.5px / 1.45.
- (31) version 1797884758-9ce8: home (#welcome, `.hubhd.hmhub`) intro text back to 15px — the 13.5px rule now uses `.hubhd:not(.hmhub)`; Markets and Baskets keep 13.5px.
- (32) version 1797884935-4ace: All my stuff cards (Your baskets + page top card), dark mode → graphite #1f2329 (mock colour 3).
- (33) version 1797885108-dc51: Baskets phone sheet head (`.pubk .pfhh`): "Your baskets" title + icon + count hidden; `.bkpunw` spans the row, Want Lot (`.bkpun.w`, order -1) left, Sell Lot right.
- (34) version 1797885682-1eab: mock `tools/mock/hd21/mock.png`; JD: remove the header card everywhere on mobile (desktop later). Phones: every `.hban` page header (home, Markets, Baskets, Watchlist, Blotter, Messages, market banners) has no background, border, shadow or ::before/::after.
- (35) version 1797886231-eea3: Baskets phones: sheet head hidden (`.pfhh.bkhhnone`); after puSheet the `.bkpunw` pair moves into the Lots header (`.bkc2>.bkmh2`, class `inlots`) as pills like Add (grey pill, Want gold left, Sell cyan right). Their click binding now targets `.bkpunw [data-newcoll|newwant]` (was `.pfhh …`, which lost them after the move). Collections' Add (`.bknew2[data-stadd]`) green text in dark mode. dec15f phone fold checks pass (the "basket card half height" line fails as before).
- (36) version 1797887055-7513: JD video (New basket from Want Lot: tap Name → sheet slid up off screen, keyboard "unusable"). Cause: KEYBOARD KEEPER fitted the fixed pop-up to visualViewport (top=offsetTop, height=vv) and refit on vv scroll — on iOS that chases iOS's own pan (iOS pans again, pop-up moves again) and the 46%-keyboard fallback for web views that don't report the keyboard made it worse. Now: `fit()` is a no-op (pop-ups never moved/resized), no assumed keyboard (`band()` returns null unless vv.height shrank by 120+), no refit on vv scroll; only the pop-up's own scrolling list (or the page) is scrolled, when the keyboard is reported and the field is hidden. ticketkb / kbmsg pass; kbkeep's simulated-keyboard expectations no longer fit (it can't mimic iOS panning — low fields in non-scrolling sheets "fail" there; iOS itself brings them up, as at the start of JD's video). NEEDS JD's iPhone check.
- (37) version 1797888408-8a4a: JD video (new lot → Add → "Save and set the price" → price sheet: sheet dropped, page redrew, new sheet slid up, and the sheet's top moved while picking % prices). Now: `bkSessSave` keeps #intm up (`dataset.keep='1'`, old sheet inert, 2.5s safety) when the price step follows (st.glAsk or goMkt); the basket page opens the price sheet after 30ms (was 350) into the same box; `openGoLive` starts the sheet at the Add sheet's height and never lets it shrink (`hold()` → min-height), buttons pinned to the bottom (`.sheet.glv` flex column, `.sheetft` margin-top auto); content fades in (`kswapin`). New check `tools/check/dec21/glswap.py` (real UI flow): hand-over has 0 hidden frames, 0 closing copies, no top jump >40px; tops while tapping the 5 % buttons identical. editstay/cancelstay/lapsed/private/ticketkb pass.
- (38) version 1797888610-b381: mock `tools/mock/col22/mock.png` (light-mode card pasted into dark). JD then picked plum: dark-mode All my stuff cards = linear-gradient(160deg,#352448,#1d1529) (mock colour 9).
- (39) version 1797888716-8913: toasts (`#toast.toast`) are now a full-width gold bar (#F5B82E, dark text, shadow) right under the header (`top:var(--ckhd)`), z-index 9999, no taps; light mode's flip turns it rust with light text. Same `toast()` function, 2.2s.
- (40) version 1797888951-6af2: new colour mock `tools/mock/col23/mock.png` (12 options); JD picked 2, midnight teal: dark-mode All my stuff cards = linear-gradient(160deg,#0f3b44,#0b2229).
- (41) version 1797889141-8a77: Holdings row button "What price did you pay?" → "Price I Paid" (row button + ⋯ menu item when unpaid). Mock of 12 Holdings row colours: `tools/mock/hr21/mock.png` (awaiting JD's pick; rows = `.pflist>.pfr` and `>.pfrf` background).
- (42) version 1797889712-ee7f: Holdings rows deep navy #141d33 in dark mode (option 3 of tools/mock/hr21; light unchanged). Price I Paid and the Public/Private switch are both fixed 96×26, one line, right edges aligned; rows ~129px tall. err ERR [], swipe_test underlays 0.
- (43) version 1797890198-7be6: Watchlist rows (a.wlrow) and Messages rows (.thg a.thr) deep navy #141d33 in dark mode like Holdings. Holdings phone rows (.pfw:not(.pfwide)): price + change on one line (.pfrvv row), .pfrv stretches the row height with space-between so price / Price I Paid / Public are evenly spaced. err/err_light ERR [], swipe_test underlays 0.
- (44) version 1797891989-0457: JD saw "This page did not load" on Search. Cause: `load()` cached a failed fetch forever (3 MB data/search.json on a phone connection). Now each download retries twice (700ms, 1400ms, cache:'reload') and a failure is dropped from the cache; route's error page has a Try again button (#rtry → route()). Check: tools/check/dec21/srretry.py FAILS 0 (note: pg.route must use route.fallback(), not continue_(), to reach the harness server). swipe_test "profile tabs" rows fail on missing .pnav links (stale since Blotter became its own page); messages/market item underlays 0.
- Search row tone mock: tools/mock/sr21/mock.png (now #18223a, down 1-3, up 1-3; rows = .srres/.srlist background). Awaiting pick.
- (45) version 1797892219-b00b: Search rows (.srres/.srlist) #1b2640 in dark mode (Up 1 of tools/mock/sr21); light unchanged.
- (46) version 1797892959-6185: Search rows now Down 1 #161f36 in dark mode (Up 1 tried first).
- Layering mock (dark mode, rows lighter than sheet #18223a): tools/mock/lay21/mock.png — Now #141d33 vs Lighter A #1c2741 vs Lighter B #202c48 on Holdings, Watchlist, Messages. Light mode already lighter-inside (it is the flip). Awaiting pick.
- (47) version 1797895336-65ce: reverted Search rows (back to #18223a, override removed) and Messages rows (back to transparent on the sheet). Holdings and Watchlist rows stay deep navy #141d33.
- (48) version 1797895560-dbbb: phones (max-width 760) .srbox has no gradient sweep, just page + faint outline. Search field colour is #18223a (same as sheets). Holdings rows now #18223a in dark mode (navy #141d33 tried); Messages rows already that colour (transparent on the #18223a inbox). Watchlist rows stay navy #141d33.
- (49) version 1797895714-f72c: Holdings rows #1c2741 in dark mode, a step lighter than the #18223a sheet (Lighter A of tools/mock/lay21).
- (50) version 1797895796-672e: Holdings rows #243150 in dark mode (two steps past #1c2741, which JD found too subtle).
- (51) version 1797896005-06c1: All my stuff sheet (.pfw>.pfh.mppin>.pfscroll): when scrolled (.scd) the 16px top fade is gone; a grey 1px line (white .22, transparent border kept when not scrolled so nothing shifts) separates the Holdings header from the rows. FYI colours: search field, search rows, market cards (.cat.go) and sheets are all #18223a.
- (52) version 1797896440-e948: Holdings rows #202c48 in dark mode (one step down from #243150 to compare). FYI item page card (.ghead) is #18223a too.
- (53) version 1797896901-2f6f: DARK MODE LAYERS standard (JD approved, dark only): page #0e1524 → sheet #18223a → group header band #1b2540 (+ hairline .12) → rows #243150. Applied: Holdings rows (reverted to #243150), Watchlist a.wlrow + .wlgh, Messages .thg a.thr + .thg>summary, Blotter .blpg pcard>.pcb (+ .mkgh bands), Baskets .bkcol>.bkcb (+ .bkmh2). Old Watchlist navy rule removed. Search rows (on the page, #18223a) and the L2 item page left as they are (JD: L2 optimal). Messages rows have no sideways swipe (⋯ menu), so solid rows hide nothing. err/err_light ERR [], swipe_test messages + market item underlays 0.
- (54) version 1797900331-cb83: Holdings rows: the "· +$gain" after the % change is gone; when a paid price is set the Price I Paid slot shows `.pfpdv` "Paid $X · ±$gain" (gain coloured --kind/--dislike, tap = data-pfpaid editor). Rows with neither centre what they have. JD reported general app drag next → benchmarking.
- (55) version 1797901089-1e5f: SPEED (JD: "drag on the app"). Benchmark tools/check/bench/bench.py [cpu-slowdown] (phone, 4x CPU, second visit per tab: tap→painted, script/style/layout, long tasks; plus 5 s idle). Findings: Baskets page built ~12,700 elements, nearly all the explore carousel (.bkex: 26 cards x 6 inline SVG pictures ≈ 450 shapes per card); style recalc 4.1 s at 4x; the page after it (Watchlist) paid again when Baskets moved behind it for swipe-back. Fix: content-visibility:auto on .bkex .bkexm (408px) and .bkexc (200x289 phone / 232x291 desktop). Baskets 6.3 s→1.7 s, Watchlist after Baskets 5.8 s→1.4 s (0.24 s from Home). Search re-filtered and re-sorted 176k items on every visit (≈1.1 s): last result cached on the index (X.lastL/X.lastK keyed by words, sort, markets, filters) → 0.24 s. Idle: ~60 style recalcs/s come from the infinite bellPulse box-shadow on .abell, already off under Reduce Motion (JD has it on). Timers heal 1 s / scroll hints 400 ms / 600 ms are cheap (script <10 ms per 5 s). Next if wanted: draw the explore card pictures as cached <img> instead of inline SVG (would take Baskets to ~0.3 s). Pre-existing oddity: Search Z to A with no words starts "9th Dawn…" (same before today).
- Toast options mock: tools/mock/toast21/mock.png (1 now gold bar, 2 dark pill above tab bar, 3 black island pill under header, 4 snackbar with gold edge above tab bar, 5 swaps into the header's market chooser (short text only), 6 glass pill under header). Awaiting pick.
- Bolder toast mock: tools/mock/toast21/mock2.png (A header turns green, B header turns gold, C big centre badge, D tab bar turns green, E solid green pill on header, F bright green snackbar with timer line). JD said mock.png options could be missed.
- (56) version 1797902058-5fae: TOAST = header turns green (option A of tools/mock/toast21/mock2.png): .toast covers the header (top 0, height --ckhd), #4ADE80 with dark text and a dark check that pops in; slides down/up (.32s) with fade; Reduce Motion = fade only (.25s). Wraps to 2 lines for long messages. Light mode shows deep green with light text (page flip). Old gold-bar rule left in place but overridden.
- (57) version 1797902516-a267: toast text 600 13px, check 18px; slides down in / up out even with Reduce Motion on (JD asked; reduced-motion fade override removed).
- (58) version 1797902643-933a: toast height = header's bottom measured at each toast() (--tth on #toast, falls back to --ckhd); drop shadow removed so it doesn't look taller than the header.
- (59) version 1797903116-ee05: photo viewer (#ckzoom, ckZoom()) closes on swipe down (photo follows finger, black fades via --zbg; >110px or flick closes; not while zoomed). Item sheet photo strip .dtgt touch-action:pan-x and imgs not draggable so a downward swipe from a photo reaches the sheet on iPhone. Check: tools/check/dec21/zoomswipe.py FAILS 0.
- (60) version 1797903228-84c3: Messages list on phones (.pfscroll>.inbox): min-height 0 (no empty 520px box when groups collapsed), outline drawn as ::after on top (z 6) so header bands don't hide the sides, collapsed .thg>summary no border-bottom (one line between), last collapsed .thg no border. Next queued: Holdings row swipe actions (add photo, edit price); deal panel '$4,200 vs $4,200' mismatch bug; deal panel colour mock.
- (61) version 1797903510-77df: Holdings row swipe now Photo (data-pfph → openItemPhotos) and Price (data-pfpaid → setPaid) before Sell/Remove; Photo/Price one slate #34425f. Check tools/check/dec21/rowacts.py FAILS 0. Deal panel price mismatch fix: chatPrice number vs D.price string compared to the cent (was 'chat says $4,200 but deal is $4,200'). Deal panel colour mock still to do. JD: still big drag tapping Baskets from a market page (8 s+).
- (62) version 1797904252-cf00: REAL CAUSE OF "DRAG EVERYWHERE": the catalog is ~20 MB of data/ files per session (42 files / 8.2 MB on opening, 4.9 MB Markets, 4 MB Retro games incl. search.json 2.9 MB, 2.7 MB Search) and load() kept them only in memory, so every app open downloaded them again and on weak 5G every page waited behind them. load() now keeps each data file in Cache Storage ('ck-data-1', CKDV): second open downloads 0 files (tools/check/dec21/datacache.py on localhost:8765, FAILS 0). BUMP CKDV WHEN data/ FILES CHANGE. Still to look at: Home fetching 42 files up front (phones/pinball/arcade/snes…) could be deferred. Queued JD asks: Positive/Negative toggle too bold; lighter rows on market Trends rows?; tab control ideas mock; deal panel colour mock.
- (63) version 1797904440-abc3: market Reviews Positive/Negative toggle (.mprvsw) toned down: 500 13.5px, 36px tall, chosen side = 14% tint + thin edge in its colour (was solid green/red block). Tab control ideas mock: tools/mock/tabs21/mock.png (standalone tabs.html; 1 underline now, 2 segmented track, 3 chips gold, 4 icons over labels, 5 white pill, 6 title picker + dots, 7 big title peek, 8 floating icon dock). Still queued: deal panel colour mock; market Trends rows lighter (JD asked 'should we').
- Ink frame mock: tools/mock/ink21/mock.png — sheet/frame = page ink #0e1524, rows = search-row colour #18223a; headers A ink, B #141d33, C same as rows + stronger line; B shown on Messages and All my stuff too. Awaiting pick.
- (64) version 1797908742-dabf: DARK MODE LAYERS now option B of tools/mock/ink21: sheet + frame = page ink #0e1524 (section.pfh.pug, .pfw>section.pfh.mppin, .wllist, .pfscroll>.inbox, .bkcol; sheet keeps its outline) → header bands #141d33 → rows #18223a (search-row colour). Applied to Holdings, Watchlist, Messages, Blotter, Baskets. Market pages and L2 untouched. err/err_light ERR [], swipe underlays 0.
- (65) version 1797909531-9588: MARKET PAGES option B (dark): market sheet .hotb.mpb.mppin fill = ink #0e1524 inside its gold→cyan edge, .bdock::before ink, rows/cards (.hrow, .lotr, .mprv1, .bkexa) #18223a, .mph2 #141d33. Market tabs on phones = icons over labels (option 4 of tools/mock/tabs21): .mptabs grid of 6, flex:none + min-height:min-content (it sits in a flex column that squashed it), icons via mask on .pill[data-mpt]::before, chosen gold. Trends rows (.mppanel.mp-st .hrow) show the .rth thumbnail (52x58, .rthi zoom .26) left, rank as a badge on its corner. Checks: err/err_light, swipe_test, dec16/mptabs FAILS 0, side-swipe between sections still works. JD's 'no swipe bar at top, have that as swipe in the trends tab instead' — asked what he means.
- (66) version 1797910612-3484: market sheet plain: no gold→cyan edge, no cyan glow, ::before gold line hidden; inset .16 outline like other sheets (dark ink fill, light #000 under the flip = white). Top market tabs are tap only; the sideways drag (mptind follower) now works only inside Trends and flips Trends' own tabs (.mpvt [data-mpv]); check tools/check/dec21/trswipe.py FAILS 0. Trends rows: picture 74x82 (.rthi zoom .37), grid 'th ti a' / 'th wk b' with want and for-sale stacked on the right (76px).
- (67) version 1797911107-2760: market listing cards (.hotb.mpb .bkexc: Recent seller/want listings, price drops, best deals) whole card #18223a in dark mode (was transparent on the ink sheet; only the picture area .bkexa had it). JD's favourite row colour = #18223a.
- (68) version 1797911977-a201 → 1797912720-9463:
  · FLASH on tab taps / collection cards = iPhone's grey tap highlight over the whole element that handles the tap (the market sheet delegates its tabs' clicks). Measured in JD's video: whole sheet +10 brightness for 4-5 frames per tap. Fix: -webkit-tap-highlight-color:transparent on everything. Also the ink/no-edge rules no longer need .mppin (sheet is unpinned for a frame after re-render). Check tools/check/dec21/noflash.py (samples every frame; can't see iPhone tap highlight but guards the colours).
  · Swipe back "reset on tab bar": the page picture under a swipe back didn't keep Trends' own tab row sideways scroll (showed Most wanted… then jumped to Highest value). .mpvt,.mptabs added to SCRL.
  · Magic/Pokémon pictures in row thumbnails were 0x0: .rthi>.tcob gets width 152px.
  · CKLZ lazy picture loader (window.CKLZ): pictures not seen before are built with data-src; one IntersectionObserver per scroller (root = nearest overflow auto/scroll box, margin 100%) plus a gate on that scroller's nearness; queue max 6 in flight, on-screen first; recheck on ck:routed/scroll/resize (a box can become a scroller later, e.g. market sheet once pinned). Card scans (sfFill) go through it too; native loading=lazy and the 30-at-once row preload no longer used for new pictures. Downloads: Retro games 63→20, Trends 46→24, Baskets 98→23 (+38 when its explore rows are scrolled to), All my stuff 48→11, Magic 28→10. Check tools/check/dec21/lazyimg.py.
  · JD asked what "Recommend 66%" means (share of the market's reviews that are positive: 132 of 201).

## Dec 21 (late) — 1797913302-4176
- Market Reviews: "Recommend NN%" removed (row + header). L2 item page untouched.
- Market sheet pinned + Join dock: panel padding-bottom calc(var(--dk)+12px) so the last card clears the Join bar (was hidden behind it).
- Mock tools/mock/col24/mock.png: 34 collection card colours (old + 12 new) for JD to pick; current is midnight teal ("green doesn't work").

## Dec 21 (late) — 1797913819-01f0
- Trends bar (.mppanel.mp-st .mpvt) is sticky at the top of the market card (top:-2px, bg #0e1524 dark / #000 light) and the chosen view is gold (#F5B82E; shows amber in light). Row padded in JS (setProperty important) so first/last can centre; a new pick glides from the old scrollLeft to centre (manual rAF 280ms, works with Reduce Motion); S.vsl carries the old scroll.
- Recent tab: sections tighter (margin-top 10, padding-top 12, row padding-bottom 6).
- Collection card (Baskets All my stuff + All my stuff page top card), dark: Blue hour linear-gradient(150deg,#1f3a5f,#1a2140) (col24 no. 31).
- Mock tools/mock/lm21/mock.png: light-mode markets with app-grey card + white rows (A plain, B hairline, C soft shadow) vs now; awaiting pick.

## Dec 21 (late) — 1797914047-0a5b
- What did you pay sheet: Save (#pdgo) is the green filled button, Use Reference Price (.pdref i) is marigold #F5B82E with dark text.

## Dec 21 (late) — 1797914915-df6b
- Trends picker is a SLIDE RULER (mpRuler(v,S,re), top-level before mpStats): markup .mpvw (sticky wrapper, bg ink / #000 light) > .mpvt (scroll-snap x mandatory, padded so ends centre, wide edge fade) + i.mplens (fixed see-through gold lens, width follows the name under it). Name under the lens has .cen (gold). Scroll settles 160ms after stop -> picks (S.v, re()); tap glides (rAF) then picks. List drag in the swipe IIFE moves the row live, ONE name per swipe (>=35% or flick), then glide+pick. Old .mptind indicator unused. Check tools/check/dec21/ruler.py + trswipe.py FAILS 0.
- Market icon tabs: Trends first (T order st, rec, act, lots, rv, top); default tab unchanged (Recent).

## Dec 21 (late) — 1797915905-96ff
- Ruler wraps round: .mpvt holds 3 copies of MPVIT (outer copies .cp, aria-hidden, tabindex -1); rests on the middle copy (home() swaps an outer-copy name for its middle twin by shifting scrollLeft by one copy width). No end padding. List drag neighbours come from the name in the lens (T._cur).
- No jump on pick: pick sets S._soft=1; mpMount then keeps the pinned .hotb.mpb, tabs and the live .mpvw (never detached, so scrollLeft stays) and swaps only the panel's other children; mpGrip skipped. mpRuler returns early (just marks .on) when v._rl exists.
- ruler.py now also checks names on both sides of the first and wrap to the last; FAILS 0.

## Dec 21 (late) — 1797916932-1a98
- Stuck Trends bar on iPhone sat a few px low with rows showing above/beside it: .mpvw now has box-shadow 0 -30px 0 12px in its own bg colour (ink / #000 light) and z-index 8. Could not reproduce in Chromium (no WebKit here); ask JD to confirm.

## Dec 22 — 1797945020-8729
- Markets open on Trends (mpSt default t:'st'; st.mp is in memory only).
- Trends speed: each row thumbnail is a whole drawn cover (~110 nodes + zoom). Now every thumb starts as a placeholder `.rthi[data-lth=i]` (S._lth = list) and an IntersectionObserver on the panel (400px margin) fills them two per frame; `.mppanel.mp-st .hrow>.rth{contain:strict}`. Stats->Trends at 4x slow CPU: ~600ms -> ~290ms (Stats itself ~200).
- Ruler geometry cached (geo(): centres/widths/clientWidth; redone on touchstart, list-drag start, ResizeObserver, fonts.ready); lens writes width only when it changes; no layout reads while moving. Bar drag at 4x slow CPU: 17ms every frame (tools/check/dec21/barfps.py). tools/check/dec21/tabperf.py <rate> [nothumb|noruler] times tab switches.
- Lens vertically centred: .mpvt padding-bottom 12px, lens top 21.5px (20px above and below between the tab line and the bar's line).

## Dec 22 — 1797945994-50a2
- "Half icon" on opening a market: the Trends bar's upward cover (box-shadow 0 -30px) lay over the tab labels until the card pinned. The cover now applies only under `.hotb.mpb.mppin` (panel then clips it).
- First 4 Trends covers are queued straight away (drawn next frame), rest via the IntersectionObserver.
- Light mode: chosen Trends name and lens blue (css #4088f8 shows as #3e86f6 through the inversion; lens rgba(64,136,248,.13) + inset .6).
- New check tools/check/dec21/openlabels.py (note: box-shadow isn't hit-testable, so the label part is weak; looked at screenshots too).

## Dec 22 — 1797946401-5fbf
- LIGHT MODE LAYERS block (before FONT GUARD): sheets + market card = page grey (css rgb(18,19,22), shows light grey through the inversion), group header bands a step darker (rgb(30,32,37)), rows/item cards white (css #000). Same selectors as DARK MODE LAYERS plus market (.hotb.mpb, bdock, .mpvw + its cover shadow, .hrow/.lotr/.mprv1/.bkexc/.mprvb2/.mpstat/.mptile/.bkexa, .mph2, dock card). Screens checked: Trends, Recent, Messages, Baskets, All my stuff, Blotter (#me-posts).

## Dec 22 — 1797948281-8bc5
- Light mode layers now the SOFTER grey (option 3 of tools/mock/lt22): sheets/market card css rgb(10,10,12) (shows #f5f5f7), header bands rgb(18,19,22) (shows #ebecef), rows white.
- Light mode blue lighter: ruler name css #276cc3 (shows #5fa4fb), lens rgba(39,108,195,.12) + inset .5; chosen market icon tab (.mptabs>.pill.on) same blue + tint in light. Dark stays gold.

## Dec 22 — 1797948818-568e
- Empty Holdings (no items at all) is now .pfempty2: basket icon in a soft circle, "Nothing here yet" (want list: "Your want list is empty"), one line, and a green outlined "+ Add items" (data-additem2, opens the add sheet). The filtered-to-nothing case keeps the small line.

## Dec 22 — 1797949169-9035
- Empty Holdings icon = the cobra mark: ckMarkCopy() clones #hamb svg.ckmark with its clip ids renamed (-e), class ckmarkc, 38px in the 56px circle. Colours come from the --lg* vars, so light mode matches the header logo. Options mock tools/mock/emp22/mock.png (1 in circle [live], 2 no circle, 3 small board mark, 4 grey).

## Dec 22 — idea on hold (JD: "hold this idea close")
- The cobra mark in a soft circle (ckMarkCopy(), tools/mock/emp22 option 1) looked nice as an empty-state icon; JD wants it used ELSEWHERE later. Empty Holdings is to use the CK basket picture instead (CKBASKET via ckMarkSm()); options in tools/mock/emp23/mock.png, awaiting pick.

## Dec 22 — 1797950071-bcab
- Empty Holdings picture = CK basket (ckMarkSm()) on an 80px soft tile (radius 20), basket 60px (emp23 option 3, smaller).
- ckMarkCopy() (cobra mark for future empty states) now drops the long body path that runs behind the board (it peeked through the row gaps and looked messy small). Mock tools/mock/mark22/mock.png (as now / no hidden body [chosen for small] / body only outside board).
- Candidate places for the cobra-mark-in-circle: tools/mock/cand22/mock.png (empty market card on Trends etc. "This market is brand new" mpEmptyCard icon; empty Watchlist above "Build your watchlist"; "This page did not load" error; Search no results [injection missed in mock]). Awaiting JD's pick.

## Dec 22 — 1797952392-e157
- Shared empty/error block `.ckempty` (cobra mark via ckMarkCopy() in a 68px `.ckci` circle, title, line, `.ckeacts` pill buttons `.ckeb` / `.ckeb.pri` = bone fill).
- Search no results: replaces the grey "Nothing matches…" line (summary emptied) with the block: "No matches for “q”" (or "Nothing matches these filters"), a hint, "Search everything" (clears markets+filters, shown when narrowed) and "Clear search" (empties box, focuses it).
- "Did not load" pages via ckErr(title,line,id,inband,nohome): route error ("This page didn’t load": Try again + Go home), market band ("This market didn’t load": Try again), catalog boot ("The catalog didn’t load": Try again only). Try again = location.reload() (a half-failed first load left PK etc. empty, so the old in-place retry could fail again).
- Check tools/check/dec21/emptystates.py FAILS 0; screenshot helper tools/check/dec21/rerrshot.py.

## Dec 22 — 1797954171-a17e
- Trends bar dropped ~6px when the market card pinned: the wrapper's -10px pull-up was only honoured up to ~4px inside the pinned (scrolling) panel. Now margin-top:-4px, same 14px gap pinned or not. Check tools/check/dec21/barshift.py.
- Messages -> chat slide (iPhone): body.ckpushing used overflow-x:hidden, which with html overflow-x:clip made the body its own scroller during the slide; the incoming page was pictured from the old scroll spot (shifted up, over the header) and jumped. Now overflow-x:clip. Chromium never showed it (tools/check/dec21/msgpush.py traces scroll/picture); needs JD's eye on the phone.
- Home (markets hub, non-aggregator): title "Finally.<br>Both sides.", lede "Wants on the left and sellers on the right, side by side. Post a want or place a sell, watch the spread close, and make the deal when you both agree, using tried and tested tools straight from the stock market." Aggregator view keeps "Every market, both sides." The separate hmhub home template got the same title and first line.

## Dec 22 — 1797954709-344a
- CORRECTION: "home" = viewWelcome (#welcome, .hmhub). The Markets hub (viewHub, #home) is back to "Every market, both sides." + "For what you want or what you have, find your Market…". Only the welcome home says "Finally. / Both sides." with hmc1 "Wants on the left and sellers on the right, side by side." + "Post a want or place a sell…".
- Home: buttons closer under the text (52px -> 20px: hero padding-top 6, .hmht padding 0, .hmcta margin 0); hmc1 text-wrap:balance.

## Dec 22 — 1797955289-4b70
- Collection card (dark): Deep ocean linear-gradient(160deg,#123a63,#0b1d36) (col24 no. 12), replaces Blue hour.
- Baskets top chips: numbers white (var(--bone)); Lots/Listings were cyan/gold.
- Phones: All my stuff card on Baskets hides its item pictures (.bkmrc / .bkhcph).
- TRYING (dark): floating sheet frames + market card #131c30, halfway between page ink #0e1524 and rows #18223a (pug/pfh sections, wllist, inbox, bkcol, .hotb.mpb, its dock ::before, the Trends bar wrapper + cover). Revert = delete the "(JD, Dec 22, trying)" block.

## Dec 22 — 1797955458-69d7
- Home intro: first line (hmc1) left-aligned full width (no centring/balance), 10px space, then "Post a want…".

## Dec 22 — 1797955700-2dcd
- Baskets page only (dark): its floating sheet (.pfw.pubk>section.pfh) #151f34, a subtle step lighter than the other frames (#131c30).

## Dec 22 — 1797955813-16e7
- Reverted the lighter Baskets sheet: Baskets frame back to #131c30 like the others.

## Dec 22 — 1797956594-8400
- Dark mode, option 4 of tools/mock/frm22: rows/cards on the lifted frames are #1d2843 with inset 1px rgba(255,255,255,.07): Watchlist rows, Messages rows, Blotter pcards (+ .pcb), Baskets bkcb, Holdings rows, market page cards (#band.mpband .hotb.mpb .hrow/.lotr/.mprv1/.bkexc/.bkexa/.mpcard). Item page (L2) market untouched. Layer standard now: page #0e1524 -> frame #131c30 -> header bands #141d33 -> rows/cards #1d2843 + thin edge. Search rows still #18223a (on the page, not a frame).

## Dec 22 — 1797957004-eed9
- Card colour one shade lighter: #1d2843 -> #212d4a (+ thin edge .07) in the option-4 block.
- Same look on Markets page (groups .gpanel = frame #131c30, tiles a.cat = card #212d4a + edge) and Search (results list .srres/.aglist #212d4a, edge on .srres; market chips are a.cat). Item page untouched (checked: no #212d4a elements on #g-nes-46).
- Dark standard now: page #0e1524 -> frame #131c30 -> header bands #141d33 -> cards/rows #212d4a + inset 1px rgba(255,255,255,.07).

## Dec 22 — 1797958720-11d5
- Listing cards (.bkexc: Baskets explore rows, market Recent) in dark: card colour #212d4a, own inset shadow off, the thin edge drawn by ::after ABOVE the pictures (z 5, rgba(255,255,255,.09)); before, the inset shadow sat under the picture grid so the edge showed only round the text half. Note: .bkexc is an <a>, so :is(#zz…,*) not div.

## Dec 22 — naming (JD): layers are BOTTOM (page ink #0e1524), MIDDLE (floating frame #131c30, group header bands #141d33), TOP (content: cards/rows #212d4a + edge). JD says on his phone top blends into middle; mock tools/mock/top22/mock.png offers top #273453 / #2c3a5c / #313f62.

## Dec 22 — 1797958896-e66a
- Listing card (.bkexc) edge is now a real border 1px rgba(255,255,255,.10) (the ::after edge still got painted over by pictures on iPhone); ::after hidden.

## Dec 22 — 1797959277-1fe3
- TOP layer is #273453 (edge .08) everywhere it was #212d4a (rows, market cards, listing cards, Markets tiles, Search results). Standard: bottom #0e1524, middle #131c30 (+ bands #141d33), top #273453. Item page untouched.

## Dec 22 — 1797959683-458e
- TOP layer a hair darker: #25314f (was #273453).

## Dec 22 — 1797960343-ab66
- Trends thumbnails: first 4 drawn next frame; ALL the rest now follow on their own (queued 300ms later, two a frame) instead of waiting for the IntersectionObserver (iPhone delays those during a glide, so rows came in blank and filled late). Rows coming on screen jump the queue. All 25 drawn within ~300ms (tools/check/dec21/thfill.py). Real photos still come via CKLZ.
- TOP layer #232f4c (was #25314f).
- Note: Stats->Trends at 4x CPU is ~400ms without thumbs now (was ~300; the row edges/box-shadows cost a little); with thumbs ~450-520. Bar drag still 17ms frames.

## Dec 22 — deal panel (chat .flow) colour mock tools/mock/flow22/mock.png: 1 now, 2 quiet (gold dot only), 3 gold accent only, 4 calm + white button. Awaiting pick.

## Dec 22 — 1797961143-1af1
- Chat deal panel (section.flow), DARK only: option 2 of tools/mock/flow22 with a green confirm button (#4ADE80, dark text): progress white/grey, "Your move" grey (dot stays gold), both prices white, plain grey bars by the spread, warning line grey. Light mode not changed yet: mock tools/mock/flow22/mock2.png (A same rules + green, B deeper green), awaiting pick.

## Dec 22 — 1797961429-c7cd
- Chat deal panel: dark confirm button now the deep green light mode shows (#006e10, white text). Light mode gets the same toned-down rules (Light A of flow22/mock2): progress/labels/prices neutral, grey bars, grey warning, green button (css #4ADE80 -> shows #006e10). Screenshot helper tools/check/dec21/flowshot.py.

## Dec 22 — 1797961721-412c
- TOP layer (dark) one step darker: #212d4a (was #232f4c).

## Dec 22 — 1797963264-3190
- Swipe back to Baskets flashed/jumped (JD video): (1) the page copies (snapPut, ckPic) didn't know the real heights of the explore rows (content-visibility:auto), so the copy laid out shorter and its scroll landed higher; live elements are now marked (data-ckcv) and the measured offset sizes are written as contain-intrinsic-size on the COPY only (writing them on the live page changed where the real page came back). (2) scroll anchoring in copies nudged the restored scroll ~25px: .ulapp,.ulapp *{overflow-anchor:none}. Copy now matches the real page within 2px. Check tools/check/dec21/bkback.py (prints real vs copy scroller).
- Layer colours (HSL): bottom 221/44/10, middle 221/43/13, bands 223/44/14, top #212d4a 222/38/21 (slightly greyer), deep-ocean collection card 210/69/23.

## Dec 22 — 1797963522-adad
- TOP layer #1e2c50 (hue 223, sat 45%, light 22%: same family as bottom/middle, richer than #212d4a). Previous #212d4a if JD wants it back.

## Dec 22 — 1797963925-fced
- TOP layer #1d2b4e (hsl 223/45/21, a touch darker than #1e2c50).

## Dec 22 — 1797964074-bcb7
- TOP layer #1a2542 (hsl 223/44/18), darker toward the middle (#131c30, 13%).

## Dec 22 — 1797964226-4ba0
- TOP layer #1c2848 (hsl 223/44/19.5): compromise between #1a2542 (too dark) and #1d2b4e (too light).

## Dec 22 — 1797965331-b2f6
- TOP layer #1d2a4b (hsl 223/44/20.3), a small step lighter than #1c2848.

## Dec 22 — Markets page (hub) as a pull-up card: mock tools/mock/hub22/mock.png (A: tabs + list in the card; B: list only; resting and pinned; light A). Mock only, not built; pinned frames are rough (fixed overlay).

## Dec 22 — 1797967385-f3ff
- Price fields: transparent input (dark "rise" input rule was painting #18223a behind the digits). Caret hidden (.ckcaretoff) while a pop-up rises / keyboard pans, then selection re-set so iOS redraws it at the digits (pop-up inputs only, touch only).
- CKLZ: pictures removed while loading free their slot at once (sweep in pump; token per load) and MAX 10 (was 6): Trends rows after a few picks no longer wait behind the old list. Check tools/check/dec22/thslow.py (slow host emulation).

## Dec 22 — Markets page mock tools/mock/hub23 (mock.png phone, mock2.png desktop): slide ruler for the market groups (wraps, lens, gold / light blue), no section header, "+ Create market" grey text button in each group header, Aggregator button gone (route kept), list in a pull-up card. A = card covers hero + ruler when up; B = ruler rides on top of the pulled-up card. Not built yet.

## Dec 22 — 1797969325-2816 Markets page (viewHub)
- hubHead(tab,side,rl): rl=1 gives hubRuler() (3 copies, .mpvw.hubvw > .mpvt.hubvt + .mplens) in place of .ptabs and .hubbtns (Aggregator button gone, #m-aggregator route kept; Start a market -> grey "+ Create market" .gnew in each group header h3.gname.gnm). No .sechd unless a tab has several sections.
- List in .w.hubcard (middle layer #131c30 / light rgb(10,10,12), grabber, min-height a screen). Phone: .hubrw sticky under the bar (bg page ink, -3px cover), card scrolls up under it.
- hubRl(): phone = mpRuler; desktop = all names, no fade, mist text, lens slides (left/top inline). Pick -> st._hubSoft, navNext tab, HUBY: viewHub swaps only .hubcard; route scrolls to HUBY (card top meets the pinned ruler if it was pulled up, else stays). Click capture skips tabXfade for .hubvt.
- Checks: tools/check/dec22/hubrl.py; dec16/fades.py updated (ruler, no xfade).

## Dec 22 — 1797969898-af7b Markets page gestures
- Card sideways drag moves the group ruler one name (the Trends list-drag IIFE now takes RS = ruler selector; .hubcard -> .hubvt).
- Snap IIFE (end of last script): phone, let go with the header part-scrolled -> glides to the pinned ruler if pushing up, back to 0 if pulling down; free below. Check tools/check/dec22/hubswipe.py.

## Dec 22 — 1797970666-90e0 Markets page = standard pull-up sheet on phones
- viewHub (phones): puSheet({cls:puhub, top:[hero, ruler], body:[.hubcard]}); sheet header hidden; hero recedes via LF like Baskets/Watchlist/Messages. My snap IIFE removed.
- LF: lfStick(anc) = height of a :scope>.pustick sibling (the ruler); dock S and --mpcut/pinCut include it, so the sheet docks under the pinned ruler. Hub sheet height = vh - mpcut exactly (no max()).
- hubRl runs after puSheet (moving the ruler lost its scrollLeft -> settle picked another group on back). go(): phones keep scrollY; soft swap resets .pfscroll to top.

## Dec 22 — 1797971023-cc01 Markets show-through
- Ruler ::after (page colour, 34px) reaches behind the sheet top; .puhub>.pfh z-index 8 above it, so the receding header cannot show in the gap.
- Header contents fade by --hf (scroll IIFE at end of last script): gone by 70% of the rise, so no faint line between the bar and the ruler.

## Dec 22 — 1797971426-473b Markets sheet: list scrolls to the card top edge (sheet padding-top 0, .pfscroll padding-top 18, no top border, grab bar z 3 over it).

## Dec 22 — 1797974778-64dd Sheets with no title row (.pfhh.bkhhnone: Baskets) scroll to the card top edge like Markets (pfh padding-top 0, pfscroll padding-top 18, no top border); .pfpull z 3 on all sheets. Watchlist already did. Sheets with a title row (Chats, Blotter, Holdings) and market panels unchanged: asked JD.

## Dec 22 — 1797977306-0cc7 PERFORMANCE AUDIT (tools/check/dec22/audit.py; baseline /tmp/audit_base.json)
- LEAK: CKLZ IO and GT were Maps keyed by scroller -> every old page kept alive. Now WeakMaps. Nodes after a tour 168k -> ~45k (live + underlay + 3 SNAP copies, by design).
- LIGHT MODE: html filter replaced by html::after fixed pane with backdrop-filter invert+hue-rotate (iPhone drew the whole page through one filter; drawings/pictures came in blank, dark was fine). Screens pixel-identical in Chrome.
- Idle CPU: bell pulse and deal dot pulse were box-shadow animations (repaint every frame); now ::after ring scale/opacity (compositor). Idle main-thread work per 3s ~500-1900ms -> ~30-80ms (4x CPU).
- CKLZ.watch places pictures in one rAF batch (scOf getComputedStyle per insert forced style recalcs). fkFair memoized (WeakMap).
- Not done (bigger): pokemon/pinball/item pages draw 2-4s at 4x CPU; search index heap +60MB; mtgNames parsed on non-Magic pages.

## Dec 22 — 1797979199-62b4 Perf round 2
- mpRecWarm: warms only mpWarmKeys() = st.mpLast + joined markets (st.interests) + markets opened this visit (st.mpSeen); refreshes (5 min) only the current one; skips while hidden. Was all nine incl. every Magic/Pokemon card on any page. Heap on Markets 56MB -> 15MB; item/market pages ~100MB -> 30-75MB. First open of a never-visited market Recent builds then (as before for a cold app).
- srIndex: shared frozen mks arrays (mk1/MK_*), interned sub-lines (I_) -> Search heap 125 -> 110MB; results and text identical (compared).
- Pokemon/Pinball/item draws: remaining cost is style/layout of large pages (scOf style recalc, lfMeasure/pinCut layout); no safe big cut found.

## Dec 22 — 1797980088-7385 TEMPORARY light-mode picture test (JD: light still blank after the backdrop pane)
- #lmvbar (light mode only, bottom-left) sets html[data-lmv] 1-5, kept in localStorage ck-lmv: 1 current; 2 no flip-back filter on drawings/photos; 3 flip-back via SVG feColorMatrix filter url(#ckinv) (same look); 4 clipping boxes (.rth,.lotart…) isolation + radial mask; 5 clipping boxes overflow visible/contain none. REMOVE bar + rules once JD picks.

## Dec 22 — 1797980950-0341 Light-mode pictures FIXED (JD tested on iPhone: Test 2 and 3 showed pictures past the 6th)
- All element-level flip-backs (img, video, .obj, .pm, .fkob, .tcob, .carob, .hwo, .thumb, .devart, .gbox, .arob, .pnob, .pkbx, .xsw, .zraw svg, .admdrw, .mapcta, .pprib) use filter:url(#ckinv): an SVG feColorMatrix (sRGB) = exact inverse of invert(1)+hue-rotate(180deg), defined in an svg at the start of <body>. With CSS filter functions the iPhone drew only ~6 per list in light mode. The backdrop pane (html::after) stays. Test switcher removed.

## Dec 22 — 1797983301-c023
- Item board (l2ph): the item drawing is no longer built into every hidden board row; rows get an empty .l2pi[data-l2a]; l2ArtFill(o) fills only boards without the depth card (.dpon). Item pages ~2x faster to draw, pinball item 5.9k -> 0.7k nodes.
- SEARCH: data/search_idx.json (built by tools/search/build_index.py from srIndex(true); verify with tools/search/verify_index.py, exact match on all 176,115 items). srIndex() reads it first (falls back to the full catalogs); drops the parsed file from the load cache. Search heap 110 -> 59MB. REBUILD the file whenever a catalog in data/ changes. srretry.py now fails both files.
- Chat bell ring: .abell contain:layout (inrow bells are static; the ring had sized to the row = red ellipses).
- #ckinv filter region userSpaceOnUse -5000..+5000 (pictures clipped in some scaled boxes).
- Holdings table (.pftart) pictures fit their 44px frame (box was 44x94, only the middle showed).
- Desktop home: sample market (.hmbook) moved into the header card upper right with the buttons under the intro (.hmdesk); cobra mark phone-only there.
- Desktop market tabs (.mptabs) use the phone icon tabs, 600px centred row.
- New checks: dec22/swipe2.py (two swipes back).

## 1797984455-90a4 (Dec 22, evening)
- Desktop Baskets page, My Stuff: the All my stuff card (`.bkhubg>div.bkhc`) now uses the phone's deep-ocean gradient in dark mode (was the selling cyan mix). Light mode already matched.
- Welcome page intro (`.hmc1`): added "The first of its kind two-sided marketplace for everything you want or have to sell."
- Mock for restyling the desktop market tab-row Post a want / Place a sell (`.bdock.bcorner`): tools/mock/postbtn/ (options A pills, B tinted pills, C tiles, D one pill on the right). Waiting on JD's pick.
- Still open: Messages→chat page slide on iPhone draws the incoming chat shifted up over the header (JD video Dec 22 17:59). Chromium won't reproduce; the picture is taken when the header's bottom reads ≤0 and app top is about -100 (old docked scroll). Next idea: in routePush, scrollTo(0,0) and measure from the new page's intended scroll before ckPic('ckpushn').

## 1797984759-686f (Dec 22, evening)
- Desktop market boards: Post a want / Place a sell in the tab row corners are now option B of tools/mock/postbtn — tinted pills (colour in text and outline, 14% wash, + and tag icons via mask), 38px, level with the tabs, 16px in from the board edge. Corner mode now needs 170px of room (was 140); narrower falls back to the bottom strip as before. Light mode: overrode the `.hotb.mpb>.bdock>div{background:#000}` light rule for the corner boxes.

## 1797985239-8ed2 (Dec 22, evening)
- Sealed product photos: `tcPhoto(x)` + `tcBox` add `img.rimg` (box-art pattern: hasdrw pkphoto rld→rok, __ckok/__ckbad, CK_IMG alt fallback, removed on error so the drawn box stays) from `<base>/pokemon-sealed/<id>.webp` / `<base>/mtg-sealed/<id>.webp`. Skips complete sets. White behind the photo (`.pkbxw.pkphoto>img.rimg`). Admin → Market images has Pokémon sealed (pksealed) and Magic sealed (mtsealed), Drawn/Real only (`draw2`), both default Real (IMGREAL). Counts: totals from the data files, hosted 2,885 / 3,713. TCGS notes updated. Tested with stand-in photos (missing ones keep the drawing).
- Tickets (post form): no Listing title / Description / Note anywhere. Item posts save ltitle=autoTitle(), note=''; general posts keep only "What are you selling/looking for". loadPosts clears any saved note. Edits no longer carry a custom title (ptEdited:false).
- Home (welcome) Basket Management System sample panel rebuilt (`.hmcmp2`): deep-ocean All my stuff card with Performance / Sell some, two Lots rows (sell lot, want list), two Individual listings, footer; stacked from the top, no stretched gaps.
- Desktop: no spectrum banner behind header/title rows anywhere (.hban, Markets ::before, Search box). Phones unchanged.
- Desktop Messages: box fills the window to 20px above the bottom (`dkMsgFit` sets --dkh from the box's top, trims any page overflow; on resize). List scrolls in its column; #msgs flexes.

## 1797986012-329a (Dec 22, evening)
- ONE DESKTOP HEADER (mock tools/mock/dkhead): Markets (.w.hero.hubhd.hasmark.hban), Baskets (.hhero), Watchlist (.wlhd), Messages and Blotter (.brhd). Desktop only: title on the content's left edge (x=74 at 1280), top at the same y on every page (101), Inter 700 one line (44px; 38px for Watchlist, Messages, Blotter; the <br> in the two taglines is hidden, a space added before it), 15px intro, 34px content-width chips, marks 150px on the right (align-self:center, 60px in), Watchlist's Sort/Edit absolute top-right. Header min-height 150 so what follows starts at the same y (~279). Messages and Blotter got a desktop-only intro line (`p.lede.dko`, hidden on phones).
- Markets' group row under the header is still centred (desktop lens ruler); not changed.

## 1797986262-3a67 (Dec 22, evening)
- JD: revert the home page and Markets page. Home (#welcome, .hmhub) and Markets (#home, .w.hero.hubhd.hasmark.hban) are back to their spectrum banner and old header layout on desktop: the no-spectrum rule is `.hban:not(.hubhd)` and the shared header rules no longer list `.w.hero.hubhd.hasmark`. Baskets, Watchlist, Messages and Blotter keep the shared header and no banner. Home's intro line and the Basket Management System panel are unchanged.

## 1797986473-da10 (Dec 22, evening)
- JD: no banner anywhere on desktop, and Baskets back to its own layout too. Desktop: `.hban{--hbg:transparent}` for all (Home and Markets included, Markets ::before off). The shared header (`:is(.wlhd,.brhd).hban`) now covers only Watchlist, Messages and Blotter (38px). Home, Markets and Baskets have their pre-mock layout, without the banner box.

## 1797986567-be70 (Dec 22, evening)
- Desktop Home: no banner (from da10) and the sample market (.hmbook) lost its wide glow (::before off, small shadow), so nothing draws a box across the hero.

## 1797986723-e905 (Dec 22, evening)
- Desktop Messages list view (no chat open) now fills the window like the chat view: viewMessages adds `.dkfit` to the page wrapper on desktop and calls dkMsgFit (CSS keys on `.w.dkfit>.inbox`, was `.w.dkm` which is only set with a chat open).
- Mock for row/header contrast (Blotter, Messages list): tools/mock/rows (A light market headers + dark rows, B one surface with hairlines, C a card per market). Waiting on JD.

## 1797988022-09e3 (Dec 22, evening)
- Rows option A (tools/mock/rows), phones and desktop, dark mode: Blotter (.mkgh), Messages chat list (.thg>summary) and Watchlist (.wlgh) market headers are the light band #232e4c; rows (.mypost, a.thr, a.wlrow) on the dark sheet #121a2e with hairlines rgba(255,255,255,.07); Blotter section titles (pcard summary, pcard itself) have no band. Light mode unchanged (already white rows, grey headers).
- Baskets header (desktop) mirrors the Markets header, which is untouched: `.w.bkw3>.clhead.hhero.bkhero` is a grid like `.w.hero.hubhd.hasmark` (margin 22px -24px 0, padding 26px 54px, columns minmax(0,max-content) auto, gap clamp(28px,4.5vw,88px), align center), text column max 640 with lede 16px/60ch, the mark clamp(170px,19vw,196px) in column 2 (keeps its -8deg tilt). Measured equal to Markets at 800–1440 (title x, column widths, mark x within a few px).
- Baskets header chips: the picked one (.on) looks like the others.
- Phones, Markets page: title/intro/group ruler 16px from the edges (title left, mark right), the sheet a card 16px in from each side (radius 22) with groups 12px inside — same edges as a market page. hubrl/hubswipe/swipe2 pass.
- Listings: no Listing title or description section on the listing page; the draft/listing editor no longer has Listing title / Description fields and saves them empty. Basket "About this basket" left as is.
- Open: JD says "image ribbons on pics in listings are gone" — the listing page ribbon (For Sale / They Want This / Your …) and the Recent shelf tags (For sale / Wanted) both show in tests; asked JD which one.

## 1797988235-7998 (Dec 22, evening)
- Desktop Messages box: min height 200 (was 520), so it always ends 20px above the window bottom and follows the window as it is resized; the chat pane scrolls inside when short (thpane overflow-y:auto), #msgs min 60.
- Shared header (Watchlist, Messages, Blotter): no min-height, 22px under the chips, so the table/tabs start close under the header.

## 1797988753-1635 (Dec 22, evening)
- Desktop market scroll stutter (JD). Profiling a wheel scroll on #games: 58ms of forced layout from dockDeal, run by the app MutationObserver every time a picture img was added/removed while scrolling (lazy loads, failed loads), plus a whole-page querySelectorAll in the non-passive SCROLL LOCK wheel listener on every wheel event. Now: the observer ignores changes that are only imgs / inside .hasdrw/.pkbxw and runs dockDeal at most once a frame; the wheel listener caches the open-panel lookup for 150ms. JS during a wheel scroll dropped from ~85ms to ~6ms. Check: tools/check/dec22/scrollprof.py <hash> [css].

## 1797988855-d752 (Dec 22, evening)
- Desktop item page: the links under the facts (`.ghead .rels a`: Plays … games, sibling hardware, IPDB…) are bold, green #4ADE80 in dark mode, true orange #E8590C in light mode (filter:url(#ckinv) so the flip does not change it).

## 1797989414-e323 (Dec 22, evening)
- Stutter, part 2 (JD: still there). Desktop had three blocking (passive:false) wheel listeners on window/document, so every wheel scroll waited for the main thread. Now none on desktop when nothing is open: SCROLL LOCK wheel (SLW) is added only while a panel is open (watching body children and hidden attributes); the sheet wheel (SHW) is only listened for where sheets are on (phone widths, SHMQ change); the list-top wheel (LW) sits on each list (#band .hlist etc.) once the pointer has been over it. Check: tools/check/dec22/wheel_listeners.py (lists wheel listeners closed / with the post form open / after close).
- Home "Everything else you need": Archive replaced by Search everything (#search); Trends and Top 100 added (#home). 8 cards, two full rows.
- dec15u.py fails: it is for the old desktop pull-up sheets switch (deskCards() is false now); stale.

## 1797989659-c527 (Dec 22, evening)
- Desktop Holdings: the picked bar (`.pfhh>.pftsel`) is its own full-width row under the search/filters (pfhh wraps), tinted cyan with a cyan edge and glow, a check box mark and the count in cyan, 38px Sell / Add to basket / Clear (Clear was fixed at 32px wide and spilled out; now auto width, outlined).

## 1797990395-ea74 (Dec 22, evening)
- Recent tab stutter (JD): rendering during scroll was ~6.5s per test scroll. Causes: every Recent card picture had a finished fade (mpartIn, fill both) still applied as a live animation; fixed with fill backwards (~2.7s). Each Recent shelf (`.mprec .bkexr`) now has content-visibility:auto with contain-intrinsic-size auto 341px (321 phones) (~1.7s, long frames 95 -> 22). Skipped shelves got no lazy-load callbacks, so CKLZ now listens for contentvisibilityautostatechange and queues a shelfs waiting pictures when it starts being drawn (check tools/check/dec22/reclz.py; scroll profile dec22/scrollrec.py).
- Window resize flashing (JD): the redraw when crossing 760px now runs with html.ckbp (no animations/transitions for 450ms). Within desktop widths a resize changes almost nothing in the DOM (tested); if JD still sees flashing, ask which page and light/dark.
- Explore panel: the yellow Games/Hardware/All switch sits 14px after the word Explore (was pushed right), 14px under the header before the buttons.

## 1797990966-cb11 (Dec 22, evening)
- Recent stutter, part 3: a Chrome trace of a wheel scroll (tools/check/dec22/trace.py) showed style recalcs every frame from card pictures being inserted as shelves came near (`[data-al]` placeholders drawn by an IntersectionObserver). The drawing is now `drawAl(t)` and, besides the observer, an idle fill draws the remaining placeholders 6 at a time (requestIdleCallback, starts 900ms after the tab mounts), so scrolling rarely inserts drawings. recalcStyle per test scroll 620 -> ~390ms. Remaining cost is the huge stylesheet per recalc (CSS clean-up, item 5) and raster (software in tests).
- Item page map "That post is hidden by the filters on this page": the map listed M.wants/M.offers by index while the board rows (data-lk) are built from L/Rt, which leave sold posts out, so indexes drifted and some had no row. The map now lists L/Rt. Check dec22/mapview.py.
- Map distance steps: Any, 10, 50, 100, 200 mi (MAPRAD); a remembered value not in the list moves to the next step up.

## 1797991180-cdc8 (Dec 22, evening)
- Light mode, Home Basket Management System sample: the All my stuff card uses the real cards light colours (warm marigold tint, orange Performance, dark teal Sell some) and the panel around it is neutral light grey (was lavender).

## 1797991321-093d (Dec 22, evening)
- Light mode Explore switch (.xsw): the Messages bell colour as it shows in light mode (#FF7378; selected = that fill with dark text, others coral text, coral edge), was red #C62828.
- Mock of blues for the light-mode ruler (selected tab and selected Trends chip): tools/mock/rulerblue (now sky #6DA2EA, A cobalt #2563EB, B royal #1D4ED8, C ocean #1769AA, D navy #1E3A8A, E steel #3D6A9C, F deep teal #0E6B8A). Waiting on JD. Note: in light mode those colours are set pre-flip (dark #276CC3 shows as the sky blue); to show a chosen colour as is, use filter:url(#ckinv) or set its pre-flip value.

## 1797992371-036f (Dec 22, evening)
- Light mode ruler blue = B Royal #1D4ED8, shown as is with filter:url(#ckinv): .mptabs>.pill.on, :is(.mpvt,.hubvt) .pill.cen, :is(.mpvw,.hubvw) .mplens (the lens is an <i>; #band is outside #app).
- Welcome page (#welcome) Basket Management System sample panel white in light mode (pre-flip #000).
- Desktop welcome hero: .lede margin-top 1lh under "Finally. Both sides." (was 10px); phones unchanged.
- Recent stutter: the idle art fill now waits while anything scrolls (window.__ckScrT from one capture scroll listener). Early-scroll long frames 45 -> 25 (tools/check/dec22/stutcmp.py; light mode with the arg light). Light mode is about 1.5x the cost of dark (full-page backdrop-filter pane). Removing html:has rules or all :has rules showed no clear gain in headless; invalidation trace (tools/check/dec22/inval.py) shows image error/fallback class changes and SVG drawing as the main style/layout churn; layers.py shows the page is one big root layer.

## Dec 22 night: performance pass (JD: "work through in order, aim to do them all")
1. **Light mode without the page flip.** The full-screen backdrop-filter pane (html::after) is gone. `tools/theme/ld_compile.py` rewrote every CSS colour as light-dark(LIGHT,DARK), LIGHT = exactly what the flip made of DARK; `html[data-theme=light]:root{color-scheme:light}` picks it. Former #ckinv turn-backs are `color-scheme:dark;filter:none`. Hero art, Leaflet canvas, cvshot and map tiles keep the flipped look via filter:url(#ckinv) (filter region now box-relative: the old 10000px region silently failed at DPR 2). Script colours: `LD()` helper (first script); JSRAW vars wrapped where CSS uses them. CSS data-URL pictures with colours: `var(--lduN)` with flipped light copies. brightness() filters invert in light mode via `--ldinv`. Screen blend becomes multiply in light (.modesw). Dark mode is pixel-identical on 31 pages x 2 sizes (tools/theme/lddiff.py dark). Light mode matches except real pictures and drawings now show true colours (the double flip washed them) and the ruler shows the true Royal #1D4ED8. Menus and sheets compared too.
2. **Style sheet clean-up (selector cost).** `tools/style/sel_bucket.py` split multi-argument :is() in last/ancestor compounds into separate selectors (one-argument :where plus never-matching :not(#zzp)/:not(.zzp)/:not(zzp) padding keeps every specificity exact), so Chrome files them by class/tag instead of trying them on every element. Root-level :is(complex) lists became descendant selectors of :where() compounds (the ancestor quick-check works on those). `:not(svg):not(svg *)` became `:not(svg|*)` (@namespace svg at the top of the CSS). Selector time per element restyle about 15.5us to 9.8us. One rule kept as written: `html body :is(.brbrowse.on,...,#zzsel x4)` (Chrome never applied it; split, it started to). Checked with tools/style/cssdiff.py (computed styles, 24 pages) and screenshots. Don't re-run sel_bucket.py blindly: it would split that rule again.
3. **Picture arrivals:** onload calls `__ckOK(img)`, which swaps rld to rok at most 6 per frame. Recent cards drawn after the first 1.2s get `.mpartf.nf` (no fade; they are drawn ahead of the screen).
4. **Swipe-back copies:** `ckTrimMark/ckTrimCopy` in snapPut: parts more than a screen above, below or beside the view are copied as empty boxes of the same size (pages with 1500+ elements). swapdiff, backshift, noflash, swipe2 and hubswipe pass.
5. **Hover while wheel-scrolling:** `body.ckwh #app,body.ckwh #band{pointer-events:none}` while the document itself scrolls right after a wheel event (never touch, never inner lists or the map); off 180ms after.

Result (headless Recent scroll, slow-frame ms): dark early 4400 to 2300, late 2250 to 2000; light early 5700 to 2400, late 4300 to 2250. Tools: tools/check/dec22/stutcmp.py, selstats.py, layers.py, inval.py.

## 1798001492-48b0 (Dec 22, late): hardware photos
- hwObj shows <CK_IMG.base>/hardware/<console>/<n>.webp over hwDraw for the 306 keys in data/art/hardware.json ({"console:n":[author,licence,page]}, loaded via artReady(hw) -> ARTF hw = hardware). Falls back to the drawing on error. hw is in IMGREAL (Real by default); Admin -> Market images entry updated (306 with photos).
- hwCredit(p,j) on the hardware item page lede: "Photo: <author>, <licence>" linked to the Commons page, unless Public domain or CC0, hidden when a member photo is shown. If the credits file is not loaded yet a hidden placeholder [data-hwcr] is filled by artRedraw(hardware).
- Sealed photos (tcPhoto/tcBox, pksealed/mtsealed) were already wired on Dec 22 (1797985239-8ed2). Checked live on GitHub Pages: sealed shelves, SNES hardware list, Satellaview page with credit.

## Dec 23 (morning): Handheld electronic games market
- New market `handheld-electronic-games` under Collectibles: 399 games from MAME's handheld drivers (data/handheld.json, built by tools/handheld/build.py; 36 learning toys / digital pets held back in tools/handheld/handheld_other.json for a later market).
- Module from tools/handheld/handheld.js, wired by tools/handheld/wire.py (54 anchored hooks; refuses to run twice). Routes #handheld, #handheld-all, #hhmakers, #hhmk-<slug>, #hhgenres, #hheras, #hhseries, #hh-<set>, #admin-handheld; refs hh:<set>; item ids hh<set>.
- Pictures: 18 front scans at <CK_IMG.base>/handheld/<set>.webp (data/art/handheld.json); the rest show a drawn device (hhShape: Simon disc, watch, tabletop, Game & Watch, clamshell, pocket LCD, LED/VFD). Wikimedia Commons round for more photos is in progress on JD's Mac (hh_candidates.py).
- CKDV ck-data-2, search_idx rebuilt. Checks: err/err_light ERR [], tools/handheld/tests/func.py 14/14, smoke (only CDN image loads fail here), dec16/swipeback + push FAILS 0.

## Dec 23: light-mode ruler in the cobra orange
- Selected ruler tab, Trends/view chip and lens (pinned, hub and normal) use the logo cobra colour as it shows in light mode, #A44C08 (light-dark(#A44C08,#A44C08), tints rgba(164,76,8,a)). Replaced Royal blue and the older #276cc3 rules.

## Dec 23: ruler in the big cobra colour
- The ruler (chosen tab + icon, chosen chip, lens) matches the big cobra in the cobrakind mark (.ckmark.ckbig snake body): light mode #185A86, dark mode #14897A (was gold in dark, orange/Royal in light). Light rules are the color-scheme:dark ones near "light mode ruler colour"; dark rules are html:not([data-theme=light]) with 12 #zz just before the FONT GUARD.
- Dec 23: dark-mode ruler teal brightened to #2DD4BF (same family as the cobra #14897A).
- Dec 23: item pages (all markets): a real photo (.ghead>.hasdrw.rok) fills a box that runs the full height of the text beside it (align-self stretch, min-height clamp(120px,32vw,240px)), photo absolute inset 8px, object-fit contain. Test photos: testimg/hardware/jaguarcd/0.webp, snes/3.webp (local only).
- Dec 23: maker pages (#maker-*): Systems are tiles like a series list (conItem: console photo via hwObj of its first console piece, else drawing; name; year · games · About $), .shelf.mksysg. Header figures in one row, "hardware" label, years shortened (1972–78).
- Dec 23: row thumbnails (.rth>.rthi) with a real photo (.hasdrw.rok): the photo box fills the thumbnail (zoom 1, absolute inset), img contain inset 3px, so small scans (Starfield) are as big as the rest. Drawings keep their zoomed layout.
- Dec 23: item page photo stage option D (JD picked from tools/mock/hwphoto): white stage fading softly at the edges behind real photos (.ghead>.hasdrw.rok), both modes.

## Dec 23 morning — picture flash Trends → item page and on swipe back
- Cause found: an item with no small copy on the CDN (thumbs/…) fell back to full size, but the app only remembered the full one as seen. The next time it was drawn (item page, list rebuilt on swipe back) it asked for the small copy again, showed its drawing, failed, then showed the photo = flash.
- Fix: `__ckfb` set remembers small copies that failed; imgShow asks for the full one straight away for those. The item page's full-size swap now waits for `decode()` of the preload (off the main thread) before replacing the small picture.
- Cost: one Set lookup per picture drawn; decode happens anyway. No change to loading or scrolling.
- Check: tools/check/dec23/picflash.py (every frame, dark + light, open item and swipe back; run with some testimg/thumbs missing). Before: hero drawing→photo, two rows flashed on swipe back in light. After: none.
- Not reproducible here: WebKit-only effects (Chrome can't show them). If JD still sees flashes on iPhone for items that do have small copies, next idea is holding the last list's pictures in memory while on the item page (memory cost, ask JD first).

## Dec 23 08:40 — phone header on the 16px content edges
- JD: home and main markets page, header not padded to edges like the content below. Header row was 10px left / 12px right (menu icon drawn at 20px, account circle 12px from the right). Now `@media(max-width:760px)` `header .hd` padding 6px left / 16px right: menu icon's left edge and account circle's right edge both 16px in, same as text, buttons and sheet. Whole phone header (same on every page, so nothing jumps on a slide). Desktop unchanged.

## Dec 23 09:10 — teal Explore switch, deeper ruler blue, Trends picture flash (2nd cause)
- JD picked C + R3 from tools/mock/dec23 (explore-switch-options.png, ruler-blues.png). Light mode: `.xsw` (Cards/Sets/All, Games/Hardware/All) cobra teal #0F766E (7×#zz rule before FONT GUARD; .xsw is color-scheme:dark in light mode so both light-dark values are the same). Ruler blue #185A86 → #0A4A8C everywhere (rgba 24,90,134 → 10,74,140). Dark mode unchanged.
- Flash still in Trends lists: a list redrawn on a Trends tab switch builds new <img>s; Chrome (and surely WebKit, more) had already dropped some old ones from memory, so a picture marked ready (rok) was still reloading for a frame = empty box then photo. Fix `__ckKeep(url)`: LRU Map of the last 160 pictures shown, a hidden Image each (encoded data only, a few MB), touched in __ckOK and in the image observer's `up()`.
- Check tools/check/dec23/trflash.py ['#games'] [light|dark]: every frame, 3 rounds of 12 Trends tabs, drags, scroll, top tabs; flags a picture loaded before the step that isn't showing. With __ckKeep turned off: 7 flashes; on: 0 in both modes. stutcmp now: slowms 2316–2433 (same or better than before).

## Dec 23 09:30 — "Still flashes mobile": reuse loaded <img> elements on redraw
- Not reproducible in Chrome after __ckKeep. Theory for iPhone Safari: a brand new <img> for a cached picture can paint empty for a frame while WebKit attaches it. Fix in the image MutationObserver: removed `img.rimg` that were loaded are parked (Map by src, 120 newest); an added `img.rimg` with the same src is replaced by the parked element (attributes copied over), so the redrawn list shows the very element that was on screen. Removals handled before additions in each batch. Flags `__ckx` (discarded new node, never parked) and `__ckre` (reused node, skipped once) stop ping-pong.
- Checks: dec23/trflash 0, dec23/picflash 0, dec21 trswipe/noflash/backshift 0, dec20 swipestart and dec22 stutcmp same as previous build (/tmp/prev), err.py clean.
- If JD still sees it: ask for a screen recording (which tab, tap vs swipe vs scroll, light or dark).

## Dec 23 09:50 — JD video: swipe-back thumbnails empty for one frame; marigold switch
- Video (ScreenRecording 09:38, light): blink detector over 60fps frames found one-frame empty thumbnails right as a swipe back lands (7.95s: Superman/Jurassic Park/Mario Kart; 10.87s: Mario Kart). Cause: the returning page is drawn while the picture underneath (.ckunder, decoded ahead) is still on the page for 2 frames, so its <img>s weren't parked and the new page got fresh ones. Fix in the image observer: `reuse()` also looks in .ckunder (map built once per batch, `UM`) and swaps: the loaded element moves into the returning page, the fresh one goes into the covered copy. Check /tmp/bk/sbreuse.py style: 5/5 visible pictures after landing are the copy's elements. picflash/trflash/noflash/trswipe/backshift all 0.
- Light-mode .xsw now marigold (mock A: #B87400 text, #EAA221 fill, #2B1A00 on-text) instead of teal.
- Next: JD 09:43 — market sheet drag: in the middle of a list a drag down must scroll the list, not pull the sheet down; only at the very top of the list should a drag down bring the sheet back. Plus a very small arrow button bottom right to pull the sheet down.

## Dec 23 10:00 — watchlist right side; mid-list drag; pull-down arrow
- Watchlist phone rows (JD screenshot): right side is now three even columns `.wsx.wsx3` want / ask / last (number over label, right aligned, 56px each); spread pill removed; last's label carries the change ("last ▲16%", whole percent). Left third line is "Fair value $X" (was Last deal). Desktop columns untouched.
- Sheet drag (JD 09:43): the Dec 9 list-pull handler (`SEL='#band .hlist, #band .half .list, #app .book .lvcol'`) only checked the list's own scrollTop, which is always 0 now that the pinned panel (.mppanel) scrolls the lists, so a drag down mid-list pulled the card down. It now checks every scrolling box between the list and the page (`scAt`). At the very top of the list a drag down still brings the card down.
- New `#ckshdn`: small round down-arrow, lower right above the tab bar (lifted above a market's join bar when there is one), shown only on phones while a sheet is docked (body.ckshdock, set in the attop check; home/basket .pfh sheets count as docked under their .pustick bar). Tap = smooth scroll to the top, card comes down.
- Checks: tools/check/dec23/sheetdrag.py ['#games' '#home' '#pokemon'] FAILS 0 (mid drag scrolls list, top drag brings card down, arrow), l2sheet/dock_test same as before, trswipe/noflash/backshift/picflash 0, err clean.

## Dec 23 10:40 — light .xsw = Post a want brown #4E2800 (on-text #F6F5F3), was marigold
- 10:45 mock tools/mock/dec23/watchlist-last-options.png (wlrows.py): A change on its own line, B change chip beside last price, C arrow only, D % replaces the "last" label. Waiting on JD's pick.
- Flash plan sent to JD (waiting on go-ahead): 1) on-phone flash recorder (hidden switch) to get real Safari data; 2) hold the old view until the new pictures are decoded (decode(), capped ~120 ms); 3) if needed, keep the list's real page element on leave/return and keep each Trends tab's list built, so pictures are never recreated.
- 10:50 mock tools/mock/dec23/watchlist-columns.png (wlcols.py): column header row under each group (ITEM / WANT / ASK / LAST), labels gone from rows. 1 = change under the last price; 2 = change as its own CHG column. Waiting on JD.

## Dec 23 10:50 — watchlist columns built (JD: variation 1, no uppercase, a bit tighter, rows edge to edge)
- Phone: `.wlch` header row per open market (Item / Want / Ask / Last, normal case, 12px) right after the group header; rows show numbers only (want/ask labels hidden; last shows just its change under it). Columns 54/54/60px, gap 4px (was 56×3, gap 8). Watchlist sheet list is edge to edge: .puwl .pfscroll no side padding (margin -14px), .wllist square, rows padded 16px left/14px right, so text lines up with the toolbar. Header columns line up with the values exactly (right edges 268/326/390 at 420 wide). Desktop unchanged (its .wlcols header).

## Dec 23 11:00 — flash recorder + Trends decode safety net (JD: "build that and also the diagnostic version")
- Recorder (IIFE before ckShDn): off unless localStorage ck-flashrec=1; toggled by 5 taps on the header logo within 2.5 s (toast says on/off). While on: for 1.5 s after every touchstart/touchend/hashchange/ck:routed it walks every visible `.hasdrw` each frame and logs empty (rok but img not loaded), drawing (rld but src already in __ckok), new el (slot got a different <img>: fresh / parked / copy + ms since inserted; image observer now stamps `__ins` and `__mv`), slow (>40 ms frame). Action labels: tap/swipe back/swipe left/drag down + button text, page #hash, drawn #hash. Red "REC n" badge lower left → panel with the report, Copy (clipboard, falls back to selecting the text), Clear, Off, Close. Test tools/check/dec23/recorder.py [off].
- Safety net: Trends soft swap in mpMount builds the new list in a detached div (not a <template>: template images never load), decodes up to 14 of its already-seen pictures (cap 120 ms, token so a newer tap wins) before replacing the old list. Tab switch timing unchanged (~410 ms both builds). Swipe-back landing NOT gated: the returning page already takes the copy's loaded elements, and hiding it would show the copy with the swapped-in empty ones.
- Checks: trflash/picflash/noflash/trswipe/backshift/sheetdrag 0, err clean.
- Next: JD sends a recorder report from his iPhone → real cause.

## Dec 23 11:20 — first iPhone recorder report (tools/check/dec23/reports/iphone-1116.txt) and recorder v2
- Report (iOS 18.7 Safari webview, light, 420 wide): NO "empty" anywhere; after swipe back the live list logged nothing. "drawing loaded before" only on first opening Retro games (likely first load, v1 couldn't tell). Pattern seen: item pages take the list's parked <img>s (their related rows show the same pictures), so the swipe-back copy then gets FRESH clones for those (e.g. nes/46, nes/1528), and at landing the live list takes the copy's elements.
- So Safari's flash is invisible to JS state (elements are complete). v2 measures how long img.decode() takes for each newly shown picture (>12 ms logged as "decode N ms (fresh|parked|copy)") — in Chrome fresh elements take 33–53 ms, i.e. a few blank frames in Safari is plausible — and the REC badge now marks "*** I SAW A FLASH ***" on tap; the log opens from a small "log" button above it. Drawing notes now only count pictures loaded before the step.
- Next: JD records again, tapping REC the moment it flashes.
- 11:25 mock tools/mock/dec23/tabbars-matched.png (tabbars.py): Lots (.mplseg), Reviews (.mprvsw, green dropped) and Trends ruler (.mpvt, lens hidden, chosen name = white pill) restyled like Recent/Stats .mptf (grey track rgba(0,0,0,.08) r11 p3, white pill r8 h28 700 13px). Top 100 has no bar (filters). Waiting on JD.

## Dec 23 11:25 — "Open now" live dot
- `.gpanel.glive .gld` was an inline span, so its 7px size was ignored and only its 3px ring showed as a thin bar beside the title (both modes). Now inline-block 8px, vertically centred, 9px gap.

## Dec 23 11:35 — market tab bars matched to Recent (built)
- Lots `.mplseg` and Reviews `.mprvsw` now look like Recent/Stats `.mptf`: grey track r11 p3, buttons 28px 13px, chosen = white raised pill bold (dark: white .16). Reviews labels are "Positive Reviews" / "Negative Reviews" (JD's words), green fill gone.
- Trends ruler: same grey track (mpvw::before, top 4.5px h34 r11, behind .mpvt z1), lens is a soft fill r8 h28 with no ring in the Trends tab colour (light rgba(10,74,140,.12), dark rgba(45,212,191,.16)); names 13px #262626/#d9d9d9, chosen bold #0A4A8C / #2DD4BF. Hub ruler on the home page unchanged.
- Gotcha: ld_compile treats plain colours as dark values and derives light ones; a rule only for light mode must write light-dark(V,V) or it gets the flipped colour (fixed here).
- tools/check/dec21/ruler.py colour expectation updated to today's ruler colours (it was stale: failed on the previous build too). ruler/trswipe/noflash 0, err clean.

## Dec 23 11:50 — swipe to change in each tab; Trends ruler sway (JD video 11:37)
- Sway: in the video the Trends names slid 2 css px back and forth every ~0.37 s while idle (lens steady). Cause: my 11:35 style made the chosen name bold (700) and the rest 400, so the chosen name got wider when it became chosen, moving the centre the ruler settles on; Safari's snap and the ruler's re-centre then chased each other. Fix: every name 500 13px, the chosen one thickened with -webkit-text-stroke .45px (no width change; checked: widths identical chosen vs not).
- Swipe: new IIFE before the "Join bar and bottom docks" block. Phones, inside .mppanel of Recent/Stats (.mptf), Lots (.mplseg), Reviews (.mprvsw): sideways drag (not from x≤48, the bar, menus/inputs, Recent shelves .bkexr/.bkexsc or any sideways scroller) leans the panel (max 40px) and on release past 35% of 120px or a flick clicks the next/previous button. Trends keeps its ruler drag; top tabs stay tap only. side() test fixed: overflow-x auto makes overflow-y auto, so "scrolls sideways" = scrollWidth > clientWidth and not scrollHeight > clientHeight.
- Checks: tools/check/dec23/tabswipe.py FAILS 0 (both modes), ruler/trswipe/noflash/sheetdrag/picflash/backshift 0, err clean.

## Dec 23 12:15 — the flash, found (iPhone report 11:53, tools/check/dec23/reports/iphone-1153.txt) + no panel lean + home padding shift
- JD: flash = market list, open an item, swipe back, a thumbnail flashes. Every flash mark followed a swipe back landing. Debugging the landing showed the returning Trends list had 25 rows but 0 pictures: mpStats built every row cover as an empty `.rthi[data-lth]` box and drew them two a frame afterwards (Dec 22 speed change; its comment said "first five drawn with the list" but the code drew none, `i<0`). So every redraw (swipe back, Trends tab, first open) showed empty boxes, then covers. Chrome's frame timing hid it; Safari showed it.
- Fix 1: `NI=8+ceil(S._sy/100)` rows (first eight plus how far the panel was scrolled; S._sy kept by a passive scroll listener on the panel) get rowThumb inline; the rest still pump two a frame. Trends tab switch ~+15 ms (430 vs 415 ms incl. the 230 ms glide).
- Fix 2 (land → clean): before the page is let go, wait for #band's .mppanel (≤20 frames), then hold (#app hidden, the identical painted copy underneath shows) until the visible pictures' decode() resolves, cap 160 ms. Picks pictures by height only (the page is still slid off to the side then). The copy→page element swap (UQ) is switched off (`if(false&&…)`) so the copy keeps its painted pictures while held. Test tools/check/dec23/swipehold.py (decode slowed 100 ms: 6–8 held frames, always with the copy under, page visible after).
- tools/check/dec23/emptyrows.py: no empty cover box on screen in any frame after open / Trends tab / swipe back.
- JD 11:56: swiping in other tabs moved the whole panel (my lean) → lean removed; swipe still changes the tab's bar.
- JD 12:01: phone home sheet list had 12px sides until the sheet pinned (~100 ms), then the pinned -14px/14px: cards jumped 14px wider. `.pfw>.pfh:not(.mppin)>.pfscroll` gets the pinned sides from the start (phones). Desktop showed no shift in the same test.
- All related checks 0, err clean, swipestart same as before.

## Dec 23 12:35 — Recent swipe removed; tab bar pill follows the finger; clean removals
- JD rule (saved to memory /preferences.md): "remove" = back the change out cleanly, no legacy code (no disabled branches, unused helpers, leftover flags or comments). Applied now: the switched-off copy→page element swap (UQ, UM, the `if(false&&…)` branch, `__mv='copy'`) is deleted, and the per-tab swipe IIFE was rewritten without the old lean/side()/shelf exclusions.
- Per-tab swipe now only in Stats, Lots, Reviews (`.mppanel` .mp-act/.mp-lots/.mp-rv). Recent has none (its shelves need the swipe). While the finger is down a `.segind` pill (same white-pill look) slides from the chosen button toward the next one with the finger (bar gets .segdrag: chosen button's own pill hidden, buttons above the moving pill); the panel never moves. Release: commits if it has travelled ≥44px and a third of the way, or a flick ≥24px; otherwise glides back (160 ms). Test tools/check/dec23/tabswipe.py (pill follows mid-drag, drag back keeps, short drag keeps, Recent heading/shelf drags keep) FAILS 0.

## Dec 23 12:45 — tab bar choice colour = Trends; sticky bar evaluated (not built)
- Recent/Stats .mptf, Lots .mplseg, Reviews .mprvsw: chosen option and the finger-following .segind use the Trends lens colours (light rgba(10,74,140,.12) + #0A4A8C, dark rgba(45,212,191,.16) + #2DD4BF), weight 600, no white pill or shadow. Light rules written as light-dark(V,V).
- Sticky evaluation (tools/check/dec23/stickybar.py, injected CSS): `position:sticky;top:0` on .mppanel>.mptf/.mprvsw/.mpvw and .mplots>.mplbar sticks at the panel top in all four tabs; scrolling the panel 150 frames: median 16.7 ms, p95 16.7–16.8 ms with or without it, no extra long frames. Needs an opaque sheet-coloured band behind the bar (its track is see-through), no blur. Waiting on JD's go-ahead.

## Dec 23 12:58 — sticky tab bars built
- `.mppanel>.mptf/.mprvsw/.mpvw` and `.mplots>.mplbar`: position sticky top 0, z 6. Solid: .mptf/.mprvsw background = track gradient over the card colour (light #F5F5F7, dark #131C30); .mpvw/.mplbar card colour; a card-colour band via `box-shadow:0 0 0 100vmax` clipped with `clip-path:inset(-12px -100vmax)` so nothing shows beside or 12px above/below. Desktop (page scrolls, not the card): top = var(--ckhd) - 1px, band clipped to inset(-12px -6px) so it stays inside the card. Screens tools/mock/dec23/sticky-bars.png. All swipe/flash/sheet checks 0, err clean.

## Dec 23 13:05 — market page selection in darker marigold
- On a market's own page (`.hotb.mpb`): chosen top tab (.mptabs>.pill.on, icon + label), Trends lens + chosen name, and every tab bar's chosen option + .segind are darker marigold: light #A35A00 on rgba(217,138,0,.16), dark #E9A320 on rgba(233,163,32,.16). Main Markets page ruler (.hubvw) unchanged (blue/teal). ruler.py expectation updated. Screens tools/mock/dec23/tabbars-built.png.

## Dec 23 13:10 — Trends rows tighter; ruler band cut at its hairline
- Trends rows (.mppanel.mp-st a.hrow) padding 9→5px top and bottom: 9px from cover to border (was 13), rows 101px (was 109).
- The sticky Trends ruler's band now ends exactly at its hairline (.mpvt border-bottom = .mpvw bottom): clip-path bottom 0 (phone and desktop); the list is cut there, no card colour below. Other bars keep their 12px band.

## Dec 23 13:15 — Trends ruler padding
- .mppanel.mp-st>.mpvw>.mpvt padding-bottom 12px → 5px: ruler 52px tall (was 59), list cut ~10px under the names.

## Dec 23 13:30 — tab bars centred, a hairline under every bar, no rubber band
- Trends ruler: margin-top -6.5px, sticky top -4.5px, .mpvt padding-bottom 7.5px → track 16px under the tabs' divider and 16px over its hairline (was 20 / 13), and it sticks exactly where it sits.
- Phones: Recent/Stats/Reviews bars margin-bottom 16px with a hairline ::after at -16px (band clipped there); Lots .mplbar hairline 10px under its menus, sticky top 2px (it sat 2px lower, so no jump). Hairline light rgba(0,0,0,.08), dark rgba(255,255,255,.08). tools/check/dec23/stuckpos.py: bar position the same at rest and scrolled in every tab.
- `.hotb.mpb>.mppanel` and `.pfw>.pfh>.pfscroll`: overscroll-behavior-y none, so iPhone's rubber band can't pull the list (and the sticky bar) down past its top (JD screenshot 13:18). The card pull-down at the top is JS, unaffected (sheetdrag 0).

## Dec 23 13:35 — space under each bar line
- Write a review (and every tab first block) sat on the new hairline. Phones: .mptf/.mprvsw margin-bottom 28px (line still at 16px), .mplbar 22px (line at 10px, collapses with the next margin): content starts 12px under the line in all five tabs (tools/check/dec23/afterbar.py).

## Dec 23 14:10 — card stays put on tab switches, Write a review button, toast inside header, flash recorder removed
- Same-tab changes (Lots For sale/Wanted/Collections, Reviews Positive/Negative, Recent time frames) now set `S._soft=1` and `mpMount` swaps only the panel's insides (`oldP`), so the pinned card never drops, even when a view is empty. Test tools/check/dec23/lotreset.py.
- Write a review (`.pbtn.mprvw`, both phone and desktop Reviews): filled darker marigold with a pen icon, 600 13px like the tab bars (light #A35A00 / white, dark #E9A320 / #1A1205). Shot tools/mock/dec23/write-review-built.png.
- Toast (JD: "don't override the phone title bar, just the ck header bar"): `toast()` moves #toast into a clipped `header>.cktw` box and it slides down inside the header bar only. If something covers the header it falls back to the old fixed spot. Test tools/check/dec23/toastbar.py.
- JD: flash is gone → recorder removed cleanly (IIFE, logo 5-tap switch, REC badge/panel, the image observer's `__ins`/`__mv` stamps, tools/check/dec23/recorder.py). The park/reuse, decode hold and inline covers stay.
- Checks: tabswipe, ruler, trswipe, emptyrows, sheetdrag, afterbar, picflash, trflash, swipehold, noflash, backshift, toastbar, err — all pass. Artifact 1798056669-11fc.

## Dec 23 14:27 — dark market card headers bordered, offer send buttons full colour
- Dark mode market cards (Stats lists like Top risers/fallers, charts): card outline raised to rgba(255,255,255,.12); the first `.mph2` title strip is #18233F with radius 14 14 0 0 and draws the outline round its top and sides (its fill used to hide the card's outline and matched the page). Light mode unchanged. Test tools/check/dec23/cardhead.py, shot tools/mock/dec23/dark-card-headers.png.
- Send button on every bid / sell sheet (`#intm .sheet.isbid/.issell .pgo[data-send]`, basket offer included): full colour instead of the page-mixed --mbuy/--msell. Dark: gold #F5B82E / dark text, cyan #67E8F9 / dark text. Light: #A35A00 / white, #00687F / white. Disabled keeps the old dim look. Test tools/check/dec23/offerbtn.py (#coll-b1 buy, #coll-l3 sell), shot offer-buttons-built.png.
- Artifact 1798057629-8938.

## Dec 23 15:01 — holdings swipe 2x2, Remove always asks; mocks for calmer rows and card
- All my stuff rows with four swipe actions show them two over two (`.pfra:has(>.pfx:nth-child(4))` grid 78px×2): Photo / Price on top, Sell (says Listing once the item is up) / Remove below. Covers everything in the row ⋯ menu (Price paid, Photos, Listing/Sell, Remove) so ⋯ can go if JD picks the row mock.
- Remove (`[data-rmit]`) always asks now: "Remove <name>?" Keep it / Remove (All my stuff with no other baskets, and plain baskets); the existing other-baskets and last-item prompts stay. Test tools/check/dec23/rowrm.py (also shoots swipe2x2-dark/light.png); rowacts still passes.
- Mocks waiting on JD (tools/mock/dec23/cleaner.py → collcard/card-simple.png, rows-simple.png): card without "N of N on your profile", ⋯ beside the gear, bottom Stats / Manage / Add in the Add style (two colourings); rows without ⋯, plain white Public switch, quiet "+ Price paid"/Paid, no "· N wants" (Rows 2 also drops "sold …" and the switch).
- Artifact 1798059673-cb5d.

## Dec 23 15:13 — All my stuff card and rows simplified, swipe tip
- Card (All my stuff only, phone and desktop): status line is just "N items · N markets" (no "N of N on your profile"); the ⋯ (Photos, Share; `PFMORE`) sits beside the gear and its menu drops down to the right; the Photos/Share icon buttons on desktop are hidden for it. Bottom row: Stats (`data-pfperf`, chart icon `I_PFST`, opens performance) / Manage (`data-bkcm2`, sliders `I_PFMG`, the old Sell some: copy or move into baskets) / Add, equal widths, all in Add's outline, white words, green only on Add. The "Collections performance ›" link is gone for All my stuff.
- Rows (All my stuff, phones, `.pfr.pfr3`): no ⋯ (swipe has every action); grid: art | title lines | value + smaller change (11.5px) / Price I Paid (gold text, no box) or Paid (quiet); bottom line Tags across the row, centred with a plain Public switch (white track and words). "· N wants" removed after Top bid everywhere.
- Swipe Remove now carries `data-rmit` itself (the old `data-pfrm` relay to the ⋯ menu's Remove is gone, since that menu is gone).
- One-time tip over the holdings on phones: "← Swipe left on an item for its actions ✕" (`pfSwTip`, localStorage ck-swtip).
- Tests: tools/check/dec23/collnew.py (shot collnew-built.png), rowrm.py, dec21/rowacts.py, err. Artifact 1798060428-9ec0.

## Dec 23 15:27 — one market picker, dark teal market tabs, white Join, post buttons beside Join off
- `mkPick({sel,title,go,done})` (before viewSearch) is THE market picker: every market by kind (open ones first), Find a market box, ticks, All markets / Clear, Done. It opens over whatever sheet is in #intm: that sheet's nodes, click handler and scroll are set aside and put back on close or Done. `mkPickLabel(S,I)` gives the button words, `MKP_IC` its icon. Search's "Markets to search" now uses it (its old inline copy removed).
- Add to <basket> sheet: an "All markets ▾" button under its search (`data-admk`, `st.addMk`, reset on a fresh Add) narrows the items to the ticked markets (`it.mks`). Test tools/check/dec23/mkpick.py (Pik: 594 → 309 Pokémon only; Search Pinball still works); baskets/add_search.py passes.
- Dark mode, a market's own page: chosen top tab, Trends lens/centre name and every tab bar's chosen option + drag pill are the Markets page teal #2DD4BF on rgba(45,212,191,.14/.16) (the 7 dark marigold rules edited in place; light stays marigold). Explore Games/Hardware/All switch dark: teal outline, light-teal words, All filled teal. Join market (not joined) dark: white outline, white words. dec21/ruler.py expects dark rgb(45, 212, 191) now. Shot dark-teal-market.png.
- JD 15:23 "remove, but keep closeby / commented out": the Post a want / Place a sell buttons beside Join are commented out in place (marked Dec 23 15:23), not deleted — JD's explicit exception to the clean-removal rule.
- Artifact 1798061273-a758.

## Dec 23 15:52 — market chips (JD picked "B chips you can ✕")
- `mkChipsH(S,I)` / `mkChipsBind(el,S,changed,pick)`: one teal chip per market ticked with ✕, then an outlined add chip (All markets when none, Markets after) that opens mkPick. Used on Search (replaces the "Arcade +1 ▾" button and the market chips in the filter-chip row; facet chips stay there; Sort sits right of the chips' first line) and in the Add sheet (`.admkbar`).
- Add sheet: with markets ticked the kinds list shows only their kinds ("IN 2 MARKETS"; map KM in openCollAddItem, funko-* for Funko); list headers are a quiet uppercase label on a hairline, not the grey block (`.sheet.mkpick div.mkph`; the gold Suggested summary is untouched).
- Tests: dec23/mkchips.py (shot mkchips-built.png), dec23/mkpick.py (updated selectors), baskets/add_search.py. Artifact 1798062742-b100.

## Dec 23 16:01 — keyboard Done button by the keyboard and white; Markets chip beside the search field
- #kbdone (the one Done button for every text field on phones): white with bold black words in both modes (light adds a hairline edge). Where the keyboard isn't reported (the Claude app's viewer never shrinks the visible area), it now sits where the keyboard's top will be, right edge, 12px above it: keyboard taken as 47% of the screen, 260–380px (347 of 725 on iPhone Air per JD's screenshot). Where it is reported (Safari) it sits just above it as before. dec16/kbdone.py passes; dec20/kbmsg.py "missing on search" fails before and after this change (its 400 ms focus on #search) — not from this.
- Market control: the add chip (`mkAddH`) now sits right of its search field, as tall as it, 10px apart (Add sheet `.admkrow`, Search `#srf`, its label kept current by drawBars); ticked chips (`mkChipsH`, empty when none) sit below. Tests dec23/mkchips.py (also checks Done position/colour and the row gap), dec23/mkpick.py. Shot kbdone-built.png.
- Artifact 1798063293-4c03.

## Dec 23 16:21 — All my stuff rows: Tags and Price Paid swapped; mock for the What did you pay? sheet
- Rows (`.pfr.pfr3`, phones): Tags (label + chips) now sit under the price on the right (grid col 3, row 2); the bottom line is Price Paid as a round-ended 28px button (gold outline + gold words while unset, renamed from "Price I Paid" on these rows; a quiet outline "Paid $X · gain" once set) centred with the Public switch. dec23/collnew.py now checks Paid vs Public centring. Shot rows-pricepaid.png.
- Mock waiting on JD (tools/mock/dec23/paidsheet.py → paidsheet.png): the What did you pay? sheet (`.pdsheet`) blends into the page in dark (sheet #0E1524 = page). Options: A lifted sheet (#1B2540, edge, darker dim), B + the price in a boxed field, C + a gold top edge and header band; light versions alongside.
- Artifact 1798064496-5c0c.

## Dec 23 16:24 — What did you pay? built as option B
- `.pdsheet` only: lifted sheet (dark #1B2540 / light #FFFFFF, 1px edge, darker dim + 3px blur behind via `#intm:has(>.sheet.pdsheet)`), footer on the same colour with a hairline, reference row dark #232F50 / light #F7F4EC, and the minus / price / plus in one rounded field (dark #0E1524 / light #F2F3F6, radius 18) with the old underline gone. Offered to JD: the same lift for the other pop-up sheets.
- Test dec23/paidsheet.py (shot paidsheet-built.png). Artifact 1798064647-2002.

## Dec 23 16:55 — Choose Market; blank price when not set
- The market add chip beside the search fields (`mkAddH`) always reads "Choose Market" (was All markets / Markets), 12px with a 13px icon. Shot choose-market.png.
- What did you pay? (`openPaid`): with no price set the box is blank (placeholder was the reference price in grey, which read as a price). Use Reference Price and the ± still start from it.
- Artifact 1798066487-8330.

## Dec 23 17:16 — batch: own listing buttons, review before selling, plurals, Tags sheet, row tag button, toast status bar, market shelves, range size
- Your own listing page (`primary` in the listing view): Edit / Cancel (red, takes it off the market) / Manage, one row, equal widths (draft: Edit / Sell it / Manage). Test dec23/ownacts.py.
- Selling from All my stuff (JD 16:57): the swipe has Photo, Price, Listing (`data-dredit`, edit the draft) / Sell (Unlist once up), Remove — three columns, Sell across two. An item goes on the market only from a reviewed draft: `openDraftEdit(key,next)` saving sets `mi.drOk`; `bkPubSheet` opens "Review your listing" (Save and continue → the Sell sheet) when `!mi.drOk`; the Sell sheet has an Edit listing button. Once reviewed, Sell goes straight to the Sell sheet. Tests dec23/draftsell.py; dec19b/draft.py brought up to date (swipe instead of the gone ⋯ menu, no title/description since Dec 22, phones only).
- Plurals (JD 16:59): Trends/hot rows "1 want / 3 wants" (was inverted) and "1 sell / 3 sells" (was "N for sale"); replies, reviews, items, deals, markets, wants counts are singular at 1 across the app (25 template spots + the review counts).
- Tags sheet (`.tagsh`) gets the same lift as What did you pay? (selectors now `:is(.pdsheet,.tagsh)`), its search a boxed field.
- Rows: the TAGS word is gone (and its CSS); the tag button is 28px, ≥96px wide, outlined as a whole, right edge lined with the price and Public.
- Toast and the iPhone status bar (JD 17:04 "still green"): the toast's background-color is the header's and the green is a gradient from 2px down (the status bar takes the colour at the very top); when a sheet covers the header the toast is placed absolute on the page at the header's spot instead of fixed. dec23/toastdock.py. Not verifiable here — waiting on JD's phone.
- Market panel shelves (phones): the panel reaches the card's inner edges (margin -12 / padding 16) and each sideways shelf (`.bkexm`, `.bkexr` — both content-visibility clip — and `.bkexsc`) runs edge to edge with its first item where it was. Shot shelf-bleed.png. tabswipe, sheetdrag, stuckpos, trswipe, emptyrows, afterbar pass.
- Collection card range (1W…All) 11px on phones.
- Artifact 1798067812-6f05.

## Dec 23 17:27 — white / navy selectors; Baskets collection cards like the inner one; Explore All first; no desktop post corners
- Main Markets page and every market (JD 17:17): ruler's chosen name + lens, chosen top tab (icon and label), every tab bar's chosen option and drag pill: dark #FFFFFF on rgba(255,255,255,.12) (lens edge .55), light navy #16284A on rgba(22,40,74,.10). Market-page Trends cards "1 want / N wants", "1 sell / N sells" (the second copy of the row template). dec21/ruler.py expects white / navy. Shot selectors-white-navy.png.
- Baskets page collection cards (phone `.bkall2`, desktop `.bkhc`): "N items · N markets" (no "on your profile"), "+$X (+Y%) past month", buttons Stats / Manage / Add (`.bka2o`, Add green) like the inner card. Old Performance (`.bka2p`) styles removed; `.bka2s` stays for the empty card's "＋ Add what you own". Shot baskets-card.png.
- Explore switch: All first and chosen by default, then games / cards / items, then the rest.
- Desktop market boards (JD 17:19 "remove"): no Post a want / Place a sell. `dockDeal` on desktop now only hides the page's own bar (and puts the More button back); phones keep the Join row. The corner code and all `.bcorner` / `.hascorner` styles are gone. dec22/wheel_listeners.py clicks the page's own hidden button instead.
- Next (JD 17:20): mock a better desktop way to post a want / post a sell on an item page (not I want this / Sell Mine) — several options. JD 17:24: the "past month" text should be a dropdown of time frames.
- Artifact 1798068423-134b.

## Dec 23 18:00 — mock: check the board first (crossing want)
One sheet, only when a new want would cross: sellers at or under the price, "This one" sends a request at their price (want held, not posted), or "Post my want" with optional reasons ("passed on 3 lower"). Phone + desktop, dark + light: tools/mock/dec23/crosscheck/. Not built.
- 18:14 JD wording: "3 sellers are already listed better than the price you asked for / Check them out:", "I checked... None of these are what I want because: (Optional)" chips, then "Your want:" row laid out like the sellers with "Just post my want".
- 18:22 JD: dropped "I checked", more space around reasons and Your want row, one-sentence header. Picked option C buttons (Post a want / Post a sell under the facts, only as wide as the words); mocked phone + desktop in tools/mock/dec23/postc/ (old I want this / Map / Sell Mine row hidden). Waiting on go to build both.
- 18:28 JD: "This one" -> "Inquire". Phone buttons remocked smaller: A (small, with line) and B (slim pills, no line) in tools/mock/dec23/postc/phone.png.
- 18:32 JD: phone B pills moved above the Last price bar (own grid row "post" in .ghead): tools/mock/dec23/postc/phone-above.png.

## Dec 23 18:50 — built: Post a want / Post a sell + check the board first (artifact 1798073467-27f0)
- Item header (market mode only): GPOST pills (.ghead>.gpost, grid-area post). Phone: slim 36px pills above the price bar ("art info" "post post" "figs figs" ...). Desktop: under the facts in the right column ("art info" "art post" ...), with a second line. Both use data-act so openPost runs as before.
- Board (l2Depth market card): no .dpact row (I want this / Sell Mine gone); .spine (Map) sits in .dph beside Spread.
- openPost: crossAll = the board's own rows (mergeMine when the condition on screen). If any cross and not an edit -> openCross({np,rows,art,post:fin}) instead of posting. "Just post my want" -> fin({n,why}) (NP.passed/why; no heads-up to those passed). Board row of yours says "passed on N lower" (phone "passed N").
- Inquire -> startContact msg at their price, hold saved in ck-holds (np, rows left, art); sent sheet; chat shows .thhold (Post it now / See the other N / Cancel). 24h text after HOLDH.
- Check: tools/check/dec23/crossing.py. Also passed: offerbtn afterbar tabswipe sheetdrag stuckpos toastdock draftsell l2live qty ticketkb err.
- 19:04 JD: desktop post buttons moved to the upper right corner of the item card, level with the picture (share the info cell, title padded 390px) from 1024px; 761-1023px they sit under the facts. Artifact 1798074398-db7e.
- 19:06 JD: desktop market tab bars taller, words not wrapping, tapping an item transitions there. Mocked all six tabs (tools/mock/dec23/mktabs/): bars 38px buttons in 44px tracks, Trends This week on one line, titles nowrap+ellipsis, slide-in transition. Waiting on go.

## Dec 23 19:16-19:20 (artifact 1798075410-141c)
- Desktop market tabs: bars 38px in 44px tracks (ruler ::before 44 / lens 38, .mptf, .mplseg/.mprvsw, .mpfil selects), Trends .hwk two lines, titles nowrap+ellipsis (.bkext .lott .mktx>b .mph2), items :active press. Items picked in a market panel slide in (navNext.mk -> routePush on desktop).
- Desktop baskets All my stuff card: the picture grid (.bkhcph) removed cleanly (markup, CSS, ph/sl/strip vars).
- 19:18-19:24 (artifact 1798075822-741d): Sell some New lot grey; manager lot rows as Trends-style cards; light manager panel #F5F5F7; Add sheet 12px under search row, Save green when enabled; desktop Public/Private plain switch.
- 19:29-19:30 (artifact 1798076081-4ef6): All my stuff desktop: card 1/3 (minmax(380px,1fr) 2fr); All my stuff card and New tag card removed from Sub-collections (empty tags get no card; hint text when none); the Collection label is a button that clears the tag; "Open this sub-collection ›"; Tags sheet bottom chips neutral when on.
- 19:33-19:45 (artifact 1798077040-046a): Reviews: GREV buttons (Good Stuff / negWord) in the item header like Post a want/sell, the rvb board row and unused la/lb gone. Baskets/Markets hero text left at 28px (h1 lines up with My Stuff / cards). All my stuff card name 22px. Holdings search transparent; Holdings rows as Trends-style cards; Price you paid centred with its heading. No toast on Public/Private. Desktop Trends ruler: one copy (cpx hidden), lens slides to the picked name, row glides (mprl1, atl/atr masks); .mpvt clicks skip the desktop tab cross-fade. Join market 44px on desktop. Watchlist desktop fixed: the phone .wsx3 rules were outside their media query.
- 19:59-20:00 (artifact 1798077740-97a6): Markets page desktop: group ruler (.hubvt) one line, scrolls sideways when narrow; 34px above each section. All my stuff card 2fr/3fr (40%). Sub-collection thumbnails use the holdings thumbnail fit (.hasdrw fills).
- 20:03 (artifact 1798077848-246f): "Sold from this basket" -> "Items that you sold". Mocks: tools/mock/dec23/cond (condition A bold line / B chip, Any pill) and tools/mock/dec23/hfilt (Filters pop-up: Showing / Basket / Price paid segmented, Markets checklist). Waiting on picks.
- 20:06-20:09: phones: card border drawn over the tab bars (.hotb.mpb::after); lots search 280px, transparent field; phone dark .pflist rows #1D2A4B; All my stuff card 9fr/11fr; "Manage My Baskets and Listings". JD approved condition style A + filters mock + Any plan: building next.
- 20:10-20:28: basket cards (lots, want lists) like All my stuff: ⋯ in the top right (desktop icon row .pfico removed with its handler and CSS), Edit / Cancel lot / Add outlined, count beside name (.pfcnt), "Live · asking $X", Deep Teal card, rows #1D2A4B, phone header grid; price edits that meet the other side get the Inquire card too (openCross held cb takes the old post off), crossing uses mergeMine for the post condition from any page; .sheet overflow-x hidden (sheetft was 4px wider); green #ckshdn; Explore .xsw white/ink; Place want/sell bright green; item lede 18px under the post buttons.
- 20:44: lot/want-list card light mode = option 5, white into #D6EEF1 (dark stays Deep Teal).
- 20:45-20:46: basket piece listings use the item picture (x.art before x.draw; caption "Catalog picture. No seller photo yet" when it is one); card count reads "N Item Lot" / "N Item Want List" (posted lots), else "N Items".
- 20:48: swapped: All my stuff card (page, .bkall2, hub .bkhc) Deep Teal with a teal glow at the right edge (light: white into soft teal); lots/want lists take the old blue (dark) / old default (light).
- 20:53: post page head card (.pphead.pphero): navy ink with the side glow blended in, gold for wants, cyan for sells, like the board; light mode white-navy with the same glows.
- 21:02: All my stuff card light: pale teal #EEF8F9 -> #CCE5EA (less white at left), right-edge teal glow kept. Want/sell post head card: JD disliked navy+glow; options2.png (A before .. F) sent, waiting on a letter.
- 21:06: post head cards light mode kept (JD likes them): want glow more gold, base less white at upper left (#E8EDF6 -> #DAE2F1). Dark post cards still navy+glow; JD said "dont like it" (likely dark) and has options2.png to pick from.
- 21:13: lots/want lists light mode = light sky #EAF2FC -> #CFE0F6 (chips blue tint). Home (#welcome) sample basket: .all teal like All my stuff, Stats/Manage/Add outlined (old .pf/.sl colours removed), lot rows .r.lot on the blue lot card with "2 Item Lot" / "3 Items" by the name.
- 21:18: want post card light = soft white #F7F7F8 -> #ECEDF0 under the gold glow (sell card light unchanged).
- 21:20: home sample: SNES lot 12 Item Lot asking $1,240; Zelda want list 7 Items $460; All my stuff 24 items · 18 on your profile.
- 21:21-21:22: All my stuff desktop: Collection / Show everything clears tag + search + Filters (PT.q/f/mk); Showing bar (.pfcarsel, PFCARSEL) moved out of the carousel into its own full-width grid row 3, centred (card no longer grows); pfset/pfh/pfperf/pfbelow rows shifted to 4/5/6/7.
- 21:41: the chosen sub-collection card (.pfcc.on) carries data-pfcar="" so tapping it again shows everything (clears tag/search/filters).
- 21:46: dark want card = between options 2 and 8: midnight navy #1C2850 -> #0F162C, honey-gold glow rgba(248,196,70,.42) top right, faint bottom-left. Dark sell card unchanged (JD likes it).
- 21:50: light post cards (want + sell) = option C: light grey #F2F3F5 -> #E3E5E9, side glow .40 upper right only (no bottom-left glow in light).
- 21:56: dark post cards (want + sell) = option C: glow .45 upper right only, base 200deg #1E2B52 -> #080C1A ink at lower left (gold wants, cyan sells).
- 22:01: dark post cards switched to option B: base 200deg #26375F -> #0A0F20, glow .42 upper right.
- 22:03: resize flashing: the phone/desktop redraw now starts on the 760px matchMedia change (was a 150ms debounced resize, which showed the new layout CSS on the old markup); one redraw at a time, again if it crossed back. Frame strip check: tools-free /tmp/mt/rz3.py.


## 1798117040-44cc — Dec 24: Other TCGs, LEGO, US coins, Bullion; more Funko and handheld photos
- Merged branch `markets2` into main and ran the wiring scripts in order: `tools/otcg/wire.py` (53 hooks), `tools/funko/wire_pics.py` (10), `tools/lego/wire.py` (52), `tools/handheld/wire_commons.py` (5), `tools/coins/wire.py` (50). CKDV now ck-data-7. Search list 291,029 items (5.0 MB gzipped).
- Pictures on the CDN: `tcg/<pid>.webp` (197,208), `lego/<set or fig>.webp` (33,563), `funko/<id>.webp` (14,412), `handheld/<k>.webp` (95), `coins/<series key>.webp` (50, Wikimedia Commons, credits in `data/art/coins.json`).
- Checks: err, err_light, swipeback, push, and the otcg, lego, coins and handheld func and smoke tests all pass.
- Before launch: TCGplayer data needs a licence or must only tune a formula; coin and bullion prices use a sample spot table (`CNSPOT` in the coins code); see `docs/QUEUE_markets2.md`.

## Dec 24 07:47 (UI chat) — search Market column; search dark middle layer; basket tiles blue (artifact 1798134044-8801)
- Search rows (`row` in the search view) carry `.agmk` = I.names[it.mks[0]]. Desktop columns: name, platform/set, Market, year, icons; each cell nowrap + ellipsis (the set names ran over the year and icons). Phones: name line 1, platform/set line 2, icons right (long set names had pushed the name out); Market hidden.
- Dark: .srres/.srlist on #18223a (middle layer) instead of the rows blue #1d2a4b.
- Baskets page dark: the .bmcards>.bmc tiles (For sale lots, Want list lots, Selling, Wants) take the lot blue #123a63 -> #0b1d36.
- Checks: err, err_light, dec16/swipeback.

### Dec 24 (UI chat) — colour revamp, whole app (version 1798134044-8801)
JD: "We have enough now to just go and build in full - every page / route / dialog / side menu / all the app… remove unused rules… no stutters."
- Built from the approved mocks (tools/mock/dec24: home, market, item, listing, baskets) and docs/COLOURS.md. Pipeline in tools/theme/, rebuild with `revamp.sh` (from 6ceff5d): deadcss.py (286 rules for classes used nowhere), overridden.py (197 declarations a later same-selector rule always beats), tokens.py (every UI colour → token by job; light-only rules removed, 479 declarations; 109 backdrop blurs, 89 shadows, 28 glows, 72 surface gradients gone; art untouched; control drawings with hard stops kept), winpatch.py + fixes/t1.py (Chrome DevTools: rewrite the declaration that actually wins; used for .back and the post-button icon circle), revamp_edits.py (dialog scrim + solid sheet, item post buttons beside the price bar on desktop ≥1024, listing title + price above the photo on phones, map dots, two script-set colours, theme-color), cleanup.py, apply_standard.py (standard.css → before the FONT GUARD).
- standard.css: the mocks' page parts, list prices B/C3 (.hrow lists, Watchlist), board depth bars = side tint, holdings as a true list, deal-bar go button up green, want listing's sell-to-them button sell cyan.
- Tokens: --n-bg s1 s2 s3 line t1 t2 t3 on tint veil dlg scrim shc, --x-want sell up dn (+ -t tints).
- Checks: every route ×4 modes via tools/check/revamp/crawl.py (+ sheet.py, audit.py: accent pixels mostly 6–46% → 0.2–5%), dialogs.py (ask, paid, map, zoom, join, share, filters, sort). dec23/* and dec16 swipeback/more: same as before the change (ownacts still fails as it did); crossing / mkchips / paidsheet updated to the new placement and colours. err ERR [], err_light ERR []. bench.py at 4× CPU: style/layout time within run-to-run noise of before; no backdrop blur left to composite.

## Dec 24 afternoon (artifact 1798136448-766f)
- **Any condition** on every item board (desktop + phone): `Any` pill first; merges each condition's board via `anyCollect` (re-renders the viewer once per condition into `ANYC.ms`), rows carry their condition (`x.cl`); ticket from Any starts with no condition ("Pick a condition"). Phone: condition chips are one sideways-scroll row (`.gpcond`, skipped by wrapChips).
- **Bid → Want** in every visible word (tags, ticket, baskets, deals, settings). Internal `side:'bid'` keys unchanged.
- Phone listing crumb one line (`.crx` hidden on phone). Reviews board: positive/negative in up/down (`.w.rt` remap). Recent cards: `--kc` stays contextual (tokens.py build_env fix).
- Sticky market toolbars solid (s1/s2). Home sample corner glow toned down. Light logo eyes filled (light-only `--lg*`/`--ldu*` kept by tokens.py). `hmcta` margin 22px.
- Messages group headers: no bell; "N need(s) you" in red words (`.thact`). Row bells kept.
- Chat deal box smaller (title 12, strip names 13, price 14).
- **Basket cards** (bkall2, desktop bkhc, `.bmcards>.bmc` tiles, every `.pfw>.pfb` head, basket listing `.bxhero`): dark = the earlier lot blue #123A63 → #0B1D36 (160deg); light = cream #FAF1DD → honey #EFD9A9 (160deg, option 4 of tools/mock/dec24/bklight), its round buttons and range chip honey-tinted, outlines a honey line; dark controls stay s3. (12:36, artifact 1798137400-7dea; teal and flat #E0D4CC tried first and dropped.)
- **Map button** option B (tools/mock/dec24/map): raised s3, 1.5px t3 ring, bold, inverse count.
- Choose Market now sits left of its search field (search page #srf and the Add sheet's .admkrow); markup order swapped, gap layout unchanged. (12:40, artifact 1798137594-d43c)
- Desktop All my stuff: in a sub-collection, clicking anywhere on the left card (not its buttons, links, inputs or chart svg) clears the tag, same as Collection / Show everything; card gets .pfclr (pointer cursor). (12:43, artifact 1798137771-b167)
- Light basket cards now cornflower #EAF1FE → #C3D6F7 (160deg, B3 of tools/mock/dec24/bklight/mock_blue.py), controls rgba(30,70,170,.11) fill / .24 line; replaces cream to honey. (12:55, artifact 1798138498-dbb9)
- Light basket cards changed to sky B1: #EEF5FD → #CFE1F6, controls rgba(20,70,140,.10) fill / .22 line (replaces cornflower B3). (12:58, artifact 1798138666-0992)
- Phone search: input inside the field is see-through (iOS drew a second box); field on its own line, Choose Market + sort on the second, chosen markets their own sliding line (.srbox grid, #srf/#srbars contents). (13:21)
- Swipe Remove tile (.pfx.rm) filled down red with on text. Toast placement now decided a frame later (rAF): a just-closed sheet still had the page locked, header scrolled away, so the toast landed mid-page. (13:28, artifact 1798140503-b1e4)
- Item page upper card (.ghead) option D of tools/mock/dec24/upper: dark s2 (light white), inset 1px n-line edge + soft drop shadow; its .modesw.giseg track sinks to bg in dark, chosen .pill.on rises to s3. (13:38, artifact 1798141107-76a6)
- Board rows under Any: the condition line (.dpst>.dpcd) gets min-width:0;max-width:100% so it ends in … instead of running over the avatar. (13:52, artifact 1798141929-3964)
- Ticket cash/trade switch (.kindsw): the sliding pill is x-sell when selling (wside), x-want when buying, under either choice; chosen words n-on. It was s3 grey under white words in light. (13:57, artifact 1798142264-d562)
- Every dialog Send (.pgo.sendgo: trade offer/changes, Send counter, request to buy/offer to sell, basket offer data-send, job reply #jcgo, Send for review ×2) is solid x-up green with n-on words; disabled fades to .45 but stays green. The trade send was enabled but drawn grey (trgo mapped to s3 on the sell side). Trade cash field now re-checks Send on input, not only on blur. Post want / Place sell keep their side colours. (14:05, artifact 1798142736-4cf3)

### Dec 24 14:29 (UI chat) — condition line, Holdings filters, collection time frames (artifact 1798144189-ece9)
JD: "Go to it on those" (the three approved Dec 23, not built).
- Board rows: condition on its own bold line (option A of tools/mock/dec23/cond), phone and desktop, own rows too (l2card now emits .l2c for them), whichever condition is picked. "or better" shortens to + on phones. aria labels say it too.
- Holdings Filters (tools/mock/dec23/hfilt): Showing / Basket / Price paid are separate and combine; Markets checklist; Clear all + Show N items (t1 fill). Active chips on their own row (they used to squeeze the search and move the open pop-up sideways).
- "past month" on the Baskets page collection card is a drop-down (JD Dec 23 17:24); updates in place, no page redraw. Phone card is now a div with a stretched link (.bka2a) under the drop-down.
- Checks: err, err_light, dec20/fonts, dec16/swipeback, dec16/l2live, new dec24/condfilt all pass. dec20/mgr (2), dec20/tags (4), dec19/mineshow (3) fail the same on 3ac8c93. dec23/crossing could not run (/tmp/bk/bx.py missing).

### Dec 24 14:42 (UI chat) — My Stuff heading time frame (artifact 1798144925-326c)
JD highlighted the plain "past month" beside My Stuff (Baskets, desktop): it is the same drop-down as the card's now, and changing either updates both. Checks: err, err_light, dec24/condfilt.

### Dec 24 15:11 (UI chat) — live market sections first (artifact 1798146659-777f)
JD: "swap funko with comic books. Toys after Funko (where music is). ie put live market sections first on the lists for now". Done at read time in tabDoms (liveFirst, GRP1), data/markets.json untouched so CKDV stays. Checks: err, err_light, new dec24/livefirst (all tabs, phone + desktop). dec22/hubswipe can't run (/tmp/bk/bx.py missing from the repo).

### Dec 24 15:26 (UI chat) — Set Ref Price (artifact 1798147600-8dd4)
JD: "In my collections, lets add a Set Ref Price function incase the ref price we have from the market is not what the user wants." See NEW_CHAT.md section 5. Checks: err, err_light, dec20/fonts, dec16/swipeback, dec24/condfilt, new dec24/refprice; a row swipe that starts on the value still opens the tray.

### Dec 24 15:49-16:40 (UI chat) — action strip, folding, conditions, selected chips, three phone fixes, handheld2 merge (artifacts 1798148964-6afe, 1798150804-9b40, 1798151494-7c04, 1798152020-8a9c)
What and why: NEW_CHAT.md section 5. Selected chips: measured first (almost every chosen control was about 1.1:1 against its neighbour), now t1/on like List / Preview; the older per-place grey rules in standard.css are gone. Phone fixes proved against 3ac8c93 with dec24/phonefix.py (old code fails all three). Merge: origin/handheld2 5024818, no conflicts, search list rebuilt (293,066 items, same file), func FAILS 0, smoke only pictures the sandbox can't load. Checks: err, err_light, dec20/fonts, dec16/swipeback, push, liveback, mptabs, dec19/exswipe, dec24/*. dec20/rowkeep fails the same on 3ac8c93 here.

### Dec 24 17:07 (UI chat) — card grading (artifact 1798153632-bba0)
JD: "What about Card grading system we have?" then "Yes, match other serious markets, we need to be precise here". See NEW_CHAT.md section 5. Sources: eBay trading card condition descriptors, TCGplayer card conditions, PSA / Beckett / CGC / SGC / TAG scales. Price multipliers for the new steps are sample values. Not done: Sports cards (not live), looking up a certification number with the company. Checks: new dec24/grades (phone + desktop), err, err_light, dec16/swipeback, dec16/l2live, dec24 condfilt, refprice, bkfold, phonefix, otcg func.

### Dec 24 20:05 (UI chat) — set the condition from the item and the listing (artifact 1798164299-83d0)
JD, with a picture of the sell ticket's condition picker: "But there is no way to set that condition on a listing". The only setter was hidden under Listing, and pieces in lots and want lists had none. See NEW_CHAT.md section 5. Checks: new dec24/setcond, refprice, grades, err, err_light, dec16/swipeback.

### Dec 24 23:37 (UI chat) — board bars twice as strong (artifact 1798177058-1d5c)
JD: "mock up, using our colors, brighter bars on the cards", then "Build 2 times we can always modify". The two older rules that faded the bars to 55% are gone; the strength is now only in the "Board depth bars" rules (10% light, 11-12% dark). Checks: bar colour measured on Pokémon, games and reviews boards, phone + desktop, light + dark; dec16/swipeback.

### Dec 25 08:32 (UI chat) — the board lettered like Trends (artifact 1798209110-595c)
JD: "too much bold font ... feels like a different experience", 12 ideas mocked, then "11 for sure as Long as any maintains conditions. Make sure photos are the listing photo and not the items stock photo." See NEW_CHAT.md section 5. Sample sellers have no listing photos, so they show initials. Checks: new dec25/board11, dec24 grades (updated for the condition rule) and setcond, err, err_light, dec16 swipeback and l2live.

### Dec 25 08:41 (UI chat) — board price 16px to 15px on phones (artifact 1798209670-b078)
JD: "Decrease price font slightly smaller. Wondering if we should try semi bold". It was semibold (600) already; sent him 600 next to medium (500). One place: the `.dppl>.dppx` rule in standard.css.

### Dec 25 08:53 (UI chat) — softer board prices in light mode (artifact 1798210392-1637)
JD: "Light mode price text let's try a different shade of black ... stand out less", five shades mocked, "B". New colour token `--n-px` (light #384052, two thirds from t1 to t2; dark unchanged), only for prices on the market board, phone and desktop. In docs/COLOURS.md and tools/theme/tokens.py.

### Dec 25 10:51 (UI chat) — buy message; review colours mocked (artifact 1798217455-87ad)
JD: "message when suggesting a buy or sell - keep the price part, drop the meet part" (built) and "The green and red on reviews in both dark and light mode needs to change. Come up with many mock ups" (11 ideas, not built). See NEW_CHAT.md section 5.

### Dec 25 10:57 (UI chat) — the ruler band matches the card (artifact 1798217861-4ea0)
JD: "Fix the header tab on the slide ruler - it's blue should be same as background". The pinned ruler on Recent, Stats, Lots and Reviews painted a hard-coded #dbe4f8 (light) / #131C30 (dark) behind itself; both are now `--n-s1`. The Trends ruler's grey band (`.mpvt`) too. Checks: all six tabs in both modes, dec16 swipeback and mptabs.

### Dec 25 11:41 (UI chat) — review colours (artifact 1798220478-55f0)
JD: "The green and red on reviews in both dark and light mode needs to change", then idea 8, "keep the green ... just the sell side red", a crop of the dark rust red, "4" (chestnut) for light, "Yes". See NEW_CHAT.md section 5 and docs/COLOURS.md. Checks: new dec25/revcolors (every review screen, phone + desktop, both modes), err, err_light, dec16/swipeback, dec25/board11.

### Dec 25 15:45 (UI chat) — phone board text one step smaller (artifact 1798235134-07ef)
JD: "One step lower on mobile l2 font all light and dark". Phone market board only: price 15 to 14, name / miles / condition 12 to 11, headings 13 to 12, Map 12.5 to 11.5, footer figures 20 to 19. Initials stay 10. Reviews board and desktop unchanged. Check: dec25/board11.

### Dec 25 19:22 (UI chat) — picked look for This market / Reviews; smaller reviews text (artifact 1798248125-29af)
JD: "Yes" (reviews board one step smaller), "we show if reviews is selected but don't show if markets is selected. Fix that" and "a way to show that the items in explore section is selected such as a border (also if market is selected) - mock up". The first two are built, the last is mocked. See NEW_CHAT.md section 5. Checks: new dec25/switch, dec25/revcolors, dec16/swipeback.

### Dec 25 19:46 (UI chat) — Market / Explore show what's picked (artifact 1798249572-0728)
JD: "Build 1". See NEW_CHAT.md section 5. Found on the way: tapping a tile marked it but left Market marked until the page loaded; invisible before, fixed. Checks: new dec25/explore, dec25/switch, dec16 swipeback and push, dec19/exswipe, err, err_light.

### Dec 25 20:08 (UI chat) — softer picked border (artifact 1798250924-4aa7)
JD: "Tone down the border select to one of the matching greys", then "Yes" to idea 2 in light, 1 in dark. See NEW_CHAT.md section 5. Checks: dec25/switch, dec25/explore, dec16/swipeback.

### Dec 25 20:46 (UI chat) — rating stars and Rate button (artifact 1798253153-231e)
JD: "Fix the unrated stars to stand out in light and dark modes. Also, fix the rate data button". See NEW_CHAT.md section 5. Checks: new dec25/rate, dec16/dealbtn, dec16/swipeback.

### Dec 25 20:57 (UI chat) — slimmer quantity field (artifact 1798253849-e764)
JD: "Less padding / height on the quantity field". See NEW_CHAT.md section 5. Check: dec16/qty.

### Dec 25 23:08 (UI chat) — price field spotlight (artifact 1798261699-d2ac)
JD: "hard to tell we are there. Mock up a way to have visual focus there", then "Try 4". See NEW_CHAT.md section 5. Checks: new dec25/pricefocus, dec20/ticketkb, dec24/setcond, dec16/qty, dec16/swipeback. Not checked on a real iPhone: the drawn cursor and the hand-over to the phone's own cursor after the first digit.

### Dec 25 23:30 (UI chat) — the field in use, every price box and dialog text field (artifact 1798263042-1540)
See NEW_CHAT.md section 5. Checks: new dec25/fields, dec25/pricefocus, rate, buymsg, dec20/ticketkb, dec24/setcond, refprice, dec16/swipeback, push, err, err_light. Not opened: a live basket's own Lot price box (#bkask), sold for / paid boxes (pxCtl), profile and tag pop-up fields.

### Dec 25 23:35 (UI chat) — basket sale buttons green (artifact 1798263358-c9c1)
JD: "Yes" to making Use price / Post listings green. See NEW_CHAT.md section 5. Checks: dec25/fields, colors read on phone and computer in both modes.

### Dec 26 00:05 (UI chat) — title and description on posts, highlight, Done, sell blue (artifact 1798265103-8a84)
See NEW_CHAT.md section 5. Checks: dec25 titledesc, ring, faint, fields, pricefocus; dec24 grades, setcond; dec20/ticketkb; dec16 qty, kbdone, swipeback, push; err, err_light. Done's spot is from JD's screenshots, not yet seen on his phone.

### Dec 26 09:28 (UI chat) — item picture in forms, picked tile, Done, $ in Set Ref Price (artifact 1798298928-809f)
See NEW_CHAT.md section 5. Checks: dec26_top, dec26_done, dec25 explore, switch, fields, ring, titledesc, pricefocus; dec24/refprice; dec16 kbdone, push, swipeback. Not seen on JD's phone: Done and the autocorrect fix.

### Dec 26 10:37 (UI chat) — own posts, Expand all, console switch, L2 dock, picked tile (artifact 1798303063-dd85)
See NEW_CHAT.md section 5. Checks: dec26_own, dec26_lines, dec26_dock, dec26_top, dec25 board11 and explore, dec16 mine, qty, l2live, sheetup, push, swipeback, dec19/cancelstay. Loading pictures: mockup only.

### Dec 26 10:48 (UI chat) — empty board white (artifact 1798303702-09f2)
See NEW_CHAT.md section 5. Checks: dec26_empty, dec26_dock, dec25/board11.

### Dec 26 11:45 (UI chat): soft sweep, Done by the keyboard, item pictures, market and reviews line up (artifact 1798307106-9744)
See NEW_CHAT.md section 5. Checks: dec26_loading, dec26_empty, dec26_search, dec26_done (and dbl), dec26_thumbs, dec26_lineup, dec26_dock, dec16/swipeback, dec16/push.

### Dec 26 12:04 (UI chat): Done above the keyboard, You get / You give headings (artifact 1798308252-08b2)
See NEW_CHAT.md section 5. Checks: dec26_done, dec26_trade.

### Dec 26 14:18 (UI chat): speed audit and code cleanup (artifact 1798316286-9edc)
See NEW_CHAT.md section 5. Checks: guard, all dec26_*, dec25 board11, fields, ring, revcolors, dec16 swipeback, push (failed once, passed on rerun), mine, l2live, sheetup, kbdone, err, err_light, samepix (same as before), search results the same as the old Search for 12 cases, verify_index exact on 293,066 items.

### Dec 26 14:50 (UI chat): Baskets opens at once (artifact 1798318250-a5c4)
See NEW_CHAT.md section 5. Checks: guard, dec26_baskets, dec26_thumbs, dec26_search, dec16 swipeback, push, mine, sheetup, err.
