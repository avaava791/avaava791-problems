#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
int main(int c,char**v){ long N=atol(v[1]); uint32_t*spf=calloc(N+1,4); unsigned char*g=malloc(N+1);
 for(long i=2;i<=N;i++) if(!spf[i]){ for(long j=i;j<=N;j+=i) if(!spf[j]) spf[j]=i; }
 g[0]=0; g[1]=0; long first[16]; for(int i=0;i<16;i++) first[i]=-1; first[0]=0; long cnt[16]={0}; cnt[0]=2;
 for(long n=2;n<=N;n++){ int seen=0; long m=n; while(m>1){ long p=spf[m]; seen|=1<<g[n-p]; while(m%p==0) m/=p; }
   int x=0; while(seen>>x&1) x++; g[n]=x; cnt[x]++; if(first[x]<0){ first[x]=n; printf("first g=%d at n=%ld\n",x,n); fflush(stdout);} 
   if((n & (n-1))==0 || n%100000000==0){ printf("n=%ld counts:",n); for(int i=0;i<8;i++) printf(" %ld",cnt[i]); printf("\n"); fflush(stdout);} }
}
