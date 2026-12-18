// segmented sieve up to X; track mod-4 ties among odd primes (from 3) and mod-12 class counts at ties
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
typedef long long ll;
int main(int argc,char**argv){ ll X=atoll(argv[1]); ll S=1<<22; int r=(int)sqrtl((long double)X)+1;
 char*sm=calloc(r+1,1); int*pr=malloc(sizeof(int)*r); int np=0; for(int i=2;i<=r;i++){ if(!sm[i]){pr[np++]=i; for(ll j=(ll)i*i;j<=r;j+=i) sm[j]=1;}}
 char*seg=malloc(S); ll N[12]={0}; ll n=0; ll ties=0, ok1=0, ok2=0; ll firstok1=-1, firstok2=-1; ll lasttie=0;
 // include 3
 N[3]=1; n=1;
 for(ll lo=5; lo<=X; lo+=S){ ll hi=lo+S-1; if(hi>X) hi=X; memset(seg,0,hi-lo+1);
   for(int k=0;k<np;k++){ ll p=pr[k]; if(p*p>hi) break; ll st=((lo+p-1)/p)*p; if(st<p*p) st=p*p; for(ll j=st;j<=hi;j+=p) seg[j-lo]=1; }
   for(ll x=lo;x<=hi;x++) if(!seg[x-lo] && (x&1)){ N[x%12]++; n++;
      ll A=N[1]+N[5], B=N[7]+N[11]+N[3];
      if(A==B){ ties++; lasttie=x; int c1=(N[5]<=N[7]+1), c2=(N[1]<=N[11]+1); if(c1){ok1++; {firstok1=x; printf("half+1-feasible tie: p=%lld n=%lld N1=%lld N5=%lld N7=%lld N11=%lld\n",x,n,N[1],N[5],N[7],N[11]);}} if(c2){ok2++;} else if(0) printf("half-1 infeasible tie p=%lld n=%lld\n",x,n);} }
 }
 printf("X=%lld primes=%lld ties=%lld feasible(half+1)=%lld feasible(half-1)=%lld lasttie=%lld\n",X,n,ties,ok1,ok2,lasttie);
 printf("final N1=%lld N5=%lld N7=%lld N11=%lld\n",N[1],N[5],N[7],N[11]);
}
