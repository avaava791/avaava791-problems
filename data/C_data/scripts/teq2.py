import sys; sys.path.insert(0,'/root/npC'); from gens import tor_d2
res=[];none=[]
for n in range(2,46):
    ex=None
    for a in range(n):
        for b in range(n):
            if (a,b)==(0,0): continue
            d=tor_d2(a,b,n)
            for c in range(n):
                for e in range(n):
                    if (c,e) in ((0,0),(a,b)): continue
                    if tor_d2(c,e,n)==d and tor_d2(c-a,e-b,n)==d and (a*e-b*c)%n!=0:
                        ex=((0,0),(a,b),(c,e),d); break
                if ex: break
            if ex: break
        if ex: break
    (res if ex else none).append(n)
    if ex: print(n,ex)
print('YES',res); print('NO',none)
