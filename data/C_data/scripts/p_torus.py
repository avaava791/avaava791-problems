import sys, itertools, time
sys.path.insert(0,'/root/npC')
from msat import max_free_set, two_color
from collections import defaultdict

def tor_d2(dx,dy,n):
    dx%=n; dy%=n
    dx=min(dx,n-dx); dy=min(dy,n-dy)
    return dx*dx+dy*dy

def iso_edges_torus(n):
    N=n*n; E=set()
    for a in range(N):
        ax,ay=divmod(a,n); g=defaultdict(list)
        for b in range(N):
            if b==a: continue
            bx,by=divmod(b,n); g[tor_d2(bx-ax,by-ay,n)].append(b)
        for L in g.values():
            for b,c in itertools.combinations(L,2):
                E.add(tuple(sorted((a,b,c))))
    return N,list(E)

def distinct_dist_edges_torus(n):
    # forbid two pairs with equal torus distance: pairs {a,b},{c,d} (may share a point -> triple)
    N=n*n; g=defaultdict(list)
    for a in range(N):
        for b in range(a+1,N):
            ax,ay=divmod(a,n); bx,by=divmod(b,n)
            g[tor_d2(bx-ax,by-ay,n)].append((a,b))
    E=set()
    for L in g.values():
        for p,q in itertools.combinations(L,2):
            E.add(tuple(sorted(set(p)|set(q))))
    return N,list(E)

if __name__=='__main__':
    which=sys.argv[1]; ns=[int(x) for x in sys.argv[2].split(',')]; tl=float(sys.argv[3]) if len(sys.argv)>3 else 100
    for n in ns:
        if which=='iso': N,E=iso_edges_torus(n)
        elif which=='dd': N,E=distinct_dist_edges_torus(n)
        b,ex,w,t=max_free_set(N,E,fixed=[0],timelimit=tl)
        print(which,n,b,'exact' if ex else 'lb',round(t,1),[divmod(v,n) for v in w] if w else None,flush=True)
