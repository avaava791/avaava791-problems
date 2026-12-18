// sum-free placement game on [n]: common set S, add x keeping S sum-free (x+y=z, x=y allowed). Normal play.
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
typedef uint64_t u64;
int n; 
#define HB 26
static u64 *hk; static signed char *hv; static u64 hmask; long nstates=0;
static int lookup(u64 k){u64 h=(k*0x9E3779B97F4A7C15ULL)>>(64-HB);while(hv[h]!=-1){if(hk[h]==k)return hv[h];h=(h+1)&hmask;}return -1;}
static void store(u64 k,int v){u64 h=(k*0x9E3779B97F4A7C15ULL)>>(64-HB);while(hv[h]!=-1){h=(h+1)&hmask;}hk[h]=k;hv[h]=v;nstates++;}
// forbidden mask F: numbers that cannot be added. Adding x forbids: x itself, x+s, |x-s|, 2x, x/2, and s with s... (x+s), (x-s),(s-x)
// state key: S. Compute forb from S on the fly incrementally: pass F.
static int win(u64 S,u64 F){ // returns 1 if player to move wins
  int v=lookup(S); if(v>=0) return v;
  u64 avail=~F & ((n==64)?~0ULL:((1ULL<<n)-1)); int res=0;
  while(avail){int b=__builtin_ctzll(avail); avail&=avail-1; int x=b+1;
    // new forbidden: F | x | x+s | |x-s| for s in S∪{x}
    u64 S2=S|(1ULL<<b); u64 F2=F|(1ULL<<b);
    u64 T=S2; while(T){int c=__builtin_ctzll(T);T&=T-1;int s=c+1;if(s!=x){int a=2*s-x; if(a>=1&&a<=n)F2|=1ULL<<(a-1); a=2*x-s; if(a>=1&&a<=n)F2|=1ULL<<(a-1); if(((x+s)&1)==0){a=(x+s)/2; F2|=1ULL<<(a-1);}}}
    if(!win(S2,F2)){res=1;break;}
  }
  store(S,res); return res;}
int main(int argc,char**argv){int N1=atoi(argv[1]),N2=atoi(argv[2]);
 hk=malloc(sizeof(u64)<<HB);hv=malloc(1<<HB);hmask=(1ULL<<HB)-1;
 for(n=N1;n<=N2;n++){memset(hv,-1,1<<HB);nstates=0; int w=win(0,0);
  // list winning first moves
  printf("n=%d %s states=%ld firstwins:",n,w?"N(first wins)":"P(second wins)",nstates);
  for(int x=1;x<=n;x++){u64 S2=1ULL<<(x-1),F2=S2;  if(!win(S2,F2))printf(" %d",x);} printf("\n");fflush(stdout);}
}
