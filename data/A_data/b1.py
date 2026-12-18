import sys, itertools
from lib import *
from surf import twisted
ps=lambda a,b: isprime(a+b)
k=sys.argv[1]
if k=='tw':
  for R in range(2,9):
    for C in range(2,13):
      if R*C>72 or R*C%2: continue
      for s in range(0,C):
        V,E=twisted(R,C,s)
        if not bipartite(V,E): continue
        st,t,f=embed(V,E,range(1,R*C+1),ps,tl=30)
        if st!='SAT': print('twist',R,C,s,st,t,flush=True)
  print('twdone')
if k=='3d':
  for dims in [(2,2,2),(2,2,4),(2,2,6),(2,4,4),(2,2,8),(2,4,6),(4,4,4),(2,2,10),(2,6,6),(4,4,6),(2,4,8),(4,6,6),(4,4,8),(6,6,6),(2,2,2,2),(2,2,2,4),(2,2,4,4),(2,4,4,4),(4,4,4,4)]:
    V,E=torus(dims); N=len(V)
    st,t,f=embed(V,E,range(1,N+1),ps,tl=150); print('3d',dims,st,t,flush=True)
if k=='circ':
  # C_{2n}(1,3) and (1,3,5)
  for D in [(1,3),(1,3,5),(1,5)]:
    res=[]
    for m in range(4,61,2):
      V=list(range(m)); E=set()
      for v in V:
        for d in D:
          w=(v+d)%m
          if w!=v: E.add(tuple(sorted((v,w))))
      if any(d>=m/2 for d in D) : continue
      st,t,f=embed(V,sorted(E),range(1,m+1),ps,tl=60,sym=[(0,1)])
      res.append((m,st)); 
      if st!='SAT': print(D,m,st,t,flush=True)
    print(D,'checked up to',res[-1][0],flush=True)
