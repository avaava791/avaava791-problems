import sys,time,networkx as nx
sys.argv=[sys.argv[0],'1']+sys.argv[1:]
exec(open('/root/npD/trees.py').read().split('for n in range(2')[0])
import collections
lo,hi=int(sys.argv[2]),int(sys.argv[3])
for n in range(lo,hi+1):
    t=time.time(); st=collections.Counter(); fl=collections.Counter(); ex={}
    for T in nx.nonisomorphic_trees(n):
        D=max(d for _,d in T.degree())
        r=labelable(T,n)
        if r=='unbal': continue
        st[D]+=1
        if not r:
            fl[D]+=1
            if D==3 and D not in ex: ex[D]=list(T.edges())
    print(n,'balanced by maxdeg',dict(sorted(st.items())),'fail',dict(sorted(fl.items())),round(time.time()-t,1),ex,flush=True)
