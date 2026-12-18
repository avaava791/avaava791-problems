import sys; sys.path.insert(0,'/root/npC'); from gens import tor_d2
for n in range(2,31):
    cnt=0; ex=None
    for a in range(n):
        for b in range(n):
            if a==0 and b==0: continue
            d=tor_d2(a,b,n)
            for c in range(n):
                for e in range(n):
                    if (c,e)==(0,0) or (c,e)==(a,b): continue
                    if tor_d2(c,e,n)==d and tor_d2(c-a,e-b,n)==d:
                        cnt+=1; ex=ex or ((0,0),(a,b),(c,e))
    print(n,cnt//2,ex)
