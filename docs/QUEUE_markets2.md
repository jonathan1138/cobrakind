# Queued on branch `markets2` (JD, Dec 23): merge only when JD gives the all-clear

The UI chat is changing `index.html` at the same time, so nothing on this branch touches `index.html`.
Every market comes as data files, a module file and a wiring script that adds the module and its hooks to `index.html` at merge time.

## What is queued

| Market | Data | Module and wiring | Pictures (bucket folder) |
|---|---|---|---|
| Other TCGs (18 card games) | `data/otcg/games.json`, `data/otcg/<game>.json` | `tools/otcg/otcg.js`, `tools/otcg/wire.py` | `tcg/<TCGplayer product id>.webp`, small copies `thumbs/tcg/` |
| Handheld games: 77 more photos (Wikimedia Commons, credited) | `data/art/handheld.json` (now 95 games) | `tools/handheld/wire_commons.py` | `handheld/<game>.webp` (uploaded Dec 23, hh_photos.py) |
| Funko Pop! photos, plus 8,248 Pops added from the Funko wiki and band/show series on 13,840 (tools/funko/wiki_add.py) | `data/funko.json` (19,187 Pops), `data/art/funko.json` (14,412 photos) | `tools/funko/wire_pics.py` | `funko/<Pop id>.webp`, small copies `thumbs/funko/` (JD: Funko Pops zip, then Funko Pops 2 zip) |
| LEGO sets and minifigures | `data/lego.json`, `data/lego_figs.json` (tools/lego/build.py) | `tools/lego/lego.js`, `tools/lego/wire.py` (after otcg) | `lego/<set number>.webp`, `lego/fig/<fig number>.webp`, small copies `thumbs/lego/` |
| US coins (3,037 coins, 50 series) and Bullion (18 programs, 607 coin-years) | `data/coins.json`, `data/bullion.json` (tools/coins/parse_wiki.py, build.py) | `tools/coins/coins.js`, `tools/coins/wire.py` (after lego) | `coins/<series key>.webp`: 50 series and US Mint bullion photos from Wikimedia Commons, credited (uploaded Dec 23, coin_photos.py) |

The ranked list of the remaining Collectibles markets is in `docs/MARKETS_LIST.md` ("markets list").

## Merge steps (one window, the UI chat paused)

```
cd /home/claude/cobrakind && git checkout main && git pull
git merge --no-edit markets2          # (or origin/markets2)
python3 tools/otcg/wire.py            # prints "wired 53 hooks"
python3 tools/funko/wire_pics.py      # prints "wired 10 hooks"
python3 tools/lego/wire.py            # prints "wired 52 hooks" (needs otcg wired first)
python3 tools/coins/wire.py           # prints "wired 50 hooks" (needs lego wired first)
python3 tools/handheld/wire_commons.py # prints "wired 5 hooks"
mkdir -p /tmp/bk && python3 -c "import re;s=open('index.html').read();open('/tmp/bk/all.js','w').write('\n;\n'.join(re.findall(r'<script>(.*?)</script>',s,re.S)))" && node --check /tmp/bk/all.js
python3 tools/search/build_index.py   # search list gets the new markets (about 282,500 items)
python3 -m http.server 8765 &         # then:
python3 tools/check/err.py; python3 tools/check/err_light.py
python3 tools/otcg/tests/func.py; python3 tools/otcg/tests/smoke.py
python3 tools/lego/tests/func.py; python3 tools/lego/tests/smoke.py
python3 tools/coins/tests/func.py; python3 tools/coins/tests/smoke.py
python3 tools/check/dec16/swipeback.py; python3 tools/check/dec16/push.py
git add -A && git commit -qm "Other TCGs, LEGO, US coins and Bullion markets; Funko and handheld photos" && git -c push.negotiate=true push -q
```
Then update the artifact with publish_files: `index.html`, `data/markets.json`, `data/search_idx.json`, `data/funko.json`, `data/art/funko.json`, `data/art/handheld.json`,
`data/otcg/games.json`, every `data/otcg/<game>.json`, `data/lego.json`, `data/lego_figs.json`, `data/coins.json`, `data/bullion.json`, `data/art/coins.json`. Add a HANDOFF.md note.

If a wiring script stops with `ANCHOR xN`, the UI chat changed that line: read the line in `index.html`, fix the anchor in the script, run it again (each script refuses to run twice, so start from a clean `index.html`: `git checkout index.html data/markets.json`).

## Coins and Bullion: known gaps (Dec 23)
- US coins not listed yet: dimes before 1946 (Barber, Mercury), Seated Liberty, Trade, Eisenhower, Susan B. Anthony, Sacagawea and
  Presidential dollars, quarter and half eagles, $3, $5 and $20 gold, American Women quarters. Source tables: Wikipedia mintage pages.
- Spot prices are a SAMPLE table in coins.js (`CNSPOT`, Dec 23): needs a live metals feed before launch.
- Coin values are sample: hand-set key dates (`CNFAME`), else series base x mintage rarity, never below melt.

## Before launch: prices (JD, Dec 23)
- Other TCGs and the Pokémon/Magic sealed products show TCGplayer market prices (via tcgcsv.com). Before launch: license them, or use them
  only to tune a card-price formula, and show our own estimate per item.
- PriceCharting data is "internal use only" (their API terms): fine for privately checking our formulas by category, never shown in the app.
- Plan agreed: a reference price per item from a per-market formula (estimate), checked privately against PriceCharting by category,
  then blended with Cobra Kind's own completed trades as they come in. Being built in a separate chat (reference-price layer).
