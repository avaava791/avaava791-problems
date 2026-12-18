from sympy import isprime, factorint
import math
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
from math import gcd
rules['p_or_2p']=lambda a,b: isprime(a+b) or ((a+b)%2==0 and isprime((a+b)//2))
rules['gcd_eq_diff']=lambda a,b: gcd(a,b)==abs(a-b)
rules['sum_sq_or_prime']=lambda a,b: isprime(a+b) or int(math.isqrt(a+b))**2==a+b
rules['lcm_tri']=lambda a,b: False
rules['xor_prime']=lambda a,b: isprime(a^b)
rules['sum_prime_cube']=lambda a,b: isprime(a**3+b**3) 
rules['a2pb_prime']=lambda a,b: isprime(a*a+b) and isprime(b*b+a)
