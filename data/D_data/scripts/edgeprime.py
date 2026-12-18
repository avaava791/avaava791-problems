import networkx as nx, sys, itertools, random
from sympy import isprime
sys.setrecursionlimit(10000)
PR=[isprime(s) for s in range(2000)]
def exact(G):
    E=list(G.edges()); m=len(E); V=list(G.nodes())
    # order edges so vertices complete early: BFS order
    order=[]; seen=set()
    for v in sorted(V,key=lambda v:-G.degree(v)):
        for e in G.edges(v):
            k=tuple(sorted(e))
            if k not in seen: seen.add(k); order.append(k)
    E=order
    rem={v:G.degree(v) for v in V}; S={v:0 for v in V}
    used=[False]*(m+1)
    # last edge index touching vertex
    def rec(i):
        if i==m: return True
        u,w=E[i]
        for a in range(1,m+1):
            if used[a]: continue
            S[u]+=a; S[w]+=a; rem[u]-=1; rem[w]-=1
            ok=(rem[u]>0 or PR[S[u]]) and (rem[w]>0 or PR[S[w]])
            if ok:
                used[a]=True
                if rec(i+1): return True
                used[a]=False
            S[u]-=a; S[w]-=a; rem[u]+=1; rem[w]+=1
        return False
    return rec(0)
def parity_ok(G):
    m=G.number_of_edges(); n=G.number_of_nodes()
    if n%2: return False
    # need spanning subgraph with all degrees odd and exactly ceil(m/2) edges: brute force over edge subsets for small m
    E=list(G.edges()); k=(m+1)//2
    for sub in itertools.combinations(range(m),k):
        deg={v:0 for v in G}
        for i in sub:
            deg[E[i][0]]+=1; deg[E[i][1]]+=1
        if all(d%2 for d in deg.values()): return True
    return False
res=[]
for G in nx.graph_atlas_g()[1:]:
    if G.number_of_nodes()<2 or not nx.is_connected(G): continue
    if min(d for _,d in G.degree())<2: continue
    if G.number_of_edges()>11 or G.number_of_nodes()>int(sys.argv[1]): continue
    p=parity_ok(G)
    e=exact(G)
    if p!=e: res.append((G.number_of_nodes(),G.number_of_edges(),p,e,sorted(G.edges())))
    if e and not p: print('labelable but parity fails?!',G.edges())
print('mismatches (parity ok but not labelable):',len(res))
for r in res[:20]: print(r)
