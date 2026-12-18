import sys, time
sys.path.insert(0,'/root/npD')
from pysat.solvers import Cadical153
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool
from sympy import isprime
from qn import cube
from math import isqrt
kind=sys.argv[1]; n=int(sys.argv[2]); N0=int(sys.argv[3]); N1=int(sys.argv[4])
ok = (lambda a,b: isprime(a+b)) if kind=='prime' else (lambda a,b: isqrt(a+b)**2==a+b)
V,E=cube(n)
def dom(v,N):
    if kind=='prime':
        par = 1 if bin(v).count('1')%2==0 else 0
        return [a for a in range(1,N+1) if a%2==par]
    return list(range(1,N+1))
for N in range(N0,N1+1):
    t=time.time()
    pool=IDPool(); x=lambda v,a: pool.id((v,a)); cl=[]
    D={v:dom(v,N) for v in V}
    for v in V:
        cl.append([x(v,a) for a in D[v]])
        cl+= CardEnc.atmost([x(v,a) for a in D[v]],1,vpool=pool,encoding=EncType.seqcounter).clauses
    for a in range(1,N+1):
        lits=[x(v,a) for v in V if a in D[v]]
        if len(lits)>1: cl+= CardEnc.atmost(lits,1,vpool=pool,encoding=EncType.seqcounter).clauses
    for (u,v) in E:
        for a in D[u]:
            cl.append([-x(u,a)]+[x(v,b) for b in D[v] if b!=a and ok(a,b)])
        for a in D[v]:
            cl.append([-x(v,a)]+[x(u,b) for b in D[u] if b!=a and ok(a,b)])
    # symmetry: vertex 0 gets the max label among even-weight vertices? skip
    s=Cadical153(bootstrap_with=cl); r=s.solve()
    lab=None
    if r:
        m=set(l for l in s.get_model() if l>0); lab=[a for v in V for a in D[v] if x(v,a) in m]
    print(kind,'Q%d'%n,'N=',N,'YES' if r else 'NO',round(time.time()-t,1), lab if r else '',flush=True)
    if r: break
