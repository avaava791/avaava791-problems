import sys,time; sys.path.insert(0,'/root/npC')
from msat import max_free_set,two_color
import gens
mode=sys.argv[1]; prob=sys.argv[2]; ns=[int(x) for x in sys.argv[3].split(',')]; tl=float(sys.argv[4])
fix=len(sys.argv)>5 and sys.argv[5]=='fix'; arg=sys.argv[6] if len(sys.argv)>6 else None
for n in ns:
    t0=time.time()
    if prob=='gallai': N,E=gens.gallai_tri(n,eval(arg))
    elif prob=='tgallai': N,E=gens.torus_gallai_tri(n,eval(arg))
    elif prob=='ratio': N,E=gens.grid_right_ratio(n,int(arg))
    elif prob=='tri_region_iso': N,E=gens.region_iso(gens.tri_region_pts(n),gens.trid)
    elif prob=='tri_region_dd': N,E=gens.region_dd(gens.tri_region_pts(n),gens.trid)
    elif prob=='grid_unimod': N,E=gens.grid_unimod(n,1)
    else: N,E=getattr(gens,prob)(n)
    if mode=='max':
        b,ex,w,t=max_free_set(N,E,fixed=[0] if fix else None,timelimit=tl)
        print(prob,arg or '',n,b,'exact' if ex else 'lb',round(time.time()-t0,1),w,flush=True)
    else:
        r,c=two_color(N,E,timelimit=tl)
        print(prob,arg or '',n,{True:'COLORABLE',False:'FORCED',None:'timeout'}[r],round(time.time()-t0,1),''.join(map(str,c)) if c else '',flush=True)
