import sys
sys.path.insert(0,'/root/npD')
from hc import build, posa
from run1rules import rules
name=sys.argv[1]; lo,hi,step=int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4])
bad=[]
for n in range(lo,hi+1,step):
    adj=build(n,rules[name])
    r=posa(adj,True,tries=6,steps=60000,seed=n)
    if not r: bad.append(n)
print(name,lo,hi,'step',step,'heuristic failures:',bad,flush=True)
