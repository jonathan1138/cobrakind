import json,os,sys,urllib.request,urllib.parse
key=sys.argv[1];d=json.load(open(f'/home/claude/cobrakind/data/p/{key}.json'));repo=d['repo']
B=f'https://raw.githubusercontent.com/libretro-thumbnails/{repo}/master/Named_Boxarts/'
n=0
for g in d['games']:
    p=f"box_{key}/{g['i']}.png"
    if not os.path.exists(p):continue
    for _ in range(3):
        b=open(p,'rb').read()
        if b[:4]==b'\x89PNG':break
        tgt=b.decode().strip()
        open(p,'wb').write(urllib.request.urlopen(B+urllib.parse.quote(tgt),timeout=60).read());n+=1
print('resolved links',n)
