import json,os,sys,subprocess,collections,concurrent.futures as cf
M=json.load(open('match.json'))
need=collections.defaultdict(set)
for i,v in M.items():
    if v['f']:need[v['repo']].add('Named_Boxarts/'+v['f']+'.png')
def one(repo):
    d=f'repos/{repo}';L=sorted(need[repo])
    open(f'{d}.need','w').write('\n'.join(L)+'\n')
    r=subprocess.run(['git','-C',d,'-c','core.symlinks=true','checkout','HEAD','--pathspec-from-file='+os.path.abspath(f'{d}.need')],capture_output=True,text=True)
    # follow links: the box-art repo stores some images as links to another file
    T=set()
    for p in L:
        fp=os.path.join(d,p)
        if os.path.islink(fp):T.add('Named_Boxarts/'+os.readlink(fp))
    T-=set(L)
    if T:
        open(f'{d}.need2','w').write('\n'.join(sorted(T))+'\n')
        subprocess.run(['git','-C',d,'-c','core.symlinks=true','checkout','HEAD','--pathspec-from-file='+os.path.abspath(f'{d}.need2')],capture_output=True,text=True)
    ok=sum(1 for p in L if os.path.isfile(os.path.join(d,p)))
    return repo,len(L),ok,r.returncode,r.stderr[-200:]
todo=[r for r in sorted(need,key=lambda r:-len(need[r])) if os.path.isdir(f'repos/{r}/.git')]
with cf.ThreadPoolExecutor(2) as ex:
    for res in ex.map(one,todo):print(*res[:4],res[4].strip()[:120] if res[3] else '')
