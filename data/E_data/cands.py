import sys
from sympy import isprime, primerange
from math import isqrt
N=int(sys.argv[2]); mode=sys.argv[1]
if mode=='sq1':   # even n = a+b, a<=b, a^2+1 and b^2+1 prime
    S=[a for a in range(1,N+1) if isprime(a*a+1)]
    ok=bytearray(N+1)
    for i,a in enumerate(S):
        for b in S[i:]:
            if a+b>N: break
            ok[a+b]=1
    ex=[n for n in range(2,N+1,2) if not ok[n]]
    print(len(ex), ex[:60], ex[-10:])
if mode=='dio':  # odd n = a+b, a<b, ab+1 square
    ok=bytearray(N+1)
    for a in range(1,N//2+1):
        # b>a, ab+1=k^2 -> b=(k^2-1)/a
        k=isqrt(a*a+1)+1
        while True:
            if (k*k-1)%a==0:
                b=(k*k-1)//a
                if b>a:
                    if a+b>N: break
                    ok[a+b]=1
            k+=1
            if (k*k-1)//a + a > N+ a: break
    ex=[n for n in range(3,N+1) if not ok[n]]
    print(len(ex), ex[:80], ex[-10:])
