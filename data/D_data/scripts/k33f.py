import sys, time, itertools
from pysat.solvers import Cadical153
from pysat.card import CardEnc, EncType
from sympy import isprime
k=int(sys.argv[2])
for n in range(1,int(sys.argv[1])+1):
    N=2*k*n; t=time.time()
    odd=list(range(1,N+1,2)); ev=list(range(2,N+1,2))
    blocks=[]
    for A in itertools.combinations(odd,k):
        cand=[c for c in ev if all(isprime(a+c) for a in A)]
        for C in itertools.combinations(cand,k): blocks.append(A+C)
    cov={x:[] for x in range(1,N+1)}
    for i,B in enumerate(blocks):
        for x in B: cov[x].append(i+1)
    if any(not cov[x] for x in cov): print(n,'N',N,'uncovered',[x for x in cov if not cov[x]][:5],'NO',flush=True); continue
    top=len(blocks); cnf=[]
    for x in range(1,N+1):
        cnf.append(cov[x]); enc=CardEnc.atmost(cov[x],1,top_id=top,encoding=EncType.seqcounter); top=max(top,enc.nv); cnf+=enc.clauses
    s=Cadical153(bootstrap_with=cnf); r=s.solve()
    sol=[blocks[l-1] for l in s.get_model() if 0<l<=len(blocks)] if r else None
    print(n,'N',N,'#blocks',len(blocks),'YES' if r else 'NO',round(time.time()-t,1), sol if (r and n<=3) else '',flush=True)
