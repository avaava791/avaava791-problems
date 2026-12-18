import sys, time
from pysat.solvers import Cadical153
from pysat.card import CardEnc, EncType
from sympy import isprime
from math import isqrt
kind=sys.argv[1]
okd={'prime':isprime,'square':lambda d: isqrt(d)**2==d,'pow2':lambda d: d&(d-1)==0,'fib':lambda d: d in {1,2,3,5,8,13,21,34,55,89,144,233}, 'oddprime':lambda d: isprime(d) and d>2, 'composite': lambda d: d>3 and not isprime(d)}[kind]
res=[]
for n in range(1,int(sys.argv[2])+1):
    N=3*n
    blocks=[(x,x+d,x+2*d) for d in range(1,N) if okd(d) for x in range(1,N-2*d+1)]
    cov={x:[] for x in range(1,N+1)}
    for i,B in enumerate(blocks):
        for x in B: cov[x].append(i+1)
    if any(not cov[x] for x in cov): res.append(f"{n}:N"); continue
    top=len(blocks); cnf=[]
    for x in cov:
        cnf.append(cov[x]); enc=CardEnc.atmost(cov[x],1,top_id=top,encoding=EncType.seqcounter); top=max(top,enc.nv); cnf+=enc.clauses
    s=Cadical153(bootstrap_with=cnf); r=s.solve(); res.append(f"{n}:{'Y' if r else 'N'}")
print(kind,' '.join(res))
