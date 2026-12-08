# Drawn-art pilot (Dec 8): Atari 2600

- `fetch.py KEY` downloads the libretro-thumbnails box art named in each game's `img` field into `box_KEY/` (work folder only; images are never committed or shipped). `fix.py KEY` follows the repo's linked files.
- `pal2.py KEY` keeps only colours: `f` = the box's frame colour (sampled just inside the scan edge on the left, right and bottom), `a` = three artwork colours (saturation-weighted, distinct from the frame). Output: `data/art/KEY.json`.
- `draw.py` `box2(g, pal)` draws the level-2/3 box: the platform's box form (frame round an art panel), real frame colour, abstract shapes in the artwork colours, a genre glyph, title, platform, publisher, year. Nothing is traced.
- Atari 2600: 565 games, 492 with a box-art reference, all 492 fetched and coloured.
