import itertools
from collections import defaultdict
from math import gcd

def tor_d2(dx,dy,n):
    dx%=n; dy%=n; dx=min(dx,n-dx); dy=min(dy,n-dy); return dx*dx+dy*dy

# ---- colorings
def torus_axis_squares(n):
    E=set()
    for x in range(n):
        for y in range(n):
            for d in range(1,n):
                pts=[((x)%n)*n+y%n,((x+d)%n)*n+y,(x*n+(y+d)%n),((x+d)%n)*n+(y+d)%n]
                if len(set(pts))==4: E.add(tuple(sorted(pts)))
    return n*n,list(E)

def grid_axis_squares(n,sides):
    E=[]
    for x in range(n):
        for y in range(n):
            for d in sides:
                if x+d<n and y+d<n:
                    E.append((x*n+y,(x+d)*n+y,x*n+y+d,(x+d)*n+y+d))
    return n*n,E

def torus_corners(n):
    E=set()
    for x in range(n):
        for y in range(n):
            for d in range(1,n):
                pts=(x*n+y,((x+d)%n)*n+y,x*n+(y+d)%n)
                E.add(tuple(sorted(pts)))
    return n*n,list(E)

def grid_corners(n):  # right isosceles with axis legs, all 4 orientations
    E=set(); P=lambda x,y:x*n+y
    for x in range(n):
        for y in range(n):
            for d in range(1,n):
                for sx in(1,-1):
                    for sy in (1,-1):
                        a,b=x+sx*d,y+sy*d
                        if 0<=a<n and 0<=b<n: E.add(tuple(sorted((P(x,y),P(a,y),P(x,b)))))
    return n*n,list(E)

def grid_any_squares(n):
    E=set(); P=lambda x,y:x*n+y
    for x in range(n):
        for y in range(n):
            for p in range(0,n):
                for q in range(1,n):
                    pts=[(x,y),(x+p,y+q),(x+p-q,y+q+p),(x-q,y+p)]
                    if all(0<=a<n and 0<=b<n for a,b in pts): E.add(tuple(sorted(P(a,b) for a,b in pts)))
    return n*n,list(E)

def torus_any_squares(n):
    E=set()
    for x in range(n):
        for y in range(n):
            for p in range(n):
                for q in range(n):
                    if p==0 and q==0: continue
                    pts=[(x,y),(x+p,y+q),(x+p-q,y+q+p),(x-q,y+p)]
                    s=tuple(sorted(set((a%n)*n+b%n for a,b in pts)))
                    if len(s)==4: E.add(s)
    return n*n,list(E)

# triangular lattice: (a,b) -> a + b*w, w=e^{i pi/3}; rot60 (a,b)->(-b,a+b); norm a^2+ab+b^2
def tri_torus_equilateral(n):
    E=set()
    for x in range(n):
        for y in range(n):
            for a in range(n):
                for b in range(n):
                    if a==0 and b==0: continue
                    ra,rb=-b,a+b
                    pts=[(x,y),(x+a,y+b),(x+ra,y+rb)]
                    s=tuple(sorted(set((u%n)*n+v%n for u,v in pts)))
                    if len(s)==3: E.add(s)
    return n*n,list(E)

def tri_torus_norm(dx,dy,n):
    best=None
    for u in (dx%n,dx%n-n):
        for v in (dy%n,dy%n-n):
            val=u*u+u*v+v*v
            if best is None or val<best: best=val
    return best

def tri_torus_iso(n):
    N=n*n;E=set()
    for a in range(N):
        ax,ay=divmod(a,n); g=defaultdict(list)
        for b in range(N):
            if b!=a:
                bx,by=divmod(b,n); g[tri_torus_norm(bx-ax,by-ay,n)].append(b)
        for L in g.values():
            for b,c in itertools.combinations(L,2): E.add(tuple(sorted((a,b,c))))
    return N,list(E)

def tri_region_pts(n):  # triangle of side n: a,b>=0,a+b<=n-1
    return [(a,b) for a in range(n) for b in range(n-a)]

def region_iso(pts,dist):
    N=len(pts);E=set()
    for i in range(N):
        g=defaultdict(list)
        for j in range(N):
            if j!=i: g[dist(pts[i],pts[j])].append(j)
        for L in g.values():
            for b,c in itertools.combinations(L,2): E.add(tuple(sorted((i,b,c))))
    return N,list(E)

def region_dd(pts,dist):
    N=len(pts);g=defaultdict(list)
    for i in range(N):
        for j in range(i+1,N): g[dist(pts[i],pts[j])].append((i,j))
    E=set()
    for L in g.values():
        for p,q in itertools.combinations(L,2): E.add(tuple(sorted(set(p)|set(q))))
    return N,list(E)

