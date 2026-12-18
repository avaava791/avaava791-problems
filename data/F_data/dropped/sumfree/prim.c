// primitive-set game on {2..n}: add x, then forbid all multiples/divisors of x. last mover wins. Memo on available mask.
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
typedef unsigned __int128 u128; typedef uint64_t u64;
int n; u128 nb[130];
#define HB 26
static u128 *hk; static signed char *hv; static u64 hmask; long nst;
static u64 hh(u128 k){u64 a=(u64)k,b=(u64)(k>>64);return ((a^(b*0x9E3779B97F4A7C15ULL))*0xC2B2AE3D27D4EB4FULL)>>(64-HB);}
static int get(u128 k){u64 h=hh(k);while(hv[h]!=-1){if(hk[h]==k)return hv[h];h=(h+1)&hmask;}return -1;}
static void put(u128 k,int v){u64 h=hh(k);while(hv[h]!=-1)h=(h+1)&hmask;hk[h]=k;hv[h]=v;nst++;}
static int win(u128 av){ if(!av)return 0; int v=get(av);if(v>=0)return v;int r=0;
 for(int x=2;x<=n&&!r;x++) if(av>>x&1){ if(!win(av&~nb[x]))r=1;}
 put(av,r);return r;}
int main(int c,char**v){hk=malloc(sizeof(u128)<<HB);hv=malloc(1<<HB);hmask=(1ULL<<HB)-1;
 for(n=atoi(v[1]);n<=atoi(v[2]);n++){memset(hv,-1,1<<HB);nst=0;
  for(int x=2;x<=n;x++){nb[x]=0;for(int y=2;y<=n;y++)if(y%x==0||x%y==0)nb[x]|=(u128)1<<y;}
  u128 av=0;for(int x=2;x<=n;x++)av|=(u128)1<<x;
  int w=win(av); printf("n=%d %s states=%ld wins:",n,w?"N":"P",nst);
  for(int x=2;x<=n;x++) if(!win(av&~nb[x]))printf(" %d",x); printf("\n");fflush(stdout);}}
