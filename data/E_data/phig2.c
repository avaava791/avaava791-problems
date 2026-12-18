// phi(n)+gpf(n) dynamics; table for n<=M, Pollard rho beyond. memo terminal attractor id for n<=M.
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
typedef unsigned long long u64; typedef __uint128_t u128;
#ifndef M
#define M 100000000L
#endif
static int *phi,*gp; static int *term; // attractor id+1, 0 unknown
u64 mulm(u64 a,u64 b,u64 m){return (u128)a*b%m;}
u64 powm(u64 a,u64 e,u64 m){u64 r=1;a%=m;while(e){if(e&1)r=mulm(r,a,m);a=mulm(a,a,m);e>>=1;}return r;}
int isprime(u64 n){ if(n<2)return 0; static int sp[]={2,3,5,7,11,13,17,19,23,29,31,37}; for(int i=0;i<12;i++){if(n%sp[i]==0)return n==(u64)sp[i];}
 u64 d=n-1;int s=0;while(!(d&1)){d>>=1;s++;}
 for(int i=0;i<12;i++){u64 x=powm(sp[i],d,n); if(x==1||x==n-1)continue; int ok=0; for(int r=1;r<s;r++){x=mulm(x,x,n); if(x==n-1){ok=1;break;}} if(!ok)return 0;} return 1;}
u64 gcdu(u64 a,u64 b){while(b){u64 t=a%b;a=b;b=t;}return a;}
u64 rho(u64 n){ if(n%2==0)return 2; for(u64 c=1;;c++){ u64 x=2,y=2,d=1; while(d==1){x=(mulm(x,x,n)+c)%n; y=(mulm(y,y,n)+c)%n; y=(mulm(y,y,n)+c)%n; d=gcdu(x>y?x-y:y-x,n);} if(d!=n) return d; } }
u64 fac[64]; int nf;
void factor(u64 n){ if(n==1)return; if(n<=M){ while(n>1){u64 p=gp[n]; fac[nf++]=p; n/=p;} return;} if(isprime(n)){fac[nf++]=n;return;} for(u64 p=2;p<200;p++) if(n%p==0){fac[nf++]=p; factor(n/p); return;} u64 d=rho(n); factor(d); factor(n/d);}
u64 F(u64 n){ if(n<=M) return (u64)phi[n]+gp[n]; nf=0; factor(n); u64 ph=n, g=0; 
  // distinct primes
  for(int i=0;i<nf;i++){ int dup=0; for(int j=0;j<i;j++) if(fac[j]==fac[i]) dup=1; if(!dup){ ph=ph/fac[i]*(fac[i]-1);} if(fac[i]>g)g=fac[i]; }
  return ph+g; }
int main(int argc,char**argv){
  long LIM=atol(argv[1]);
  phi=malloc(sizeof(int)*(M+1)); gp=malloc(sizeof(int)*(M+1)); term=calloc(M+1,sizeof(int));
  for(long i=0;i<=M;i++){phi[i]=i;gp[i]=1;}
  for(long p=2;p<=M;p++) if(phi[p]==p){ for(long j=p;j<=M;j+=p){phi[j]-=phi[j]/p; gp[j]=p;} }
  u64 cmin[5000]; int clen[5000]; long ccount[5000]; int nc=0;
  u64 maxpeak=0, maxn=0; long maxsteps=0, msn=0;
  static u64 path[2000000];
  long checkpoint=10;
  for(long n=2;n<=LIM;n++){
    if(term[n]>0) { ccount[term[n]-1]++; goto cp; }
    {
    // walk until reaching memoized small value or a cycle (detect via Brent on big values)
    long len=0; u64 x=n, peak=n; int id=-1;
    // Brent cycle detection with path storage limited
    while(1){
      if(x<=M && term[x]>0){ id=term[x]-1; break; }
      path[len++]=x; if(len>=2000000){fprintf(stderr,"long path n=%ld\n",n); exit(1);}
      x=F(x); if(x>peak)peak=x;
      // check if x already in current path (only cheap when values small: use term marking with -tag)
      if(x<=M && term[x]==-1){ // cycle found within this path
        u64 mn=x; int L=0; u64 y=x; do{ if(y<mn)mn=y; y=F(y); L++; }while(y!=x);
        int kk; for(kk=0;kk<nc;kk++) if(cmin[kk]==mn) break; if(kk==nc){cmin[nc]=mn; clen[nc]=L; ccount[nc]=0; nc++;} id=kk; break; }
      if(x>M){ u64 fx=F(x); if(fx==x){ int kk; for(kk=0;kk<nc;kk++) if(cmin[kk]==x) break; if(kk==nc){cmin[nc]=x; clen[nc]=1; ccount[nc]=0; nc++;} id=kk; break; } }
      if(x<=M) term[x]=-1;
      if(len>1000000){ fprintf(stderr,"suspicious n=%ld\n",n); exit(2); }
    }
    for(long i=0;i<len;i++) if(path[i]<=M) term[path[i]]=id+1;
    ccount[id]++;
    if(peak>maxpeak){maxpeak=peak;maxn=n;} if(len>maxsteps){maxsteps=len;msn=n;}
    }
    cp:
    if(n==checkpoint){ printf("N=%ld attractors=%d maxpeak=%llu (n=%llu) maxsteps=%ld (n=%ld)\n",n,nc,maxpeak,maxn,maxsteps,msn); fflush(stdout); checkpoint*=10; }
  }
  // print attractors
  long fixedcnt=0; int nfixed=0;
  for(int k=0;k<nc;k++){ if(clen[k]==1){nfixed++; fixedcnt+=ccount[k];} else printf("cycle min=%llu len=%d basin=%ld\n",cmin[k],clen[k],ccount[k]); }
  printf("fixed points used: %d, total basin %ld\n",nfixed,fixedcnt);
  // top fixed points
  for(int r=0;r<10;r++){ long b=-1;int bk=-1; for(int k=0;k<nc;k++) if(clen[k]==1 && ccount[k]>b){b=ccount[k];bk=k;} if(bk<0)break; printf("fix %llu basin %ld\n",cmin[bk],ccount[bk]); ccount[bk]=-ccount[bk]-1; }
}
