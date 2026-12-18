import sys
from lib import *
ps=lambda a,b: isprime(a+b)
def circulant(m,D):
    E=set()
    for v in range(m):
        for d in D:
            w=(v+d)%m
            if w!=v: E.add(tuple(sorted((v,w))))
    return list(range(m)),sorted(E)
# mod-3 relaxation: residues of labels
def mod3_relax(m,D):
    V,E=circulant(m,D)
    # labels 1..m: class = label mod 6 ; assign classes to positions with counts; edge ok if sum class allows prime: sum odd and sum mod3 !=0 (ignore sum=3)
    cls=lambda a: 6 if a==1 else (7 if a==2 else a%6)
    cnt={c:sum(1 for a in range(1,m+1) if cls(a)==c) for c in range(8)}
    from pysat.formula import IDPool
    from pysat.card import CardEnc,EncType
    pool=IDPool(); x=lambda v,c: pool.id((v,c)); cl=[]
    for v in V: cl+=CardEnc.equals([x(v,c) for c in range(8)],1,vpool=pool,encoding=EncType.seqcounter).clauses
    for c in range(8): cl+=CardEnc.equals([x(v,c) for v in V],cnt[c],vpool=pool,encoding=EncType.seqcounter).clauses
    for a,b in E:
        for c in range(8):
            for d in range(8):
                if {c,d}=={6,7}: continue
                s=(c if c<6 else c-5)+(d if d<6 else d-5)
                if s%2==0 or s%3==0: cl.append([-x(a,c),-x(b,d)])
    ok,_=runsat(cl,60)
    return ok
if __name__=="__main__":
    Ds=[(1,3),(1,5),(3,5),(1,3,5),(1,3,7),(1,5,7),(1,3,9),(1,5,9)]
    for D in Ds:
        bad=[];relaxbad=[];to=[]
        for m in range(2*max(D)+2,71,2):
            V,E=circulant(m,D)
            st,t,f=embed(V,E,range(1,m+1),ps,tl=40,sym=[(0,1)])
            r=mod3_relax(m,D)
            if st=='UNSAT': bad.append(m)
            if st=='TIMEOUT': to.append(m)
            if not r: relaxbad.append(m)
        print(D,'UNSAT',bad,'TIMEOUT',to,'mod3-obstructed',relaxbad,flush=True)
