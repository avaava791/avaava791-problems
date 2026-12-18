import sys
from functools import lru_cache
sys.setrecursionlimit(10000)
def solve(n):
    @lru_cache(maxsize=None)
    def win(used,mn,t):
        # used: bitmask of used values (1..n); mn: current minimum (n+1 if none); t: threshold: next value must be < t (n+1 if none)
        # only values < t and unused matter; restrict used to bits below t
        for v in range(1,min(t,n+1)):
            if used>>v&1: continue
            # new threshold: if v>mn then v becomes a 'b' -> t=min(t,v)
            nt=min(t,v) if v>mn else t
            nm=min(mn,v)
            nu=(used|(1<<v)) & ((1<<nt)-1)
            if not win(nu,nm,nt): return True
        return False
    r=win(0,n+1,n+1); return r
for n in range(1,int(sys.argv[1])+1): print(n, "N" if solve(n) else "P", flush=True)
#print([('N' if solve(n) else 'P') for n in range(1,int(sys.argv[1])+1)])
