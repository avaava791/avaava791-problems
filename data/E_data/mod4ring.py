import sys, subprocess
from sympy import primerange, isprime
from posa import posa
P=list(primerange(3,3*10**6))
ties=[]; a=b=0
for i,p in enumerate(P):
    if p%4==1: a+=1
    else: b+=1
    if a==b: ties.append(i+1)
print("ties count",len(ties),"first",ties[:40],"last",ties[-5:], "maxprime",P[-1])
conds={'half+1':lambda x,y: isprime((x+y)//2+1),'half-1':lambda x,y: isprime((x+y)//2-1)}
for name,f in conds.items():
  out=[]
  for n in [t for t in ties if t<=int(sys.argv[1])]:
    S=P[:n]; adj=[set(j for j in range(n) if j!=i and f(S[i],S[j])) for i in range(n)]
    md=min(len(s) for s in adj)
    if md<2: out.append((n,'NONE-deg')); continue
    res=None
    if n<=30:
        inp=f"{n}\n"+"\n".join(" ".join('1' if j in adj[i] else '0' for j in range(n)) for i in range(n))
        res=subprocess.run(['./ham','100000000'],input=inp,capture_output=True,text=True,timeout=100).stdout.split()[0]
    if res not in ('FOUND','NONE'):
        c=posa(n,adj,tries=30,steps=100000)
        ok = c is not None and all(c[(i+1)%n] in adj[c[i]] for i in range(n)) and len(set(c))==n
        res='FOUND(posa)' if ok else 'nf(posa)'+(f'/dfs {res}' if res else '')
    out.append((n,res))
  print(name,out,flush=True)
