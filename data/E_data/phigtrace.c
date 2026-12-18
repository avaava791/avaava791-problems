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
  phi=malloc(sizeof(int)*(M+1)); gp=malloc(sizeof(int)*(M+1));
  for(long i=0;i<=M;i++){phi[i]=i;gp[i]=1;}
  for(long p=2;p<=M;p++) if(phi[p]==p){ for(long j=p;j<=M;j+=p){phi[j]-=phi[j]/p; gp[j]=p;} }
  for(int a=1;a<argc;a++){ u64 x0=atoll(argv[a]);
    // Brent
    u64 power=1,lam=1,t=x0,h=F(x0); while(t!=h){ if(power==lam){t=h;power*=2;lam=0;} h=F(h); lam++; }
    u64 mu=0; t=x0; h=x0; for(u64 i=0;i<lam;i++) h=F(h); while(t!=h){t=F(t);h=F(h);mu++;}
    u64 mn=t,mx=t; u64 y=t; for(u64 i=0;i<lam;i++){ if(y<mn)mn=y; if(y>mx)mx=y; y=F(y);} 
    u64 pk=x0; y=x0; for(u64 i=0;i<mu;i++){y=F(y); if(y>pk)pk=y;}
    printf("n=%llu preperiod=%llu cycle len=%llu min=%llu max=%llu peak-before=%llu\n",x0,mu,lam,mn,mx,pk);
  }
}
