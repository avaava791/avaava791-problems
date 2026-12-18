import sys, time
sys.path.insert(0,'/root/npD')
from hc import build, posa
from sathc import sat_ham
from sympy import isprime, factorint
import math
def ispp(m): return m>1 and len(factorint(m))==1
tri=set(k*(k+1)//2 for k in range(1,2000))
sq=set(k*k for k in range(1,2000))
fib=set(); a,b=1,2
while a<10**6: fib.add(a); a,b=b,a+b
rules={
 'pp_sum': lambda a,b: ispp(a+b),
 'sumdiff_prime': lambda a,b: isprime(a+b) and isprime(abs(a-b)),
 'abp1_prime': lambda a,b: isprime(a*b+1),
 'abm1_prime': lambda a,b: isprime(a*b-1),
 'xor_prime': lambda a,b: isprime(a^b),
 'tri_sum': lambda a,b: (a+b) in tri,
 'fib_sum': lambda a,b: (a+b) in fib,
 'sq2_prime': lambda a,b: isprime(a*a+b*b),
 'eis_prime': lambda a,b: isprime(a*a+a*b+b*b),
 'semi_sum': lambda a,b: sum(factorint(a+b).values())==2,
 'twin_mid': lambda a,b: isprime(a+b-1) and isprime(a+b+1),
 'ab_plus_a_plus_b_prime': lambda a,b: isprime(a*b+a+b),
}
name=sys.argv[1]; cyc=sys.argv[2]=='c'; N=int(sys.argv[3])
rel=rules[name]
out=[]
for n in range(2,N+1):
    adj=build(n,rel)
    if n<=int(sys.argv[4]) :
        r=sat_ham(adj,cyc)
        out.append((n, 'Y' if r else 'N'))
    else:
        r=posa(adj,cyc,tries=20,steps=20000)
        out.append((n,'y' if r else '?'))
print(name, 'cycle' if cyc else 'path')
print(' '.join(f"{n}{s}" for n,s in out))
