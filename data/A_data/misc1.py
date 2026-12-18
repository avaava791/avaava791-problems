import sys, math
from lib import *
k=sys.argv[1]
def P(*a): print(*a,flush=True)
if k=='sqgrid':
    f=lambda a,b: math.isqrt(a+b)**2==a+b
    for n in range(3,15):
        V,E=grid(n,n); st,t,_=embed(V,E,range(1,n*n+1),f,tl=60); P('square flat grid',n,st,round(t,1))
    for R in [2,3,4]:
        for C in range(R,31):
            V,E=grid(R,C); st,t,_=embed(V,E,range(1,R*C+1),f,tl=30); P('square flat grid',R,C,st,round(t,1))
if k=='gp':
    f=lambda a,b: isprime(a+b)
    for kk in [1,3,5]:
        res=[]
        for n in range(4,41,2):
            if 2*kk>=n: continue
            V=[(s,i) for s in range(2) for i in range(n)]
            E=[((0,i),(0,(i+1)%n)) for i in range(n)]+[((1,i),(1,(i+kk)%n)) for i in range(n)]+[((0,i),(1,i)) for i in range(n)]
            st,t,_=embed(V,E,range(1,2*n+1),f,tl=40); res.append((n,st))
        P('GP(n,%d) prime-sum: non-SAT'%kk,[r for r in res if r[1]!='SAT'],'max n',res[-1][0])
