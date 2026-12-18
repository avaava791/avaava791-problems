import sys, time, math
sys.path.insert(0,'/root/npD')
from sathc import sat_ham
def lcm(a,b): return a*b//math.gcd(a,b)
def test(n,T,cyc):
    adj={v:set(w for w in range(1,n+1) if w!=v and lcm(v,w)<=T) for v in range(1,n+1)}
    return sat_ham(adj,cyc)
cyc = sys.argv[1]=='c'
res=[]
for n in range(2,int(sys.argv[2])+1):
    vals=sorted(set(lcm(a,b) for a in range(1,n+1) for b in range(a+1,n+1)))
    lo,hi=0,len(vals)-1
    # lower bound: binary search
    while lo<hi:
        mid=(lo+hi)//2
        if test(n,vals[mid],cyc): hi=mid
        else: lo=mid+1
    res.append(vals[lo]); print(n,vals[lo],flush=True)
print(','.join(map(str,res)))
