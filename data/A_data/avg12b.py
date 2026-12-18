from hcpy import hamcycle
from lib import isprime
from sympy import primerange
for r in [1,5,7,11]:
    P=[p for p in primerange(5,40000) if p%12==r]
    bad=[];nf=[]
    for n in list(range(3,41))+list(range(50,301,25)):
        L=P[:n]; f=lambda x,y:isprime((x+y)//2)
        st,c=hamcycle(L,f,exhaustive=(n<=18),tries=40,maxsteps=300000,timeout=10)
        if st=='NONE': bad.append(n)
        elif st!='FOUND': nf.append(n)
    print('r=%d mod 12: impossible n'%r,bad,'notfound',nf,flush=True)
