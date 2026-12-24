# Queued on branch `prices` (Dec 23): reference prices for every market

Built on `markets2`, so merging this branch brings Other TCGs, Funko pictures and LEGO too. Nothing here touches `index.html`.
Merge only when JD gives the all-clear. How it all works: `tools/price/README.md`.

## Merge steps
Follow `docs/QUEUE_markets2.md`, with `prices` instead of `markets2` in the merge, and add after `tools/lego/wire.py`:
```
python3 tools/price/wire.py                      # prints "wired 60 hooks; renamed ~94 fair value to ref price" (needs otcg, funko and lego wired first)
python3 tools/theme/ld_compile.py index.html
node tools/price/build.js                        # only matters if a catalog changed since
node tools/price/tests/formula.js                # FAILS 0
CKROOT=$PWD python3 tools/price/tests/app.py     # FAILS 0
node tools/refupdate/tests/test.js               # FAILS 0
CKROOT=$PWD python3 tools/refupdate/tests/app.py # FAILS 0
cat docs/HANDOFF_prices.md >> HANDOFF.md
```
Optional, JD's decision (see "The card switch" in the README): `node tools/price/build.js --cards`, then bump CKDV, run app.py again, and
publish the changed files in data/mtg, data/otcg and the two sealed files as well. Until then cards say "TCGplayer price".

`data/ref/` is for the server and the checks; the app does not load it, so it need not go to the artifact, except `data/ref/live.json` and `data/ref/status.json`, which the app does load.
Trial merge on Dec 23 with main at b367f7d: every script wired cleanly; err, err_light, swipeback, push, fonts, dealbtn clean.

## Arcade1Up market (JD asked Dec 24)
`data/arcade1up.json` (162 machines in 16 lines; 137 confirmed from a source, 25 marked 0 still to confirm), its list, build script, screens (`arcade1up.js`), wiring and test in `tools/arcade1up/`,
a price formula (`F.a1up`), first estimates (`data/ref/a1up.json`) and its place in the `best` search run. No photos yet: every machine has a drawn picture by type.
Merge order: `tools/arcade1up/wire.py` ("wired 46 hooks") BEFORE `tools/price/wire.py`, then `tools/search/build_index.py` (its search list), then
`CKROOT=$PWD python3 tools/arcade1up/tests/smoke.py` (FAILS 0). Publish `data/arcade1up.json`, `data/markets.json`, `data/search_idx.json`.
Trial on Dec 24 with main at 5be6a78 (LEGO, coins, other TCGs and handheld already in, so only these two scripts are needed): both wire cleanly; err, err_light, swipeback, push clean.
