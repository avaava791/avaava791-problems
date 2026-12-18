import sys, networkx as nx
from sympy import isprime, Matrix, ZZ, factorint
from sympy.matrices.normalforms import invariant_factors
def crit(G):
    V=sorted(G); idx={v:i for i,v in enumerate(V)}
    L=[[0]*len(V) for _ in V]
    for u,w in G.edges():
        i,j=idx[u],idx[w]; L[i][j]-=1; L[j][i]-=1; L[i][i]+=1; L[j][j]+=1
    M=Matrix([r[1:] for r in L[1:]])
    inv=[int(x) for x in invariant_factors(M,domain=ZZ)]
    return [d for d in inv if d!=1]
kind=sys.argv[1]
for n in range(3,int(sys.argv[2])+1):
    if kind=='ps': G=nx.Graph(); G.add_nodes_from(range(1,n+1)); G.add_edges_from((a,b) for a in range(1,n+1) for b in range(a+1,n+1) if isprime(a+b))
    if kind=='cop': G=nx.Graph(); G.add_nodes_from(range(1,n+1)); G.add_edges_from((a,b) for a in range(1,n+1) for b in range(a+1,n+1) if __import__('math').gcd(a,b)==1)
    if kind=='div': G=nx.Graph(); G.add_nodes_from(range(1,n+1)); G.add_edges_from((a,b) for a in range(1,n+1) for b in range(a+1,n+1) if b%a==0)
    c=crit(G)
    print(n, 'rank',len(c), c if len(c)<6 else c[:3]+['...']+c[-2:], flush=True)
