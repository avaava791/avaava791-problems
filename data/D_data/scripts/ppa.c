#include <stdio.h>
#include <stdlib.h>
#include <string.h>
int cmp(const void*a,const void*b){return *(int*)a-*(int*)b;}
int main(int argc,char**argv){ int N=atoi(argv[1]);
 char*comp=calloc(N+3,1); for(long i=2;i*i<=N;i++) if(!comp[i]) for(long j=i*i;j<=N;j+=i) comp[j]=1;
 int *S=malloc(4*100000); int ns=0; for(long p=2;p*p<=N;p++) if(!comp[p]) for(long q=p*p;q<=N;q*=p) S[ns++]=q; qsort(S,ns,4,cmp);
 unsigned char*g=malloc(N+1); char seen[256];
 for(int n=0;n<=N;n++){memset(seen,0,64); for(int i=0;i<ns&&S[i]<=n;i++) seen[g[n-S[i]]]=1; int m=0; while(seen[m])m++; g[n]=m;}
 int blk=N/8; for(int b=0;b<8;b++){ long c[64]={0}; int mx=0; for(int n=b*blk;n<(b+1)*blk;n++){c[g[n]]++; if(g[n]>mx)mx=g[n];} printf("[%d,%d) P=%.4f g1=%.4f g2=%.4f max=%d\n",b*blk,(b+1)*blk,(double)c[0]/blk,(double)c[1]/blk,(double)c[2]/blk,mx);}
 {long c[64]={0}; for(int n=N-blk;n<=N;n++)c[g[n]]++; for(int i=0;i<32;i++)printf("%ld ",c[i]); printf(" dist last block\n");}
 long r[8]={0}; for(int n=N-blk;n<=N;n++) if(g[n]==0) r[n%8]++; for(int i=0;i<8;i++) printf("%ld ",r[i]); printf(" (P mod 8, last block)\n");
}
