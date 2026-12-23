
### Dec 23 — Reference prices for every market
- One formula module, `tools/price/ref.js` (`REFP` in the app), replaces the random part of every sample price: games, hardware, pinball, arcade, handhelds, phones, cars, Funko, Pokémon, sealed, Magic, other card games, LEGO sets and minifigures. Coins formula ready, no catalog yet. Same facts, same price, every time.
- Tuned by hand against 323 anchor items (`anchors.txt`). Most ranges are general knowledge written from memory, not looked up, so they need JD's eye. Thin: Funko 6, other card games 4, minifigures none.
- Stored: `data/ref/<market>.json`, 581,435 prices, source "estimate". The app works out the same numbers itself.
- Blend: `refB()` / `refTrades()`; w = n/(n+5). Uses finished deals on the device now, the server's sales later. Label under Ref price (`.rfsrc`): Estimate / Based on N Cobra Kind sales / TCGplayer price.
- Magic's prices are TCGplayer's too (through Scryfall). Card switch: `build.js --cards`. Not run, waiting on JD: license, or our estimates.
- TCGplayer's API terms bar derivative works, so card formulas were NOT tuned on their prices.
- Private check by category: `tools/price/check.js`. CSVs stay out of the public repo.
- Checks: tools/price/tests/formula.js, tests/app.py.
- Name (JD): "Fair value" is now "Ref price" across the app, "reference price" in explaining sentences. The wiring script renames by pattern at merge, so new UI wording is caught too. Members' sample reviews and messages keep their own words. `tools/check/dec15p.py` accepts both.
