import sys, collections
N=int(sys.argv[1])
# Ulam numbers
u=[1,2]; reps=collections.Counter()
reps[3]=1
x=3
isU=bytearray(N+1); isU[1]=isU[2]=1
cnt=[0]*(2*N+2); cnt[3]=1
while x<=N:
    if cnt[x]==1:
        u.append(x); isU[x]=1
        for a in u[:-1]:
            if a+x<=2*N: cnt[a+x]+=1
    x+=1
g=[0]*(N+1)
for n in range(1,N+1):
    s=set()
    for a in u:
        if a>n: break
        s.add(g[n-a])
    m=0
    while m in s: m+=1
    g[n]=m
P=[n for n in range(N+1) if g[n]==0]
print('#U',len(u),'#P',len(P),'maxg',max(g))
print('P',P[:60])
print('P mod 5 counts', collections.Counter(p%5 for p in P))
print('non-multiples of 5 in P:',[p for p in P if p%5][:30])
print('multiples of 5 not P (first):',[n for n in range(0,N+1,5) if g[n]][:30])
print('Ulam numbers divisible by 5:',[a for a in u if a%5==0][:20])
