#!/usr/bin/env python3
"""
CobraKind - one photo for each US coin series and US Mint bullion coin, onto the image CDN (one command).

For each series it looks up the chosen picture on Wikipedia / Wikimedia Commons (or, if that file is gone, the series
article's main picture), keeps it only if its licence is public domain or Creative Commons (never "fair use"),
makes the two copies the app expects (longest side 600 px, and a small copy 360 x 420), uploads them with rclone to
cobrakind-img/coins/, and writes  ~/Desktop/CobraKind/coin_photos.json  with each photo's author and licence.

Run (Pillow and rclone are already set up from the earlier scripts):

    python3 ~/Desktop/CobraKind/coin_photos.py

About 60 pictures, 2 to 5 minutes. It can be run again: pictures already made are skipped.
When it finishes, attach  coin_photos.json  in the chat (it's small) so the app can show the credits.
"""
import json, os, io, re, sys, time, subprocess, urllib.request, urllib.parse, urllib.error
try:
    from PIL import Image
except ImportError:
    sys.exit('Pillow is missing. Run:  pip3 install --user pillow   and then run this again.')

UA = 'CobraKindCatalog/0.1 (collectibles marketplace prototype; github.com/jonathan1138)'
API = 'https://en.wikipedia.org/w/api.php'
BASE = os.path.expanduser('~/Desktop/CobraKind')
WORK = os.path.join(BASE, 'coin_up')
OUTJ = os.path.join(BASE, 'coin_photos.json')
for d in ('coins', 'thumbs/coins'):
    os.makedirs(os.path.join(WORK, d), exist_ok=True)

