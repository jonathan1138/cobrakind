# Phones market: data and photos

## Catalogue (`data/phones.json`)

`tools/art/build_phones.py` builds the catalogue. It reads the listing from
github.com/ilyasozkurt/mobilephone-brands-and-models (`devices.json` and `brands.json`). That listing was mined from
GSMArena in September 2021 and the repository is GPL-3.0. Only facts are used: name, brand, year, size, storage and
colours. No pictures and no text come from it.

What the script does:

- Leaves out tablets, watches and cancelled phones.
- Sorts each phone into a type: touch, bar, flip, qwerty, slider, fold, flipfold or brick.
- Adds the phones in `added.json`: phones from late 2021 to 2026, and early classics such as the DynaTAC, MicroTAC and
  IBM Simon. These rows are flagged 1 ("Added by Cobra Kind").

```
git clone --depth 1 https://github.com/ilyasozkurt/mobilephone-brands-and-models /tmp/mb
PHSRC=/tmp/mb python3 tools/art/build_phones.py data/phones.json
```

Row: `[id, name, brand#, year, type, screen×10, os#, storage GB list, colours, height, width, thickness×10, grams, flags]`.

Before launch, check the source's licence. The listing is GPL and was scraped from GSMArena, so do one of these:

- get legal advice on using facts only;
- rebuild the listing from another source;
- or enter the phones by hand.

## Real photos (`data/art/phones.json`, `data/art/phones-manifest.csv`)

`tools/art/phone_commons.py` looks up each phone's Wikipedia article. It keeps the article's lead image only when the
image is on Wikimedia Commons under a free licence (CC0, public domain, CC BY or CC BY-SA) and is not an SVG. Each kept
photo has its author, licence and file page, and the app shows that credit under the phone's name.

If the photo is of the phone's series and not that exact model, the match is marked 's' and shows as "Check match" in
Admin → Market images → Phones.

```
cd <work folder>   # PHWORK, default /home/claude/work/phones; state.json keeps progress
PHMAX=400 python3 tools/art/phone_commons.py match info out   # famous phones first; drop PHMAX to do all
python3 tools/art/phone_commons.py dl 200 out                 # download 640px webp to $PHWORK/img/<id>.webp
```

Wikipedia and Commons throttle this, so the script waits between requests and backs off on 429.

Upload the pictures to `<CK_IMG.base>/phones/<id>.webp`. The app shows the real photo only when real photos are
selected for Phones and that address is set.
