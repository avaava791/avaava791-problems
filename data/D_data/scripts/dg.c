#include <stdio.h>
#include <stdlib.h>
int main(int c,char**v){ long N=atol(v[1]); unsigned char*g=malloc(N+1); g[0]=0; long first[16]; for(int i=0;i<16;i++)first[i]=-1; first[0]=0;
 long cnt[16]={0};
 for(long n=1;n<=N;n++){ int seen=0; long m=n; while(m){int d=m%10; if(d) seen|=1<<g[n-d]; m/=10;} int x=0; while(seen>>x&1)x++; g[n]=x; cnt[x]++; if(first[x]<0){first[x]=n; printf("first g=%d at %ld\n",x,n); fflush(stdout);} }
 for(int i=0;i<10;i++) printf("count g=%d: %ld\n",i,cnt[i]);
}
