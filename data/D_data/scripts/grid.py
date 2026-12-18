import sys, time, networkx as nx
from pysat.solvers import Cadical153
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool
from sympy import isprime
def lab(G, N, ok):
    V=list(G.nodes()); col=nx.bipartite.color(G)
    res=[]
    for flip in (0,1):
        A=[v for v in V if col[v]==flip]
        odd=[a for a in range(1,N+1) if a%2]; ev=[a for a in range(1,N+1) if a%2==0]
        if len(A)!=len(odd): continue
        D={v:(odd if col[v]==flip else ev) for v in V}
        pool=IDPool(); x=lambda v,a: pool.id((v,a)); cl=[]
        for v in V:
            cl.append([x(v,a) for a in D[v]]); cl+=CardEnc.atmost([x(v,a) for a in D[v]],1,vpool=pool,encoding=EncType.seqcounter).clauses
        for a in range(1,N+1):
            l=[x(v,a) for v in V if a in D[v]]; cl.append(l); cl+=CardEnc.atmost(l,1,vpool=pool,encoding=EncType.seqcounter).clauses
        for u,w in G.edges():
            for p,q in ((u,w),(w,u)):
                for a in D[p]: cl.append([-x(p,a)]+[x(q,b) for b in D[q] if ok(a,b)])
        s=Cadical153(bootstrap_with=cl)
        if s.solve():
            m=set(l for l in s.get_model() if l>0); return {v:a for v in V for a in D[v] if x(v,a) in m}
    return None
ok=lambda a,b: isprime(a+b)
for m in range(2,int(sys.argv[1])+1):
    row=[]
    for n in range(m,int(sys.argv[2])+1):
        G=nx.grid_2d_graph(m,n); t=time.time()
        r=lab(G,m*n,ok); row.append(f"{m}x{n}:{'Y' if r else 'N'}")
        if r and m==n==4: print([[r[(i,j)] for j in range(n)] for i in range(m)])
    print(' '.join(row),flush=True)
