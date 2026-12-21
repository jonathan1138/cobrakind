# cobrakind logo

## Small mark (Dec 21): A2, board with text lines

JD picked A2 for small sizes (browser tab, home-screen icon): the board alone, 3 rows a side, each with the big logo's two light
"text" lines (short bold, long faint), rows tilted 4°, gold/cyan tabs at the inner ends, no snake (at 16-30px the snake read as a blob).
Files in `simple/`: `favicon.svg` (the page's tab icon, also embedded in index.html), `favicon-16/32/180.png` (180 is the iPhone
home-screen icon, linked as `apple-touch-icon`), `app-icon-dark.svg` + 1024 PNG, `mark-for-dark/light-backgrounds.svg` + 512 PNGs.
Options it was picked from: `tools/mock/mark21/` (mock.png, mock2.png). The big X2 peeking-snake mark stays for large uses (home hero,
Markets hub), copied from the hidden `#hamb svg.ckmark`.

# The two finalists (large mark)

Picked on Dec 8, 2026 after seven rounds on the canvas "Cobra Kind logo options". Both are winners; the final choice between them is still open. X2 is the one live in the app right now.

| | X2 · Peeking snake | X2c · Green wrap |
|---|---|---|
| Folder | `finalists/x2-peeking-snake/` | `finalists/x2c-green-wrap/` |
| Idea | The snake hides behind the market board: its head, with one eye and a pink tongue, pokes out at the top right; the tip of its tail shows at the bottom left, and (since Dec 8) its hidden body runs behind the board on the line from tail to neck, showing only in the small gaps between rows and where it comes out at the third blue row. | A plain green band loops once around the board, behind it at the back and across the front. No head, no eyes, no tongue. |
| Live in the app | Yes (since version 1796740830-e2c6) | No; swap in with `app-header-mark.svg.html` |

## What both share

- **The board:** two columns of five market rows. Wants on the left in "cobra" gold, offers on the right in "kind" blue, like the item-page market board. Each row has a dim body and a bright price tab at its inner end, so the bright tabs meet in the middle at the spread.
- **The tilt:** each row tilts 8° down and away from the middle, about its inner end.
- **Solid rows:** the dim row bodies must be solid colours, never see-through, or the snake's hidden parts show through the board.
- **The word:** `cobrakind`, one word, lowercase, Space Grotesk Bold, upright, letter-spacing −0.03em. "cobra" in gold, "kind" in blue, no space.
- **No tagline.**

## Colours

| Part | Dark backgrounds | Light backgrounds |
|---|---|---|
| cobra (wants), bright | #F5B82E | #C9650A |
| cobra (wants), dim row | #7A5D1E | #EBC3A0 |
| kind (offers), bright | #67E8F9 | #137EA6 |
| kind (offers), dim row | #25616E | #A9D3E4 |
| snake | #4ADE80 | #16A34A |
| tongue (X2 only) | #F43F5E | #F43F5E |
| dark ground | #0F1626 | |
| light ground | | #F4F6FB |

In the app, the colours come from theme variables (`--cobra`, `--kind`, `--cobra-dim`, `--kind-dim`, `--snake`, `--tongue`, `--pg`), so the mark follows light and dark mode by itself. The light-mode values in the app are written before the page's colour flip, so they differ from the table on purpose.

## Files in each folder

- `mark-for-dark-backgrounds.svg` / `-light-` and 512 px PNGs: the mark alone, transparent.
- `logo-for-dark-backgrounds.svg` / `-light-` and PNGs: mark plus `cobrakind`, transparent.
- `app-icon-dark.svg` / `-light-` and 1024 px PNGs: rounded-square app icons.
- `favicon.svg` and 16, 32 and 180 px PNGs (180 is the iPhone home-screen size).
- `app-header-mark.svg.html`: the exact markup for the app header's menu-button mark, using the theme variables. To switch the app between X2 and X2c, replace the `<svg class="ckmark" …>…</svg>` inside `#hamb` in `index.html` with this file's contents, and swap the favicon link for the matching `favicon.svg`.

Text in the SVGs is converted to shapes, so the word looks right without the font installed.
