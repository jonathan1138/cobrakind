# Cobrakind colour list (agreed with JD, Dec 24 2026; mocks in tools/mock/dec24/)

Every colour on every page comes from this list. Nothing else. Light and dark values are chosen together (not computed).

## Neutrals: one navy scale, hue 221 (the 60% and the 30%)

| Name | Light | Dark | Use |
|---|---|---|---|
| bg | #F4F6F9 | #0E1524 | page (the 60%) |
| s1 | #FFFFFF | #151D2E | cards, panels, the market sheet (the 30%) |
| s2 | #EDF0F5 | #1C2538 | raised / inset: tiles, hover, selected tab, inputs, dialogs (dark) |
| s3 | #E3E8EF | #2A354B | pressed, strong selected |
| line | #DDE2EA | #2A354B | dividers; outlines only where nothing else separates |
| t1 | #0E1524 | #E7E9EE | headings, figures, prices in lists, primary button fill |
| px | #384052 | #E7E9EE | prices on the market board only (token --n-px; JD, Dec 25, option B) |
| edge | #9199AC | #65718B | border of the picked Market / Explore tile only (token --n-edge; both greys were already here, as dark t2 and dark t3; JD, Dec 26) |
| t2 | #4E576B | #9199AC | secondary text, labels, quiet figures (spread, this week) |
| t3 | #6B7487 | #65718B | disabled, placeholders, ranks, arrows |

Dialogs: scrim light rgba(16,20,28,.38) / dark rgba(0,0,0,.62), no blur; sheet light #FFFFFF / dark #1A1C21-class step above the page (use s2 #1C2538); no see-through, no backdrop blur.

## Accents (the 10%)

| Name | Light | Dark | Use |
|---|---|---|---|
| want | #8A5A00 | #F5B82E | wants: labels in lists, prices on the board and ticket, Post a want |
| sell | #0D6E89 | #67E8F9 | sells: same places, Post a sell |
| up | #00873C | #4ADE80 | rises, gains, success, the go button of a ticket |
| down | #C2364D | #FB7185 | falls, Cancel / destructive |
| good | #065431 | #71B898 | reviews only: Good Stuff, positive (token --x-good; JD, Dec 25) |
| bad | #6E3B2A | #CE835F | reviews only: Ugh, negative words, numbers and bars (--x-bad) |
| bad fill | #6E3B2A | #83452E | reviews only: the Ugh button, words on it #FFFFFF / #E7E9EE (--x-badf, --x-badon) |

Each accent may also appear as a faint tint (about 6–8% alpha) behind its own side on the board, and nowhere else.

## Rules

- One loud (filled) button per section: t1 fill with bg text. Everything else is a quiet outline (line) with t1 text.
- Lists (Trends, Recent, Top 100, Search, Watchlist): desktop = option B (prices t1 semibold, "5 wants" in want, "3 sells" in sell); phone = option C3 (prices t1 14px semibold, labels t2 with a small want/sell dot).
- The board and the post ticket keep coloured prices (the two sides are the content there).
- Rows are true lists: hairline dividers (line), hover s2, no card per row.
- No gradients or glows on surfaces. Kept: the board's depth bars (want / sell at 10% light, 11–12% dark; set in one place in `standard.css`) and pictures / drawings / hero art (content, not UI colour).
- Eyebrow labels are t2, not gold.
- Controls that used ad-hoc colours become neutral: e.g. the phone bring-the-card-down arrow (#ckshdn) = s2 fill, t1 chevron (JD Dec 24 09:06; was green).
- Contrast: every text colour on its surface ≥ 4.5:1 in both modes (checked: want 7.9 / 5.9, sell 9.8 / 5.8, t2 6.4 dark).

## Built (Dec 24, JD: "go and build in full")

The list above is now the app's only palette. In `index.html` it is the first rule of the `<style>`:

| Token | Light | Dark | Use |
|---|---|---|---|
| --n-bg --n-s1 --n-s2 --n-s3 --n-line --n-t1 --n-t2 --n-t3 | as above | as above | |
| --n-on | #FFFFFF | #0E1524 | text and icons on a filled button (accent or t1 fill) |
| --n-tint | navy 5% | white 6% | a faint wash that must stay see-through (icon circles on filled buttons, chips on photos) |
| --n-veil | navy 8% | black 22% | a faint darkening wash |
| --n-dlg | #FFFFFF | #1C2538 | dialog sheets (solid) |
| --n-scrim | rgb(16 20 28/.38) | rgb(0 0 0/.62) | the page behind a dialog; no blur anywhere |
| --n-shc | navy 14% | black 50% | the one shadow colour, only on things that float (menus, sheets, toasts) |
| --x-want --x-sell --x-up --x-dn | as above | as above | |
| --x-want-t --x-sell-t --x-up-t --x-dn-t | 9% | 10–11% | the board's side tints only |

How it was done (all under `tools/theme/`, rebuild with `revamp.sh <commit before the revamp>`):
1. `deadcss.py` / `overridden.py`: rules that can never match (classes used nowhere) and declarations always overridden by a later
   rule with the same selector are gone.
2. `tokens.py`: every colour in every rule is read at its dark value and replaced by the token for its job (surface by lightness,
   text by lightness, lines, the four accents). Light-only colour rules are gone: light mode is the tokens' light values. Gradients
   on surfaces became one colour, glows and coloured shadows went, backdrop blur and text shadows went. Pictures, drawings, logos,
   avatars and maps (ART in tokens.py) are untouched. Control drawings with hard edges (switch knobs, dots) keep their shape.
3. `revamp_edits.py`: dialog scrim + solid sheet; item page Post a want / Post a sell beside the price bar (desktop); listing title
   and price above the photo (phones).
4. `standard.css` (written into the end of the `<style>` by `apply_standard.py`): the page parts from the approved mocks, list
   prices B (desktop) / C3 (phones), board depth bars, holdings as a true list, the deal bar's go button. Edit that file, not the
   page, and re-run `apply_standard.py`.

Rules for new CSS: use only `var(--n-*)` / `var(--x-*)`; no `light-dark()` literals, no gradients on surfaces, no blur, no
`html[data-theme=light]` colour rules (the tokens already switch).
