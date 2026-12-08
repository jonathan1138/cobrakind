# Sources JD needs to sort out (Dec 8, 2026)

Re-tested after JD allowed the domains. These still can't be used from the workspace:

| Source | What it would fix | Why it's blocked | What JD needs to do |
|---|---|---|---|
| hobbyDB (hobbydb.com, images.hobbydb.com) | Funko photos and every Funko release since Jan 2021 | Cloudflare bot check on every page (we don't get around those) | Ask hobbyDB for a data/API licence (they sell one) |
| Funko wiki (funko.fandom.com, static.wikia.nocookie.net) | Funko box numbers and photos | Cloudflare bot check | Nothing workable; hobbyDB or Funko licence instead |
| funko.com | Current Funko products and photos (28,717 products in its site map) | Reachable, but copying its catalogue and photos at scale needs Funko's permission; its terms page wouldn't load to check | Read funko.com's terms or ask Funko; tell Claude to go ahead only if allowed |
| IPDB (www.ipdb.org) | Pinball data and photos | Cloudflare bot check | Ask IPDB for permission/export, or rely on OPDB |
| OPDB (opdb.org) | Pinball data, IPDB ids, machine photos | Every useful API call needs an API token | Make a free OPDB account, create an API token, add it safely (not in chat) |
| IGDB (api.igdb.com, images.igdb.com) | Xbox One/Series and Switch games since mid 2026 (about 147 missing), box art for the 7,226 modern games still without | Needs a Twitch developer app (client id + secret); images.igdb.com also still blocked | Create a Twitch developer app, allow images.igdb.com, add the keys safely |
| TheGamesDB API (api.thegamesdb.net) | Publisher and developer names, faster updates | Needs a free API key | Optional: request a key. The public database file already gave 12,026 box art images |
| TCGdex API (api.tcgdex.net) | Pokémon after the old list closes (Mar 2027) | Answered 503 today | Nothing yet; the GitHub copy works meanwhile |
| Card backs (backs.scryfall.io; a Pokémon back image) | The one shared back of every Magic card and every Pokémon card | backs.scryfall.io isn't allowed yet; Wikipedia's file API is rate-limiting this workspace | Allow backs.scryfall.io, or upload a photo of each card back |
| Public display of card images | Showing the stored Magic and Pokémon images in the app | Wizards' Fan Content Policy says fan content must be free; The Pokémon Company licenses its images | Lawyer review before launch; keep the per-source off switch |
