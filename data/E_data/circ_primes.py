import sys, subprocess
from sympy import primerange, isprime
P=list(primerange(3,5000))
conds={'p+q+1':lambda a,b:isprime(a+b+1),'p+q-1':lambda a,b:isprime(a+b-1),'pq+2':lambda a,b:isprime(a*b+2)}
which=sys.argv[1]; lo=int(sys.argv[2]); hi=int(sys.argv[3]); lim=sys.argv[4] if len(sys.argv)>4 else '20000000'
f=conds[which]
for n in range(lo,hi+1):
    S=P[:n]
    s=f"{n}\n"+"\n".join(" ".join('1' if i!=j and f(S[i],S[j]) else '0' for j in range(n)) for i in range(n))
    r=subprocess.run(['./ham',lim],input=s,capture_output=True,text=True).stdout.strip()
    A=sum(1 for p in S if p%3==1);B=sum(1 for p in S if p%3==2)
    tag=r.split()[0]
    print(n,S[-1],'A',A,'B',B,tag, ' '.join(str(S[int(x)]) for x in r.split()[1:]) if tag=='FOUND' and n<=12 else '',flush=True)
