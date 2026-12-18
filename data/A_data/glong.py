from lib import *
f=lambda a,b:isprime(a*a+b*b)
for R,C in [(2,14),(2,16),(2,20),(4,12),(6,10),(8,10),(10,10),(12,12)]:
    V,E=torus((R,C)); st,t,_=embed(V,E,range(1,R*C+1),f,tl=900,sym=[((0,0),1)]); print('gauss torus long',R,C,st,t,flush=True)
