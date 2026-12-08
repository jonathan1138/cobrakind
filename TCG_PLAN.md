# Trading card markets: Pokémon and Magic (prep, Dec 7 2026)

**Status:** Pokémon is live (version 1796688915-5ee2; see HANDOFF). Magic is waiting on Scryfall access.

Both are already listed as preview markets in `data/markets.json` under Collectibles → Trading cards (`pokemon-tcg`, `magic-the-gathering`, condition scales `grade_10; general_7`). Building them means making them live the way Funko Pop is.

## 1. Data sources

### Pokémon
| Source | What it has | Cost | Can this workspace reach it? |
|---|---|---|---|
| **PokemonTCG/pokemon-tcg-data** on GitHub (MIT) | Every English card: set, number, rarity, types, artist, Pokédex no., image links. No prices. | Free | **Yes** (raw.githubusercontent.com). Pulled Dec 7. |
| **TCGdex** (api.tcgdex.net, MIT, open source) | Same plus 10+ languages, card images, some market prices | Free, no key | No (blocked here) |
| **Scrydex** (scrydex.com) | Successor to pokemontcg.io. Pokémon, Magic, Lorcana, One Piece and more; raw and graded prices, price history, population reports, images | $29/mo (5k credits) up to $399/mo; no free tier | No |
| pokemontcg.io API | Prices from TCGplayer and Cardmarket | Free | No. **Shuts down March 1, 2027.** |

The GitHub data is frozen (the repo says it's legacy), but it is current through **Delta Reign (Nov 6, 2026)**.

**Pulled:** 177 sets, 20,776 cards (17,543 Pokémon, 2,836 Trainer, 397 Energy), 17 series, 45 rarity names, 4,471 distinct card names.
- Trimmed for the app (id, name, number, rarity, type), it comes to about 1.1 MB.
- Every card has an image link: 19,783 on images.pokemontcg.io and 993 on images.scrydex.com.
- Script: `tools/tcg/fetch_pokemon.py OUTDIR`

**Recommendation:**
- Build now from the GitHub data.
- Pick up sets after Nov 2026 from TCGdex (free).
- Consider Scrydex only if real live and graded prices become worth $29–99 a month.

### Magic: The Gathering
| Source | What it has | Cost | Reachable? |
|---|---|---|---|
| **Scryfall** bulk data (data.scryfall.io) | Every printing: set, collector number, rarity, artist, colors, USD/EUR prices (daily), image links | Free | **No (blocked here)** |
| MTGJSON (mtgjson.com) | Same catalog; prices in a separate file | Free | No |
| Scrydex | As above | Paid | No |

There is no current copy of the Magic data on GitHub or npm, so **Magic needs Scryfall unblocked.**
- JD can allow these hosts in claude.ai Settings → Capabilities: `api.scryfall.com`, `data.scryfall.io`, and `cards.scryfall.io` (images, only if we test pictures).
- Or he can attach a Scryfall bulk file. "Default Cards" is several hundred MB, so allowing the hosts is easier.

**Scryfall rules:**
- No paywall on the data.
- Don't just republish it; the app must add value. A marketplace does.
- Don't imply Scryfall endorses us.
- Ask before more than 2 requests a second to the search API. The bulk files and image host (*.scryfall.io) have no rate limit.
- Cache for at least 24 hours. Prices in bulk files are for estimates only.

**Size (from memory, not yet checked here):** about 100k+ English paper printings.
- Expect roughly 80–90k after dropping tokens, art cards and digital-only sets.
- Split per set like `data/p/*`, it comes to about 10–15 MB trimmed.

## 2. How items map to markets
- **One market per printing**: set and collector number, the way one game on one console is one market. Example: *Charizard, Base Set 4/102* and *Charizard, Base Set 2 4/130* are different markets.
- **Finish and edition as variant chips**, the way Funko variants work:
  - Pokémon: Normal, Holo, Reverse Holo, 1st Edition, Shadowless
  - Magic: Nonfoil, Foil, Etched
- **Condition:** ungraded NM / LP / MP / HP / Damaged, plus graded PSA / BGS / CGC 1–10. The existing `grade_10; general_7` scales almost cover this; add the grading company.
- **Search facets:**
  - Pokémon: Set, Series (era), Rarity, Type, Supertype, Artist
  - Magic: Set, Rarity, Color, Card type, Artist
- **Language:** English first. Japanese Pokémon would be a separate market later (TCGdex has it).
- **Fair values (sample data, as elsewhere):**
  - Magic can seed from Scryfall's USD price.
  - Pokémon has no prices in the GitHub data, so it seeds from a rarity × age model, or TCGdex prices if reachable.

## 3. Pictures
**In the artifact (prototype): no card scans.**
- The artifact only shows images shipped inside it; remote images are blocked.
- The app today has one photo (the Twilight Zone placeholder) and draws everything else.
- 20k Pokémon plus about 90k Magic scans would be gigabytes, far past what an artifact holds.
- Plan: a drawn, card-shaped tile, in the spirit of the drawn game covers:
  - frame colour from the Pokémon type or Magic colour
  - name, set code and number, rarity mark
  - foil shimmer for holo variants
- Listings still carry members' own photos, as now.

**On the real domain: real card images.**
- A switch like `CK_MAP`, say `window.CK_IMG={pokemon:'tcgdex'|'scrydex', mtg:'scryfall'}`, loads real images and falls back to the drawn tile.
- Scryfall allows its images in Magic software, with these rules:
  - Don't crop or cover the copyright or artist line.
  - Don't stretch, blur or recolour.
  - No watermarks.
  - If using art crops, show the artist and copyright nearby.
- Scrydex allows its image links, but says it doesn't own the images and leaves copyright compliance to us.
- Pokémon image links in the GitHub data point at images.pokemontcg.io, which may go when the API shuts down (Mar 2027). TCGdex or Scrydex links are the durable choice.

**Rights (not legal advice): check before a public launch.**
- Card images belong to Wizards of the Coast and to The Pokémon Company / Nintendo / Creatures / GAME FREAK.
- Wizards' Fan Content Policy requires fan content to be free; ads and sponsorships are allowed. A marketplace that takes fees may fall outside it.
- Pokémon has no comparable published fan policy.
- Same status as the Funko data note.

## 4. Build steps (when JD says go)
1. Magic access: allow the Scryfall hosts (or attach the bulk file).
2. Build scripts:
   - `tools/tcg/build_pokemon.py`: raw → `data/tcg/pk/<set>.json`, plus the set list and search index entries
   - `tools/tcg/build_mtg.py`: the same for Magic
3. Items:
   - market pages through `itemPage(o)` with `pkMarket` / `pkRatings` / `pkBand` / `pkRated` (and the same for Magic)
   - the drawn card tile
   - variant and condition chips
4. Hubs:
   - Pokémon: Set → cards, plus Series, Rarity and Type tabs
   - Magic: Set → cards, plus Rarity and Colour
   - both in Search, Baskets (sets map naturally to Baskets "sets") and posting
5. Flip the two preview markets to live, and update the market data sources.
6. Usual checks:
   - error sweeps
   - no-jump check
   - screenshots in both themes
   - the bad-language gate still passes (card names like "Dick" are allowed by the item-title rule)
