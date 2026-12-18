import sys,itertools,time
from signed import placements
from tt import PIECES
from pysat.solvers import Cadical153
from pysat.card import CardEnc, EncType
from threading import Timer
def maxpack(p,m,n,tl=60):
    pl=placements(PIECES[p],m,n); N=m*n; cov=[[] for _ in range(N)]
    for k,c in enumerate(pl):
        for x in c: cov[x].append(k+1)
    best=None
    k=N//len(PIECES[p])
    while k>0:
        s=Cadical153()
        for x in range(N):
            for a,b in itertools.combinations(cov[x],2): s.add_clause([-a,-b])
        cnf=CardEnc.atleast(list(range(1,len(pl)+1)),bound=k,top_id=len(pl),encoding=EncType.seqcounter)
        for c in cnf.clauses: s.add_clause(c)
        t=Timer(tl,lambda:s.interrupt());t.start(); r=s.solve_limited(expect_interrupt=True);t.cancel();s.delete()
        if r: return k
        if r is None: return f'<{k+1}?'
        k-=1
for m,n in eval(sys.argv[2]):
    t=time.time(); k=maxpack(sys.argv[1],m,n); print(sys.argv[1],m,n,'maxpack',k,'gap',(m*n-4*k) if isinstance(k,int) else '?',round(time.time()-t,1),flush=True)
