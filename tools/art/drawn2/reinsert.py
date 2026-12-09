import re,subprocess
subprocess.run(['python3','/home/claude/work/drawn2/mkapp.py'],check=True,cwd='/home/claude/work/drawn2')
p='/home/claude/cobrakind/index.html';s=open(p).read();app=open('/home/claude/work/drawn2/app_d2.js').read()
a=s.index("/* DRAWN v2 (Dec 9): the item's own box");b=s.index("function gbox2(g,p,i,pal){")
s=s[:a]+app+s[b:];open(p,'w').write(s)
open('/tmp/big.js','w').write(max(re.findall(r'<script>(.*?)</script>',s,re.S),key=len))
print('reinserted')
