#include <stdio.h>
#include <stdlib.h>
#include <string.h>
int n; char adj[200][200]; int deg[200]; int path[200]; char used[200]; long long cnt; long long limit;
int isp(long long x){if(x<2)return 0;for(long long d=2;d*d<=x;d++)if(x%d==0)return 0;return 1;}
void rec(int k){
  if(cnt>=limit) return;
  if(k==n){ if(adj[path[n-1]][1]) cnt++; return;}
  int last=path[k-1];
  for(int v=2;v<=n;v++) if(!used[v]&&adj[last][v]){
    used[v]=1;path[k]=v;rec(k+1);used[v]=0;
  }
}
int main(int c,char**a){int N=atoi(a[1]); limit=atoll(a[2]);
 for(n=2;n<=N;n+=2){memset(adj,0,sizeof adj);
  for(int i=1;i<=n;i++)for(int j=1;j<=n;j++) if(i!=j && isp((long long)i*i+(long long)j*j)) adj[i][j]=1;
  memset(used,0,sizeof used); used[1]=1; path[0]=1; cnt=0; rec(1);
  printf("n=%d cycles(directed,capped)=%lld\n",n,cnt); fflush(stdout);}
}
