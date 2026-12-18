from sympy import primerange
P=list(primerange(3,3000))
A=B=0
viol=[];viol2=[];ties=[]
for n,p in enumerate(P,1):
    if p%3==1:A+=1
    elif p%3==2:B+=1
    if A>B+1: viol.append(n)
    if B>A+1: viol2.append(n)
    if abs(A-B)<=1: ties.append(n)
print("p+q+1 race violations (A>B+1) n<=",len(P),":",viol[:20])
print("p+q-1 ok (B<=A+1):",[n for n in range(1,len(P)+1) if n not in set(viol2)][:60])
print("near ties:",ties[:60])
