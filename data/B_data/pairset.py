from sympy import isprime
import time
def greedy(cond,K,start=1,maxv=10**12,tl=40):
    S=[start]; x=start; t=time.time()
    while len(S)<K and time.time()-t<tl:
        x+=1
        if all(cond(s,x) for s in S): S.append(x)
    return S
print("ab+1:",greedy(lambda a,b:isprime(a*b+1),30))
print("ab-1:",greedy(lambda a,b:isprime(a*b-1),30,start=1))
print("a2+ab+b2:",greedy(lambda a,b:isprime(a*a+a*b+b*b),30))
print("2ab+1:",greedy(lambda a,b:isprime(2*a*b+1),30))
print("ab+a+b:",greedy(lambda a,b:isprime(a*b+a+b),30))
