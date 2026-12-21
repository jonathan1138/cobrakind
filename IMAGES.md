# Cobrakind Classifieds: every picture we have (as of Dec 18 2026)

This file lists the pictures behind the app: what exists, where it came from, its licence, where the files are and how the app shows them. Counts are worked out from the data files in the repo. Details of each pipeline are in HANDOFF.md (Dec 7–10 notes) and in `tools/art/README.md` / `tools/arcade/README.md`.

## 1. How the app shows pictures

Every item picture goes through one policy layer (block "IMAGE DISPLAY POLICY" in index.html: `imgShow`, `imgWrap`, `IMGP`). Each market is set to one of three modes:

| Mode | What shows |
|---|---|
| **Generic** | The market's plain stand-in: cartridge chip, pinball cabinet, Pop box with silhouette, card tile, car tile, device. |
| **Drawn** (the default for every market) | The item's own drawing, made in code from the real picture's colours where we hold them. Examples: game boxes (`gbox`), backglasses (`pinDraw`), Pop boxes (`popDraw`), hardware boxes (`hwDraw`), cars (`carDraw`), cards (`cardDraw`), phones (`phnDraw`), arcade (`arcScene`/`arcObj`), sealed products (`tcBox`). |
| **Real** | The real picture laid over the drawing. If it fails to load, the drawing shows. Only works when an image host is set. |

