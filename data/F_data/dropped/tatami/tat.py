import sys,itertools,time
from pysat.solvers import Cadical153
def tatami(m,n,twist=0):
    # dominoes on m x n torus; var for each domino; exact cover; no grid point where 4 tiles meet.
    dom=[];idx={}
    for i in range(m):
        for j in range(n):
            a=i*n+j
            for (di,dj) in ((0,1),(1,0)):
                b=((i+di)%m)*n+(j+dj)%n
                key=frozenset((a,b))
                if a==b or key in idx and False: pass
                dom.append((a,b)); idx.setdefault(key,[]).append(len(dom))
    s=Cadical153(); cov=[[] for _ in range(m*n)]
    for k,(a,b) in enumerate(dom):
        cov[a].append(k+1); 
        if b!=a: cov[b].append(k+1)
    for x in range(m*n):
        s.add_clause(cov[x])
        for p,q in itertools.combinations(cov[x],2): s.add_clause([-p,-q])
    # grid point at lower-right corner of cell (i,j): cells (i,j),(i,j+1),(i+1,j),(i+1,j+1). 4 tiles meet iff none of the 4 internal edges around the point is covered by a domino
    def d(a,b):
        return [v for v in idx.get(frozenset((a,b)),[])]
    for i in range(m):
        for j in range(n):
            c=lambda di,dj: ((i+di)%m)*n+(j+dj)%n
            edges=[(c(0,0),c(0,1)),(c(1,0),c(1,1)),(c(0,0),c(1,0)),(c(0,1),c(1,1))]
            cl=[]
            for a,b in edges: cl+=d(a,b)
            s.add_clause(cl)
    r=s.solve(); s.delete(); return r
M=int(sys.argv[1])
for m in range(2,M+1):
    row=''
    for n in range(2,M+1):
        if n<m: row+=' '; continue
        if (m*n)%2: row+='.'; continue
        row+='Y' if tatami(m,n) else 'N'
    print(f'{m:2d} '+row,flush=True)
