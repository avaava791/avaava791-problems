import sys,time
from blk import lines
from pysat.formula import WCNF
from pysat.examples.rc2 import RC2
for n in range(3,int(sys.argv[1])+1):
    t=time.time(); L=lines(n,int(sys.argv[2])); w=WCNF()
    for l in L: w.append([x*n+y+1 for x,y in l])
    for v in range(1,n*n+1): w.append([-v],weight=1)
    r=RC2(w); m=r.compute(); P=sorted(((v-1)//n,(v-1)%n) for v in m if v>0)
    print(n,len(P),len(L),round(time.time()-t,1),P if n<=8 else '',flush=True); r.delete()
