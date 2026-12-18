import sys, itertools
from lib import *
from hcpy import hamcycle
from sympy import primerange
k=sys.argv[1]
def P(*a): print(*a,flush=True)
if k=='narrow':
    for N in range(4,61,2):
        best=None
        for W in range(2,4*N,2):
            found=None
            for L in range(3, 2*N+2, 2):
                U=L+W
                if L>2*N+1 or U<2*N+1: continue
                S=set(p for p in primerange(L,U+1))
                if len(S)<2: continue
                ex = N<=26
                st,c=hamcycle(range(1,N+1),lambda a,b,S=S:(a+b) in S,exhaustive=ex,tries=20,maxsteps=100000,timeout=20)
                if st=='FOUND': found=(L,U,c); break
            if found: best=(W,found[0],found[1]); break
        P('narrow N=%d minimal width W=%d window=[%d,%d]'%(N,best[0],best[1],best[2]) if best else 'N=%d none'%N)
if k=='block':
    # 2x2 block sums prime on R x C torus with labels 1..RC
    from pysat.formula import IDPool
    from pysat.card import CardEnc,EncType
    for R,C in [(2,2),(2,3),(2,4),(3,3),(3,4),(4,4),(4,5),(5,5),(4,6),(6,6),(6,8),(8,8)]:
        N=R*C; V=[(r,c) for r in range(R) for c in range(C)]
        # parity pattern first via SAT then full via SAT with 4-ary constraints encoded through enumeration is heavy; use CSP via pysat with aux: forbid combos is too many. Use simple search on parity + local search.
        P('block skip',R,C)
