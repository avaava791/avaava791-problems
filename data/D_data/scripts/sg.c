#include <stdio.h>
#include <stdlib.h>
#include <string.h>
// usage: sg N kind ; kinds: semi tri fib cube pp pf digit
int N; int *S; int ns=0; int *g;
int isprime(int m){ if(m<2) return 0; for(int d=2;(long)d*d<=m;d++) if(m%d==0) return 0; return 1;}
int bigomega(int m){int c=0; for(int d=2;(long)d*d<=m;d++) while(m%d==0){m/=d;c++;} if(m>1)c++; return c;}
int ispp(int m){ if(m<2) return 0; for(int d=2;(long)d*d<=m;d++) if(m%d==0){ while(m%d==0) m/=d; return m==1;} return 1;}
int main(int argc,char**argv){ N=atoi(argv[1]); char*k=argv[2]; S=malloc(sizeof(int)*(N+1)); g=calloc(N+1,sizeof(int));
 if(!strcmp(k,"semi")) for(int m=1;m<=N;m++) if(bigomega(m)==2) S[ns++]=m;
 if(!strcmp(k,"tri")) for(int t=1;t*(t+1)/2<=N;t++) S[ns++]=t*(t+1)/2;
 if(!strcmp(k,"fib")){int a=1,b=2; while(a<=N){S[ns++]=a; int c=a+b;a=b;b=c;}}
 if(!strcmp(k,"cube")) for(int t=1;t*t*t<=N;t++) S[ns++]=t*t*t;
 if(!strcmp(k,"pp")) for(int m=2;m<=N;m++) if(ispp(m)) S[ns++]=m;
 if(!strcmp(k,"pent")) for(int t=1;t*(3*t-1)/2<=N;t++) S[ns++]=t*(3*t-1)/2;
 if(!strcmp(k,"sqprime")) {for(int t=1;t*t<=N;t++) S[ns++]=t*t;}
 int seen[4096]; int maxg=0;
 for(int n=1;n<=N;n++){
   if(!strcmp(k,"pf")||!strcmp(k,"digit")){
     memset(seen,0,sizeof(seen));
     if(!strcmp(k,"pf")){ int m=n; for(int d=2;(long)d*d<=m;d++) if(m%d==0){ seen[g[n-d]]=1; while(m%d==0)m/=d;} if(m>1) seen[g[n-m]]=1; }
     else { int m=n; while(m){int d=m%10; if(d) seen[g[n-d]]=1; m/=10;} }
   } else {
     memset(seen,0,sizeof(int)*(maxg+2));
     for(int i=0;i<ns && S[i]<=n;i++) seen[g[n-S[i]]]=1;
   }
   int v=0; while(seen[v]) v++; g[n]=v; if(v>maxg) maxg=v;
 }
 for(int n=0;n<=N;n++) printf("%d\n",g[n]);
}
