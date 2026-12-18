from hcpy import hamcycle
from lib import isprime
from sympy import primerange
for r in [1,5]:
    P=[p for p in primerange(5,20000) if p%6==r]
    ties=[]; a=b=0
    for i,p in enumerate(P):
        if p%4==1: a+=1
        else: b+=1
        if a==b: ties.append(i+1)
    print('r=%d mod 6 tie n (first 400 primes):'%r,[t for t in ties if t<=400],flush=True)
    res=[]
    for n in [t for t in ties if 4<=t<=400][:40]:
        L=P[:n]; f=lambda x,y:isprime((x+y)//2)
        st,c=hamcycle(L,f,exhaustive=(n<=20),tries=40,maxsteps=400000,timeout=15)
        res.append((n,st))
    print('r=%d results'%r,res,flush=True)
