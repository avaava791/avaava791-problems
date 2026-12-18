import sys, random, itertools
from lib import *
from hcpy import hamcycle
from sympy import primerange
k=sys.argv[1]
def P(*a): print(*a,flush=True)
ps=lambda a,b:isprime(a+b)
def cycles(parts):
    V=[];E=[]
    for i,L in enumerate(parts):
        for j in range(L):
            V.append((i,j)); E.append(((i,j),(i,(j+1)%L)))
    return V,E
def evenparts(n,minp=4,maxp=None):
    if n==0: yield []; return
    if maxp is None: maxp=n
    for p in range(min(n,maxp),minp-1,-1):
        if p%2: continue
        for rest in evenparts(n-p,minp,p): yield [p]+rest
if k=='ober':
    for N in range(8,27,2):
        bad=[]; tot=0
        for parts in evenparts(N):
            if len(parts)==1: continue
            tot+=1
            V,E=cycles(parts); st,t,_=embed(V,E,range(1,N+1),ps,tl=60)
            if st!='SAT': bad.append((parts,st))
        P('2-factors of P(%d): types'%N,tot,'failing',bad)
if k=='c4':
    for N in range(8,161,4):
        V,E=cycles([4]*(N//4)); st,t,_=embed(V,E,range(1,N+1),ps,tl=100)
        if st!='SAT': P('C4-factor',N,st,t)
    P('C4 done to 160')
    for N in range(12,151,6):
        if N%2: continue
        V,E=cycles([6]*(N//6)); st,t,_=embed(V,E,range(1,N+1),ps,tl=100)
        if st!='SAT': P('C6-factor',N,st,t)
    P('C6 done to 150')
if k=='pack':
    # edge-disjoint prime circles: greedy with restarts
    for N in list(range(6,41,2))+[50,60,80,100]:
        adj={a:set(b for b in range(1,N+1) if b!=a and ps(a,b)) for a in range(1,N+1)}
        delta=min(len(adj[a]) for a in adj); best=0
        for rep in range(6 if N<=40 else 3):
            A={a:set(adj[a]) for a in adj}; cnt=0
            random.seed(rep)
            while True:
                st,c=hamcycle(range(1,N+1),lambda a,b: b in A[a],tries=20,maxsteps=200000,timeout=30)
                if st!='FOUND': break
                cnt+=1
                for i in range(N):
                    a,b=c[i],c[(i+1)%N]; A[a].discard(b); A[b].discard(a)
            best=max(best,cnt)
            if best==delta//2: break
        P('pack N=%d delta=%d floor(delta/2)=%d greedy_found=%d'%(N,delta,delta//2,best))
if k=='mindist':
    for N in range(4,41,2):
        primes=[p for p in primerange(3,2*N) ]
        found=None
        for s in range(2,8):
            hit=None
            combos=itertools.combinations(primes,s)
            tested=0
            for S in combos:
                S=set(S)
                # quick necessity: every vertex needs >=2 partners
                if any(sum(1 for p in S if 1<=p-a<=N and p-a!=a)<2 for a in range(1,N+1)): continue
                tested+=1
                st,c=hamcycle(range(1,N+1),lambda a,b,S=S:(a+b) in S,exhaustive=True,timeout=20)
                if st=='FOUND': hit=(sorted(S),c); break
            if hit: found=(s,hit); break
        P('N=%d min distinct prime sums=%s example primes=%s'%(N,found[0] if found else None, found[1][0] if found else None))
if k=='interval':
    # for each m, which 2n admit prime circle on m+1..m+2n
    res={}
    for m in list(range(0,101))+list(range(150,1001,50)):
        bad=[]
        for n2 in range(4,61,2):
            L=range(m+1,m+n2+1)
            if n2<=20: st,c=hamcycle(L,ps,exhaustive=True,timeout=20)
            else: st,c=hamcycle(L,ps,tries=30,maxsteps=200000,timeout=20)
            if st!='FOUND': bad.append(n2 if st=='NONE' else (n2,st))
        P('m=%d failing 2n<=60:'%m,bad)
if k=='avgp':
    from hcpy import hamcycle
    from sympy import prime
    bad=[];nf=[]
    for n in range(3,301):
        L=list(primerange(3,prime(n+1)+1))
        f=lambda a,b:isprime((a+b)//2)
        if n<=22: st,c=hamcycle(L,f,exhaustive=True,timeout=60)
        else: st,c=hamcycle(L,f,tries=40,maxsteps=300000,timeout=60)
        if st=='NONE': bad.append(n)
        elif st!='FOUND': nf.append((n,st))
    P('first n odd primes circle (p+q)/2 prime: impossible',bad,'notfound',nf)
