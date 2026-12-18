import sys,time
from tt import *
from threading import Timer
from pysat.solvers import Cadical153
def tile_t(p,m,n,tl=60):
    pl=set()
    for o in orients(p,True):
        for i in range(m):
            for j in range(n):
                cells=tuple(sorted(((i+a)%m)*n+(j+b)%n for a,b in o))
                if len(set(cells))==len(p): pl.add(cells)
    pl=list(pl); cov=[[] for _ in range(m*n)]
    for k,c in enumerate(pl):
        for x in c: cov[x].append(k+1)
    s=Cadical153()
    for x in range(m*n):
        s.add_clause(cov[x])
        for a,b in itertools.combinations(cov[x],2): s.add_clause([-a,-b])
    t=Timer(tl,lambda: s.interrupt()); t.start()
    r=s.solve_limited(expect_interrupt=True); t.cancel(); s.delete(); return r
if __name__=="__main__":
  name=sys.argv[1]; ms=eval(sys.argv[2]); ns=eval(sys.argv[3])
  for m in ms:
      for n in ns:
          t0=time.time(); r=tile_t(PIECES[name],m,n)
          print(name,m,n,{True:'Y',False:'N',None:'?'}[r],round(time.time()-t0,1),flush=True)
  