import sys
from sympy import isprime, divisor_sigma
N=int(sys.argv[1]); LIM=10**60
worst=[]; hist={}
memo={}
for n in range(2,N+1):
    x=n; s=0; seen=[]
    while not isprime(x):
        if x in memo: s+=memo[x]; break
        seen.append(x); x=int(divisor_sigma(x))-1; s+=1
        if x>LIM: s=-1; break
    if s<0: worst.append((n,'ESCAPE')); continue
    # memo
    t=s
    for y in seen: memo[y]=t; t-=1
    hist[s]=hist.get(s,0)+1
    if s>=20: worst.append((n,s))
print(sorted(hist.items())[:40]); print(worst[:40])
