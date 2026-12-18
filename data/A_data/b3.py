import sys, itertools, random
from lib import *
import networkx as nx
k=sys.argv[1]
def P(*a): print(*a,flush=True)
if k=='gauss':
    f=lambda a,b:isprime(a*a+b*b)
    for R,C in [(2,4),(2,6),(4,4),(2,8),(4,6),(2,10),(6,6),(4,8),(2,12),(4,10),(6,8),(8,8),(6,10),(10,10),(12,12)]:
        V,E=torus((R,C)); st,t,_=embed(V,E,range(1,R*C+1),f,tl=150,sym=[((0,0),1)]); P('gauss torus',R,C,st,t)
if k=='eis':
    f=lambda a,b:isprime(a*a+a*b+b*b)
    for R,C in [(3,3),(3,4),(3,5),(4,4),(3,6),(4,5),(5,5),(3,7),(4,6),(5,6),(6,6),(5,7),(7,7),(6,8),(8,8),(9,9),(10,10)]:
        V,E=torus((R,C)); st,t,_=embed(V,E,range(1,R*C+1),f,tl=150,sym=[((0,0),1)]); P('eis torus',R,C,st,t)
if k=='sq':
    import math
    f=lambda a,b: math.isqrt(a+b)**2==a+b
    for R,C in [(3,3),(4,4),(5,5),(6,6),(7,7),(8,8),(9,9),(10,10),(11,11),(12,12),(13,13),(14,14),(15,15),(16,16),(18,18),(20,20)]:
        V,E=torus((R,C)); st,t,_=embed(V,E,range(1,R*C+1),f,tl=200); P('square torus',R,C,st,t)
if k=='sqgrid':
    import math
    f=lambda a,b: math.isqrt(a+b)**2==a+b
    for n in range(2,16):
        V,E=grid(n,n); st,t,_=embed(V,E,range(1,n*n+1),f,tl=120); P('square flat grid',n,st,t)
if k=='knight':
    f=lambda a,b:isprime(a+b)
    for R,C in [(3,4),(4,4),(3,6),(4,5),(4,6),(5,5),(5,6),(6,6),(6,7),(7,7),(7,8),(8,8),(9,9),(10,10),(11,11),(12,12),(14,14),(16,16)]:
        V=[(r,c) for r in range(R) for c in range(C)]
        E=[(u,v) for u in V for v in V if u<v and {abs(u[0]-v[0]),abs(u[1]-v[1])}=={1,2}]
        st,t,_=embed(V,E,range(1,R*C+1),f,tl=150); P('knight',R,C,st,t)
if k=='cube':
    f=lambda a,b:isprime(a+b)
    for d in [3,4,5]:
        V=list(range(2**d)); E=[(v,v^(1<<i)) for v in V for i in range(d) if v<v^(1<<i)]
        N=2**d
        while True:
            st,t,_=embed(V,E,range(1,N+1),f,tl=200,bij=False)
            P('Q%d into [1..%d]'%(d,N),st,t)
            if st!='UNSAT': break
            N+=1
if k=='trees':
    f=lambda a,b:isprime(a+b)
    random.seed(1)
    for n in [10,14,20,30,40,60,80,100]:
        cnt=0; bad=[]
        tries=0
        while cnt<30 and tries<5000:
            tries+=1
            T=nx.random_labeled_tree(n,seed=random.randrange(10**9))
            if max(d for _,d in T.degree())>3: continue
            c=nx.bipartite.color(T)
            if sum(c.values())!=n//2: continue
            cnt+=1
            st,t,_=embed(list(T.nodes()),list(T.edges()),range(1,n+1),f,tl=60)
            if st!='SAT': bad.append((st,sorted(d for _,d in T.degree())))
        P('trees maxdeg<=3 balanced n=',n,'tested',cnt,'failures',bad)
if k=='trees_small':
    # exhaustive over all balanced trees with maxdeg<=3 up to n=16
    f=lambda a,b:isprime(a+b)
    for n in range(4,19,2):
        tot=0; bad=[]
        for T in nx.nonisomorphic_trees(n):
            if max(d for _,d in T.degree())>3: continue
            c=nx.bipartite.color(T)
            if sum(c.values())!=n//2: continue
            tot+=1
            st,t,_=embed(list(T.nodes()),list(T.edges()),range(1,n+1),f,tl=60)
            if st!='SAT': bad.append((st,sorted(T.edges())))
        P('balanced trees maxdeg<=3 n=',n,'count',tot,'nonlabelable',len(bad),bad[:3])
if k=='trees_star':
    # balanced trees with any max degree: which fail? n<=14
    f=lambda a,b:isprime(a+b)
    for n in range(4,17,2):
        tot=0; bad=[]
        for T in nx.nonisomorphic_trees(n):
            c=nx.bipartite.color(T)
            if sum(c.values())!=n//2: continue
            tot+=1
            st,t,_=embed(list(T.nodes()),list(T.edges()),range(1,n+1),f,tl=60)
            if st!='SAT': bad.append(max(d for _,d in T.degree()))
        P('all balanced trees n=',n,'count',tot,'nonlabelable',len(bad),'maxdegs of failures',sorted(bad))
