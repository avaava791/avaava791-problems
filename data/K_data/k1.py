import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'A_data'))
from surf import klein, ps
from lib import embed
R,C=int(sys.argv[1]),int(sys.argv[2])
V,E=klein(R,C); st,t,f=embed(V,E,range(1,R*C+1),ps,tl=900)
print('klein',R,C,st,round(t,1),flush=True)
