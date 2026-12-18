import sys, time, itertools
from pysat.solvers import Cadical153
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool
from sympy import isprime
# C4-factor of prime-sum graph on [4n]: partition into quadruples {a,b odd; c,d even} with all 4 cross sums prime
for n in range(1,int(sys.argv[1])+1):
    N=4*n; t=time.time()
    odd=[x for x in range(1,N+1,2)]; ev=[x for x in range(2,N+1,2)]
    blocks=[]
    for a,b in itertools.combinations(odd,2):
        cand=[c for c in ev if isprime(a+c) and isprime(b+c)]
        for c,d in itertools.combinations(cand,2): blocks.append((a,b,c,d))
    pool=IDPool(); cl=[]
    cov={x:[] for x in range(1,N+1)}
    for i,B in enumerate(blocks):
        for x in B: cov[x].append(i+1)
    ok=True
    for x in range(1,N+1):
        if not cov[x]: ok=False; break
        cl.append(cov[x]); cl+=CardEnc.atmost(cov[x],1,top_id=len(blocks)+10**6*0+ (pool.top if False else 0) or len(blocks),encoding=EncType.pairwise if len(cov[x])<60 else EncType.seqcounter).clauses if False else []
    if not ok: print(n,'N',N,'some vertex uncovered -> NO'); continue
    # use exact-one via pairwise for small, else ladder
    from pysat.formula import CNF
    top=len(blocks)
    cnf=[]
    for x in range(1,N+1):
        cnf.append(cov[x])
        enc=CardEnc.atmost(cov[x],1,top_id=top,encoding=EncType.seqcounter); top=max(top,enc.nv); cnf+=enc.clauses
    s=Cadical153(bootstrap_with=cnf); r=s.solve()
    sol=[blocks[l-1] for l in s.get_model() if 0<l<=len(blocks)] if r else None
    print(n,'N',N,'#blocks',len(blocks),'YES' if r else 'NO',round(time.time()-t,1), sol if (r and n<=4) else '',flush=True)
