import sys, time
sys.path.insert(0,'/root/npD')
from pysat.solvers import Cadical153
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool
from sympy import isprime
from qn import cube
from math import isqrt
def embed(V,E,N,ok,timeout=60):
    labels=range(1,N+1)
    pool=IDPool(); x=lambda v,a: pool.id((v,a)); cl=[]
    for v in V:
        cl.append([x(v,a) for a in labels])
        cl+= CardEnc.atmost([x(v,a) for a in labels],1,vpool=pool,encoding=EncType.seqcounter).clauses
    for a in labels:
        cl+= CardEnc.atmost([x(v,a) for v in V],1,vpool=pool,encoding=EncType.seqcounter).clauses
    for (u,v) in E:
        for a in labels:
            good=[b for b in labels if b!=a and ok(a,b)]
            cl.append([-x(u,a)]+[x(v,b) for b in good])
            cl.append([-x(v,a)]+[x(u,b) for b in good])
    s=Cadical153(bootstrap_with=cl)
    r=s.solve()
    if not r: return None
    m=set(l for l in s.get_model() if l>0)
    return {v:a for v in V for a in labels if x(v,a) in m}
kind=sys.argv[1]; n=int(sys.argv[2]); N0=int(sys.argv[3]); N1=int(sys.argv[4])
ok = (lambda a,b: isprime(a+b)) if kind=='prime' else (lambda a,b: isqrt(a+b)**2==a+b)
V,E=cube(n)
for N in range(N0,N1+1):
    t=time.time(); r=embed(V,E,N,ok)
    print(kind,'Q%d'%n,'N=',N,'YES' if r else 'NO',round(time.time()-t,1), [r[v] for v in V] if r else '',flush=True)
    if r: break
