from pysat.solvers import Cadical153
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool
def sat_ham(adj, cycle=True, timeout=None):
    V=sorted(adj); n=len(V); idx={v:i for i,v in enumerate(V)}
    pool=IDPool(); x=lambda i,p: pool.id((i,p))
    cl=[]
    for i in range(n):
        cl.append([x(i,p) for p in range(n)])
        for p in range(n):
            for q in range(p+1,n): cl.append([-x(i,p),-x(i,q)])
    for p in range(n):
        cl.append([x(i,p) for i in range(n)])
        for i in range(n):
            for j in range(i+1,n): cl.append([-x(i,p),-x(j,p)])
    L = n if cycle else n-1
    for i,v in enumerate(V):
        nb=[idx[w] for w in adj[v]]
        for p in range(L):
            q=(p+1)%n
            cl.append([-x(i,p)]+[x(j,q) for j in nb])
    if cycle: cl.append([x(0,0)])
    s=Cadical153(bootstrap_with=cl)
    r=s.solve()
    if not r: return None
    m=set(l for l in s.get_model() if l>0)
    order=[None]*n
    for i in range(n):
        for p in range(n):
            if x(i,p) in m: order[p]=V[i]
    return order
