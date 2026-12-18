import sys, subprocess
from sympy import primerange, isprime
P=list(primerange(3,200000))
conds={'p+q+1':lambda a,b:isprime(a+b+1),'p+q-1':lambda a,b:isprime(a+b-1),'pq+2':lambda a,b:isprime(a*b+2)}
which=sys.argv[1]; ns=[int(x) for x in sys.argv[2].split(',')]; lim=sys.argv[3]
f=conds[which]
for n in ns:
    S=P[:n]
    M=[[1 if i!=j and f(S[i],S[j]) else 0 for j in range(n)] for i in range(n)]
    s=f"{n}\n"+"\n".join(" ".join(map(str,r)) for r in M)
    r=subprocess.run(['./ham',lim],input=s,capture_output=True,text=True).stdout.split()
    ok=None
    if r[0]=='FOUND':
        c=[int(x) for x in r[1:]]; ok= len(set(c))==n and all(M[c[i]][c[(i+1)%n]] for i in range(n))
    A=sum(1 for p in S if p%3==1);B=sum(1 for p in S if p%3==2)
    print(n,S[-1],'A',A,'B',B,r[0],'verified' if ok else '',flush=True)
