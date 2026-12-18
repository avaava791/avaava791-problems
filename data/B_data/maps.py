import numpy as np, sys
L=4*10**6+10
spf=np.zeros(L,dtype=np.int64)
for p in range(2,int(L**.5)+1):
    if spf[p]==0:
        m=spf[p*p::p]; idx=np.where(m==0)[0]; m[idx]=p; spf[p*p::p]=m
spf[(spf==0)]=np.arange(L)[spf==0]
spf=spf.tolist()
def fac(n):
    d={}
    while n>1:
        p=spf[n]; d[p]=d.get(p,0)+1; n//=p
    return d
def lpfgpf(n):
    d=fac(n); return min(d)+max(d)
def radmap(n):
    d=fac(n); r=1
    for p in d: r*=p
    return r+n//r
def gpf(n): return max(fac(n)) if n>1 else 1
def m7(n): return gpf(n-1)+gpf(n+1)
def phi_tau(n):
    d=fac(n); ph=1;t=1
    for p,e in d.items(): ph*=p**(e-1)*(p-1); t*=e+1
    return ph+t
def sig_tau(n):
    d=fac(n); s=1;t=1
    for p,e in d.items(): s*=(p**(e+1)-1)//(p-1); t*=e+1
    return s-t
def cycles(f,lo,hi,cap):
    seen={}; cyc=set(); esc=0
    for n0 in range(lo,hi):
        x=n0; path=[]; ps={}
        while True:
            if x in seen: break
            if x in ps:
                c=tuple(path[ps[x]:]); m=c.index(min(c)); cyc.add(c[m:]+c[:m]); break
            if x>=cap: esc+=1; break
            ps[x]=len(path); path.append(x); x=f(x)
        for y in path: seen[y]=1
    return cyc,esc
for name,f,lo in [("lpf+gpf",lpfgpf,2),("rad+n/rad",radmap,1),("gpf(n-1)+gpf(n+1)",m7,3),("phi+tau",phi_tau,1),("sigma-tau",sig_tau,2)]:
    cyc,esc=cycles(f,lo,10**6,L-2)
    print(name,"cycles:",sorted(cyc,key=len)[:12],"num",len(cyc),"escaped cap",esc)
