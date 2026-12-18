#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
typedef unsigned __int128 u128; typedef uint64_t u64;
int n;
#define HB 27
static u128 *hk; static signed char *hv; static u64 hmask; long nst;
static u64 hh(u128 k){u64 a=(u64)k,b=(u64)(k>>64);return ((a^(b*0x9E3779B97F4A7C15ULL))*0xC2B2AE3D27D4EB4FULL)>>(64-HB);}
static int get(u128 k){u64 h=hh(k);while(hv[h]!=-1){if(hk[h]==k)return hv[h];h=(h+1)&hmask;}return -1;}
static void put(u128 k,int v){u64 h=hh(k);while(hv[h]!=-1)h=(h+1)&hmask;hk[h]=k;hv[h]=v;nst++;}
int S[64],ns; 
static int ok(int y){ // S ∪ {y} Sidon? check y+a = b+c with a,b,c in S∪{y}, i.e. new sums y+a (a in S∪{y}) distinct from each other and from existing sums
 static int seen[512]; memset(seen,0,sizeof(int)*(2*n+2));
 for(int i=0;i<ns;i++)for(int j=i;j<ns;j++)seen[S[i]+S[j]]=1;
 for(int i=0;i<ns;i++){if(S[i]==y)return 0; int s=y+S[i]; if(seen[s])return 0; seen[s]=1;}
 if(seen[2*y])return 0; return 1;}
static u128 refl(u128 k){u128 r=0;while(k){int b; u64 lo=(u64)k; if(lo){b=__builtin_ctzll(lo);}else{b=64+__builtin_ctzll((u64)(k>>64));} k&=k-1; r|=(u128)1<<(n-1-b);}return r;}
static int win(u128 key){u128 rk=refl(key); u128 ck=key<rk?key:rk; int v=get(ck);if(v>=0)return v;int r=0;
 for(int y=1;y<=n&&!r;y++){ if(key>>(y-1)&1)continue; if(!ok(y))continue; S[ns++]=y; if(!win(key|((u128)1<<(y-1))))r=1; ns--;}
 put(ck,r);return r;}
int main(int c,char**v){hk=malloc(sizeof(u128)<<HB);hv=malloc(1<<HB);hmask=(1ULL<<HB)-1;
 for(n=atoi(v[1]);n<=atoi(v[2]);n++){memset(hv,-1,1<<HB);nst=0;ns=0;int w=win(0);
  printf("n=%d %s states=%ld wins:",n,w?"N":"P",nst); for(int x=1;x<=n;x++){S[0]=x;ns=1;if(!win((u128)1<<(x-1)))printf(" %d",x);} ns=0; printf("\n");fflush(stdout);}}
