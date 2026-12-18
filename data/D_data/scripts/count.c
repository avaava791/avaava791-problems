// count undirected Hamilton cycles in graph given adjacency as bitmasks, read from stdin: n then n lines of neighbors masks (uint64)
#include <stdio.h>
#include <stdint.h>
int n; uint64_t adj[64]; long long cnt;
void dfs(int u, uint64_t vis, int len){
  if(len==n){ if(adj[u]&1ULL) cnt++; return; }
  uint64_t c=adj[u]&~vis;
  while(c){ int w=__builtin_ctzll(c); c&=c-1; dfs(w, vis|(1ULL<<w), len+1);}
}
int main(){ scanf("%d",&n); for(int i=0;i<n;i++){unsigned long long m; scanf("%llu",&m); adj[i]=m;}
 if(n<3){printf("0\n");return 0;}
 dfs(0,1ULL,1); printf("%lld\n",cnt/2); }