def trid(p,q):
    u=q[0]-p[0];v=q[1]-p[1]; return u*u+u*v+v*v
def sqd(p,q):
    return (q[0]-p[0])**2+(q[1]-p[1])**2

def grid_pts(n): return [(x,y) for x in range(n) for y in range(n)]

def grid_right(n, isosc=False):
    pts=grid_pts(n);N=len(pts);E=set()
    for i,j,k in itertools.combinations(range(N),3):
        A,B,C=pts[i],pts[j],pts[k]
        for P,Q,R in ((A,B,C),(B,A,C),(C,A,B)):
            u=(Q[0]-P[0],Q[1]-P[1]);v=(R[0]-P[0],R[1]-P[1])
            if u[0]*v[0]+u[1]*v[1]==0 and (not isosc or u[0]**2+u[1]**2==v[0]**2+v[1]**2):
                E.add((i,j,k));break
    return N,list(E)

def grid_unimod(n,area2=1):
    pts=grid_pts(n);N=len(pts);E=[]
    for i,j,k in itertools.combinations(range(N),3):
        A,B,C=pts[i],pts[j],pts[k]
        d=(B[0]-A[0])*(C[1]-A[1])-(B[1]-A[1])*(C[0]-A[0])
        if abs(d)==area2: E.append((i,j,k))
    return N,E

def grid_slopes(n):
    pts=grid_pts(n);N=len(pts);g=defaultdict(list)
    for i,j in itertools.combinations(range(N),2):
        dx=pts[j][0]-pts[i][0];dy=pts[j][1]-pts[i][1];h=gcd(dx,dy);dx//=h;dy//=h
        if dx<0 or (dx==0 and dy<0): dx,dy=-dx,-dy
        g[(dx,dy)].append((i,j))
    E=set()
    for L in g.values():
        for p,q in itertools.combinations(L,2): E.add(tuple(sorted(set(p)|set(q))))
    return N,list(E)

def torus3_iso(n):
    N=n**3;E=set()
    def d(a,b):
        s=0
        for u,v in zip(a,b):
            t=(u-v)%n; t=min(t,n-t); s+=t*t
        return s
    pts=[(x,y,z) for x in range(n) for y in range(n) for z in range(n)]
    for i in range(N):
        g=defaultdict(list)
        for j in range(N):
            if j!=i: g[d(pts[i],pts[j])].append(j)
        for L in g.values():
            for b,c in itertools.combinations(L,2): E.add(tuple(sorted((i,b,c))))
    return N,list(E)

def torus_tilted_corners(n):  # z, z+w, z+iw on torus, w != 0
    E=set()
    for x in range(n):
        for y in range(n):
            for a in range(n):
                for b in range(n):
                    if a==0 and b==0: continue
                    pts=[(x,y),(x+a,y+b),(x-b,y+a)]
                    s=tuple(sorted(set((u%n)*n+v%n for u,v in pts)))
                    if len(s)==3: E.add(s)
    return n*n,list(E)

def tri_region_eq(n):
    pts=tri_region_pts(n); idx={p:i for i,p in enumerate(pts)}; E=set()
    for p in pts:
        for a in range(-n,n):
            for b in range(-n,n):
                if a==0 and b==0: continue
                q=(p[0]+a,p[1]+b); r=(p[0]-b,p[1]+a+b)
                if q in idx and r in idx: E.add(tuple(sorted((idx[p],idx[q],idx[r]))))
    return len(pts),list(E)

def collinear_edges(pts):
    N=len(pts);E=[]
    for i,j,k in itertools.combinations(range(N),3):
        A,B,C=pts[i],pts[j],pts[k]
        if (B[0]-A[0])*(C[1]-A[1])-(B[1]-A[1])*(C[0]-A[0])==0: E.append((i,j,k))
    return N,E

def tri_region_no3(n): return collinear_edges(tri_region_pts(n))

def grid_angle_edges(n, test):
    pts=grid_pts(n);N=len(pts);E=[]
    for i,j,k in itertools.combinations(range(N),3):
        P=[pts[i],pts[j],pts[k]]
        for t in range(3):
            A=P[t];B=P[(t+1)%3];C=P[(t+2)%3]
            u=(B[0]-A[0],B[1]-A[1]);v=(C[0]-A[0],C[1]-A[1])
            if test(u,v): E.append((i,j,k));break
    return N,E

def grid_angle45(n):
    def t(u,v):
        d=u[0]*v[0]+u[1]*v[1]; c=u[0]*v[1]-u[1]*v[0]
        return d>0 and abs(c)==d
    return grid_angle_edges(n,t)

