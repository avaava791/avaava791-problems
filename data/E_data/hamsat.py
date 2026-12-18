import sys
from sympy import primerange, isprime
from pysat.solvers import Cadical153
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool
P=list(primerange(3,5000))
conds={'half+1':lambda a,b:isprime((a+b)//2+1),'half-1':lambda a,b:isprime((a+b)//2-1),'twin':lambda a,b:(a+b)%6==0 and isprime(a+b-1) and isprime(a+b+1),'p+q+1':lambda a,b:isprime(a+b+1),'p+q-1':lambda a,b:isprime(a+b-1),'pq+2':lambda a,b:isprime(a*b+2)}
f=conds[sys.argv[1]]
for n in map(int,sys.argv[2].split(',')):
    S=P[:n]; pool=IDPool(); x=lambda v,k: pool.id((v,k))
    cl=[]
    for v in range(n):
        cl+=CardEnc.equals([x(v,k) for k in range(n)],1,vpool=pool,encoding=EncType.seqcounter).clauses
    for k in range(n):
        cl+=CardEnc.equals([x(v,k) for v in range(n)],1,vpool=pool,encoding=EncType.seqcounter).clauses
    cl.append([x(0,0)])
    for k in range(n):
        for v in range(n):
            nbrs=[u for u in range(n) if u!=v and f(S[u],S[v])]
            cl.append([-x(v,k)]+[x(u,(k+1)%n) for u in nbrs])
    s=Cadical153(bootstrap_with=cl); r=s.solve()
    print(n,'SAT' if r else 'UNSAT',flush=True)
