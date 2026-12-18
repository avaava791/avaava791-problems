import sys, random
from sympy import primerange, isprime
P=list(primerange(3,200000))
conds={'p+q+1':lambda a,b:isprime(a+b+1),'p+q-1':lambda a,b:isprime(a+b-1),'pq+2':lambda a,b:isprime(a*b+2)}
def posa(n,adj,tries=200,steps=200000):
    for t in range(tries):
        random.seed(t)
        path=[random.randrange(n)]; inp={path[0]:0}
        for s in range(steps):
            end=path[-1]
            if len(path)==n and path[0] in adj[end]: return path
            free=[u for u in adj[end] if u not in inp]
            if free:
                u=random.choice(free); inp[u]=len(path); path.append(u); continue
            # rotation
            u=random.choice(list(adj[end])); i=inp[u]
            if i==len(path)-2: 
                if random.random()<0.5: path.reverse(); inp={v:k for k,v in enumerate(path)}
                continue
            path[i+1:]=path[i+1:][::-1]
            for k in range(i+1,len(path)): inp[path[k]]=k
    return None
if __name__=="__main__":
  which=sys.argv[1]; f=conds[which]
  for n in map(int,sys.argv[2].split(',')):
    S=P[:n]; adj=[set(j for j in range(n) if j!=i and f(S[i],S[j])) for i in range(n)]
    c=posa(n,adj)
    ok = c is not None and len(set(c))==n and all(c[(i+1)%n] in adj[c[i]] for i in range(n))
    print(n,which,'FOUND verified' if ok else 'not found',flush=True)
