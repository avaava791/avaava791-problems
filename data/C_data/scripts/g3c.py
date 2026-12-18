import sys,time; sys.path.insert(0,'/root/npC'); import gens
from pysat.solvers import Solver
shape=eval(sys.argv[1]); n=int(sys.argv[2]); k=3
N,E=gens.gallai_tri(n,shape)
var=lambda v,c: v*k+c+1
cl=[[var(v,c) for c in range(k)] for v in range(N)]
for v in range(N):
    for a in range(k):
        for b in range(a+1,k): cl.append([-var(v,a),-var(v,b)])
for e in E:
    for c in range(k): cl.append([-var(v,c) for v in e])
s=Solver(name='cd19',bootstrap_with=cl); s.add_clause([var(0,0)])
# break color symmetry: point 1 colored 0 or 1
s.add_clause([var(1,0),var(1,1)])
t=time.time(); r=s.solve(); print(shape,'3col n=',n,'COLORABLE' if r else 'FORCED',round(time.time()-t,1),flush=True)
