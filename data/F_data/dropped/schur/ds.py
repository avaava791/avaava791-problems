import sys,time
from pysat.solvers import Cadical153
from threading import Timer
def colorable(N,k,cond,tl=100):
    v=lambda x,c:(x-1)*k+c+1
    s=Cadical153()
    for x in range(1,N+1):
        s.add_clause([v(x,c) for c in range(k)])
    s.add_clause([v(1,0)])
    for x in range(1,N+1):
        for y in range(x,N+1-x):
            if cond(x,y):
                z=x+y
                for c in range(k):
                    cl=list({-v(x,c),-v(y,c),-v(z,c)}); s.add_clause(cl)
    t=Timer(tl,lambda:s.interrupt());t.start()
    r=s.solve_limited(expect_interrupt=True);t.cancel();s.delete();return r
conds={'and0':lambda x,y:(x&y)==0 and x!=y,'schur':lambda x,y:True,'distinct':lambda x,y:x!=y}
if __name__=="__main__":
  name=sys.argv[1];k=int(sys.argv[2]);N=1
  cond=conds[name]
  # find largest N colorable (monotone in N)
  while True:
      r=colorable(N,k,cond)
      if r is None: print(name,k,'timeout at N',N);break
      if not r: print(name,k,'max colorable N =',N-1,flush=True);break
      N+=1
  