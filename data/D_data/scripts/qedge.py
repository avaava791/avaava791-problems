import random, sys, math
from sympy import isprime
sys.path.insert(0,'/root/npD')
from qn import cube
PR=None
def run(V,E,seed,iters=400000):
    global PR
    m=len(E); rnd=random.Random(seed)
    maxs=m*len(V)
    PR=[isprime(s) for s in range(maxs*2)]
    lab=list(range(1,m+1)); rnd.shuffle(lab)
    inc={v:[] for v in V}
    for i,(u,w) in enumerate(E): inc[u].append(i); inc[w].append(i)
    S={v:sum(lab[i] for i in inc[v]) for v in V}
    bad=sum(1 for v in V if not PR[S[v]])
    T=1.0
    for it in range(iters):
        if bad==0: return lab
        i,j=rnd.randrange(m),rnd.randrange(m)
        if i==j: continue
        d=lab[j]-lab[i]
        aff={}
        for v in E[i]: aff[v]=aff.get(v,0)+d
        for v in E[j]: aff[v]=aff.get(v,0)-d
        nb=bad
        for v,dd in aff.items():
            if dd==0: continue
            nb+= (not PR[S[v]+dd]) - (not PR[S[v]])
        if nb<=bad or rnd.random()<math.exp((bad-nb)/T):
            for v,dd in aff.items(): S[v]+=dd
            lab[i],lab[j]=lab[j],lab[i]; bad=nb
        T=max(0.05,T*0.99999)
    return None
if __name__=="__main__":
 for n in range(2,int(sys.argv[1])+1):
     V,E=cube(n); found=None
     for s in range(20):
         r=run(V,E,s)
         if r: found=r; break
     print('Q%d'%n,'edges',len(E),'found' if found else 'not found', found if found and n<=3 else '',flush=True)
