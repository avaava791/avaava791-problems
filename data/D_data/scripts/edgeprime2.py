import networkx as nx, sys, random, itertools
sys.path.insert(0,'/root/npD')
from qedge import run
import qedge
def sa(G,tries=30,iters=200000):
    V=list(G.nodes()); E=[tuple(e) for e in G.edges()]
    for s in range(tries):
        r=run(V,E,s,iters)
        if r: return True
    return False
def parity_possible(G):
    # existence of odd-degree spanning subgraph with exactly ceil(m/2) edges via ILP-free check: use SAT with cardinality
    from pysat.solvers import Minisat22
    from pysat.card import CardEnc, EncType
    from pysat.formula import IDPool
    if G.number_of_nodes()%2: return False
    E=list(G.edges()); m=len(E); k=(m+1)//2
    pool=IDPool(); x=lambda i: pool.id(('e',i)); cl=[]
    cl+=CardEnc.equals([x(i) for i in range(m)],k,vpool=pool,encoding=EncType.seqcounter).clauses
    for v in G:
        inc=[i for i,(a,b) in enumerate(E) if v in (a,b)]
        # xor of inc = 1
        for bits in itertools.product([0,1],repeat=len(inc)):
            if sum(bits)%2==0:
                cl.append([ (-x(i) if b else x(i)) for i,b in zip(inc,bits)])
    return Minisat22(bootstrap_with=cl).solve()
tests={}
for n in [4,6,8,10]: tests[f'K{n}']=nx.complete_graph(n)
for a,b in [(2,2),(2,4),(3,3),(4,4),(3,5),(2,6),(5,5),(4,6)]: tests[f'K{a},{b}']=nx.complete_bipartite_graph(a,b)
for n in [6,8,10,12]: tests[f'W{n}']=nx.wheel_graph(n)
tests['Petersen']=nx.petersen_graph(); tests['prism6']=nx.circular_ladder_graph(3); tests['prism8']=nx.circular_ladder_graph(4)
tests['K4-e']=nx.complete_graph(4); tests['K4-e'].remove_edge(0,1)
tests['grid4x4']=nx.grid_2d_graph(4,4); tests['torus4x4']=nx.grid_2d_graph(4,4,periodic=True)
tests['octahedron']=nx.octahedral_graph(); tests['dodeca']=nx.dodecahedral_graph(); tests['icosa']=nx.icosahedral_graph()
for name,G in tests.items():
    p=parity_possible(G); s=sa(G) if p else None
    print(name,'n',G.number_of_nodes(),'m',G.number_of_edges(),'parityOK',p,'found',s,flush=True)
