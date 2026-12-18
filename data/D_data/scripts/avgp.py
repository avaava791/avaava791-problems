import sys
sys.path.insert(0,'/root/npD')
from hc import posa
from sathc import sat_ham
from sympy import isprime, prime
out=[]
P=[prime(i) for i in range(2,200)]  # odd primes
for n in range(3,int(sys.argv[1])+1):
    V=P[:n]
    adj={p:set(q for q in V if q!=p and isprime((p+q)//2)) for p in V}
    if min(len(a) for a in adj.values())<2: out.append(f"{n}n"); continue
    if n<=int(sys.argv[2]): r=sat_ham(adj,True); out.append(f"{n}{'Y' if r else 'N'}")
    else: r=posa(adj,True,tries=5,steps=20000); out.append(f"{n}{'y' if r else '?'}")
print(' '.join(out))
print('degrees of first primes in n=60:', [(p,len([q for q in P[:60] if q!=p and isprime((p+q)//2)])) for p in P[:12]])
