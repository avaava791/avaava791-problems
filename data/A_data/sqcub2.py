from lib import *
import math, networkx as nx
f=lambda a,b: math.isqrt(a+b)**2==a+b
for N in [40,60,80,100,128,160]:
    G=nx.random_regular_graph(3,N,seed=N); 
    c4=sum(1 for _ in nx.simple_cycles(G,length_bound=4) )
    st,t,_=embed(list(G.nodes()),list(G.edges()),range(1,N+1),f,tl=40); print('sq random cubic',N,'short cycles',c4,st,round(t,1),flush=True)
# hamilton cycle plus perfect matching of long chords: C_N + i~i+N/2 (Mobius-like) 
for N in [40,60,80,100]:
    V=list(range(N)); E=[(i,(i+1)%N) for i in range(N)]+[(i,i+N//2) for i in range(N//2)]
    st,t,_=embed(V,E,range(1,N+1),f,tl=40); print('sq Mobius ladder',N,st,round(t,1),flush=True)
