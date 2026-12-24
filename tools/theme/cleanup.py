"""Drop rules left with no declarations (and @media blocks left empty) after the revamp passes."""
import re,sys
sys.path.insert(0,'tools/theme');import csstree as T
s,a,b=T.load();t=T.parse(s[a:b]);n=0
def pr(nodes):
    global n
    out=[]
    for x in nodes:
        if x['t']=='rule' and not re.sub(r'/\*[\s\S]*?\*/','',x['body']).strip(' ;\n\t'):n+=1;continue
        if x['t']=='at':
            x['kids']=pr(x['kids'])
            if not any(k['t']!='raw' or k['txt'].strip() for k in x['kids']):n+=1;continue
        out.append(x)
    return out
t=pr(t);c=T.ser(t);open('index.html','w').write(s[:a]+c+s[b:]);print('empty removed',n,'css',b-a,'->',len(c))
