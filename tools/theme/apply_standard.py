"""Write tools/theme/standard.css into index.html, between the CK-STANDARD markers, just before the FONT GUARD block.

Two things are done on the way, so the source stays short and the page stays fast:
- `Z40` in the source is a weight: it becomes `#zz` 40 times. No element has that id, so it matches nothing; it only decides which of two
  rules wins (`html body #app .card:is(Z40,div)`). A new rule that must win takes the highest Z in the file, or a higher one.
- a rule that ends in a list, like `:is(.a,.b):is(Z40,div)`, is written once per item (tools/perf/cssbucket.py). As a list the browser tests
  it on every element of the page; one by one it looks only at elements with that class. What it matches and its weight stay the same."""
import re,sys
sys.path.insert(0,'tools/perf')
from cssbucket import walk
P='index.html';MARK=('/*CK-STANDARD*/','/*/CK-STANDARD*/')
s=open(P).read();a=s.index('<style>')+7;b=s.index('</style>',a);css=s[a:b]
css=re.sub(r'\n?'+re.escape(MARK[0])+r'[\s\S]*?'+re.escape(MARK[1])+r'\n?','',css)
src=open('tools/theme/standard.css').read()
std=walk(re.sub(r'\bZ(\d+)\b',lambda m:'#zz'*int(m[1]),src))
k=css.index('/* ===== FONT GUARD')   # the FONT GUARD stays the last rules of the sheet
open(P,'w').write(s[:a]+css[:k]+MARK[0]+'\n'+std+MARK[1]+'\n'+css[k:]+s[b:]);print('standard',len(src),'->',len(std))
