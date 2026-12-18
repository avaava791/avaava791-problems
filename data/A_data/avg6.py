from hcpy import hamcycle
from lib import isprime
from sympy import primerange
for r in [1,5]:
    P=[p for p in primerange(5,3000) if p%6==r]
    bad=[];nf=[]
    for n in range(3,61):
        L=P[:n]; f=lambda a,b:isprime((a+b)//2)
        st,c=hamcycle(L,f,exhaustive=(n<=16),tries=30,maxsteps=300000,timeout=8)
        if st=='NONE': bad.append(n)
        elif st!='FOUND': nf.append(n)
    print('r=%d mod 6: first n primes, avg-prime circle impossible n='%r,bad,'notfound',nf,flush=True)
