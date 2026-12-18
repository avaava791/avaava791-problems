import sys; sys.path.insert(0,'/root/npC'); import gens,time
from pysat.solvers import Solver
n=int(sys.argv[1]); N,E=gens.torus_axis_squares(n)
cl=[]
for e in E: cl+= [[v+1 for v in e],[-(v+1) for v in e]]
s=Solver(name='cd19',bootstrap_with=cl); s.add_clause([1])
t=time.time(); r=s.solve(); print('torus_axis_squares',n,'COLORABLE' if r else 'FORCED',round(time.time()-t,1),flush=True)