# key (the app's series id: name--metal) -> (file names to try in order, article whose main picture is the fallback)
PICK = {
 'flowing-hair-large-cent--copper': (['NNC-US-1793-1C-Flowing Hair Cent (chain).jpg'], 'Flowing Hair cent'),
 'liberty-cap-large-cent--copper': (["1794 1C 'Venus Marina' (S-32) (obv).jpg"], 'Liberty Cap cent'),
 'draped-bust-large-cent--copper': (['1797 cent obv.jpg'], 'Draped Bust cent'),
 'classic-head-large-cent--copper': (['1811 cent obv.jpg'], 'Classic Head cent'),
 'coronet-matron-head-large-cent--copper': (['1819 cent obv.jpg'], 'Large cent'),
 'braided-hair-large-cent--copper': (['1853 Large cent.png'], 'Large cent'),
 'flying-eagle-cent--copper-nickel': (['NNC-US-1858-1C-Flying Eagle Cent.jpg'], 'Flying Eagle cent'),
 'indian-head-cent--copper-nickel': (['NNC-US-1859-1C-Indian Head Cent (wreath).jpg'], 'Indian Head cent'),
 'indian-head-cent--bronze': (['1877 1C Proof Red and Brown (obv).jpg', 'NNC-US-1860-1C-Indian Head Cent (wreath & shield).jpg'], 'Indian Head cent'),
 'lincoln-wheat-cent--bronze': (['1909-S VDB Lincoln cent obverse.jpg', 'Wheatback2014.png'], 'Lincoln cent'),
 'lincoln-memorial-cent--bronze': (['United States penny, obverse, 2002.png'], 'Lincoln cent'),
 'lincoln-bicentennial-cent--copper-plated-zinc': (['United States penny, obverse, 2002.png'], 'Lincoln cent'),
 'lincoln-shield-cent--copper-plated-zinc': (['United States penny, obverse, 2002.png'], 'Lincoln cent'),
 'shield-nickel--copper-nickel': (['Shield nickel obverse by Howard Spindel.png'], 'Shield nickel'),
 'liberty-head-v-nickel--copper-nickel': (['NNC-US-1883-5C-Liberty Nickel (no cents).jpg'], 'Liberty Head nickel'),
 'buffalo-nickel--copper-nickel': (['Buffalo nickel obverse.png'], 'Buffalo nickel'),
 'jefferson-nickel--copper-nickel': (['US Nickel Obverse.jpeg', 'Jefferson-Nickel-Unc-Obv.jpg'], 'Jefferson nickel'),
 'roosevelt-dime--silver': (['1996-S dime obverse.jpg'], 'Roosevelt dime'),
 'roosevelt-dime--copper-nickel-clad': (['1996-S dime obverse.jpg'], 'Roosevelt dime'),
 'draped-bust-quarter--silver': ([], 'Draped Bust quarter'),
 'capped-bust-quarter--silver': ([], 'Capped Bust quarter'),
 'seated-liberty-quarter--silver': (['Seated Liberty Quarter with Arrows and Rays.jpg'], 'Seated Liberty quarter'),
 'barber-quarter--silver': (['1914 Barber Quarter NGC AU58 Obverse.png', '1903 proof Barber quarter obverse.jpg'], 'Barber quarter'),
 'standing-liberty-quarter--silver': (['1916 Standing Liberty quarter obverse 1.png', 'Standing Liberty Quarter Type1 1917S Obverse.png'], 'Standing Liberty quarter'),
 'washington-quarter--silver': (['98 quarter obverse.png'], 'Washington quarter'),
 'washington-quarter--copper-nickel-clad': (['98 quarter obverse.png'], 'Washington quarter'),
 'washington-quarter-bicentennial--copper-nickel-clad': (['1976 Bicentennial Quarter Rev.png'], 'Washington quarter'),
 'dc-and-us-territories-quarter--copper-nickel-clad': (['2009 DC Proof.png'], 'District of Columbia and United States Territories quarters'),
 'america-the-beautiful-quarter--copper-nickel-clad': (['America the Beautiful quarter obverse (Philadeplhia).jpg', '2010-AZ Unc.jpg'], 'America the Beautiful quarters'),
 'standing-liberty-quarter-gold-centennial--gold': (['1916 Standing Liberty quarter obverse 1.png'], 'Standing Liberty quarter'),
 'washington-crossing-the-delaware-quarter--copper-nickel-clad': (['United States Quarter Reverse 2021.jpg'], 'Washington quarter'),
 'american-women-quarter--copper-nickel-clad': (['2022 Washington quarter obverse.jpeg', 'American Women quarter 2022 Maya Angelou.jpeg'], 'American Women quarters'),
 'flowing-hair-half-dollar--silver': ([], 'Flowing Hair half dollar'),
 'draped-bust-half-dollar--silver': ([], 'Draped Bust half dollar'),
 'capped-bust-half-dollar--silver': ([], 'Capped Bust half dollar'),
 'seated-liberty-half-dollar--silver': ([], 'Seated Liberty half dollar'),
 'barber-half-dollar--silver': (['1913-D Barber half obverse.jpg'], 'Barber half dollar'),
 'walking-liberty-half-dollar--silver': (['Walking Liberty Half Dollar 1945D Obverse.png'], 'Walking Liberty half dollar'),
 'franklin-half-dollar--silver': (['Franklin Half 1963 D Obverse.png'], 'Franklin half dollar'),
 'kennedy-half-dollar--silver': (['US Half Dollar Obverse 2015.png'], 'Kennedy half dollar'),
 'kennedy-half-dollar--40-silver': (['US Half Dollar Obverse 2015.png'], 'Kennedy half dollar'),
 'kennedy-half-dollar--copper-nickel-clad': (['US Half Dollar Obverse 2015.png'], 'Kennedy half dollar'),
 'morgan-dollar--silver': (['1879S Morgan Dollar NGC MS67plus Obverse.png'], 'Morgan dollar'),
 'peace-dollar--silver': (['NNC-US-1921-1$-Peace dollar.jpg'], 'Peace dollar'),
 'eisenhower-dollar--copper-nickel-clad': (['1974S Eisenhower Obverse.jpg'], 'Eisenhower dollar'),
 'eisenhower-dollar--40-silver': (['1974S Eisenhower Obverse.jpg'], 'Eisenhower dollar'),
 'sacagawea-dollar--manganese-brass': (['Sacagawea dollar obverse.png'], 'Sacagawea dollar'),
 'presidential-dollar--manganese-brass': (['George Washington Presidential $1 Coin obverse.png'], 'Presidential dollar coin'),
 'gold-dollar--gold': (['NNC-US-1849-G$1-Liberty head (Ty1).jpg'], 'Gold dollar'),
 'indian-head-eagle-10--gold': (['NNC-US-1907-G$10-Indian Head (no motto).jpg'], 'Indian Head eagle'),
 # US Mint bullion (other mints' designs are copyrighted, so those stay drawn)
 'bullion--american-silver-eagle': (['2022-american-eagle-silver-one-ounce-bullion-coin-obverse.png', 'Liberty $1 Obverse.png'], 'American Silver Eagle'),
 'bullion--american-gold-eagle': (['Liberty $50 Obverse.png'], 'American Gold Eagle'),
 'bullion--american-gold-buffalo': (['Buffalo $50 Obverse.png'], 'American Buffalo (coin)'),
 'bullion--american-platinum-eagle': (['Platinum Obverse.png'], 'American Platinum Eagle'),
 'bullion--american-palladium-eagle': (['2017 $25 Palladium obverse.jpg'], 'American Palladium Eagle'),
 'bullion--america-the-beautiful-5-oz-silver': (['5oz America the Beautiful Bullion (comparison).jpg'], 'America the Beautiful silver bullion coins'),
}
RCLONE = ['rclone', 'copy', WORK, 'ck:cobrakind-img', '--include', '*.webp', '--s3-acl', 'public-read',
          '--header-upload', 'Cache-Control: public, max-age=31536000, immutable', '--transfers', '16', '--checkers', '16']


