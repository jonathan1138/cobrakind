# Dec 19 audit: rows of buttons (same line, close together) with mixed heights / type / weights / shapes; cut-off labels; small taps
import json,collections
D=json.load(open('/tmp/aud/aud.json'))
def fnum(s):
    try:return float(s.replace('px',''))
    except:return 0
rep={}
for page,r in D.items():
    B=[b for b in r['B'] if b['h']<90]
    B.sort(key=lambda b:(b['y']+b['h']/2,b['x']))
    rows=[];
    for b in B:
        cy=b['y']+b['h']/2
        for row in rows:
            ry=row[0]['y']+row[0]['h']/2
            if abs(cy-ry)<=8 and any(abs(b['x']-(o['x']+o['w']))<60 or abs(o['x']-(b['x']+b['w']))<60 for o in row):row.append(b);break
        else:rows.append([b])
    flags=[]
    for row in rows:
        if len(row)<2:continue
        hs=[b['h'] for b in row];fs=[fnum(b['lfs']) for b in row];fw=[b['fw'] for b in row];rad=[fnum(b['rad']) for b in row]
        issues=[]
        if max(hs)-min(hs)>3:issues.append(f"heights {min(hs)}-{max(hs)}")
        if max(fs)-min(fs)>=1:issues.append(f"type {min(fs):g}-{max(fs):g}px")
        if len(set(fw))>1:issues.append(f"weights {'/'.join(sorted(set(fw)))}")
        if max(rad)-min(rad)>6 and min(hs)>24:issues.append(f"shapes radius {min(rad):g}-{max(rad):g}")
        if issues:flags.append(('row',issues,[(b['t'][:22],b['h'],b['lfs'],b['fw']) for b in row],min(b['y'] for b in row),min(b['x'] for b in row),max(b['x']+b['w'] for b in row),max(b['y']+b['h'] for b in row)))
    for b in B:
        if b['cut'] and b['t']:flags.append(('cut',['label cut off'],[(b['t'][:30],b['w'],b['lfs'])],b['y'],b['x'],b['x']+b['w'],b['y']+b['h']))
        if page.startswith('phone') and b['h']<28 and b['w']<200 and b['t']:flags.append(('small',[f"tap target {b['w']}x{b['h']}"],[(b['t'][:22],)],b['y'],b['x'],b['x']+b['w'],b['y']+b['h']))
    # page-wide: distinct button heights among standalone action buttons (pill-like, h 28-48)
    hs=collections.Counter(b['h'] for b in B if 28<=b['h']<=48)
    rep[page]={'flags':flags,'heights':hs.most_common(6),'types':collections.Counter(b['lfs'] for b in B if 28<=b['h']<=48).most_common(6)}
json.dump(rep,open('/tmp/aud/rep.json','w'),default=list)
for page,v in rep.items():
    fl=v['flags'];rows=[f for f in fl if f[0]=='row'];cut=[f for f in fl if f[0]=='cut'];sm=[f for f in fl if f[0]=='small']
    print(f"== {page}: {len(rows)} mixed rows, {len(cut)} cut labels, {len(sm)} small taps | heights {v['heights']} | type {v['types']}")
    for f in rows[:8]:print('   ROW',f[1],f[2][:5])
    for f in cut[:4]:print('   CUT',f[2])
    for f in sm[:4]:print('   SMALL',f[1],f[2])
