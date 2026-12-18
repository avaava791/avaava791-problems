#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#define L 30000002
uint32_t *gp,*sf,*sr; 
int which;
static inline uint64_t F(uint64_t n){
 switch(which){case 0:return (uint64_t)gp[n-1]+gp[n+1];
 case 1:return (uint64_t)gp[n-1]+gp[n]+gp[n+1];
 case 2:return (uint64_t)sr[n-1]+sr[n+1];
 case 3:return (uint64_t)sf[n-1]+sf[n+1];}
 return 0;}
int main(int argc,char**argv){which=atoi(argv[1]); uint64_t N=atoll(argv[2]);
 gp=calloc(L+2,4); sf=calloc(L+2,4); sr=calloc(L+2,4);
 for(uint64_t p=2;p<=L;p++) if(gp[p]==0){ for(uint64_t m=p;m<=L;m+=p){gp[m]=p; sf[m]+=p;} for(uint64_t q=p;q<=L;q*=p){for(uint64_t m=q;m<=L;m+=q) sr[m]+=p; if(q>L/p)break;} }
 gp[1]=1;
 // label array: 0 unknown, k>0 cycle id; use int32 over [0,L]
 int32_t *lab=calloc(L+2,4); uint64_t *path=malloc(sizeof(uint64_t)*100000);
 uint64_t cycmin[100]; int cyclen[100]; long cnt[100]={0}; int nc=0; long esc=0; uint64_t maxv=0, argmax=0; int maxsteps=0; uint64_t argsteps=0;
 uint64_t lo = (which==1)?3:3;
 for(uint64_t n0=lo;n0<=N;n0++){
   int len=0; uint64_t x=n0; int res=0; uint64_t mx=n0;
   while(1){
     if(x>=L-1){res=-1;break;}
     if(lab[x]>0){res=lab[x];break;}
     if(lab[x]==-2){ // on current path: new cycle
        int i=len-1; while(path[i]!=x)i--; uint64_t mn=x; for(int j=i;j<len;j++) if(path[j]<mn)mn=path[j];
        cycmin[nc]=mn; cyclen[nc]=len-i; nc++; res=nc; break;}
     lab[x]=-2; path[len++]=x; x=F(x); if(x>mx)mx=x;
     if(len>=99999){res=-1;break;}
   }
   for(int j=0;j<len;j++) lab[path[j]]= res>0?res:0;
   if(res>0) cnt[res-1]++; else {esc++; if(esc<20) printf("escape from %llu at %llu\n",(unsigned long long)n0,(unsigned long long)x);}
   if(mx>maxv){maxv=mx;argmax=n0;} if(len>maxsteps){maxsteps=len;argsteps=n0;}
 }
 printf("map %d, start<=%llu: cycles=%d escapes=%ld maxvalue=%llu (from %llu) longest new-path=%d (from %llu)\n",which,(unsigned long long)N,nc,esc,(unsigned long long)maxv,(unsigned long long)argmax,maxsteps,(unsigned long long)argsteps);
 for(int i=0;i<nc;i++){ printf(" cycle min=%llu len=%d basin=%ld :",(unsigned long long)cycmin[i],cyclen[i],cnt[i]); uint64_t x=cycmin[i]; for(int j=0;j<cyclen[i];j++){printf(" %llu",(unsigned long long)x); x=F(x);} printf("\n"); }
}
