import sys
from tt import PIECES, orients
def placements(p,m,n):
    pl=set()
    for o in orients(p,True):
        for i in range(m):
            for j in range(n):
                c=tuple(sorted(((i+a)%m)*n+(j+b)%n for a,b in o))
                if len(set(c))==len(p): pl.add(c)
    return list(pl)
def in_lattice(vecs,b,N):
    # integer row-echelon basis via HNF-like reduction
    basis={}  # pivot -> vector (list)
    def reduce(v):
        v=v[:]
        for piv in sorted(basis):
            if v[piv]:
                w=basis[piv]
                if v[piv]%w[piv]==0:
                    q=v[piv]//w[piv]; v=[x-q*y for x,y in zip(v,w)]
                else: return v,piv
        return v,None
    def insert(v):
        while True:
            piv=next((i for i,x in enumerate(v) if x),None)
            if piv is None: return
            if piv not in basis:
                if v[piv]<0: v=[-x for x in v]
                basis[piv]=v; return
            w=basis[piv]
            # gcd step
            a,b=w[piv],v[piv]
            while b:
                q=a//b; w,v=v,[x-q*y for x,y in zip(w,v)]; a,b=b,a-q*b
            if w[piv]<0: w=[-x for x in w]
            basis[piv]=w
            # v now has zero at piv; continue inserting v
    for vec in vecs: insert(vec)
    # reduce b fully
    v=b[:]
    for piv in sorted(basis):
        if v[piv]:
            w=basis[piv]
            if v[piv]%w[piv]: return False
            q=v[piv]//w[piv]; v=[x-q*y for x,y in zip(v,w)]
    return not any(v)
if __name__=="__main__":
  name=sys.argv[1]
  for m,n in eval(sys.argv[2]):
    pl=placements(PIECES[name],m,n); N=m*n
    vecs=[[1 if i in set(c) else 0 for i in range(N)] for c in pl]
    print(name,m,n,'signed-tileable' if in_lattice(vecs,[1]*N,N) else 'signed-NOT',flush=True)
