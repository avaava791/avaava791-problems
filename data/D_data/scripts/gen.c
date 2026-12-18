#include <stdio.h>
#include <stdlib.h>
#include <string.h>
// generic subtraction game: kind twin (twin primes), ppow (p^k,k>=2)
int main(int argc,char**argv){ int N=atoi(argv[1]); char*kind=argv[2];
 char*comp=calloc(N+3,1); comp[0]=comp[1]=1; for(long i=2;i*i<=N+2;i++) if(!comp[i]) for(long j=i*i;j<=N+2;j+=i) comp[j]=1;
 int *S=malloc(sizeof(int)*(N+1)); int ns=0;
 if(!strcmp(kind,"twin")){ for(int p=2;p<=N;p++) if(!comp[p] && ((p>=3&&!comp[p-2])||(p+2<=N+2&&!comp[p+2]))) S[ns++]=p; }
 else { for(long p=2;p*p<=N;p++) if(!comp[p]) for(long q=p*p;q<=N;q*=p) S[ns++]=q; 
   // sort
   int cmp(const void*a,const void*b){return *(int*)a-*(int*)b;} qsort(S,ns,sizeof(int),cmp);}
 unsigned char *g=malloc(N+1); int maxg=0; long cnt[256]={0}; char seen[256];
 for(int n=0;n<=N;n++){ memset(seen,0,256); for(int i=0;i<ns&&S[i]<=n;i++) seen[g[n-S[i]]]=1; int m=0; while(seen[m])m++; g[n]=m; cnt[m]++; if(m>maxg){maxg=m; fprintf(stderr,"first g=%d at %d\n",m,n);} 
  if(argc>3 && m==0 && n<=atoi(argv[3])) printf("%d ",n);
 }
 printf("\nmaxg %d counts:",maxg); for(int i=0;i<=maxg;i++) printf(" %ld",cnt[i]); printf("\n");
}
