from sympy import prevprime, nextprime, isprime
import time
def is_cons_sum(N):
    # N = p+q, p<q consecutive primes => p = prevprime(N/2 (+)) , q = nextprime(p)
    m=N//2
    if N%2: return None
    p=prevprime(m+1) if not isprime(m) else None
    if p is None: return None  # m prime: p=prevprime(m), q=m... sum != N unless.. skip
    q=nextprime(m)
    return (p,q) if p+q==N else None
t=time.time(); res=[]
for k in range(2,400):
    r=is_cons_sum(2**k)
    if r: res.append((k,2**k//2-r[0]))
print("2^k = p+q consecutive primes, (k, half-gap):",res, time.time()-t)
res=[]
for k in range(2,2001):
    r=is_cons_sum(2*k*k)  # (2k)^2? squares even
    pass
# squares: even squares (2m)^2
sq=[m for m in range(1,20001) if is_cons_sum(4*m*m)]
print("even squares (2m)^2 = p+q consecutive: count m<=20000:",len(sq), sq[:30])
