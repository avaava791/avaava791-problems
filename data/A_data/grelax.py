import sys
from lib import *
from pysat.formula import IDPool
from pysat.card import CardEnc,EncType
# mod-5 relaxation of Gaussian torus: classes (parity, r mod 5 class A/B/C) ; label 1 and 2 special (edge 1-2 allowed)
def relax(R,C,tl=120):
    V,E=torus((R,C)); N=R*C
    def cl(l):
        if l==1: return 'one'
        if l==2: return 'two'
        r=l%5; return ('A' if r in(1,4) else 'B' if r in (2,3) else 'C')+str(l%2)
    classes=sorted(set(cl(l) for l in range(1,N+1)))
    cnt={c:sum(1 for l in range(1,N+1) if cl(l)==c) for c in classes}
    par={c:(1 if c=='one' else 0 if c=='two' else int(c[1])) for c in classes}
    typ={c:('A' if c=='one' else 'B' if c=='two' else c[0]) for c in classes}
    pool=IDPool(); x=lambda v,c:pool.id((v,c)); cls=[]
    for v in V:
        dom=[c for c in classes if par[c]==(1 if (v[0]+v[1])%2==0 else 0)]
        cls+=CardEnc.equals([x(v,c) for c in dom],1,vpool=pool,encoding=EncType.seqcounter).clauses
        for c in classes:
            if c not in dom: cls.append([-x(v,c)])
    for c in classes: cls+=CardEnc.equals([x(v,c) for v in V],cnt[c],vpool=pool,encoding=EncType.seqcounter).clauses
    for a,b in E:
        for c in classes:
            for d in classes:
                if {c,d}=={'one','two'}: continue
                if {typ[c],typ[d]}=={'A','B'} or (typ[c]=='C' and typ[d]=='C'):
                    cls.append([-x(a,c),-x(b,d)])
    ok,_=runsat(cls,tl); return ok
for R,C in [(2,10),(4,10),(6,6),(6,8),(8,8),(6,10),(8,10),(10,10),(10,12),(12,12),(12,14),(14,14),(16,16),(18,18),(20,20)]:
    print('gauss mod5 relaxation',R,C,relax(R,C),flush=True)
