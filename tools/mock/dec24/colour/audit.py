exec(open('/tmp/bk/bx.py').read().split('\ntag=')[0])
import io,colorsys,json
from PIL import Image
D='tools/mock/dec24/colour/'
PAGES=['#welcome','#games','#g-nes-46','#baskets','#basket-mystuff','#watchlist','#messages','#search']
FAM=[('red/rose',345,15),('orange',15,38),('gold',38,58),('yellow-green',58,90),('green',90,160),('teal/cyan',160,200),('blue',200,250),('violet/pink',250,345)]
def fam(h):
    for n,a,b in FAM:
        if (a<=h<b) or (a>b and (h>=a or h<b)):return n
def classify(im):
    im=im.convert('RGB').resize((im.width//4,im.height//4));px=list(im.getdata());n=len(px)
    out={'neutral':0};fams={}
    for r,g,b in px:
        h,l,s=colorsys.rgb_to_hls(r/255,g/255,b/255)
        chroma=(max(r,g,b)-min(r,g,b))/255
        if chroma<0.12: out['neutral']+=1
        else:
            f=fam(h*360);fams[f]=fams.get(f,0)+1
    return n,out['neutral'],fams
res={}
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for L in (False,True):
        for ph in (False,True):
            for h in PAGES:
                ctx,pg,errs=page(b,ph,L,SEED+';'+IMG+W)
                if not ph: pg.set_viewport_size({'width':1300,'height':900})
                pg.goto(BASE+h);pg.wait_for_timeout(2800)
                # hide pictures and drawings: they are content, not UI colour
                pg.add_style_tag(content=".hasdrw,.rth,img,canvas,.leaflet-container,svg.hart,.hmart{visibility:hidden!important}")
                pg.wait_for_timeout(200)
                im=Image.open(io.BytesIO(pg.screenshot(full_page=False)))
                n,neu,fams=classify(im)
                res[f"{'light' if L else 'dark'}|{'phone' if ph else 'desk'}|{h}"]={'neutral':round(100*neu/n,1),'fams':{k:round(100*v/n,2) for k,v in sorted(fams.items(),key=lambda x:-x[1])}}
                if h in('#games','#baskets','#basket-mystuff') and not ph: im.save(D+f"{'l' if L else 'd'}_{h[1:]}.png")
                ctx.close()
json.dump(res,open(D+'audit.json','w'),indent=1)
for k,v in res.items():
    tot=sum(v['fams'].values());big=[f for f,p in v['fams'].items() if p>=0.5]
    print('%-34s neutral %5.1f%%  colour %5.1f%%  families>=0.5%%: %d  %s'%(k,v['neutral'],tot,len(big),', '.join(f'{f} {p}' for f,p in list(v['fams'].items())[:5])))
