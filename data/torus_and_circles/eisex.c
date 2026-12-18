#include <stdio.h>
#include <stdlib.h>
#include <string.h>
int isp(long x){if(x<2)return 0;for(long d=2;d*d<=x;d++)if(x%d==0)return 0;return 1;}
int main(){
 for(int n=3;n<=22;n++){
  int adj[32]={0};
  for(int i=0;i<n;i++)for(int j=0;j<n;j++)if(i!=j){long a=i+1,b=j+1;if(isp(a*a+a*b+b*b))adj[i]|=1<<j;}
  unsigned N=1u<<n; unsigned *dp=calloc(N,4); // dp[mask] = set of end vertices reachable from vertex 0
  dp[1]=1;
  for(unsigned m=1;m<N;m++){ if(!(m&1)||!dp[m])continue; unsigned e=dp[m];
    for(int v=0;v<n;v++) if(e>>v&1){unsigned nx=adj[v]&~m; while(nx){int w=__builtin_ctz(nx);nx&=nx-1;dp[m|1u<<w]|=1u<<w;}}}
  int ok=0; unsigned e=dp[N-1]; for(int v=1;v<n;v++) if((e>>v&1)&&(adj[v]&1)) ok=1;
  printf("%d %s\n",n,ok?"YES":"NO"); fflush(stdout); free(dp);
 }}
