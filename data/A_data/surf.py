import sys, itertools
from lib import *
ps=lambda a,b: isprime(a+b)
def mobius(R,C):  # columns wrap with reflection
    V=[(r,c) for r in range(R) for c in range(C)]; E=set()
    for r,c in V:
        if r+1<R: E.add(((r,c),(r+1,c)))
        if c+1<C: E.add(((r,c),(r,c+1)))
        else: E.add(tuple(sorted(((r,c),(R-1-r,0)))))
    return V,sorted(E)
def twisted(R,C,s): # torus with shift s on vertical wrap
    V=[(r,c) for r in range(R) for c in range(C)]; E=set()
    for r,c in V:
        E.add(tuple(sorted(((r,c),(r,(c+1)%C)))))
        if r+1<R: E.add(((r,c),(r+1,c)))
        else: E.add(tuple(sorted(((r,c),(0,(c+s)%C)))))
    return V,sorted(E)
def klein(R,C):
    V=[(r,c) for r in range(R) for c in range(C)]; E=set()
    for r,c in V:
        E.add(tuple(sorted(((r,c),(r,(c+1)%C)))))
        if r+1<R: E.add(((r,c),(r+1,c)))
        else: E.add(tuple(sorted(((r,c),(0,C-1-c)))))
    return V,sorted(E)
kind=sys.argv[1] if __name__=="__main__" else ""
if kind=='mob':
    for R in range(1,11):
        for C in range(3,21):
            if R*C>90 or R*C%2: continue
            V,E=mobius(R,C)
            if not bipartite(V,E): continue
            st,t,f=embed(V,E,range(1,R*C+1),ps,tl=40)
            print('mobius',R,C,st,t,flush=True)
if kind=='klein':
    for R in range(2,9):
        for C in range(3,9):
            V,E=klein(R,C); print('klein',R,C,bipartite(V,E))
if kind=='tw':
    for R in range(2,9):
        for C in range(2,11):
            if R*C>64: continue
            for s in range(1,C):
                V,E=twisted(R,C,s)
                if not bipartite(V,E) or R*C%2: continue
                st,t,f=embed(V,E,range(1,R*C+1),ps,tl=40)
                print('twist',R,C,s,st,t,flush=True)
