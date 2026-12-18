// Hamiltonian cycle: reads n, then adjacency matrix rows (0/1). exhaustive DFS with node limit.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
int n; unsigned char adj[2000][2000]; int deg[2000]; int nb[2000][2000];
int path[2000], used[2000]; long long nodes, LIM;
int remdeg(int v){int c=0;for(int i=0;i<deg[v];i++) if(!used[nb[v][i]]) c++; return c;}
int dfs(int k){
  if(++nodes>LIM) return -1;
  int v=path[k-1];
  if(k==n) return adj[v][path[0]];
  // prune: any unused vertex with <1 unused-or-endpoint neighbours
  // order neighbours by remaining degree (Warnsdorff)
  int cand[2000],cd[2000],m=0;
  for(int i=0;i<deg[v];i++){int u=nb[v][i]; if(!used[u]){cand[m]=u;cd[m]=remdeg(u);m++;}}
  for(int i=1;i<m;i++){int a=cand[i],b=cd[i],j=i-1;while(j>=0&&cd[j]>b){cand[j+1]=cand[j];cd[j+1]=cd[j];j--;}cand[j+1]=a;cd[j+1]=b;}
  for(int i=0;i<m;i++){int u=cand[i]; used[u]=1; path[k]=u;
    // quick check: neighbours of v that are unused (other than u) need >=... skip
    int r=dfs(k+1); if(r) return r; used[u]=0;}
  return 0;
}
int main(int argc,char**argv){LIM=argc>1?atoll(argv[1]):100000000LL;
 if(scanf("%d",&n)!=1) return 1;
 for(int i=0;i<n;i++){deg[i]=0;for(int j=0;j<n;j++){int x;scanf("%d",&x);adj[i][j]=x;if(x)nb[i][deg[i]++]=j;}}
 for(int i=0;i<n;i++) if(deg[i]<2){printf("NONE deg\n");return 0;}
 // start from min degree vertex
 int s=0;for(int i=0;i<n;i++) if(deg[i]<deg[s]) s=i;
 memset(used,0,sizeof used); used[s]=1; path[0]=s;
 int r=dfs(1);
 if(r==1){printf("FOUND");for(int i=0;i<n;i++)printf(" %d",path[i]);printf("\n");}
 else if(r==0) printf("NONE\n"); else printf("TIMEOUT\n");
}
