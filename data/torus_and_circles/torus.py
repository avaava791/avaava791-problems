import sys, sympy, time
from pysat.solvers import Cadical153
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool
def solve(R,C,torus=True):
    N=R*C; pool=IDPool()
    x=lambda c,v: pool.id((c,v))
    cl=[]
    cells=[(r,c) for r in range(R) for c in range(C)]
    idx={rc:i for i,rc in enumerate(cells)}
    # parity: checkerboard; cell (r+c) even -> odd numbers
    odds=[v for v in range(1,N+1) if v%2]; evens=[v for v in range(1,N+1) if v%2==0]
    dom={}
    for (r,c) in cells:
        dom[idx[(r,c)]]= odds if (r+c)%2==0 else evens
    if torus and (R%2 or C%2): return None
    for i in range(N):
        lits=[x(i,v) for v in dom[i]]
        enc=CardEnc.equals(lits=lits,bound=1,vpool=pool,encoding=EncType.seqcounter); cl+=enc.clauses
    for v in range(1,N+1):
        lits=[x(i,v) for i in range(N) if v in dom[i]]
        enc=CardEnc.equals(lits=lits,bound=1,vpool=pool,encoding=EncType.seqcounter); cl+=enc.clauses
    P=set(sympy.primerange(2,2*N+2))
    edges=set()
    for (r,c) in cells:
        for dr,dc in((0,1),(1,0)):
            r2,c2=r+dr,c+dc
            if torus: r2%=R; c2%=C
            elif r2>=R or c2>=C: continue
            a,b=idx[(r,c)],idx[(r2,c2)]
            if a!=b: edges.add((min(a,b),max(a,b)))
    for a,b in edges:
        for (p,q) in ((a,b),(b,a)):
            for v in dom[p]:
                cl.append([-x(p,v)]+[x(q,w) for w in dom[q] if v+w in P])
    # symmetry: put 1 at cell 0
    cl.append([x(0,1)])
    s=Cadical153(bootstrap_with=cl); t=time.time(); ok=s.solve(); 
    sol=None
    if ok:
        m=set(l for l in s.get_model() if l>0)
        sol=[[next(v for v in dom[idx[(r,c)]] if x(idx[(r,c)],v) in m) for c in range(C)] for r in range(R)]
    return ok, round(time.time()-t,1), sol
for n in map(int,sys.argv[1:]):
    print(n, solve(n,n,True)); sys.stdout.flush()
