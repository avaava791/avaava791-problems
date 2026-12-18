#include <stdio.h>
#include <stdlib.h>
// n=a+b with phi(a)=sigma(b) (a,b>=1). values bucketed.
int main(int c,char**v){ int N=atoi(v[1]); long *phi=malloc(8L*(N+1)),*sig=malloc(8L*(N+1));
 for(int i=0;i<=N;i++){phi[i]=i;sig[i]=0;} for(int p=2;p<=N;p++) if(phi[p]==p) for(int j=p;j<=N;j+=p) phi[j]-=phi[j]/p;
 for(int d=1;d<=N;d++) for(int j=d;j<=N;j+=d) sig[j]+=d;
 // for each value t, list a with phi(a)=t (a<=N) ; b with sigma(b)=t, b<=N
 int *ha=calloc(N+2,sizeof(int)); for(int a=1;a<=N;a++) if(phi[a]<=N) ha[phi[a]]++;
 int *st=malloc(sizeof(int)*(N+2)); st[0]=0; for(int t=0;t<=N;t++) st[t+1]=st[t]+ha[t];
 int *la=malloc(sizeof(int)*st[N+1]); int *pos=calloc(N+2,sizeof(int)); for(int a=1;a<=N;a++) if(phi[a]<=N){int t=phi[a]; la[st[t]+pos[t]++]=a;}
 char*ok=calloc(N+1,1);
 for(int b=1;b<=N;b++){ long t=sig[b]; if(t>N) continue; for(int k=st[t];k<st[t+1];k++){ long s=(long)la[k]+b; if(s<=N) ok[s]=1; } }
 int cnt=0,last=0; for(int n=2;n<=N;n++) if(!ok[n]){cnt++; last=n; if(cnt<=80) printf("%d ",n);} printf("\ncount %d last %d\n",cnt,last);
 for(int M=1000;M<=N;M*=10){int k=0; for(int n=2;n<=M;n++) if(!ok[n]) k++; printf("<=%d: %d\n",M,k);} }
