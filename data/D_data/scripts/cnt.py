import sys, subprocess
sys.path.insert(0,'/root/npD')
from run1rules import rules
name=sys.argv[1]; lo=int(sys.argv[2]); hi=int(sys.argv[3]); start=int(sys.argv[4]) if len(sys.argv)>4 else 1
res=[]
for n in range(lo,hi+1):
    V=list(range(start,n+1)); m=len(V)
    s=f"{m}\n"+"\n".join(str(sum(1<<j for j,b in enumerate(V) if b!=a and rules[name](min(a,b),max(a,b)))) for a in V)
    try:
        out=subprocess.run(['./count'],input=s,capture_output=True,text=True,timeout=60).stdout.strip()
    except subprocess.TimeoutExpired:
        out='TO'; res.append(out); break
    res.append(out)
print(name, ','.join(res))
