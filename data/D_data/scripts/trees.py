import sys, time, networkx as nx
from pysat.solvers import Minisat22
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool
from sympy import isprime
PR=set(p for p in range(200) if isprime(p))
def labelable(T,n):
    col=nx.bipartite.color(T); A=[v for v in T if col[v]==0]; B=[v for v in T if col[v]==1]
    odd=[a for a in range(1,n+1) if a%2]; even=[a for a in range(1,n+1) if a%2==0]
    opts=[]
    if len(A)==len(odd): opts.append((A,B))
    if len(B)==len(odd): opts.append((B,A))
    if not opts: return 'unbal'
    for (O,Ev) in opts:
        pool=IDPool(); x=lambda v,a: pool.id((v,a)); cl=[]
        D={v:(odd if v in O else even) for v in T}
        for v in T:
            cl.append([x(v,a) for a in D[v]]); cl+=CardEnc.atmost([x(v,a) for a in D[v]],1,vpool=pool).clauses
        for a in range(1,n+1):
            cl+=CardEnc.atmost([x(v,a) for v in T if a in D[v]],1,vpool=pool).clauses
        for u,v in T.edges():
            for (p,q) in ((u,v),(v,u)):
                for a in D[p]:
                    cl.append([-x(p,a)]+[x(q,b) for b in D[q] if a+b in PR])
        s=Minisat22(bootstrap_with=cl)
        if s.solve(): return True
    return False
for n in range(2,int(sys.argv[1])+1):
    t=time.time(); tot=bal=bad=0; badlist=[]
    for T in nx.nonisomorphic_trees(n):
        tot+=1
        r=labelable(T,n)
        if r=='unbal': continue
        bal+=1
        if not r: bad+=1; badlist.append(sorted(d for _,d in T.degree()))
    print(n,'trees',tot,'balanced',bal,'non-labelable',bad, round(time.time()-t,1), badlist[:6],flush=True)
