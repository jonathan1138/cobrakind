import re,json,glob,unicodedata
def clean(c):
    c=re.sub(r'<ref[^>]*/>','',c);c=re.sub(r'<ref[^>]*>.*?</ref>','',c,flags=re.S);c=re.sub(r'\{\{[^{}]*\}\}','',c);c=re.sub(r'\{\{[^{}]*\}\}','',c)
    c=re.sub(r'\[\[(?:[^|\]]*\|)?([^\]]*)\]\]',r'\1',c);c=re.sub(r"''+",'',c);c=re.sub(r'<br\s*/?>',' / ',c);c=re.sub(r'<[^>]+>','',c)
    if '|' in c and 'style=' in c:c=c.split('|',1)[1]
    return c.strip()
rows=[]
for f in glob.glob('*.wiki'):
    t=open(f).read()
    for tb in re.findall(r'\{\|.*?\n\|\}',t,flags=re.S):
        hdr=[clean(h) for h in re.findall(r'^!(?:[^|\n]*\|)?([^\n]*)$',tb,flags=re.M)]
        for blk in tb.split('\n|-')[1:]:
            cells=[]
            for line in blk.strip().split('\n'):
                if line.startswith('|') and not line.startswith('|}'):
                    for c in re.split(r'\|\|',line[1:]):cells.append(c)
                elif cells: cells[-1]+='\n'+line
            if len(cells)<4:continue
            C=[clean(c) for c in cells]
            d=dict(zip(hdr,C))
            if not d.get('Title'):continue
            rows.append({'t':d.get('Title'),'alt':d.get('Alternate Title(s)',''),'y':d.get('Year',''),'m':d.get('Manufacturer',''),'g':d.get('Genre(s)','')})
json.dump(rows,open('wiki.json','w'),indent=0)
print(len(rows));print(rows[:3])
