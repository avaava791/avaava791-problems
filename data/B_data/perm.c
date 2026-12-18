// greedy permutation engine: a(1)=1, a(n)=smallest unused k with P(a(n-1),k)
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
typedef unsigned __int128 u128; typedef uint64_t u64;
static u64 mulmod(u64 a,u64 b,u64 m){return (u128)a*b%m;}
static u64 pw(u64 a,u64 e,u64 m){u64 r=1;a%=m;while(e){if(e&1)r=mulmod(r,a,m);a=mulmod(a,a,m);e>>=1;}return r;}
int isprime(u64 n){if(n<2)return 0;static const u64 sp[]={2,3,5,7,11,13,17,19,23,29,31,37};
 for(int i=0;i<12;i++){if(n%sp[i]==0)return n==sp[i];}
 u64 d=n-1;int s=0;while(!(d&1)){d>>=1;s++;}
 for(int i=0;i<12;i++){u64 x=pw(sp[i],d,n);if(x==1||x==n-1)continue;int ok=0;for(int r=1;r<s;r++){x=mulmod(x,x,n);if(x==n-1){ok=1;break;}}if(!ok)return 0;}return 1;}
int isprimepower(u64 n){ if(n<2)return 0; if(isprime(n))return 1;
 for(u64 p=2;p*p<=n;p++){ if(n%p==0){ while(n%p==0)n/=p; return n==1;} } return 0;}
int ispp_fast(u64 n){ // prime power k>=1 check via small factor then root
 if(n<2)return 0; if(isprime(n))return 1;
 for(int k=2;k<64;k++){ double r=__builtin_pow((double)n,1.0/k); if(r<2)break; for(u64 c=(u64)r-1;c<=(u64)r+1;c++){ if(c<2)continue; u64 t=1;int ov=0; for(int j=0;j<k;j++){ if(t>n/c){ov=1;break;} t*=c;} if(!ov&&t==n&&isprime(c))return 1;}}
 return 0;}
int rule;
u64 gcd(u64 a,u64 b){while(b){u64 t=a%b;a=b;b=t;}return a;}
int P(u64 a,u64 b){
 switch(rule){
 case 1: return ispp_fast(a+b);
 case 2: return isprime(a*b+1);
 case 3: return isprime(a*a+a*b+b*b);
 case 4: return isprime(a*a-a*b+b*b);
 case 5: return isprime(a*b+a+b);
 case 6: return isprime(a+b) && isprime(a>b?a-b:b-a);
 case 7: return isprime(a*b-1);
 case 9: return isprime(a+b) && isprime(a*b+1);
 case 10: return isprime(a*a+b) && isprime(b*b+a);
 case 11: return isprime(a*b+2);
 case 12: return isprime(a*a+b*b+1);
 case 13: return isprime(a*b+a+b) && 1;
 case 14: return isprime(a+b+1) ; 
 case 15: { u64 l=a/gcd(a,b)*b; return isprime(l+1);} 
 case 16: return isprime(a*a+b); // asymmetric
 case 17: return ispp_fast(a*b+1); // ab+1 prime power
 case 18: return isprime(2*a*b+1); 
 case 19: return isprime(a*b+a+b+2); 
 case 20: return isprime(a+b) && isprime(a+b+2) ; // twin pair sums
 case 21: return isprime(a*b-1) && isprime(a*b+1);
 case 22: return ispp_fast(a*a+b*b); 
 case 24: { u64 s=a+b; u64 r=(u64)__builtin_sqrt((double)s); while(r*r>s)r--; while((r+1)*(r+1)<=s)r++; return isprime(s)||r*r==s; }
 case 25: { u64 s=a+b; if(isprime(s))return 1; u64 r=(u64)__builtin_cbrt((double)s); while(r*r*r>s)r--; while((r+1)*(r+1)*(r+1)<=s)r++; return r*r*r==s;}
 case 23: return isprime(a+2*b) && isprime(2*a+b);
 }
 return 0;}
int main(int argc,char**argv){
 rule=atoi(argv[1]); long N=atol(argv[2]); int start=argc>3?atoi(argv[3]):1;
 long M=N*20+1000; char*used=calloc(M,1); long *a=malloc(sizeof(long)*(N+1));
 a[1]=start; used[start]=1; long lo=1;
 for(long n=2;n<=N;n++){ while(used[lo])lo++; long k=lo; while(1){ if(k>=M){fprintf(stderr,"overflow at n=%ld\n",n);return 1;} if(!used[k]&&k!=a[n-1]&&P(a[n-1],k))break;k++;} a[n]=k;used[k]=1; }
 FILE*f=stdout; for(long n=1;n<=N;n++)fprintf(f,"%ld\n",a[n]); return 0;}
