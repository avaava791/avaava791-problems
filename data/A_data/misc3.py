from lib import *
from misc2 import hexT
f=lambda a,b:isprime(a*a+b*b)
for R,C in [(2,4),(2,6),(4,4),(2,8),(4,6),(6,6),(4,8),(2,12),(6,8),(8,8)]:
    V,E=hexT(R,C); st,t,_=embed(V,E,range(1,R*C+1),f,tl=15); print('honeycomb gauss',R,C,st,round(t,1),flush=True)
g=lambda a,b:isprime(a+b); bad=[]
for C in range(4,17,2):
    for R in range(2,9):
        V=[(r,c) for r in range(R) for c in range(C)]
        E=[((r,c),(r,(c+1)%C)) for r in range(R) for c in range(C)]+[((r,c),(r+1,c)) for r in range(R-1) for c in range(C)]
        st,t,_=embed(V,E,range(1,R*C+1),g,tl=8)
        if st!='SAT': bad.append((R,C,st))
print('prime-sum cylinder C_C x P_R, C even 4..16, R 2..8: non-SAT',bad,flush=True)
