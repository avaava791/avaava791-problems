import sys
from surf import mobius, ps
from lib import embed
for W,L in [(12,3),(14,3),(11,4),(13,4),(16,3),(15,4)]:
    V,E=mobius(W,L); st,t,f=embed(V,E,range(1,W*L+1),ps,tl=250); print('mob',W,L,st,t,flush=True)
