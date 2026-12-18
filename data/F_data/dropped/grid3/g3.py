import sys,itertools,time,math
from pysat.solvers import Cadical153
from threading import Timer
def run(R,C,mode,tl=150):
    cells=[(i,j) for i in range(R) for j in range(C)]; N=len(cells); idx={c:k for k,c in enumerate(cells)}
    var={}; cnt=0
    for a in range(N):
        for b in range(a+1,N): cnt+=1; var[(a,b)]=cnt
    def lt(a,b): return var[(a,b)] if a<b else -var[(b,a)]
    s=Cadical153()
    for a,b,c in itertools.combinations(range(N),3):
        # transitivity both orientations
        s.add_clause([-lt(a,b),-lt(b,c),lt(a,c)]); s.add_clause([lt(a,b),lt(b,c),-lt(a,c)])
    dirs=set()
    for dx in range(-R,R+1):
        for dy in range(0,C+1):
            if (dx,dy)==(0,0): continue
            if dy==0 and dx<0: continue
            if mode=='rc' and dx!=0 and dy!=0: continue
            if mode=='rcd' and not (dx==0 or dy==0 or abs(dx)==dy): continue
            dirs.add((dx,dy))
    tri=0
    for (i,j) in cells:
        for dx,dy in dirs:
            p=(i+dx,j+dy); q=(i+2*dx,j+2*dy)
            if q in idx:
                a,b,c=idx[(i,j)],idx[p],idx[q]
                s.add_clause([-lt(a,b),-lt(b,c)]); s.add_clause([lt(a,b),lt(b,c)]); tri+=1
    t=Timer(tl,lambda:s.interrupt());t.start()
    r=s.solve_limited(expect_interrupt=True);t.cancel()
    sol=None
    if r:
        m=set(x for x in s.get_model() if x>0)
        rank=[sum(1 for b in range(N) if b!=a and ((a<b and var[(a,b)] not in m) or (a>b and var[(b,a)] in m))) for a in range(N)]
        # rank = number of cells smaller than a
        sol=[[rank[idx[(i,j)]]+1 for j in range(C)] for i in range(R)]
    s.delete(); return r,tri,sol
if __name__=='__main__':
    mode=sys.argv[1]
    for R,C in eval(sys.argv[2]):
        t=time.time(); r,tri,sol=run(R,C,mode); print(mode,R,C,r,tri,round(time.time()-t,1),sol if (sol and R*C<=36) else '',flush=True)
