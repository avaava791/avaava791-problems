import sys
from sympy import isprime, factorint, primerange
N=int(sys.argv[1]) if len(sys.argv)>1 else 3000
def mex(s):
    m=0
    while m in s: m+=1
    return m
def subgame(S,N):
    S=sorted(S); g=[0]*(N+1)
    for n in range(1,N+1):
        g[n]=mex({g[n-s] for s in S if s<=n})
    return g
sets={}
sets['primepow']=[m for m in range(2,N+1) if len(factorint(m))==1]
sets['primepow1']=[1]+sets['primepow']
sets['tri']=[k*(k+1)//2 for k in range(1,200) if k*(k+1)//2<=N]
f=[1,2]
while f[-1]<N: f.append(f[-1]+f[-2])
sets['fib']=f
sets['semiprime']=[m for m in range(4,N+1) if sum(factorint(m).values())==2]
sets['3smooth']=[m for m in range(1,N+1) if all(p in (2,3) for p in factorint(m))]
sets['fact']=[1,2,6,24,120,720,5040]
sets['cubes']=[k**3 for k in range(1,30) if k**3<=N]
res={}
for k,S in sets.items():
    g=subgame(S,N); res[k]=g
    P=[n for n in range(N+1) if g[n]==0]
    print(k,'maxG',max(g),'#P',len(P),'P:',P[:25])
    print('  g:',''.join(str(x) if x<10 else '+' for x in g[:120]))
# digit subtraction
g=[0]*(N+1)
for n in range(1,N+1):
    g[n]=mex({g[n-int(d)] for d in str(n) if d!='0'})
print('digit maxG',max(g),'P',[n for n in range(N+1) if g[n]==0][:30]); print(' g:',''.join(map(str,g[:150])))
# subtract a prime factor
g=[0]*(N+1)
for n in range(2,N+1):
    g[n]=mex({g[n-p] for p in factorint(n)})
print('primefactor maxG',max(g),'P',[n for n in range(N+1) if g[n]==0][:40]); print(' g:',''.join(str(x) if x<10 else '+' for x in g[:150]))
# subtract proper divisor
g=[0]*(N+1)
from sympy import divisors
for n in range(2,N+1):
    g[n]=mex({g[n-d] for d in divisors(n)[:-1]})
print('properdiv maxG',max(g)); print(' g:',' '.join(map(str,g[:80])))
