import sys,time
from ds import colorable, conds
k=int(sys.argv[1]); Ns=eval(sys.argv[2])
for N in Ns:
    t=time.time(); r=colorable(N,k,conds['and0'],150); print(k,N,r,round(time.time()-t,1),flush=True)
