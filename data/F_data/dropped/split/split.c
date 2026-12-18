#include <stdio.h>
#include <stdlib.h>
static int gcd(int a,int b){while(b){int t=a%b;a=b;b=t;}return a;}
int main(int argc,char**argv){int N=atoi(argv[1]);int mode=atoi(argv[2]);
 int *g=calloc(N+1,sizeof(int)); char seen[4096];
 for(int n=1;n<=N;n++){ for(int i=0;i<4096;i++)seen[i]=0;
  for(int a=1;2*a<=n;a++){int b=n-a;int c=gcd(a,b);
    if(mode==0 && c!=1) continue; if(mode==1 && c==1) continue;
    if(mode==2 && (c!=1 || a==b)) continue;
    seen[g[a]^g[b]]=1;}
  int m=0; while(seen[m])m++; g[n]=m; printf("%d %d\n",n,m);}
}
