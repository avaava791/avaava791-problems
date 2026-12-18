import subprocess, random
from lib import isprime
def anneal(V,E,labels,compat,cls_v,cls_l,iters=50_000_000,seed=0,timeout=300):
    V=list(V); labels=list(labels); N=len(V); idx={v:i for i,v in enumerate(V)}
    # initial assignment respecting classes
    pool={}
    for l in labels: pool.setdefault(cls_l(l),[]).append(l)
    for k in pool: random.Random(seed).shuffle(pool[k])
    lab=[]
    for v in V: lab.append(pool[cls_v(v)].pop())
    li={l:i for i,l in enumerate(labels)}
    out=[f"{N} {len(E)}"]+[f"{idx[a]} {idx[b]}" for a,b in E]
    out.append(' '.join(str(cls_v(v)) for v in V)); out.append(' '.join(str(li[l]) for l in lab))
    for a in labels: out.append(' '.join('1' if (a!=b and compat(a,b)) else '0' for b in labels))
    try: r=subprocess.run(['/root/npA/anneal',str(iters),str(seed)],input='\n'.join(out),capture_output=True,text=True,timeout=timeout).stdout.split()
    except subprocess.TimeoutExpired: return None,None
    cost=int(r[0])
    if cost==0:
        f={V[i]:labels[int(r[1+i])] for i in range(N)}
        for a,b in E: assert compat(f[a],f[b])
        return 0,f
    return cost,None
