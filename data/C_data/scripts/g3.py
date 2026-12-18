import sys,time; sys.path.insert(0,'/root/npC'); import gens
from msat import two_color
shape=eval(sys.argv[1])
for n in range(int(sys.argv[2]),int(sys.argv[3])):
    N,E=gens.gallai_tri(n,shape); t=time.time()
    r,_=two_color(N,E,timelimit=100,k=3)
    print(shape,'3col n=',n,{True:'COLORABLE',False:'FORCED',None:'timeout'}[r],round(time.time()-t,1),flush=True)
    if r is not True: break
