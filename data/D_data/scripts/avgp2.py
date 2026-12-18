import sys
sys.path.insert(0,'/root/npD')
from hc import posa
from sathc import sat_ham
from sympy import isprime, primerange
r=int(sys.argv[1]); M=int(sys.argv[2]); S=int(sys.argv[3])
P=[p for p in primerange(5,100000) if p%12==r]
out=[]
for n in range(3,M+1):
    V=P[:n]
    adj={p:set(q for q in V if q!=p and isprime((p+q)//2)) for p in V}
    if min(len(a) for a in adj.values())<2: out.append(f"{n}n"); continue
    if n<=S: rr=sat_ham(adj,True); out.append(f"{n}{'Y' if rr else 'N'}")
    else: rr=posa(adj,True,tries=4,steps=20000); out.append(f"{n}{'y' if rr else '?'}")
print('r=',r,' '.join(out),flush=True)
