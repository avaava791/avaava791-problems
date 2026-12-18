import sys,itertools,time; sys.path.insert(0,'/root/npC'); import gens
from pysat.solvers import Solver
from pysat.card import CardEnc,EncType
n=int(sys.argv[1]); k=int(sys.argv[2])
N,E=gens.grid_linf_dd(n)
cl=[[-(v+1) for v in e] for e in E]
enc=CardEnc.atleast(list(range(1,N+1)),bound=k,top_id=N,encoding=EncType.seqcounter)
s=Solver(name='cd19',bootstrap_with=cl+enc.clauses); t=time.time(); r=s.solve()
m=s.get_model() if r else None
print('linf n',n,'k',k,r,round(time.time()-t,1),[divmod(v,n) for v in range(N) if m and m[v]>0])
