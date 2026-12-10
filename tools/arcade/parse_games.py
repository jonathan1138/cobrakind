# Parse GAME()/GAMEL() driver macros from MAME source: year, set name, parent, monitor rotation, company, title, flags.
import os,re,json,sys
root=sys.argv[1]
out={}
pat=re.compile(r'^\s*(GAMEL?)\s*\((.*)\)\s*;?\s*$')
def split(s):
    a=[];cur='';q=False;dep=0;i=0
    while i<len(s):
        c=s[i]
        if q:
            cur+=c
            if c=='\\' and i+1<len(s): cur+=s[i+1];i+=1
            elif c=='"': q=False
        elif c=='"': q=True;cur+=c
        elif c=='(': dep+=1;cur+=c
        elif c==')': dep-=1;cur+=c
        elif c==',' and dep==0: a.append(cur.strip());cur=''
        else: cur+=c
        i+=1
    a.append(cur.strip());return a
def unq(x):
    x=x.strip()
    # concatenated literals "a" "b"
    parts=re.findall(r'"((?:[^"\\]|\\.)*)"',x)
    return ''.join(parts).replace('\\"','"').replace('\\\\','\\') if parts else x
for dp,_,fs in os.walk(root):
    for f in fs:
        if not f.endswith('.cpp'):continue
        p=os.path.join(dp,f)
        for line in open(p,encoding='utf-8',errors='replace'):
            line=re.sub(r'/\*.*?\*/','',line);line=re.sub(r'//.*$','',line)
            m=pat.match(line)
            if not m:continue
            a=split(m.group(2))
            if len(a)<11:continue
            yr,name,parent=a[0],a[1],a[2]
            out[name]={'y':yr,'p':parent if parent!='0' else '','rot':a[7],'co':unq(a[8]),'t':unq(a[9]),'fl':a[10],'src':os.path.relpath(p,root)}
json.dump(out,open(sys.argv[2],'w'))
print(len(out))
