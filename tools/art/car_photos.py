"""Download the car photos listed in data/art/cars-manifest.csv and save them as WebP, ready to upload.

Run this on your own computer or on the DigitalOcean server. The Claude workspace shares an address that Wikimedia
rate-limits hard (about one image a minute there), so the download was not finished there.

    pip install pillow
    python3 tools/art/car_photos.py                 # writes out/cars/<slug>.webp
    python3 tools/art/car_photos.py --out /var/www/img

Then upload the cars/ folder next to games/, pinball/, pokemon/ and mtg/ (the app reads <CK_IMG.base>/cars/<slug>.webp).
It is polite (about one request a second, longer after a "too many requests"), and it skips files it already has, so
it can be stopped and started again.

Every photo is from Wikimedia Commons under a free licence (CC0, public domain, CC BY or CC BY-SA). The app shows
each photo's credit (author, licence, link to the file page) on the car's page; data/art/cars.json holds them.
"""
import csv, io, os, sys, time, urllib.request, urllib.error
from PIL import Image

UA = 'CobraKindCatalog/0.1 (collectibles marketplace prototype; credits kept per image; github.com/jonathan1138)'
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
out = 'out'
if '--out' in sys.argv:
    out = sys.argv[sys.argv.index('--out') + 1]
os.makedirs(os.path.join(out, 'cars'), exist_ok=True)

rows = list(csv.DictReader(open(os.path.join(ROOT, 'data/art/cars-manifest.csv'), newline='', encoding='utf-8')))
gap, done, failed = 1.0, 0, []
for n, r in enumerate(rows):
    dst = os.path.join(out, r['upload_path'])
    if os.path.exists(dst):
        continue
    data = None
    for attempt in range(6):
        try:
            data = urllib.request.urlopen(urllib.request.Request(r['image_url'], headers={'User-Agent': UA}), timeout=60).read()
            break
        except urllib.error.HTTPError as e:
            if e.code == 429:
                gap = min(10, gap + 1)
                time.sleep(20 * (attempt + 1))
                continue
            break
        except Exception:
            time.sleep(5)
    if data:
        try:
            im = Image.open(io.BytesIO(data)).convert('RGB')
            im.thumbnail((640, 640))
            im.save(dst, 'WEBP', quality=80, method=5)
            done += 1
        except Exception:
            failed.append(r['slug'])
    else:
        failed.append(r['slug'])
    if n % 50 == 0:
        print(f'{n}/{len(rows)}  saved {done}  failed {len(failed)}', flush=True)
    time.sleep(gap)
print(f'done: saved {done}, failed {len(failed)}', ', '.join(failed[:20]))