if k=='cubic':
    f=lambda a,b:isprime(a+b)
    random.seed(2)
    for n2 in [8,10,12,14,16,20,24,30,40,50,60,80,100]:
        bad=[]; tested=0
        for trial in range(25):
            # random cubic bipartite: union of 3 random perfect matchings without repeats
            n=n2//2
            for _ in range(1000):
                Es=set()
                ok=True
                for m in range(3):
                    p=list(range(n)); random.shuffle(p)
                    for i in range(n):
                        e=(('a',i),('b',p[i]))
                        if e in Es: ok=False
                        Es.add(e)
                if ok: break
            G=nx.Graph(); G.add_edges_from(Es)
            if not nx.is_connected(G): continue
            tested+=1
            V=list(G.nodes()); st,t,_=embed(V,list(G.edges()),range(1,n2+1),f,tl=60)
            if st!='SAT': bad.append(st)
        P('random connected cubic bipartite',n2,'tested',tested,'fail',bad)
if k=='cubic_all':
    # all connected cubic bipartite graphs on small orders via networkx atlas? use generation by brute: orders 6,8,10,12 via geng not available -> random many
    pass
if k=='hex':
    f=lambda a,b:isprime(a+b)
    # honeycomb torus: brick-wall representation R x C grid, horizontal wrap edges all, vertical edge only when (r+c) even
    for R,C in [(2,4),(4,4),(2,6),(4,6),(6,6),(4,8),(6,8),(8,8),(10,10),(12,12)]:
        V=[(r,c) for r in range(R) for c in range(C)]; E=set()
        for r,c in V:
            E.add(tuple(sorted(((r,c),(r,(c+1)%C)))))
            if (r+c)%2==0: E.add(tuple(sorted(((r,c),((r+1)%R,c)))))
        st,t,_=embed(V,sorted(E),range(1,R*C+1),f,tl=100); P('honeycomb torus',R,C,st,t)
if k=='tridiff':
    f=lambda a,b:isprime(abs(a-b))
    for n in range(2,16):
        V=[(i,j) for i in range(n) for j in range(i+1)]
        S=set(V); E=[]
        for i,j in V:
            for di,dj in ((0,1),(1,0),(1,1)):
                w=(i+di,j+dj)
                if w in S: E.append(((i,j),w))
        st,t,_=embed(V,E,range(1,len(V)+1),f,tl=100); P('triangle board |a-b| prime side',n,st,t)
if k=='kingdiff':
    f=lambda a,b:isprime(abs(a-b))
    for n in range(2,14):
        V=[(i,j) for i in range(n) for j in range(n)]; S=set(V); E=[]
        for i,j in V:
            for di,dj in ((0,1),(1,0),(1,1),(1,-1)):
                w=(i+di,j+dj)
                if w in S: E.append(((i,j),w))
        st,t,_=embed(V,E,range(1,n*n+1),f,tl=100); P('king grid |a-b| prime',n,st,t)
if k=='tritorusdiff':
    f=lambda a,b:isprime(abs(a-b))
    for R,C in [(3,3),(3,4),(4,4),(4,5),(5,5),(5,6),(6,6),(7,7),(8,8),(9,9),(10,10)]:
        V=[(r,c) for r in range(R) for c in range(C)]; E=set()
        for r,c in V:
            for dr,dc in ((0,1),(1,0),(1,1)):
                w=((r+dr)%R,(c+dc)%C); 
                if w!=(r,c): E.add(tuple(sorted(((r,c),w))))
        st,t,_=embed(V,sorted(E),range(1,R*C+1),f,tl=100); P('triangular torus |a-b| prime',R,C,st,t)
if k=='torusdiff':
    f=lambda a,b:isprime(abs(a-b))
    for R,C in [(3,3),(3,4),(4,4),(3,5),(4,5),(5,5),(6,6),(7,7),(8,8),(10,10)]:
        V,E=torus((R,C)); st,t,_=embed(V,E,range(1,R*C+1),f,tl=100); P('square torus |a-b| prime',R,C,st,t)
if k=='p2p':
    f=lambda a,b:isprime(a+b) or ((a+b)%2==0 and isprime((a+b)//2))
    for R,C in [(3,3),(3,4),(4,4),(4,5),(5,5),(6,6),(7,7),(8,8),(9,9),(10,10),(12,12)]:
        V=[(r,c) for r in range(R) for c in range(C)]; E=set()
        for r,c in V:
            for dr,dc in ((0,1),(1,0),(1,1)):
                w=((r+dr)%R,(c+dc)%C)
                if w!=(r,c): E.add(tuple(sorted(((r,c),w))))
        st,t,_=embed(V,sorted(E),range(1,R*C+1),f,tl=120); P('tri torus p or 2p',R,C,st,t)
    for n in range(2,13):
        V=[(i,j) for i in range(n) for j in range(n)]; S=set(V); E=[]
        for i,j in V:
            for di,dj in ((0,1),(1,0),(1,1),(1,-1)):
                w=(i+di,j+dj)
                if w in S: E.append(((i,j),w))
        st,t,_=embed(V,E,range(1,n*n+1),f,tl=120); P('king grid p or 2p',n,st,t)
if k=='leyland':
    from hcpy import hamcycle
    f=lambda a,b: isprime(a**b+b**a)
    for n in range(3,61):
        st,c=hamcycle(range(1,n+1),f,exhaustive=True,timeout=100)
        P('leyland circle n=',n,st,c if st=='FOUND' else '')
if k=='3d':
    f=lambda a,b:isprime(a+b)
    for dims in [(2,2,2),(2,2,4),(2,2,6),(2,4,4),(2,2,8),(2,4,6),(4,4,4),(2,2,10),(2,6,6),(4,4,6),(2,4,8),(4,6,6),(4,4,8),(6,6,6),(2,2,2,2),(2,2,2,4),(2,2,4,4),(2,4,4,4)]:
        V,E=torus(dims); N=len(V)
        st,t,_=embed(V,E,range(1,N+1),f,tl=150); P('3d',dims,st,t)
