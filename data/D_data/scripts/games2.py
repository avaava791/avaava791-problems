import sys, collections
from sympy import isprime, factorint, primerange
N=int(sys.argv[1])
def mex(s):
    m=0
    while m in s: m+=1
    return m
def ulam(N):
    u=[1,2]; cnt=collections.Counter({3:1})
    x=3
    while x<=N:
        # x is ulam if represented exactly once as sum of two distinct earlier
        c=0
        s=set(u)
        for a in u:
            if a>=x-a: break
            if x-a in s: c+=1
            if c>1: break
        if c==1: u.append(x)
        x+=1
    return u
sets={
 'properpp':[m for m in range(4,N+1) if len(factorint(m))==1 and sum(factorint(m).values())>=2],
 'squarefree>1':[m for m in range(2,N+1) if all(e==1 for e in factorint(m).values())],
 'sumtwosq':[m for m in range(1,N+1) if all(e%2==0 for p,e in factorint(m).items() if p%4==3)],
 'p1mod4':[p for p in primerange(2,N+1) if p%4==1],
 'ulam':ulam(N),
 'Omega3':[m for m in range(8,N+1) if sum(factorint(m).values())==3],
 'perfectpow':[m for m in range(1,N+1) if m==1 or any(round(m**(1/k))**k==m for k in range(2,20))],
 'twinprimes':[p for p in primerange(3,N+1) if isprime(p+2) or isprime(p-2)],
}
for k,S in sets.items():
    g=[0]*(N+1)
    for n in range(1,N+1):
        g[n]=mex({g[n-s] for s in S if s<=n})
    P=[n for n in range(N+1) if g[n]==0]
    print(k,'S head',S[:10],'maxG',max(g),'#P',len(P),'P',P[:22]);print('   g',''.join(str(x) if x<10 else '+' for x in g[:100]),flush=True)
