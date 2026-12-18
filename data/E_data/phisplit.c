#include <stdio.h>
#include <stdlib.h>
int main(int argc,char**argv){ int N=atoi(argv[1]);
 int *phi=malloc(sizeof(int)*(N+1)); for(int i=0;i<=N;i++) phi[i]=i;
 for(int p=2;p<=N;p++) if(phi[p]==p) for(int j=p;j<=N;j+=p) phi[j]-=phi[j]/p;
 int cnt=0,last=0; long ck=10; int odd=0, ev=0;
 for(int n=3;n<=N;n++){ int r=0; for(int a=1;2*a<n;a++) if(phi[a]+phi[n-a]==phi[n]){r++;break;}
   if(!r){cnt++; last=n; if(n%2) odd++; else ev++; if(cnt<=80) printf("%d ",n);} 
   if(n==ck){printf("\n[n<=%ld exceptions=%d (odd %d even %d) last=%d]\n",ck,cnt,odd,ev,last); ck*=10;} }
 printf("\n");}
