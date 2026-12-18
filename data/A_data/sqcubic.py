from lib import *
import math
f=lambda a,b: math.isqrt(a+b)**2==a+b
for k in range(4,41):
    N=2*k; V=[(i,j) for i in range(2) for j in range(k)]
    E=[((i,j),(i,(j+1)%k)) for i in range(2) for j in range(k)]+[((0,j),(1,j)) for j in range(k)]
    st,t,_=embed(V,E,range(1,N+1),f,tl=40); print('sq prism N=',N,st,round(t,1),flush=True)
