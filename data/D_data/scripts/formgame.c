#include <stdio.h>
#include <stdlib.h>
#include <string.h>
// usage: formgame N A B C q : S = {A x^2 + B xy + C y^2 >0, x,y>=? integers (all signs)}; predicted base-q even digits
int main(int c,char**v){int N=atoi(v[1]); long A=atol(v[2]),B=atol(v[3]),C=atol(v[4]); int q=atoi(v[5]);
 char*isS=calloc(N+1,1); long R=2000;
 for(long x=-R;x<=R;x++) for(long y=-R;y<=R;y++){ long val=A*x*x+B*x*y+C*y*y; if(val>0&&val<=N) isS[val]=1; }
 int*S=malloc(sizeof(int)*N); int ns=0; for(int i=1;i<=N;i++) if(isS[i]) S[ns++]=i;
 printf("S head:"); for(int i=0;i<12;i++) printf(" %d",S[i]); printf("\n");
 int*g=calloc(N+1,sizeof(int)); char seen[8192]; int bad=0; int mg=0;
 for(int n=1;n<=N;n++){ memset(seen,0,mg+2);
   for(int i=0;i<ns&&S[i]<=n;i++){int x=g[n-S[i]]; seen[x]=1;}
   int x=0; while(seen[x])x++; g[n]=x; if(x>mg)mg=x;
   int m=n,pos=0,pred=0,pw=1; while(m){int d=m%q; if(pos%2==0){pred+=d*pw; pw*=q;} m/=q; pos++;}
   if(pred!=g[n]){ if(bad<5) printf("mismatch n=%d g=%d pred=%d\n",n,g[n],pred); bad++;}
 }
 printf("N=%d q=%d mismatches=%d maxg=%d\n",N,q,bad,mg);
}
