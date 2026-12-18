import sympy, time, threading, itertools, random
from pysat.solvers import Cadical153
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool
from functools import lru_cache
@lru_cache(maxsize=None)
def isprime(n): return n>1 and sympy.isprime(n)

import multiprocessing as mp
def _w(cl,q):
    s=Cadical153(bootstrap_with=cl); ok=s.solve(); q.put((ok, s.get_model() if ok else None))
def runsat(cl,tl):
    q=mp.Queue(); p=mp.Process(target=_w,args=(cl,q)); p.start()
    try:
        r=q.get(timeout=tl)
    except Exception:
        p.kill(); p.join(); return None,None
    p.join(); return r
def embed(V, E, labels, compat, tl=120, sym=None, bij=None, extra=None):
    """find injective f:V->labels with compat(f(u),f(v)) for uv in E. returns (status, time, f)"""
    V=list(V); labels=list(labels); pool=IDPool(); x=lambda c,v: pool.id((c,v)); cl=[]
    nb={a:set(b for b in labels if b!=a and compat(a,b)) for a in labels}
    deg={v:0 for v in V}
    for a,b in E: deg[a]+=1; deg[b]+=1
    dom={c:[a for a in labels if len(nb[a])>=deg[c]] for c in V}
    for c in V:
        if not dom[c]: return ('UNSAT',0,None)
        cl+=CardEnc.equals([x(c,v) for v in dom[c]],1,vpool=pool,encoding=EncType.seqcounter).clauses
    if bij is None: bij=(len(V)==len(labels))
    for v in labels:
        lits=[x(c,v) for c in V if v in dom[c]]
        if bij:
            if not lits: return ('UNSAT',0,None)
            cl+=CardEnc.equals(lits,1,vpool=pool,encoding=EncType.seqcounter).clauses
        elif len(lits)>1:
            cl+=CardEnc.atmost(lits,1,vpool=pool,encoding=EncType.seqcounter).clauses
    for a,b in E:
        for p,q in ((a,b),(b,a)):
            ds=set(dom[q])
            for v in dom[p]: cl.append([-x(p,v)]+[x(q,w) for w in nb[v] if w in ds])
    if sym: 
        for c,v in sym: cl.append([x(c,v)])
    if extra: cl+=extra(x)
    t=time.time(); ok,model=runsat(cl,tl)
    dt=round(time.time()-t,1)
    if ok is None: return ('TIMEOUT',dt,None)
    if not ok: return ('UNSAT',dt,None)
    m=set(l for l in model if l>0)
    f={c:next(v for v in dom[c] if x(c,v) in m) for c in V}
    for a,b in E: assert compat(f[a],f[b]) and f[a]!=f[b]
    assert len(set(f.values()))==len(V)
    return ('SAT',dt,f)

def torus(dims):
    V=list(itertools.product(*[range(d) for d in dims])); E=set()
    for v in V:
        for i,d in enumerate(dims):
            w=list(v); w[i]=(w[i]+1)%d; w=tuple(w)
            if w!=v: E.add((min(v,w),max(v,w)))
    return V,sorted(E)
def grid(R,C):
    V=[(r,c) for r in range(R) for c in range(C)]; E=[]
    for r,c in V:
        if r+1<R: E.append(((r,c),(r+1,c)))
        if c+1<C: E.append(((r,c),(r,c+1)))
    return V,E
def bipartite(V,E):
    import networkx as nx
    G=nx.Graph(); G.add_nodes_from(V); G.add_edges_from(E)
    return nx.is_bipartite(G)
