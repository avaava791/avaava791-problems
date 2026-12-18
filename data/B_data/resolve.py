import sys,re
from sympy import factorint
def gpf(n): return max(factorint(n)) if n>1 else 1
def sopfr(n): return sum(p*e for p,e in factorint(n).items())
def sopf(n): return sum(factorint(n))
w=int(sys.argv[1])
F={0:lambda n:gpf(n-1)+gpf(n+1),1:lambda n:gpf(n-1)+gpf(n)+gpf(n+1),2:lambda n:sopfr(n-1)+sopfr(n+1),3:lambda n:sopf(n-1)+sopf(n+1)}[w]
cycles={0:{8,5,24,224},1:{37,137},2:{21,28},3:{12,7,9,40,272}}[w]
starts=[int(m.group(1)) for m in re.finditer(r"escape from (\d+)",open(sys.argv[2]).read())]
from collections import Counter
c=Counter(); mx=0
for s in starts:
    x=s; seen=set(); k=0
    while x not in seen and k<5000:
        seen.add(x); x=F(x); mx=max(mx,x); k+=1
    # find cycle min
    cyc=[x]; y=F(x)
    while y!=x: cyc.append(y); y=F(y)
    c[min(cyc)]+=1
print("map",w,"escapes resolved:",len(starts),dict(c),"unknown cycles:",[m for m in c if m not in cycles],"max value seen",mx)
