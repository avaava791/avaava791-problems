#include <stdio.h>
#include <stdlib.h>
#include <string.h>
// variants: mode0 Grundy (unequal), mode k>=1: |a-b|>=k+1 ... ; mode 100: unequal, both >=2; mode 200: a!=b and a doesn't divide b
int main(int argc,char**argv){int N=atoi(argv[1]),mode=atoi(argv[2]);int *g=calloc(N+1,4);static char seen[1<<16];
 for(int n=1;n<=N;n++){int mx=0; 
  for(int a=1;2*a<n+1;a++){int b=n-a; if(b<a)break; int ok=1;
   if(mode<100){ if(b-a<mode+1) ok=0; }
   else if(mode==100){ if(a==b||a<2) ok=0;}
   else if(mode==200){ if(a==b|| b%a==0) ok=0;}
   if(!ok)continue; int x=g[a]^g[b]; seen[x]=1; if(x>mx)mx=x;}
  int m=0;while(seen[m])m++; g[n]=m; memset(seen,0,mx+2);}
 for(int n=1;n<=N;n++)printf("%d\n",g[n]);}
