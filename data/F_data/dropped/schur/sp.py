import sys,time
from pysat.solvers import Cadical153
def test(N,with_y=True):
    s=Cadical153(); v=lambda x:x
    cnt=0
    for x in range(2,N+1):
        for y in range(x+1,N//x+1):
            S={x,x+y,x*y} | ({y} if with_y else set())
            s.add_clause([v(z) for z in S]); s.add_clause([-v(z) for z in S]); cnt+=1
    r=s.solve(); m=s.get_model() if r else None; s.delete(); return r,cnt,m
if __name__=="__main__":
 for N in eval(sys.argv[1]):
  if 1:
    t=time.time(); r,c,m=test(N, sys.argv[2]=='xy4'); print(N,r,c,round(time.time()-t,1),flush=True)
