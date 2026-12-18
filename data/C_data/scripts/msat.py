# helper: maximum subset avoiding forbidden hyperedges; 2-coloring existence
import itertools, time, sys
from pysat.solvers import Solver
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool

def max_free_set(N, edges, fixed=None, lb=0, timelimit=110, extra=None, solver='g4'):
    """maximize |S|, S subset range(N), no edge fully inside S.
    fixed: list of vertices forced in (symmetry). returns (best, exact_bool, witness)"""
    t0=time.time()
    clauses=[[-(v+1) for v in e] for e in edges]
    if extra: clauses+=extra
    best=None; wit=None; k=max(lb,1)
    top=N
    exact=False
    while True:
        enc=CardEnc.atleast(lits=list(range(1,N+1)),bound=k,top_id=max(top,N),encoding=EncType.seqcounter if N<200 else EncType.totalizer)
        s=Solver(name=solver,bootstrap_with=clauses+enc.clauses)
        if fixed:
            for v in fixed: s.add_clause([v+1])
        # time limit via interrupt
        import threading
        rem=timelimit-(time.time()-t0)
        if rem<=0: s.delete(); break
        tm=threading.Timer(rem,lambda: s.interrupt()); tm.start()
        r=s.solve_limited(expect_interrupt=True)
        tm.cancel()
        if r is True:
            m=s.get_model(); sol=[v for v in range(N) if m[v]>0]
            best=len(sol); wit=sol; k=best+1
            if k>N: exact=True; s.delete(); break
        elif r is False:
            exact=True; s.delete(); break
        else:
            s.delete(); break
        s.delete()
    return best,exact,wit,time.time()-t0

def two_color(N, edges, timelimit=110, k=2, solver='g4'):
    """k-coloring of range(N) with no monochromatic edge. returns (True/False/None, coloring)"""
    import threading
    if k==2:
        cl=[]
        for e in edges:
            cl.append([v+1 for v in e]); cl.append([-(v+1) for v in e])
        s=Solver(name=solver,bootstrap_with=cl)
        s.add_clause([1])
        tm=threading.Timer(timelimit,lambda: s.interrupt()); tm.start()
        r=s.solve_limited(expect_interrupt=True); tm.cancel()
        m=s.get_model() if r else None; s.delete()
        return r,(None if m is None else [1 if (v<len(m) and m[v]>0) else 0 for v in range(N)])
    else:
        var=lambda v,c: v*k+c+1
        cl=[[var(v,c) for c in range(k)] for v in range(N)]
        for e in edges:
            for c in range(k): cl.append([-var(v,c) for v in e])
        s=Solver(name=solver,bootstrap_with=cl); s.add_clause([var(0,0)])
        tm=threading.Timer(timelimit,lambda: s.interrupt()); tm.start()
        r=s.solve_limited(expect_interrupt=True); tm.cancel(); s.delete()
        return r,None
