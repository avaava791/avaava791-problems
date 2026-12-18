import itertools, sys
from pysat.solvers import Cadical153
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool
from lib import torus, isprime
def relax(R,C,m,ps):
    N=R*C; V,E=torus((R,C))
    cls=lambda x: ('s',x) if x<=2 else ('r',x%m)
    labels=range(1,N+1)
    cnt={}
    for x in labels: cnt[cls(x)]=cnt.get(cls(x),0)+1
    K=list(cnt)
    rep={c:[x for x in labels if cls(x)==c] for c in K}
    def ok(c,d):
        # allowed if some pair of labels in these classes could be adjacent under the mod-p test, exact for singleton pairs
        if c[0]=='s' and d[0]=='s': return c!=d and isprime(c[1]**2+c[1]*d[1]+d[1]**2)
        a=c[1]; b=d[1]
        v=a*a+a*b+b*b
        if c[0]=='s' or d[0]=='s':
            s=c[1] if c[0]=='s' else d[1]; o=d if c[0]=='s' else c
            return any(isprime(s*s+s*y+y*y) for y in rep[o][:60]) or all(v%p for p in ps)
        return all(v%p for p in ps)
    pool=IDPool(); x=lambda v,c: pool.id((v,c)); cl=[]
    for v in V:
        cl.append([x(v,c) for c in K])
        for c,d in itertools.combinations(K,2): cl.append([-x(v,c),-x(v,d)])
    A={(c,d):ok(c,d) for c in K for d in K}
    for u,w in E:
        for c in K:
            for d in K:
                if not A[(c,d)]: cl.append([-x(u,c),-x(w,d)])
    for c in K:
        cl+=CardEnc.equals([x(v,c) for v in V],cnt[c],vpool=pool,encoding=EncType.seqcounter).clauses
    return Cadical153(bootstrap_with=cl).solve()
for m,ps in [(6,[2,3]),(42,[2,3,7])]:
    for R,C in [(2,4),(2,6),(2,8),(2,12),(2,24),(4,4),(4,6),(4,8),(6,6),(6,8),(8,8),(10,10),(12,12)]:
        print('eis relax mod',m,R,C,relax(R,C,m,ps),flush=True)
