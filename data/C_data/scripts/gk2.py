import sys; sys.path.insert(0,'/root/npC'); import gens
from msat import two_color
shape=eval(sys.argv[1])
n=2
while n<60:
    N,E=gens.gallai_tri(n,shape)
    r,_=two_color(N,E,timelimit=60)
    if r is False: print(shape,'Gamma=',n,flush=True); break
    if r is None: print(shape,'timeout at',n); break
    n+=1