def get(url, tries=6):
    gap = 3
    for _ in range(tries):
        try:
            return urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': UA}), timeout=60).read()
        except urllib.error.HTTPError as e:
            if e.code in (429, 503):
                print('   (busy - waiting)', flush=True); time.sleep(gap * 5); gap = min(gap * 2, 60); continue
            if e.code == 404: return None
            time.sleep(gap)
        except Exception:
            time.sleep(gap)
    return None


def api(**q):
    q.update(format='json', formatversion='2')
    raw = get(API + '?' + urllib.parse.urlencode(q)); time.sleep(1)
    return json.loads(raw) if raw else {}


def text(v):
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', str(v or ''))).strip()


def info(fname):
    J = api(action='query', titles='File:' + fname, prop='imageinfo', iiprop='url|extmetadata', iiurlwidth='900', redirects='1')
    for p in J.get('query', {}).get('pages', []):
        ii = (p.get('imageinfo') or [None])[0]
        if not ii: continue
        md = ii.get('extmetadata', {}); lic = text(md.get('LicenseShortName', {}).get('value'))
        free = not re.search(r'(?i)fair use|non-free', lic) and re.search(r'(?i)public domain|^pd|cc0|cc[ -]by', lic)
        return {'file': p['title'][5:], 'url': ii.get('thumburl') or ii['url'], 'page': ii.get('descriptionurl'),
                'author': text(md.get('Artist', {}).get('value'))[:120], 'licence': lic, 'free': bool(free)}
    return None


def lead(article):
    J = api(action='query', titles=article, prop='pageimages', piprop='name', redirects='1')
    for p in J.get('query', {}).get('pages', []):
        if p.get('pageimage'): return p['pageimage'].replace('_', ' ')
    return None


done = json.load(open(OUTJ)) if os.path.exists(OUTJ) else {}
for k, (files, article) in PICK.items():
    if k in done and os.path.exists(os.path.join(WORK, 'coins', k + '.webp')):
        continue
    got = None
    for f in files + ([lead(article)] if article else []):
        if not f: continue
        x = info(f)
        if x and x['free']: got = x; break
        if x: print(f'   skip {f}: licence "{x["licence"]}"')
    if not got:
        print('  no free picture for', k); continue
    b = get(got['url'])
    if not b:
        print('  download failed for', k); continue
    im = Image.open(io.BytesIO(b)); im.load()
    if im.mode in ('RGBA', 'LA', 'P'):
        im = im.convert('RGBA'); bg = Image.new('RGB', im.size, (18, 19, 23)); bg.paste(im, mask=im.split()[-1]); im = bg
    else:
        im = im.convert('RGB')
    a = im.copy(); a.thumbnail((600, 600), Image.LANCZOS); a.save(os.path.join(WORK, 'coins', k + '.webp'), 'WEBP', quality=82, method=4)
    t = im.copy(); t.thumbnail((360, 420), Image.LANCZOS); t.save(os.path.join(WORK, 'thumbs', 'coins', k + '.webp'), 'WEBP', quality=76, method=4)
    done[k] = [got['file'], got['author'], got['licence'], got['page']]
    json.dump(done, open(OUTJ, 'w'), indent=0, ensure_ascii=False)
    print(f'  {k}: {got["file"]} ({got["licence"]})', flush=True)

print(f'\n{len(done)} of {len(PICK)} have a photo. Uploading...')
r = subprocess.run(RCLONE)
if r.returncode:
    sys.exit('rclone failed - check the rclone setup, then run this again.')
print('Uploaded. Check one: https://img.cobrakind.com/coins/morgan-dollar--silver.webp')
print(f'Now attach this file in the chat: {OUTJ}')
