import random, sys, time, math
from sympy import isprime, primerange, factorint
sys.setrecursionlimit(100000)
def build(n, rel, start=1):
    V=list(range(start,n+1))
    adj={v:set() for v in V}
    for i,a in enumerate(V):
        for b in V[i+1:]:
            if rel(a,b): adj[a].add(b); adj[b].add(a)
    return adj
def posa(adj, cycle=True, tries=200, steps=20000, seed=0):
    """heuristic Hamilton path/cycle via rotation-extension"""
    rnd=random.Random(seed)
    V=list(adj); n=len(V)
    if n==1: return V
    for t in range(tries):
        path=[rnd.choice(V)]; inpath={path[0]}
        for s in range(steps):
            end=path[-1]
            nb=[w for w in adj[end] if w not in inpath]
            if nb:
                w=rnd.choice(nb); path.append(w); inpath.add(w); continue
            if len(path)==n:
                if not cycle or path[0] in adj[end]: return path
            # rotate
            cand=[w for w in adj[end] if w!=path[-2]] if len(path)>1 else []
            if not cand:
                path.reverse(); continue
            w=rnd.choice(cand); i=path.index(w)
            path[i+1:]=path[i+1:][::-1]
            if rnd.random()<0.05: path.reverse()
    return None
def exact(adj, cycle=True, limit=5e6):
    """exhaustive DFS; returns path, None (proved none), or 'TO'"""
    V=sorted(adj,key=lambda v:len(adj[v])); n=len(V)
    cnt=[0]
    starts=[V[0]] if cycle else V
    if not cycle:
        # if deg-1 vertices exist, start there
        d1=[v for v in V if len(adj[v])==1]
        if len(d1)>2: return None
        if d1: starts=d1[:1]
    best=None
    vis=set()
    def dfs(path):
        cnt[0]+=1
        if cnt[0]>limit: raise TimeoutError
        if len(path)==n:
            return (not cycle) or (path[0] in adj[path[-1]])
        u=path[-1]
        nbs=sorted([w for w in adj[u] if w not in vis], key=lambda w: sum(1 for x in adj[w] if x not in vis))
        for w in nbs:
            vis.add(w); path.append(w)
            if dfs(path): return True
            path.pop(); vis.discard(w)
        return False
    try:
        for s in starts:
            vis.clear(); vis.add(s)
            p=[s]
            if dfs(p): return p
        return None
    except TimeoutError:
        return 'TO'