def grid_acute(n):
    pts=grid_pts(n);N=len(pts);E=[]
    for i,j,k in itertools.combinations(range(N),3):
        P=[pts[i],pts[j],pts[k]]
        A,B,C=P
        if (B[0]-A[0])*(C[1]-A[1])-(B[1]-A[1])*(C[0]-A[0])==0: continue
        ok=True
        for t in range(3):
            X=P[t];Y=P[(t+1)%3];Z=P[(t+2)%3]
            if (Y[0]-X[0])*(Z[0]-X[0])+(Y[1]-X[1])*(Z[1]-X[1])<=0: ok=False;break
        if ok: E.append((i,j,k))
    return N,E

def grid_right_ratio(n,k=2):  # right triangle with legs ratio k (any orientation)
    pts=grid_pts(n);N=len(pts);idx={p:i for i,p in enumerate(pts)};E=set()
    for p in pts:
        for a in range(-n,n):
            for b in range(-n,n):
                if a==0 and b==0: continue
                q=(p[0]+a,p[1]+b)
                for s in (1,-1):
                    r=(p[0]-s*k*b,p[1]+s*k*a)
                    if q in idx and r in idx: E.add(tuple(sorted((idx[p],idx[q],idx[r]))))
    return N,list(E)

def torus_axis_sq_max(n): return torus_axis_squares(n)

def grid_unimod3d(n):
    pts=[(x,y,z) for x in range(n) for y in range(n) for z in range(n)];N=len(pts);E=[]
    for c in itertools.combinations(range(N),4):
        A,B,C,D=[pts[i] for i in c]
        u=[B[t]-A[t] for t in range(3)];v=[C[t]-A[t] for t in range(3)];w=[D[t]-A[t] for t in range(3)]
        det=u[0]*(v[1]*w[2]-v[2]*w[1])-u[1]*(v[0]*w[2]-v[2]*w[0])+u[2]*(v[0]*w[1]-v[1]*w[0])
        if abs(det)==1: E.append(c)
    return N,E

def gallai_tri(n,shape):  # homothets x*shape+y, one orientation, grid [n]^2
    E=[]
    for x in range(n):
        for y in range(n):
            for d in range(1,n):
                pts=[(x+d*a,y+d*b) for a,b in shape]
                if all(0<=a<n and 0<=b<n for a,b in pts): E.append(tuple(a*n+b for a,b in pts))
    return n*n,E

def torus_gallai_tri(n,shape):
    E=set()
    for x in range(n):
        for y in range(n):
            for d in range(1,n):
                s=tuple(sorted(set(((x+d*a)%n)*n+(y+d*b)%n for a,b in shape)))
                if len(s)==len(shape): E.add(s)
    return n*n,list(E)

def l1(p,q): return abs(p[0]-q[0])+abs(p[1]-q[1])
def linf(p,q): return max(abs(p[0]-q[0]),abs(p[1]-q[1]))
def grid_l1_iso(n): return region_iso(grid_pts(n),l1)
def grid_linf_iso(n): return region_iso(grid_pts(n),linf)
def grid_l1_dd(n): return region_dd(grid_pts(n),l1)
def grid_linf_dd(n): return region_dd(grid_pts(n),linf)
def tri_torus_dd(n):
    pts=grid_pts(n); return region_dd(pts,lambda p,q: tri_torus_norm(q[0]-p[0],q[1]-p[1],n))
def torus3_dd(n):
    pts=[(x,y,z) for x in range(n) for y in range(n) for z in range(n)]
    def d(a,b):
        s=0
        for u,v in zip(a,b):
            t=(u-v)%n; t=min(t,n-t); s+=t*t
        return s
    return region_dd(pts,d)

def _tdot(u,v): return 2*u[0]*v[0]+2*u[1]*v[1]+u[0]*v[1]+u[1]*v[0]
def tri_region_angle(n,kind):
    pts=tri_region_pts(n);N=len(pts);E=[]
    for i,j,k in itertools.combinations(range(N),3):
        P=[pts[i],pts[j],pts[k]]
        A,B,C=P
        if (B[0]-A[0])*(C[1]-A[1])-(B[1]-A[1])*(C[0]-A[0])==0: continue
        ds=[]
        for t in range(3):
            X=P[t];Y=P[(t+1)%3];Z=P[(t+2)%3]
            ds.append(_tdot((Y[0]-X[0],Y[1]-X[1]),(Z[0]-X[0],Z[1]-X[1])))
        if kind=='acute' and all(d>0 for d in ds): E.append((i,j,k))
        if kind=='right' and any(d==0 for d in ds): E.append((i,j,k))
    return N,E
def tri_region_acute(n): return tri_region_angle(n,'acute')
def tri_region_right(n): return tri_region_angle(n,'right')
