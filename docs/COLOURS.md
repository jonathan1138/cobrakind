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
| t2 | #4E576B | #9199AC | secondary text, labels, quiet figures (spread, this week) |
| t3 | #6B7487 | #65718B | disabled, placeholders, ranks, arrows |

Dialogs: scrim light rgba(16,20,28,.38) / dark rgba(0,0,0,.62), no blur; sheet light #FFFFFF / dark #1A1C21-class step above the page (use s2 #1C2538); no see-through, no backdrop blur.

## Accents (the 10%)

| Name | Light | Dark | Use |
|---|---|---|---|
| want | #8A5A00 | #F5B82E | wants: labels in lists, prices on the board and ticket, Post a want |
| sell | #0D6E89 | #67E8F9 | sells: same places, Post a sell |
| up | #00873C | #4ADE80 | rises, gains, success, the go button of a ticket |
| down | #C2364D | #FB7185 | falls, negative reviews, Cancel / destructive |

Each accent may also appear as a faint tint (about 6–8% alpha) behind its own side on the board, and nowhere else.

## Rules

- One loud (filled) button per section: t1 fill with bg text. Everything else is a quiet outline (line) with t1 text.
- Lists (Trends, Recent, Top 100, Search, Watchlist): desktop = option B (prices t1 semibold, "5 wants" in want, "3 sells" in sell); phone = option C3 (prices t1 14px semibold, labels t2 with a small want/sell dot).
- The board and the post ticket keep coloured prices (the two sides are the content there).
- Rows are true lists: hairline dividers (line), hover s2, no card per row.
- No gradients or glows on surfaces. Kept: the board's depth bars (softened) and pictures / drawings / hero art (content, not UI colour).
- Eyebrow labels are t2, not gold.
- Controls that used ad-hoc colours become neutral: e.g. the phone bring-the-card-down arrow (#ckshdn) = s2 fill, t1 chevron (JD Dec 24 09:06; was green).
- Contrast: every text colour on its surface ≥ 4.5:1 in both modes (checked: want 7.9 / 5.9, sell 9.8 / 5.8, t2 6.4 dark).
