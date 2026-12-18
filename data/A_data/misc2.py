import sys
from lib import *
k=sys.argv[1] if __name__=="__main__" else ""
def P(*a): print(*a,flush=True)
def hexT(R,C):
    V=[(r,c) for r in range(R) for c in range(C)]; E=set()
    for r,c in V:
        E.add(tuple(sorted(((r,c),(r,(c+1)%C)))))
        if (r+c)%2==0: E.add(tuple(sorted(((r,c),((r+1)%R,c)))))
    return V,sorted(E)
if k=='hexeis':
    for name,f in [('eis',lambda a,b:isprime(a*a+a*b+b*b)),('gauss',lambda a,b:isprime(a*a+b*b))]:
        for R,C in [(2,4),(2,6),(4,4),(2,8),(4,6),(6,6),(4,8),(6,8),(8,8),(8,10),(10,10),(12,12)]:
            V,E=hexT(R,C); st,t,_=embed(V,E,range(1,R*C+1),f,tl=30); P('honeycomb',name,R,C,st,round(t,1))
if k=='cyl':
    f=lambda a,b:isprime(a+b)
    bad=[]
    for C in range(4,21,2):
        for R in range(2,11):
            V=[(r,c) for r in range(R) for c in range(C)]
            E=[((r,c),(r,(c+1)%C)) for r in range(R) for c in range(C)]+[((r,c),(r+1,c)) for r in range(R-1) for c in range(C)]
            st,t,_=embed(V,E,range(1,R*C+1),f,tl=20)
            if st!='SAT': bad.append((R,C,st))
    P('prime-sum cylinder C_C x P_R, C even 4..20, R 2..10: non-SAT',bad)
if k=='diff':
    f=lambda a,b:isprime(abs(a-b))
    res=[]
    for R in range(3,9):
        for C in range(R,13):
            V,E=torus((R,C)); st,t,_=embed(V,E,range(1,R*C+1),f,tl=15); res.append((R,C,st))
    P('prime-difference torus non-SAT',[r for r in res if r[2]!='SAT'])
