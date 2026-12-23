# Handheld electronic games market (JD, Dec 22)

399 dedicated handheld and tabletop games (Game & Watch, Tiger LCD, Mattel/Coleco/Entex LED and VFD games, Konami LCD,
Elektronika, Simon/Merlin-style and electronic board games, LCD game watches), one market per game, beside Arcade.
Learning toys, virtual pets, toy gadgets and child computers are held back in `handheld_other.json` (36) for a later
"Electronic toys & digital pets" market.

## Files
- `build.py` writes `data/handheld.json` from MAME's handheld drivers (sparse clone of mamedev/mame, `src/mame/handheld`) and
  progetto-SNAPS `catver.ini` (AntoPISA/MAME_SupportFiles): `python3 build.py <mame>/src/mame/handheld <sf>/catver.ini/catver.ini`.
  Row format is documented at the top.
- `data/art/handheld.json` `{set: ['b', source file]}`: 18 front scans from libretro-thumbnails/Handheld_Electronic_Game.
  Web copies `handheld/<set>.webp` were sent to JD as `Image - Handheld games.zip`; upload the `handheld/` folder to the bucket.
- `handheld.js` the market module (data, prices, reviews, drawn devices, pages, finder, admin). Routes `#handheld`,
  `#handheld-all`, `#hhmakers`, `#hhmk-<maker>`, `#hhgenres`, `#hheras`, `#hhseries`, `#hh-<set>`; refs `hh:<set>`; item ids `hh<set>`.
- `wire.py` puts the module into index.html and adds 53 hooks beside Arcade (image policy, admin, AggreGator, Live markets,
  search, finders, photo labels, Messages, baskets, watchlist, reviews, market picker, MPCFG panel, routing, Back, header),
  bumps `CKDV`, and names the category's source in data/markets.json. Every anchor must match once; if the app changed one
  it stops with `ANCHOR xN` and writes nothing. It refuses to run twice.
- `tests/func.py` (14 checks: search, finder, watchlist, admin, series, reviews, no page errors; phone + desktop) and
  `tests/smoke.py` (20 routes x phone/desktop x dark/light, screenshots in /tmp/hhshots).

## Merge into main (do this when no other chat is mid-change)
```
cd /home/claude/cobrakind && git checkout main && git pull
git fetch origin handheld && git merge --no-edit origin/handheld        # adds only new files
python3 tools/handheld/wire.py                                          # prints "wired 54 hooks"
mkdir -p /tmp/bk && python3 -c "import re;s=open('index.html').read();open('/tmp/bk/all.js','w').write('\n;\n'.join(re.findall(r'<script>(.*?)</script>',s,re.S)))" && node --check /tmp/bk/all.js
python3 tools/search/build_index.py                                     # search list now includes handheld games
(pgrep -f "http.server 8765" >/dev/null || (nohup python3 -m http.server 8765 >/dev/null 2>&1 &))
python3 tools/check/err.py; python3 tools/check/err_light.py           # ERR [] each
python3 tools/handheld/tests/func.py                                    # FAILS 0
python3 tools/check/dec16/swipeback.py; python3 tools/check/dec16/push.py   # FAILS 0
git add -A && git commit -qm "Handheld electronic games market" && git -c push.negotiate=true push -q
```
Then update the artifact (publish_files with index.html, data/handheld.json, data/art/handheld.json, data/markets.json,
data/search_idx.json; base_version = live version) and add a HANDOFF.md note.
Tested Dec 22 on main bbc99b5: 54 hooks, syntax OK, err/err_light ERR [], func 14/14, swipeback/push FAILS 0.
