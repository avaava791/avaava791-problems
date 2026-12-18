import sys,random
import numpy as np
from posa import posa
L=10**7; s=np.ones(L,bool); s[:2]=False
for i in range(2,int(L**.5)+1):
    if s[i]: s[i*i::i]=False
P=[p for p in range(3,L) if s[p]]
name=sys.argv[1]; ns=list(map(int,sys.argv[2].split(',')))
for n in ns:
    S=np.array(P[:n])
    if name=='half+1': M=s[(S[:,None]+S[None,:])//2+1]
    elif name=='half-1': M=s[(S[:,None]+S[None,:])//2-1]
    np.fill_diagonal(M,False)
    adj=[set(np.nonzero(M[i])[0].tolist()) for i in range(n)]
    c=posa(n,adj,tries=5,steps=20*n)
    ok = c is not None and all(c[(i+1)%n] in adj[c[i]] for i in range(n)) and len(set(c))==n
    print(name,n,P[n-1],'mindeg',min(len(a) for a in adj),'FOUND verified' if ok else 'not found',flush=True)
