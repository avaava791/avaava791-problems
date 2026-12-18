import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'A_data'))
from surf import klein, ps
from lib import embed, bipartite
for R in range(2,13):
    for C in range(3,21):
        if R*C>100 or R*C%2: continue
        V,E=klein(R,C)
        if not bipartite(V,E): continue
        st,t,f=embed(V,E,range(1,R*C+1),ps,tl=60)
        print('klein',R,C,st,round(t,1),flush=True)
