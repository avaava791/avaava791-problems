import sys, subprocess
from sympy import primerange, isprime
from posa import posa
P=list(primerange(5,10**6))
ties=[]; a=b=0
for i,p in enumerate(P):
    if p%6==1: a+=1
    else: b+=1
    if a==b: ties.append(i+1)
print("ties (n primes from 5) up to 1e6:", ties)
f=lambda x,y: (x+y)%6==0 and isprime(x+y-1) and isprime(x+y+1)
for n in ties:
    S=P[:n]; adj=[set(j for j in range(n) if j!=i and f(S[i],S[j])) for i in range(n)]
    res=None
    if n<=40:
        inp=f"{n}\n"+"\n".join(" ".join('1' if j in adj[i] else '0' for j in range(n)) for i in range(n))
        res=subprocess.run(['./ham','200000000'],input=inp,capture_output=True,text=True,timeout=150).stdout.split()[0]
    if res!='FOUND' and res!='NONE':
        c=posa(n,adj,tries=50,steps=200000)
        ok = c is not None and all(c[(i+1)%n] in adj[c[i]] for i in range(n)) and len(set(c))==n
        res=('FOUND(posa)' if ok else 'not found(posa)')+(f' dfs={res}' if res else '')
    mindeg=min(len(s) for s in adj)
    print(n, P[n-1], res, 'mindeg',mindeg, flush=True)
