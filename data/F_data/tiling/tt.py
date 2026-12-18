import sys, itertools
from pysat.solvers import Cadical153
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool
PIECES={
 'T4':[(0,0),(0,1),(0,2),(1,1)],
 'L4':[(0,0),(1,0),(2,0),(2,1)],
 'S4':[(0,0),(0,1),(1,1),(1,2)],
 'L3':[(0,0),(1,0),(1,1)],
 'X5':[(0,1),(1,0),(1,1),(1,2),(2,1)],
 'Y5':[(0,0),(1,0),(2,0),(3,0),(1,1)],
 'P5':[(0,0),(0,1),(1,0),(1,1),(2,0)],
 'W5':[(0,0),(1,0),(1,1),(2,1),(2,2)],
 'N5':[(0,0),(1,0),(1,1),(2,1),(3,1)],
 'F5':[(0,1),(0,2),(1,0),(1,1),(2,1)],
 'U5':[(0,0),(0,2),(1,0),(1,1),(1,2)],
 'V5':[(0,0),(1,0),(2,0),(2,1),(2,2)],
 'Z5':[(0,0),(0,1),(1,1),(2,1),(2,2)],
 'T5':[(0,0),(0,1),(0,2),(1,1),(2,1)],
 'L5':[(0,0),(1,0),(2,0),(3,0),(3,1)],
}
def orients(p,free=True):
    res=set()
    for r in range(4 if free else 1):
        for f in ([False,True] if free else [False]):
            q=[(y,x) for x,y in p] if f else list(p)
            for _ in range(r): q=[(y,-x) for x,y in q]
            mx=min(a for a,b in q); my=min(b for a,b in q)
            res.add(tuple(sorted((a-mx,b-my) for a,b in q)))
    return list(res)
def tileable(p,m,n,free=True,twist=0):
    # torus m rows x n cols; twist: going down from row m-1 shifts col by twist
    if (m*n)%len(p): return False
    pl=set()
    for o in orients(p,free):
        for i in range(m):
            for j in range(n):
                cells=[]
                for a,b in o:
                    r=i+a; c=j+b
                    c+= (r//m)*twist; r%=m; c%=n
                    cells.append(r*n+c)
                if len(set(cells))==len(cells): pl.add(tuple(sorted(cells)))
    pl=list(pl)
    cov=[[] for _ in range(m*n)]
    for k,c in enumerate(pl):
        for x in c: cov[x].append(k+1)
    s=Cadical153(); top=len(pl)
    for x in range(m*n):
        if not cov[x]: return False
        s.add_clause(cov[x])
        for a,b in itertools.combinations(cov[x],2): s.add_clause([-a,-b])
    r=s.solve(); s.delete(); return r
if __name__=='__main__':
    name=sys.argv[1]; M=int(sys.argv[2]); free=sys.argv[3]=='free' if len(sys.argv)>3 else True
    p=PIECES[name]
    for m in range(1,M+1):
        row=[]
        for n in range(1,M+1):
            if n<m: row.append(' '); continue
            if (m*n)%len(p): row.append('.'); continue
            row.append('Y' if tileable(p,m,n,free) else 'N')
        print(f'{m:2d} '+''.join(row),flush=True)