**Switches**
- **`window.CK_IMG={base:'https://<cdn>'}`**: where hosted pictures load from. Set in index.html (Dec 20) to `https://img.cobrakind.com` (CNAME to the bucket's CDN, cobrakind-img.nyc3.cdn.digitaloceanspaces.com, which also still works). Uploaded: games/ (50,540), pinball/ (3,954), pokemon/ (19,774), mtg/ (113,597 incl. 2,650 back faces), about 12 GB. Arcade not uploaded yet. URL paths under the base are listed in section 2.
- **Admin → Market images** (`#admin-images`, report rows from `IMGM`):
  - Generic / Drawn / Real per market.
  - A take-down checkbox per source.
  - A Member photos switch.
  - Saved in `IMGP` (db doc `settings/images`, cached in localStorage `ck-imgp`).
- **Vendor link** (Pokémon and Magic only), `IMGP.host`: links straight to TCGdex or Scryfall instead of our hosting. **Off by default; nothing links out until JD flips it.** The Claude artifact viewer blocks outside images, so real pictures only show on GitHub Pages or a real domain.
- **Small copies (Dec 20).** Cards and rows use `<base>/thumbs/<same path>` (fit in 360×420, WebP q74) for a folder once its marker `thumbs/<folder>/_ok.webp` is in the bucket; the item page picture, listing slides and the photo viewer use the full picture (`data-full`). A missing small copy falls back to the full one. Made and uploaded on JD's Mac by `tools/art/thumbs.py` (reads the zips directly; default folders mtg, pokemon, pinball). Why: full-size Magic scans on every card ran iPhone Safari out of memory and the tab reloaded.
- **Colour data is always loaded.** The drawings use colours taken from the real pictures (`data/art/*`, split into small pieces by `tools/art/split_art.py`), even in Drawn mode. No picture files are in git.

## 2. Item pictures by market

| Market | Items | Real pictures matched | Cover | Source and licence | Path under `CK_IMG.base` | Data in git |
|---|---|---|---|---|---|---|
| Retro video games | 48,150 | **41,567** (libretro 37,128, TheGamesDB 4,439) | 86% | Box-art scans: libretro-thumbnails (community scans) and TheGamesDB (public database file). Art belongs to the publishers | `games/<console>/<i>.webp` | `data/art/games.json`, `g/`, `boxart-manifest.csv`, `boxart-tgdb-manifest.csv`, drawn v2 `v2/g/` |
| Modern video games | 16,199 | **8,973** (libretro 1,385, TheGamesDB 7,588) | 55% | As above | `games/<console>/<i>.webp` | `games_modern.json`, `gm/`, `boxart-modern-manifest.csv` |
| Game hardware | 421 markets | none | 0% | No source chosen yet | none | Drawn only (`hwDraw`) |
| Pinball | 6,284 | **1,239 machines**, 3,954 files (playfield render 1,237, backglass 847, B2S backglass 212, cabinet render 847, flyer 811) | 20% | Virtual pinball community (vpinmediadb, VPS). The rest need an OPDB token or IPDB permission | `pinball/<ipdb>.webp`, `-flyer`, `-cab`, `-pf` | `pinball.json`, `boxart-pinball-manifest.csv`, `v2/pinball.json` |
| Arcade machines | 4,985 | **3,345** (2,636 sales flyers, 709 title screens) | 67% | libretro-thumbnails (MAME). **No pictures yet** for the 194 Mature games, the 45 games from Wikipedia and the 7 backfilled games | `arcade/<set>.webp` | `data/art/arcade.json`, `v2/arcade.json`; `arcade-manifest.csv` went with the zip |
| Pokémon cards | 20,776 | **19,774** | 95% | TCGdex scans (488×680 WebP). The rest have no scan at TCGdex (shiny vault, trainer gallery, some e-Card). Card art is © The Pokémon Company | `pokemon/<set>/<number>.webp` | `pokemon.json`, `pk/`, `pokemon-manifest.csv`, `pk_tcgdex.json` (vendor link) |
| Magic cards | 111,114 printings | **110,947** (2,650 also have a back face; 570 are Scryfall's English stand-in for a foreign printing, flagged `L`) | 99.8% | Scryfall 'normal' scans. Scryfall rules: whole card only, credit, no crop or recolour. Art is © Wizards of the Coast | `mtg/<set>/<cn>.webp` (+ `-b`) | `mtg.json`, `mt/`, `sf/` (Scryfall ids for the vendor link), `mtg-manifest.csv` |
| Pokémon sealed products | 2,992 | none | 0% | Drawn boxes only (`tcBox`). TCGplayer has product photos; their terms haven't been checked and nothing was fetched | none | none |
| Magic sealed products | 3,858 | none | 0% | As above | none | none |
| Cars and trucks | 1,613 | **1,433 matched**, but **only about 15 downloaded** (Wikimedia throttles this workspace) | 89% matched | Wikimedia Commons, credited per photo: CC BY-SA 4.0 817, public domain 281, CC BY-SA 3.0 136, CC BY-SA 3.0 de 68, CC BY 2.0 51, others | `cars/<slug>.webp` | `cars.json` (author, licence, page), `cars-manifest.csv` (image URLs) |
| Phones | 9,808 | **67 matched**, **none downloaded** | under 1% | Wikimedia Commons, credited (`pnCredit`): CC BY-SA, CC BY, CC0, public domain | `phones/<id>.webp` | `phones.json`, `phones-manifest.csv` |
| Funko Pop! | 10,939 | none | 0% | No reachable source; needs a hobbyDB licence or Funko's affiliate feed | none | Drawn only (`popDraw`) |
| Other Funko lines | 12,247 | none | 0% | As above | none | Drawn only |
| Jobs, member markets | n/a | none | n/a | Icons and drawings only | none | none |

**Member photos.**
- Members can add photos to their own listings and baskets.
- An item page also has an **Add Stock Photo** button: the photo is reviewed, and once approved it becomes that item's picture everywhere.
- In the prototype these live in the browser only (localStorage). They need the backend and a host to become real.
- Admin can switch member photos off.
- Baskets don't use stock photos unless the owner turns "Use stock photos" on.

## 3. Where the picture files are

- **Not in git, and no longer in the workspace.** The picture files were made in the Dec 7–10 sessions and sent to JD as zips. The workspace copies have since expired, so **JD's downloaded zips are the only copy**. The manifests in git can rebuild any of them (section 5).
- **Zips sent to JD** (about 12 GB in all; each unzips to the paths above):
  - `Image - Retro games box art 1, 2a, 2b, 3a, 3b, 4.zip` (libretro, `games/`)
  - `Image - Games box art TheGamesDB a, b.zip` (`games/`)
  - `Image - Modern games box art.zip` (`games/`)
  - `Image - Pinball art.zip` (`pinball/`)
  - `Image - Arcade flyers and title screens.zip` (138 MB, `arcade/` + `arcade-manifest.csv`, Dec 10)
  - `Image - Pokemon cards 1 of 3 … 3 of 3.zip` (`pokemon/`)
  - `Image - Magic cards 1-1 … 5-3.zip` (`mtg/`)
- **Never made into zips:**
  - Car photos: run `pip install pillow && python3 tools/art/car_photos.py` on another machine; it writes `out/cars/<slug>.webp`.
  - Phone photos: run `python3 tools/art/phone_commons.py dl 100` on another machine.
- **To go live:** upload the unzipped folders to one bucket (plan: DigitalOcean Spaces + CDN) as `games/`, `pinball/`, `arcade/`, `pokemon/`, `mtg/`, `cars/`, `phones/`. Then set `window.CK_IMG={base:'https://<cdn>'}` and switch markets to Real in Admin → Market images.

## 4. Pictures inside the repo

| File | Used for |
|---|---|
| `img/twilight-zone.jpg` | JD's own Twilight Zone pinball machine photo: the catalogue photo for pinball IPDB 2684 (`PHOTOS` in index.html) and the sample basket "Bally and Williams, the DMD years" |
| `brand/logo/` (16 files) | The live logo: app icons (dark and light, SVG and 1024 PNG), favicons (16, 32, 180, SVG), logo and mark for dark and light backgrounds (SVG and PNG) |
| `brand/finalists/x2-peeking-snake/`, `x2c-green-wrap/` | The two logo finalists with marks, lockups, app icons and favicons; README in `brand/` has every colour |
| `brand/ck-basket/` | The CK basket mark (SVG, previews, 13 variants) and its generator scripts |
| `brand/cobra9 … cobra23/` | Logo exploration scripts (gen9–gen16 and later). `cobra23` builds the hidden-heart cobra from the **VectorStock 56905917** licence JD bought. The source SVG and traced art stay **out of the repo**, and the logo pack (`Logo - Cobra Kind.zip`, sent to JD) must not go in a public repo |
| Every other picture in the app | Drawn in code (SVG/CSS): market hero scenes (`tvScene`, `pinSvg`, `arcScene`, `phoneScene`, `figScene`, `cardScene`), item drawings, sealed boxes, the CK mark. No photos, no logos |

## 5. How to rebuild pictures

- **Game box art:** `tools/art/` (`lists.sh` → `match.py` → `checkout.py` → `rawfill.py` → `process.py`), plus TheGamesDB (`tgdb_match.py`, `tgdb_fetch.py`) and the drawn colours (`tools/art/drawn2/batch.py`, `split_art.py`).
- **Pinball:** the pictures came from vps-db (VirtualPinballSpreadsheet, gives IPDB ids) and superhac/vpinmediadb on GitHub. The match scripts (`process_pin.py`, `pinmatch.json`) lived in the workspace and were **not saved to git**; `boxart-pinball-manifest.csv` lists every file and source path, so they can be fetched again.
- **Arcade:** `tools/arcade/match.py` then `process.py` (libretro-thumbnails/MAME blobless clone). Rerun these to give the new Mature, Wikipedia and backfilled games pictures.
- **Cards:** `tools/cards/pokemon_images.py` (TCGdex), `mtg_images.py` (Scryfall bulk data), `palettes.py` (colours), `build_vendor_links.py` (vendor-link tables).
- **Cars and phones:** `tools/art/car_commons.py` / `car_photos.py` and `phone_commons.py`. These match pictures to items, and download them on a machine without the throttle.
- Every manifest lists the exact upload path, source file or URL, and the licence or author where one applies.

## 6. Open picture items

1. **Pick an image host and upload the zips.** Then set `CK_IMG.base` and switch markets to Real. Nothing real shows until then.
2. **Download the car (1,433) and phone (67) photos** on another machine, and add them to the host.
3. **Arcade:** rerun the picture match for the 246 games added Dec 18 (Mature, Wikipedia, backfill).
4. **Missing sources:**
   - Game hardware: no source chosen.
   - Funko: needs a hobbyDB licence or Funko's affiliate feed.
   - Pinball: the remaining 80% need an OPDB token or IPDB permission.
   - Modern games: need IGDB keys (Twitch).
   - Sealed products: check TCGplayer's image terms first.
   - Member stock photos can fill gaps once there is a backend.
5. **Legal review before public display:**
   - Card art (Wizards of the Coast, The Pokémon Company). Wizards' Fan Content Policy requires fan content to be free.
   - Scryfall's display rules.
   - Box art and flyers (publishers).
   - Commons credits must show with car and phone photos (`pnCredit` is built for phones).
6. **Vendor link** for Pokémon and Magic is built and off. It's an option instead of hosting the card scans ourselves.
