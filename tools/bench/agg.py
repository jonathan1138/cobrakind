import json,sys,collections
p=json.load(open(sys.argv[1]))
N={n['id']:n for n in p['nodes']}
par={}
for n in p['nodes']:
  for c in n.get('children',[]):par[c]=n['id']
dt=collections.Counter()
for sid,d in zip(p['samples'],p['timeDeltas']):dt[sid]+=d
self_=collections.Counter();tot=collections.Counter()
def key(n):cf=n['callFrame'];return f"{cf['functionName'] or '(anon)'}:{cf['lineNumber']}"
for sid,t in dt.items():
  n=N[sid];self_[key(n)]+=t
  seen=set();x=sid
  while x is not None:
    k=key(N[x])
    if k not in seen:tot[k]+=t;seen.add(k)
    x=par.get(x)
T=sum(dt.values())/1000
print('total ms',round(T))
print('--self');[print(round(v/1000),k) for k,v in self_.most_common(22)]
print('--total');[print(round(v/1000),k) for k,v in tot.most_common(45)]
