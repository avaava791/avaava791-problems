#include <stdio.h>
#include <stdlib.h>
int main(int c,char**v){ long K=atol(v[1]); long M=6*K+2; char*s=calloc(M+1,1); for(long i=2;i*i<=M;i++) if(!s[i]) for(long j=i*i;j<=M;j+=i) s[j]=1;
 int *A=malloc(sizeof(int)*K); int na=0; for(long a=1;a<=K;a++) if(!s[6*a-1]&&!s[6*a+1]) A[na++]=a;
 char*ok=calloc(K+1,1); for(int i=0;i<na;i++) for(int j=i;j<na&&A[i]+A[j]<=K;j++) ok[A[i]+A[j]]=1;
 int cnt=0; for(long k=2;k<=K;k++) if(!ok[k]){cnt++; printf("%ld ",k);} printf("\ncount %d, |A|=%d\n",cnt,na);}
