import sys
sys.setrecursionlimit(10000)
from posa import posa, P, conds
from sympy import isprime
which=sys.argv[1]; lo,hi=int(sys.argv[2]),int(sys.argv[3]); mode=sys.argv[4]
f=conds[which]
N=hi; S=P[:N]
import numpy as np
# precompute prime table
lim=max(S)**2+10 if which=='pq+2' else 2*max(S)+10
A=B=0; out=[]
adjfull=None
for n in range(1,hi+1):
    p=S[n-1]; A+=p%3==1; B+=p%3==2
    if n<lo: continue
    if mode=='tie' and abs(A-B)>1: continue
    T=S[:n]; adj=[set(j for j in range(n) if j!=i and f(T[i],T[j])) for i in range(n)]
    c=posa(n,adj,tries=50,steps=400000)
    ok = c is not None and len(set(c))==n and all(c[(i+1)%n] in adj[c[i]] for i in range(n))
    print(n,p,A,B,'FOUND' if ok else 'notfound',flush=True)
