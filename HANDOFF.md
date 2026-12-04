# Cobra Kind — handoff for a new session

This file is the summary to paste or attach when you start a new chat.
It covers what the site is, how it's built, what's done and what's still open.

## What it is

Cobra Kind is a two-sided marketplace site. It works like "Reddit for markets." Every item has its own market:
- What people want (bids) sits on the left in gold.
- What people have (offers) sits on the right in jade.
- A Reviews mode shows likes (blue) and dislikes (coral). (Renamed from "Ratings" on Dec 3. Code still calls it `ratings`/`rated` internally; item links end in `-reviews`, and old `-ratings` links still open.)

JD (the owner) works phone-first, sends screenshots, and wants changes tested before they're published.

- Live artifact: https://claude.ai/artifact/VmUx6XrrUCBQYFwruAe5wX
  - Artifact slug: `e8f5d546-b451-4ff9-9c31-1138eff5dc02`
  - Latest version: `1796416579-e7c4`
- Everything is static. There is no backend yet. Member data (posts, deals, watchlist, collections, member markets, admin decisions) lives in the browser's localStorage.

## Design rules JD has settled on

- **Colors and type**
  - Black background, Inter and Space Grotesk fonts, a modern sleek glass look.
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
- **Main market tabs order (Dec 4):** Collectibles, Vehicles, Electronics, then the rest (`TABS`).
- **Info bar (Dec 4):** the four-figure info bar on item pages (`.figs.f4`: Last price / Spread / Fair value / Volume, or Like it / Top like / Top dislike / Good buy?) keeps four equal columns and a fixed height (52px phone, 56px desktop), and its figures sit centred between the two rules (`align-content: center`, cells top-aligned so the labels line up). In Reviews view the figures used to hug the top rule because an empty placeholder line (the space for the Last price change) still took room; it is hidden now. A short try at spreading the columns by their text width was undone: JD meant the up-and-down centring.
- **Review chips per side (Dec 4):** the Post a like / Post a dislike sheet (`openRate`) takes its chips from `RATE_TAGS[cat].like` or `.dis`, so a dislike never offers praise like "Fun to play". Sets exist for video games, modern video games, pinball, Funko Pop, cars and trucks, classic cars, and a general fallback (`_`); each also carries its own sample line for the text box (`pl`). Switching between Like it and Dislike it clears the picked chips. When editing an older review, any picked chip that is no longer in the list still shows so it is not lost.
- **Text fields (Dec 4):** every text field and text box allows selecting, cutting, copying and pasting (`user-select: text`, iOS callout on); selected text shows cyan (`::selection`). Focus is clearly visible: `.pin` fields get a coloured border and soft ring by sheet (want = marigold `.isbid`, sell = cyan `.issell`, like = green `.islike`, dislike = pink `.isdis`, other sheets white 60%); search boxes (`.favsrch`, `.bsr`) get the white 60% ring; the price box keeps its underline in the side colour. A small round clear button (`.fclr`, one shared element moved next to the focused field) sits at the far right of any focused text field or text box that has text; tapping it empties the field and keeps the keyboard up so you can retype (it fires an `input` event so the form state updates). Number-only fields (price, miles) do not get it. The browser's own search clear button is hidden so there is only one.
