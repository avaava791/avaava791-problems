import sys
from sympy import isprime, factorint
from pysat.solvers import Cadical153
def ispp(m): return m>1 and len(factorint(m))==1
rules={'pp':lambda s: ispp(s), 'p2p':lambda s: isprime(s) or (s%2==0 and isprime(s//2)), 'sq_or_p': lambda s: isprime(s) or int(s**0.5)**2==s, 'sq':lambda s:int(round(s**0.5))**2==s}
name=sys.argv[1]; k=int(sys.argv[2]); N=int(sys.argv[3])
ok=rules[name]
x=lambda v,c: (v-1)*k+c+1
s=Cadical153()
first_fail=None
for n in range(1,N+1):
    s.add_clause([x(n,c) for c in range(k)])
    for m in range(1,n):
        if ok(m+n):
            for c in range(k): s.add_clause([-x(m,c),-x(n,c)])
    if not s.solve():
        first_fail=n; break
print(name,'k=',k,'colorable up to',N if first_fail is None else first_fail-1,'first non-colorable n:',first_fail)
