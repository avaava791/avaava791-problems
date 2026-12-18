from lib import *
f=lambda a,b: int((a+b)**0.5)**2==a+b
for R in [3,4,5,6]:
    for C in range(R,25):
        V,E=torus((R,C)); st,t,_=embed(V,E,range(1,R*C+1),f,tl=60)
        print('sqtorus',R,C,st,round(t,1),flush=True)
