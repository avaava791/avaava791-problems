import sys, itertools
from tt import PIECES, orients
from pysat.solvers import Glucose4
def tile_b(p,m,n,budget):
    pl=set()
    for o in orients(p,True):
        for i in range(m):
            for j in range(n):
                c=tuple(sorted(((i+a)%m)*n+(j+b)%n for a,b in o))
                if len(set(c))==len(p): pl.add(c)
    pl=list(pl); cov=[[] for _ in range(m*n)]
    for k,c in enumerate(pl):
        for x in c: cov[x].append(k+1)
    s=Glucose4()
    for x in range(m*n):
        if not cov[x]: return False
        s.add_clause(cov[x])
        for a,b in itertools.combinations(cov[x],2): s.add_clause([-a,-b])
    s.conf_budget(budget); r=s.solve_limited(); s.delete(); return r
if __name__=='__main__':
    M=int(sys.argv[2]); B=int(sys.argv[3])
    for name in sys.argv[1].split(','):
        p=PIECES[name]; print(name,flush=True)
        for m in range(1,M+1):
            row=[]
            for n in range(1,M+1):
                if n<m: row.append(' '); continue
                if (m*n)%len(p): row.append('.'); continue
                r=tile_b(p,m,n,B); row.append({True:'Y',False:'N',None:'?'}[r])
            print(f'{m:2d} '+''.join(row),flush=True)
