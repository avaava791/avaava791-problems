import sys, time, random
from sympy import isprime, prime, primerange
sys.setrecursionlimit(10000)
def ham(vs, adj, tl=5):
    n=len(vs); start=min(vs,key=lambda v:len(adj[v]))
    T=time.time()
    while time.time()-T<tl:
        used={start}; path=[start]; t0=time.time(); nodes=[0]
        def dfs():
            nodes[0]+=1
            if nodes[0]%2000==0 and time.time()-t0>1: raise TimeoutError
            if len(path)==n: return path[0] in adj[path[-1]]
            last=path[-1]
            c=[v for v in adj[last] if v not in used]
            c.sort(key=lambda v:(sum(1 for w in adj[v] if w not in used),random.random()))
            for v in c:
                used.add(v); path.append(v)
                if dfs(): return True
                used.discard(v); path.pop()
            return False
        try:
            return dfs()
        except TimeoutError:
            continue
    return None
out=[]
for n in range(3,61):
    vs=list(primerange(3,prime(n+1)+1))[:n]
    adj={p:set(q for q in vs if q!=p and isprime((p+q)//2)) for p in vs}
    if any(len(adj[v])<2 for v in vs): out.append((n,'deg')); continue
    r=ham(vs,adj)
    out.append((n,r))
print([o for o in out if o[1] is not True])
print("max n",out[-1])
