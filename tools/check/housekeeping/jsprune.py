import json,subprocess,re,sys
p='/home/claude/cobrakind/index.html';total=0;names=[]
for it in range(10):
    out=subprocess.run(['node','/home/claude/vr/jsdead.js',p],capture_output=True,text=True).stdout
    D=json.load(open('/tmp/jsdead.json'));off=D['off'];dead=D['dead']
    if not dead:break
    s=open(p).read()
    # drop nested ranges inside other dead ranges, remove from the end
    dead.sort(key=lambda d:d['a'])
    keep=[];end=-1
    for d in dead:
        if d['a']>=end:keep.append(d);end=d['b']
    for d in sorted(keep,key=lambda d:-d['a']):
        a=off+d['a'];b=off+d['b']
        # a comment right above that only describes this declaration goes too
        pre=s[:a];m=re.search(r'\n[ \t]*/\*(?:(?!\*/)[\s\S])*\*/[ \t]*\n[ \t]*$',pre)
        if m and len(m.group(0))<600 and d['name'] in m.group(0):a=m.start()+1
        if b<len(s) and s[b]==';':b+=1
        if b<len(s) and s[b]=='\n' and (a==0 or s[a-1]=='\n'):b+=1
        total+=b-a;names.append(d['name']);s=s[:a]+s[b:]
    open(p,'w').write(s)
print('removed',len(names),'declarations,',total,'bytes:',', '.join(names))
