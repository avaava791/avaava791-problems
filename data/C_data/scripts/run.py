import sys,time; sys.path.insert(0,'/root/npC')
from msat import max_free_set,two_color
import gens
mode=sys.argv[1]; prob=sys.argv[2]; ns=[int(x) for x in sys.argv[3].split(',')]; tl=float(sys.argv[4])
fix=len(sys.argv)>5 and sys.argv[5]=='fix'
for n in ns:
    t0=time.time()
    if prob=='grid_sq_prime':
        from sympy import isprime
        N,E=gens.grid_axis_squares(n,[d for d in range(1,n) if isprime(d)])
    elif prob=='grid_sq_axis': N,E=gens.grid_axis_squares(n,range(1,n))
    elif prob=='tri_region_iso': N,E=gens.region_iso(gens.tri_region_pts(n),gens.trid)
    elif prob=='tri_region_dd': N,E=gens.region_dd(gens.tri_region_pts(n),gens.trid)
    elif prob=='grid_right': N,E=gens.grid_right(n)
    elif prob=='grid_isoright': N,E=gens.grid_right(n,True)
    elif prob=='grid_unimod': N,E=gens.grid_unimod(n,1)
    else: N,E=getattr(gens,prob)(n)
    if mode=='max':
        b,ex,w,t=max_free_set(N,E,fixed=[0] if fix else None,timelimit=tl)
        print(prob,n,b,'exact' if ex else 'lb',round(time.time()-t0,1),w,flush=True)
    else:
        r,c=two_color(N,E,timelimit=tl)
        print(prob,n,{True:'COLORABLE',False:'FORCED',None:'timeout'}[r],round(time.time()-t0,1),''.join(map(str,c)) if c else '',flush=True)
