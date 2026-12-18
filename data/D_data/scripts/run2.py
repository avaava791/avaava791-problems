import sys
sys.path.insert(0,'/root/npD')
from hc import build, posa
from sathc import sat_ham
from run1rules import rules
name=sys.argv[1]; cyc=sys.argv[2]=='c'; N=int(sys.argv[3]); S=int(sys.argv[4])
out=[]
for n in range(3,N+1):
    adj=build(n,rules[name])
    if any(len(adj[v])<(2 if cyc else 0) for v in adj) and cyc: out.append(f"{n}n"); continue
    if n<=S: r=sat_ham(adj,cyc); out.append(f"{n}{'Y' if r else 'N'}")
    else: r=posa(adj,cyc,tries=5,steps=20000); out.append(f"{n}{'y' if r else '?'}")
print(name,'cycle' if cyc else 'path',' '.join(out),flush=True)
