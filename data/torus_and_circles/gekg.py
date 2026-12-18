import sympy, sys
N=int(sys.argv[1]); f=sys.argv[2] if len(sys.argv)>2 else 'sq'
def F(a,b):
    return a*a+b*b if f=='sq' else a*a+a*b+b*b
used=set([1]); seq=[1]; lo=1
while len(seq)<N:
    p=seq[-1]; c=lo
    while c in used or not sympy.isprime(F(p,c)): c+=1
    seq.append(c); used.add(c)
    while lo in used: lo+=1
print(seq[:60])
# first missing, and positions where k appears
pos={v:i for i,v in enumerate(seq)}
print('smallest missing:',lo)
ratios=[(k,pos[k]) for k in [10,100,1000,5000] if k in pos]
print(ratios)
print('max/len',max(seq),len(seq))
