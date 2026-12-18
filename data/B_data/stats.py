import sys
a=[int(x) for x in open(sys.argv[1])]
N=len(a)
used=set();lo=1;mx=0
fixed=[i+1 for i,v in enumerate(a) if v==i+1]
checkpoints=[N//100,N//10,N//2,N]
s=set()
out=[]
lo=1
for i,v in enumerate(a):
    s.add(v)
    while lo in s: lo+=1
    if i+1 in checkpoints: out.append((i+1,lo,max(a[:i+1])))
print("N",N,"smallest-missing/max:",out)
print("fixed points count",len(fixed),"last",fixed[-5:])
import statistics
print("a(n)/n at tail mean", statistics.mean(a[k]/(k+1) for k in range(N//2,N)), "max ratio", max(a[k]/(k+1) for k in range(100,N)))
