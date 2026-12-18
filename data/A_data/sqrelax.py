import sys, itertools
from pysat.solvers import Cadical153
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool
def relax(n,m,tl=60):
    N=n*n; V=[(r,c) for r in range(n) for c in range(n)]
    sq={(k*k)%m for k in range(m)}
    cnt=[sum(1 for x in range(1,N+1) if x%m==r) for r in range(m)]
    pool=IDPool(); x=lambda v,r: pool.id((v,r)); cl=[]
    for v in V:
        cl.append([x(v,r) for r in range(m) if cnt[r]>0])
        for r,s in itertools.combinations(range(m),2): cl.append([-x(v,r),-x(v,s)])
    for (r,c) in V:
        for w in [((r+1)%n,c),(r,(c+1)%n)]:
            for a in range(m):
                for b in range(m):
                    if (a+b)%m not in sq: cl.append([-x((r,c),a),-x(w,b)])
    for r in range(m):
        e=CardEnc.equals([x(v,r) for v in V],cnt[r],vpool=pool,encoding=EncType.seqcounter); cl+=e.clauses
    s=Cadical153(bootstrap_with=cl); return s.solve()
for m in [3,4,5,8,9,12,16]:
    print(m,[ (n, relax(n,m)) for n in range(3,21)],flush=True)
