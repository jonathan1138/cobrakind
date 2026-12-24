"""Write tools/theme/standard.css into index.html just before the FONT GUARD block (between the CK-STANDARD markers)."""
import re
s=open('index.html').read();a=s.index('<style>')+7;b=s.index('</style>',a);css=s[a:b]
css=re.sub(r'\n?/\*CK-STANDARD\*/[\s\S]*?/\*/CK-STANDARD\*/\n?','',css)
std=open('tools/theme/standard.css').read()
blk='/*CK-STANDARD*/\n'+std+'/*/CK-STANDARD*/\n'
k=css.find('/* ===== FONT GUARD')   # the FONT GUARD stays the last rules of the sheet
css=css[:k]+blk+css[k:] if k>=0 else css.rstrip('\n')+'\n'+blk
open('index.html','w').write(s[:a]+css+s[b:]);print('standard',len(std))
