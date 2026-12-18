# Arcade machines market: build scripts (Dec 10)

Run in this order (paths inside point at a scratch folder, /home/claude/work):
1. `parse_games.py <mame>/src/mame games_raw.json` — reads every GAME()/GAMEL() line in MAME's driver source (sparse clone of mamedev/mame, folder src/mame).
2. `build.py` — joins with the progetto-SNAPS support files (github.com/AntoPISA/MAME_SupportFiles: Parents Arcade.ini, Mechanical Arcade.ini, Bootlegs.ini, Prototype.ini, catver.ini [Category], players.ini, series.ini, bestgames.ini) and keeps collectible arcade games: parents plus distinctly titled official clones; drops gambling, slot, medal, mahjong/tabletop, electro-mechanical, utilities, bootlegs, hacks and cartridge systems; keeps adult (catver "* Mature *") games, flag 16 (PlayChoice-10, Mega-Tech, Mega Play, NSS, SFC-Box).
3. `write_data.py` — writes data/arcade.json (row format documented at the top).
4. `match.py` — matches games to libretro-thumbnails/MAME pictures by MAME description (flyer first, then title screen, then snap; second pass by base title when that title is unique).
5. Fetch the matched files from a blobless clone of libretro-thumbnails/MAME with `git checkout HEAD --pathspec-from-file=<list>` (do not run `git ls-tree -l` on the blobless clone: asking for sizes downloads every image).
6. `process.py` — web copies (arcade/<set>.webp, flyers 400px wide, title screens scaled up with nearest-neighbour), colours (data/art/arcade.json) and drawn layouts (data/art/v2/arcade.json, D2's string format). Violet is moved to blue.
7. `wire.py` — how arcade.js was wired into index.html (one-time; kept for reference).
Tests: tests/err_sweep.py [--all], tests/func.py (33 checks), tests/shots.py — Playwright serving the site folder from disk.
