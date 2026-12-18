#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
// Prime-sum geography: vertices 1..n, edge if a+b prime. Player 1 picks start vertex freely; then players alternate moving to unvisited neighbor of last vertex. Player who cannot move loses.
// win(v, visited) : player to move at last vertex v (v already visited) wins?
int n; uint32_t adj[40]; 
// memo hash
#define HS (1u<<26)
uint64_t *key; int8_t *val;
int win(int v, uint32_t vis){
  uint64_t k=((uint64_t)vis<<6)|v; uint64_t h=(k*0x9E3779B97F4A7C15ULL)>>38; 
  while(val[h]!=-1){ if(key[h]==k) return val[h]; h=(h+1)&(HS-1);} 
  int res=0; uint32_t c=adj[v]&~vis;
  while(c){int w=__builtin_ctz(c); c&=c-1; if(!win(w,vis|(1u<<w))){res=1;break;}}
  key[h]=k; val[h]=res; return res;}
int isp(int x){if(x<2)return 0; for(int d=2;d*d<=x;d++) if(x%d==0) return 0; return 1;}
int main(int c,char**v){ int N=atoi(v[1]); key=malloc(sizeof(uint64_t)*HS); val=malloc(HS);
 for(n=1;n<=N;n++){ memset(val,-1,HS); for(int a=0;a<n;a++){adj[a]=0; for(int b=0;b<n;b++) if(a!=b&&isp(a+b+2)) adj[a]|=1u<<b;}
   // first player picks start s; then second player moves from s. First player wins if exists s with !win(s,{s})
   printf("n=%d: starts winning for P1:",n); int any=0;
   for(int s=0;s<n;s++) if(!win(s,1u<<s)){printf(" %d",s+1); any=1;}
   printf("  => %s\n", any?"P1 wins":"P2 wins"); fflush(stdout);} }
