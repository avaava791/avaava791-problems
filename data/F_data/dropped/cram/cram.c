#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
typedef uint64_t u64; int m,n,N; int dom[4096][2]; int nd; 
#define HB 27
u64 *hk; int8_t *hv; u64 hmask; long ns;
int perms[512][64]; int np;
static u64 canon(u64 s){u64 best=s; for(int p=1;p<np;p++){u64 t=0;u64 x=s;while(x){int b=__builtin_ctzll(x);x&=x-1;t|=1ULL<<perms[p][b];} if(t<best)best=t;} return best;}
static int get(u64 k){u64 h=(k*0x9E3779B97F4A7C15ULL)>>(64-HB);while(hv[h]!=-1){if(hk[h]==k)return hv[h];h=(h+1)&hmask;}return -1;}
static void put(u64 k,int v){u64 h=(k*0x9E3779B97F4A7C15ULL)>>(64-HB);while(hv[h]!=-1)h=(h+1)&hmask;hk[h]=k;hv[h]=v;ns++;}
static int win(u64 s){u64 c=canon(s);int v=get(c);if(v>=0)return v;int r=0;
 for(int d=0;d<nd&&!r;d++){u64 b=(1ULL<<dom[d][0])|(1ULL<<dom[d][1]); if(s&b)continue; if(!win(s|b))r=1;}
 put(c,r);return r;}
int main(int argc,char**argv){m=atoi(argv[1]);n=atoi(argv[2]);N=m*n;
 for(int i=0;i<m;i++)for(int j=0;j<n;j++){int a=i*n+j; dom[nd][0]=a;dom[nd][1]=i*n+(j+1)%n; nd++; dom[nd][0]=a;dom[nd][1]=((i+1)%m)*n+j;nd++;}
 // symmetries: translations x reflections (i->-i, j->-j) ; if m==n also transpose
 np=0; for(int ti=0;ti<m;ti++)for(int tj=0;tj<n;tj++)for(int fi=0;fi<2;fi++)for(int fj=0;fj<2;fj++)for(int tr=0;tr<((m==n)?2:1);tr++){
   for(int i=0;i<m;i++)for(int j=0;j<n;j++){int a=(fi?(m-i)%m:i),b=(fj?(n-j)%n:j);a=(a+ti)%m;b=(b+tj)%n; if(tr){int t=a;a=b;b=t;} perms[np][i*n+j]=a*n+b;} np++;}
 // make identity first
 hk=malloc(sizeof(u64)<<HB);hv=malloc(1<<HB);hmask=(1ULL<<HB)-1;memset(hv,-1,1<<HB);
 int r=win(0); printf("torus %dx%d: %s  states=%ld\n",m,n,r?"first player wins":"second player wins",ns);}
