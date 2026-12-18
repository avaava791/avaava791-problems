import sys, itertools, math, time
from pysat.solvers import Cadical153
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool
def lines(n,minpts=2):
    pts=[(x,y) for x in range(n) for y in range(n)]
    L=set()
    for (a,b),(c,d) in itertools.combinations(pts,2):
        dx,dy=c-a,d-b; g=math.gcd(dx,dy); dx//=g; dy//=g
        # normalize line: set of points on it
        S=frozenset((x,y) for (x,y) in pts if (x-a)*dy-(y-b)*dx==0)
        L.add(S)
    return [l for l in L if len(l)>=minpts]
def solve(n,minpts=2):
    L=lines(n,minpts); var=lambda x,y:x*n+y+1
    lo=1
    k=lo
    while True:
        s=Cadical153()
        for l in L: s.add_clause([var(x,y) for x,y in l])
        cnf=CardEnc.atmost(list(range(1,n*n+1)),bound=k,top_id=n*n,encoding=EncType.seqcounter)
        for c in cnf.clauses: s.add_clause(c)
        if s.solve():
            m=s.get_model(); sol=[(v-1)//n for v in m[:n*n] if v>0]
            P=[((v-1)//n,(v-1)%n) for v in m[:n*n] if v>0]
            s.delete(); return k,P,len(L)
        s.delete(); k+=1
if __name__=="__main__":
 for n in range(2,int(sys.argv[1])+1):
      t=time.time(); k,P,nl=solve(n,int(sys.argv[2]) if len(sys.argv)>2 else 2)
      print(n,k,nl,round(time.time()-t,1),sorted(P),flush=True)
