import sys, time, itertools
from pysat.solvers import Cadical153
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool
from sympy import isprime
def label_graph(V, E, labels, ok, fix=None, timeout=100):
    pool=IDPool(); x=lambda v,a: pool.id((v,a)); cl=[]
    for v in V:
        cl.append([x(v,a) for a in labels])
        cl+= CardEnc.atmost([x(v,a) for a in labels],1,vpool=pool,encoding=EncType.seqcounter).clauses
    for a in labels:
        cl.append([x(v,a) for v in V])
        cl+= CardEnc.atmost([x(v,a) for v in V],1,vpool=pool,encoding=EncType.seqcounter).clauses
    for (u,v) in E:
        for a in labels:
            bad=[b for b in labels if b!=a and not ok(a,b)]
            # x(u,a) -> not x(v,b) for bad b ; compress: x(u,a) -> OR good
            good=[b for b in labels if b!=a and ok(a,b)]
            cl.append([-x(u,a)]+[x(v,b) for b in good])
            cl.append([-x(v,a)]+[x(u,b) for b in good])
    if fix: 
        for v,a in fix: cl.append([x(v,a)])
    s=Cadical153(bootstrap_with=cl)
    r=s.solve()
    if not r: return None
    m=set(l for l in s.get_model() if l>0)
    return {v:a for v in V for a in labels if x(v,a) in m}
def cube(n):
    V=list(range(2**n)); E=[(v,v^(1<<i)) for v in V for i in range(n) if v<v^(1<<i)]
    return V,E
if __name__=='__main__':
    for n in range(1,int(sys.argv[1])+1):
        V,E=cube(n); t=time.time()
        r=label_graph(V,E,list(range(1,2**n+1)), lambda a,b: isprime(a+b), fix=[(0,1)])
        print('Q',n,'prime-sum labeling', 'YES' if r else 'NO', round(time.time()-t,1), [r[v] for v in V] if r and n<=4 else '')
