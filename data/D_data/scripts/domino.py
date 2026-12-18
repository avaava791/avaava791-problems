import sys
from sympy import isprime
from pysat.solvers import Cadical153
from pysat.card import CardEnc, EncType
# m x n board, cells labeled row-major 1..mn; domino valid iff labels sum to prime; tiling exists?
def count_or_exist(m,n):
    cells=[(i,j) for i in range(m) for j in range(n)]; lab=lambda i,j: i*n+j+1
    doms=[]
    for i in range(m):
        for j in range(n):
            if j+1<n and isprime(lab(i,j)+lab(i,j+1)): doms.append(((i,j),(i,j+1)))
            if i+1<m and isprime(lab(i,j)+lab(i+1,j)): doms.append(((i,j),(i+1,j)))
    cov={c:[] for c in cells}
    for k,(a,b) in enumerate(doms): cov[a].append(k+1); cov[b].append(k+1)
    if any(not v for v in cov.values()): return False
    top=len(doms); cnf=[]
    for c in cells:
        cnf.append(cov[c]); e=CardEnc.atmost(cov[c],1,top_id=top,encoding=EncType.seqcounter); top=max(top,e.nv); cnf+=e.clauses
    return Cadical153(bootstrap_with=cnf).solve()
for m in range(2,int(sys.argv[1])+1):
    print(m, ' '.join(f"{n}:{'Y' if count_or_exist(m,n) else 'N'}" for n in range(2,int(sys.argv[2])+1) if (m*n)%2==0),flush=True)
