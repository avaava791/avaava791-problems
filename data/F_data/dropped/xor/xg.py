import sys, itertools, networkx as nx, time
from pysat.solvers import Cadical153
from pysat.card import CardEnc, EncType
def solve_tree(T,k):
    n=2**k; V=list(T.nodes()); E=list(T.edges()); idx={v:i for i,v in enumerate(V)}
    x=lambda v,a: idx[v]*n+a+1   # vertex v gets label a
    top=n*n; cl=[]
    for v in V:
        cl+=CardEnc.equals([x(v,a) for a in range(n)],1,top_id=top,encoding=EncType.pairwise).clauses
    for a in range(n):
        cl+=CardEnc.atmost([x(v,a) for v in V],1,top_id=top,encoding=EncType.pairwise).clauses
    # edge label vars y(e,c), c in 1..n-1
    ycount=top; y={}
    for ei,(u,w) in enumerate(E):
        for c in range(1,n): ycount+=1; y[(ei,c)]=ycount
        for a in range(n):
            for c in range(1,n):
                # x(u,a) & y(e,c) -> x(w,a^c)
                cl.append([-x(u,a),-y[(ei,c)],x(w,a^c)])
        cl.append([y[(ei,c)] for c in range(1,n)])
    for c in range(1,n):
        for e1,e2 in itertools.combinations(range(len(E)),2): cl.append([-y[(e1,c)],-y[(e2,c)]])
    s=Cadical153(bootstrap_with=cl); s.add_clause([x(V[0],0)]); r=s.solve(); s.delete(); return r
k=int(sys.argv[1]); n=2**k; bad=[]; cnt=0; t=time.time()
for T in nx.nonisomorphic_trees(n):
    cnt+=1
    if not solve_tree(T,k):
        degs=sorted((d for _,d in T.degree()),reverse=True); bad.append(degs)
print('k',k,'trees',cnt,'failures',len(bad),round(time.time()-t,1))
for b in bad[:40]: print(b)
