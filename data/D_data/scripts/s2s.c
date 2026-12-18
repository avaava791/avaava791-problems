#include <stdio.h>
#include <stdlib.h>
#include <string.h>
int N; int main(int c,char**v){N=atoi(v[1]); char*isS=calloc(N+1,1);
 for(long a=0;a*a<=N;a++) for(long b=a;a*a+b*b<=N;b++) if(a*a+b*b>0) isS[a*a+b*b]=1;
 int*S=malloc(sizeof(int)*N); int ns=0; for(int i=1;i<=N;i++) if(isS[i]) S[ns++]=i;
 int*g=calloc(N+1,sizeof(int)); char*seen=malloc(100000); int bad=0;
 for(int n=1;n<=N;n++){ int mx=0; memset(seen,0,4096);
   for(int i=0;i<ns&&S[i]<=n;i++){int x=g[n-S[i]]; if(x<4096) seen[x]=1;}
   int x=0; while(seen[x])x++; g[n]=x;
   // predicted
   int m=n,pos=0,pred=0,pw=1; while(m){int d=m%3; if(pos%2==0){pred+=d*pw; pw*=3;} m/=3; pos++;}
   if(pred!=g[n]){ if(bad<10) printf("mismatch n=%d g=%d pred=%d\n",n,g[n],pred); bad++;}
 }
 printf("N=%d mismatches=%d\n",N,bad);
}
