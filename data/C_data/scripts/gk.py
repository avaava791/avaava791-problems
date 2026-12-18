import sys; sys.path.insert(0,'/root/npC'); import gens
from msat import two_color
a,b=int(sys.argv[1]),int(sys.argv[2])
n=2
while n<80:
    N,E=gens.gallai_tri(n,[(0,0),(a,0),(0,b)])
    r,_=two_color(N,E,timelimit=60)
    if r is False: print('a,b',a,b,'Gamma=',n,flush=True); break
    if r is None: print('a,b',a,b,'timeout at',n); break
    n+=1
