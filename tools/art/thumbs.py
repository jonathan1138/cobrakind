#!/usr/bin/env python3
"""Make small copies of the hosted pictures for cards and rows, and upload them to the bucket.

Why: every card showed the full-size scan (a Magic card is 488x680, about 1.3 MB of memory once shown), and a market page full
of them ran iPhone Safari out of memory, so the tab reloaded. The app now uses <base>/thumbs/<same path> on cards and rows, and the
full picture only on the item page, listing slides and the photo viewer. It switches a folder over by itself once the folder's
marker file thumbs/<folder>/_ok.webp is in the bucket, which this script uploads last.

Run on the Mac that has the picture zips (Dec 7-10 downloads):

  pip3 install pillow
  python3 thumbs.py --zips ~/Downloads                 # makes ~/cobrakind-thumbs/thumbs/... for mtg, pokemon, pinball
  python3 thumbs.py --zips ~/Downloads --upload        # same, then uploads with the aws command line tool

Options:
  --folders mtg pokemon pinball   which folders (also: games, arcade). Default: mtg pokemon pinball
  --out ~/cobrakind-thumbs        where the small copies go
  --box 360x420                   largest size of a small copy (it keeps its shape and is never made bigger)
  --profile NAME                  aws profile, if you use one for DigitalOcean
  --bucket cobrakind-img  --endpoint https://nyc3.digitaloceanspaces.com

It reads the zips directly (no unzipping), skips pictures it has already made, and can be run again safely.
"""
import argparse, io, os, subprocess, sys, zipfile
from concurrent.futures import ProcessPoolExecutor

try:
    from PIL import Image
except ImportError:
    sys.exit('Pillow is missing: run  pip3 install pillow  and try again.')

KNOWN = ('mtg', 'pokemon', 'pinball', 'games', 'arcade')


def rel_path(name, folders):
    """'Image - Magic cards 1-1/mtg/lea/232.webp' -> 'mtg/lea/232.webp' when mtg is wanted."""
    if not name.lower().endswith('.webp'):
        return None
    parts = name.replace('\\', '/').split('/')
    for i, p in enumerate(parts[:-1]):
        if p in folders:
            return '/'.join(parts[i:])
    return None


def make(job):
    zpath, name, out, box = job
    try:
        with zipfile.ZipFile(zpath) as z:
            data = z.read(name)
        im = Image.open(io.BytesIO(data))
        im.load()
        if im.mode not in ('RGB', 'RGBA'):
            im = im.convert('RGBA' if 'A' in im.getbands() else 'RGB')
        im.thumbnail(box, Image.LANCZOS)          # keeps the shape, never enlarges
        os.makedirs(os.path.dirname(out), exist_ok=True)
        tmp = out + '.part'
        im.save(tmp, 'WEBP', quality=74, method=4)
        os.replace(tmp, out)
        return 1
    except Exception as e:
        return 'failed: %s (%s)' % (name, e)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--zips', default='~/Downloads')
    ap.add_argument('--folders', nargs='+', default=['mtg', 'pokemon', 'pinball'])
    ap.add_argument('--out', default='~/cobrakind-thumbs')
    ap.add_argument('--box', default='360x420')
    ap.add_argument('--upload', action='store_true')
    ap.add_argument('--profile')
    ap.add_argument('--bucket', default='cobrakind-img')
    ap.add_argument('--endpoint', default='https://nyc3.digitaloceanspaces.com')
    ap.add_argument('--workers', type=int, default=max(1, (os.cpu_count() or 2) - 1))
    a = ap.parse_args()

    folders = set(a.folders)
    bad = folders - set(KNOWN)
    if bad:
        sys.exit('Unknown folder(s): %s. Use any of: %s' % (', '.join(sorted(bad)), ', '.join(KNOWN)))
    zdir, out = os.path.expanduser(a.zips), os.path.expanduser(a.out)
    bw, bh = (int(x) for x in a.box.lower().split('x'))

    zips = sorted(os.path.join(r, f) for r, _, fs in os.walk(zdir) for f in fs if f.lower().endswith('.zip'))
    jobs, seen, have = [], set(), 0
    for zp in zips:
        try:
            names = zipfile.ZipFile(zp).namelist()
        except zipfile.BadZipFile:
            continue
        for n in names:
            r = rel_path(n, folders)
            if not r or r in seen:
                continue
            seen.add(r)
            dst = os.path.join(out, 'thumbs', r)
            if os.path.exists(dst):
                have += 1
                continue
            jobs.append((zp, n, dst, (bw, bh)))
    found = {f: sum(1 for r in seen if r.startswith(f + '/')) for f in sorted(folders)}
    print('Pictures found in the zips:', ', '.join('%s %s' % (f, format(c, ',')) for f, c in found.items()))
    missing = [f for f, c in found.items() if not c]
    if missing:
        print('  None found for: %s. Is --zips pointing at the folder with those zips?' % ', '.join(missing))
    print('Already made: %s. To make now: %s' % (format(have, ','), format(len(jobs), ',')))

    done, fails = 0, []
    if jobs:
        with ProcessPoolExecutor(a.workers) as ex:
            for r in ex.map(make, jobs, chunksize=64):
                if r == 1:
                    done += 1
                    if done % 2000 == 0:
                        print('  %s of %s' % (format(done, ','), format(len(jobs), ',')), flush=True)
                else:
                    fails.append(r)
    print('Made %s small copies.' % format(done, ','))
    if fails:
        print('%d failed (first few below); run again to retry them.' % len(fails))
        for f in fails[:5]:
            print('  ' + f)

    # the marker the app looks for; written only for folders that have pictures
    for f, c in found.items():
        if c:
            mk = os.path.join(out, 'thumbs', f, '_ok.webp')
            os.makedirs(os.path.dirname(mk), exist_ok=True)
            Image.new('RGB', (1, 1), (0, 0, 0)).save(mk, 'WEBP')

    base = ['aws'] + (['--profile', a.profile] if a.profile else []) + ['--endpoint-url', a.endpoint, 's3']
    common = ['--acl', 'public-read', '--content-type', 'image/webp', '--cache-control', 'public, max-age=31536000']
    cmds = []
    for f, c in found.items():
        if not c:
            continue
        src = os.path.join(out, 'thumbs', f)
        dst = 's3://%s/thumbs/%s' % (a.bucket, f)
        # pictures first, the marker last, so the app only switches once a folder is complete
        cmds.append(base + ['sync', src, dst, '--exclude', '_ok.webp'] + common)
        cmds.append(base + ['cp', os.path.join(src, '_ok.webp'), dst + '/_ok.webp'] + common)
    if not a.upload:
        print('\nTo upload, run this script again with --upload, or run:')
        for c in cmds:
            print('  ' + ' '.join("'%s'" % x if ' ' in x else x for x in c))
        return
    for c in cmds:
        print('\n$ ' + ' '.join(c[:8]) + ' ...', flush=True)
        if subprocess.call(c) != 0:
            sys.exit('Upload stopped with an error (above). Fix it and run again; finished files are skipped.')
    print('\nUploaded. The app switches cards to the small copies on its own: reload it once.')


if __name__ == '__main__':
    main()
