import numpy as np, collections
L=8*10**6+10
spf=np.zeros(L,dtype=np.int64)
for p in range(2,int(L**.5)+1):
    if spf[p]==0:
        m=spf[p*p::p]; idx=np.where(m==0)[0]; m[idx]=p; spf[p*p::p]=m
z=spf==0; spf[z]=np.arange(L)[z]
gpf=np.ones(L,dtype=np.int64); sopf=np.zeros(L,dtype=np.int64); sopfr=np.zeros(L,dtype=np.int64)
primes=np.nonzero((spf==np.arange(L)))[0]; primes=primes[primes>=2]
for p in primes.tolist():
    gpf[p::p]=p; sopf[p::p]+=p
    q=p
    while q<L: sopfr[q::q]+=p; q*=p
gpf=gpf.tolist(); sopf=sopf.tolist(); sopfr=sopfr.tolist(); spf=spf.tolist()
maps={
 "sopfr(n-1)+sopfr(n+1)":(lambda n: sopfr[n-1]+sopfr[n+1],3),
 "gpf(n)+gpf(n+1)+gpf(n+2)":(lambda n: gpf[n]+gpf[n+1]+gpf[n+2],2),
 "gpf(n-1)+gpf(n+1)+1":(lambda n: gpf[n-1]+gpf[n+1]+1,3),
 "gpf(n-1)+gpf(n+1)-1":(lambda n: gpf[n-1]+gpf[n+1]-1,3),
 "gpf(n-1)+lpf(n+1)":(lambda n: gpf[n-1]+spf[n+1],3),
 "sopf(n)+sopf(n+1)":(lambda n: sopf[n]+sopf[n+1],2),
 "gpf(n-1)+2gpf(n)+gpf(n+1) /2?":(lambda n: (gpf[n-1]+gpf[n+1]+2*gpf[n])//2,3),
 "gpf(n^2-1)+gpf(n)":(lambda n: max(gpf[n-1],gpf[n+1])+gpf[n],3),
}
for name,(f,lo) in maps.items():
    res={}; cnt=collections.Counter()
    for n0 in range(lo,10**6):
        x=n0; path=[]; ps={}
        while True:
            if x in res: r=res[x]; break
            if x in ps:
                c=path[ps[x]:]; r=(min(c),len(c)); break
            if x+3>=L or x<lo: r=('esc',0); break
            ps[x]=len(path); path.append(x); x=f(x)
        for y in path: res[y]=r
        cnt[r]+=1
    print(name, sorted(cnt.items(),key=lambda t:-t[1])[:10], "ncycles",len(cnt), flush=True)
