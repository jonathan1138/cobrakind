# Drawn v2 prototype (Dec 9)

Goal: a drawing that reads as the item's own box or backglass without copying any artwork.

- `layout.py items.json lay.json` takes only colours from the real picture: a coarse grid of main colours (4x5 for boxes, 6x4 for backglasses; backglass cells favour the bright colour), the title colour, the frame and left-band colours. Violet hues are moved to blue.
- `draw2.js` (`DRAWN2.box`, `DRAWN2.pin`) draws the platform's box form (NES, SNES, Genesis, N64, Game Boy, GBA, PlayStation, Atari 2600; others fall back) or the era's backglass (electro-mechanical reels, early solid-state scores, dot-matrix panel), with the real title, publisher and year, and fills the art panel with crisp faceted shapes in the colour grid.
- `sheet.py [games|pin]` renders real / drawn now / new side by side (needs the real pictures in the work folder; they are never committed).
- Not wired into the app yet. Next: compact encoding of the grid (about 60 chars an item), lazy-loaded per platform, then port `DRAWN2` into `gbox` / `pinDraw`.
