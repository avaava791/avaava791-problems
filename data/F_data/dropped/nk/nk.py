import sys
from functools import lru_cache
sys.setrecursionlimit(100000)
H=int(sys.argv[1])  # rows
FULL=(1<<H)-1
def comps(cols):
    # cols: tuple of masks; split into connected components (grid adjacency)
    cells=[(c,r) for c,m in enumerate(cols) for r in range(H) if m>>r&1]
    S=set(cells); seen=set(); out=[]
    for st in cells:
        if st in seen: continue
        stack=[st]; seen.add(st); comp=[]
        while stack:
            c,r=stack.pop(); comp.append((c,r))
            for dc,dr in ((1,0),(-1,0),(0,1),(0,-1)):
                q=(c+dc,r+dr)
                if q in S and q not in seen: seen.add(q); stack.append(q)
        mn=min(c for c,_ in comp); mx=max(c for c,_ in comp)
        t=[0]*(mx-mn+1)
        for c,r in comp: t[c-mn]|=1<<r
        out.append(canon(tuple(t)))
    return out
def flipv(t): return tuple(int(format(m,'0%db'%H)[::-1],2) for m in t)
def canon(t): return min(t,t[::-1],flipv(t),flipv(t[::-1]))
@lru_cache(maxsize=None)
def g(t):
    opts=set()
    for c,m in enumerate(t):
        for r in range(H):
            if m>>r&1:
                nt=list(t)
                for dc,dr in ((0,0),(1,0),(-1,0),(0,1),(0,-1)):
                    cc,rr=c+dc,r+dr
                    if 0<=cc<len(t) and 0<=rr<H: nt[cc]&=~(1<<rr)
                x=0
                for comp in comps(tuple(nt)): x^=g(comp)
                opts.add(x)
    m=0
    while m in opts: m+=1
    return m
N=int(sys.argv[2])
print([g(tuple([FULL]*n)) for n in range(1,N+1)])
