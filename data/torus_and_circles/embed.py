# embed a balanced bipartite graph H on N=|V| vertices into prime-sum graph on [N]
import sys, sympy, time, itertools
from pysat.solvers import Cadical153
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool
def embed(V, E, side, tl=None):
    N=len(V); pool=IDPool(); x=lambda c,v: pool.id((c,v)); cl=[]
    odds=[v for v in range(1,N+1) if v%2]; evens=[v for v in range(1,N+1) if v%2==0]
    dom={c:(odds if side[c]==0 else evens) for c in V}
    for c in V: cl+=CardEnc.equals([x(c,v) for v in dom[c]],1,vpool=pool,encoding=EncType.seqcounter).clauses
    for v in range(1,N+1): cl+=CardEnc.equals([x(c,v) for c in V if v in dom[c]],1,vpool=pool,encoding=EncType.seqcounter).clauses
    P=set(sympy.primerange(2,2*N+2))
    for a,b in E:
        for p,q in ((a,b),(b,a)):
            for v in dom[p]: cl.append([-x(p,v)]+[x(q,w) for w in dom[q] if v+w in P])
    cl.append([x(V[0],1)])
    s=Cadical153(bootstrap_with=cl); t=time.time(); ok=s.solve(); return ok, round(time.time()-t,1)
def torus(dims):
    V=list(itertools.product(*[range(d) for d in dims])); E=set()
    for v in V:
        for i,d in enumerate(dims):
            w=list(v); w[i]=(w[i]+1)%d; w=tuple(w)
            if w!=v: E.add((min(v,w),max(v,w)))
    side={v:sum(v)%2 for v in V}; return V,list(E),side
def cube(d):
    V=list(range(2**d)); E=[(v,v^(1<<i)) for v in V for i in range(d) if v<v^(1<<i)]
    side={v:bin(v).count('1')%2 for v in V}; return V,E,side
for spec in sys.argv[1:]:
    if spec.startswith('Q'): H=cube(int(spec[1:]))
    else: H=torus(tuple(map(int,spec.split('x'))))
    print(spec, embed(*H)); sys.stdout.flush()
