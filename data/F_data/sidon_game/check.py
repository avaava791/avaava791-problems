from functools import lru_cache
def sidon(S):
    sums=set()
    L=sorted(S)
    for i in range(len(L)):
        for j in range(i,len(L)):
            s=L[i]+L[j]
            if s in sums: return False
            sums.add(s)
    return True
def outcome(n,mod=None):
    def ok(S):
        if mod is None: return sidon(S)
        sums=set();L=sorted(S)
        for i in range(len(L)):
            for j in range(i,len(L)):
                s=(L[i]+L[j])%mod
                if s in sums: return False
                sums.add(s)
        return True
    @lru_cache(maxsize=None)
    def win(S):
        for y in range(1,n+1):
            if y in S: continue
            T=S|frozenset([y])
            if ok(T) and not win(T): return True
        return False
    return 'N' if win(frozenset()) else 'P'
print(''.join(outcome(n) for n in range(1,31)))
print(''.join(outcome(n,n) for n in range(1,26)))
