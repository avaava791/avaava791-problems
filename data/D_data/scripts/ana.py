import sys, collections
for k in sys.argv[1:]:
    g=[int(x) for x in open(f'g_{k}.txt')]
    N=len(g)-1
    P=[n for n in range(N+1) if g[n]==0]
    c=collections.Counter(g)
    print(k,'N',N,'maxG',max(g),'#P',len(P),'first maxG at',[g.index(v) for v in range(max(g)+1)][-5:])
    for M in [10**3,10**4,10**5,10**6]:
        if M<=N: print('   P count <=',M, sum(1 for p in P if p<=M), 'maxg<=M',max(g[:M+1]))
    # periodicity check on tail
    for p in range(1,2000):
        L=N//3
        if all(g[n]==g[n-p] for n in range(N-L,N+1)):
            # find preperiod
            s=N-L
            while s>p and g[s-1]==g[s-1+p] if s-1+p<=N else False: s-=1
            print('   tail periodic period',p,'preperiod ~',s); break
    else: print('   no period <2000 on last third')
    print('   P head',P[:40])
    print('   P tail',P[-10:])
