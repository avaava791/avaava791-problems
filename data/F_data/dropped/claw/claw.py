import sys,itertools
from pysat.solvers import Cadical153
def claw(m,n):
    E={}; 
    def e(a,b): return E.setdefault(frozenset((a,b)),len(E))
    V=m*n; nb=lambda i,j:[((i+1)%m)*n+j,((i-1)%m)*n+j,i*n+(j+1)%n,i*n+(j-1)%n]
    for i in range(m):
        for j in range(n):
            for b in nb(i,j): e(i*n+j,b)
    pl=[]
    for i in range(m):
        for j in range(n):
            ns=nb(i,j)
            for skip in range(4):
                es=frozenset(e(i*n+j,b) for k,b in enumerate(ns) if k!=skip)
                if len(es)==3: pl.append(es)
    pl=list(set(pl)); cov=[[] for _ in E]
    for k,p in enumerate(pl):
        for x in p: cov[x].append(k+1)
    s=Cadical153()
    for x in range(len(E)):
        if not cov[x]: return False
        s.add_clause(cov[x])
        for a,b in itertools.combinations(cov[x],2): s.add_clause([-a,-b])
    r=s.solve(); s.delete(); return r
M=int(sys.argv[1])
for m in range(3,M+1):
    row=''
    for n in range(3,M+1):
        if n<m: row+=' '; continue
        if (2*m*n)%3: row+='.'; continue
        row+='Y' if claw(m,n) else 'N'
    print(f'{m:2d} '+row,flush=True)
