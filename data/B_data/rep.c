#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
typedef unsigned __int128 u128; typedef uint64_t u64;
static u64 mulmod(u64 a,u64 b,u64 m){return (u128)a*b%m;}
static u64 pw(u64 a,u64 e,u64 m){u64 r=1;a%=m;while(e){if(e&1)r=mulmod(r,a,m);a=mulmod(a,a,m);e>>=1;}return r;}
int isprime(u64 n){if(n<2)return 0;static const u64 sp[]={2,3,5,7,11,13,17,19,23,29,31,37};
 for(int i=0;i<12;i++){if(n%sp[i]==0)return n==sp[i];}
 u64 d=n-1;int s=0;while(!(d&1)){d>>=1;s++;}
 for(int i=0;i<7;i++){u64 x=pw(sp[i],d,n);if(x==1||x==n-1)continue;int ok=0;for(int r=1;r<s;r++){x=mulmod(x,x,n);if(x==n-1){ok=1;break;}}if(!ok)return 0;}return 1;}
int rule;
int P(u64 a,u64 b){switch(rule){
 case 1: return isprime(a*b+1);
 case 2: return isprime(a*b-1);
 case 3: return isprime(a*a+a*b+b*b);
 case 4: return isprime(2*a*b+1);
 case 5: return isprime(a*a+b)&&isprime(b*b+a);
 case 6: return isprime(a*a+b);  // ordered: a^2+b prime with a+b=n
 case 7: return isprime(a*b+1)&&isprime(a*b-1);
 case 8: return isprime(a*a+b*b+a*b) && isprime(a*a+b*b-a*b) ;
} return 0;}
int main(int c,char**v){rule=atoi(v[1]); u64 N=atoll(v[2]); int ordered=(rule==6);
 int nex=0; u64 last=0; long maxmin=0; u64 argmax=0;
 for(u64 n=2;n<=N;n++){ long found=-1;
  for(u64 a=1;a<n;a++){ u64 b=n-a; if(!ordered && a>b)break; if(P(a,b)){found=a;break;} }
  if(found<0){ nex++; last=n; if(nex<=40)printf("%llu ",(unsigned long long)n);} else if(found>maxmin){maxmin=found;argmax=n;}
 }
 printf("\nrule %d N=%llu exceptions=%d last=%llu ; max least-a=%ld at n=%llu\n",rule,(unsigned long long)N,nex,(unsigned long long)last,maxmin,(unsigned long long)argmax);}
