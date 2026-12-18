import sys
from pysat.solvers import Cadical153
def col(N,k):
    v=lambda x,c:(x-1)*k+c+1
    s=Cadical153()
    for x in range(1,N+1): s.add_clause([v(x,c) for c in range(k)])
    s.add_clause([v(1,0)])
    for a in range(1,N+1):
        for d in range(a+1,N+1):
            # a<b<c<d? quadruple a+d=b+c with a<b<c<d
            for b in range(a+1,(a+d)//2+1):
                c=a+d-b
                if c<=b: continue
                for cc in range(k): s.add_clause([-v(a,cc),-v(b,cc),-v(c,cc),-v(d,cc)])
    r=s.solve(); s.delete(); return r
k=int(sys.argv[1]); N=4
while col(N,k): N+=1
print('colors',k,'threshold N =',N)
