#include <stdio.h>
#include <stdlib.h>
#include <math.h>
int R,C,N,*g; char *isp;
static unsigned long long s=88172645463325252ULL; unsigned long long rnd(){s^=s<<13;s^=s>>7;s^=s<<17;return s;}
int blk(int r,int c){int r2=(r+1)%R,c2=(c+1)%C;int v=g[r*C+c]+g[r*C+c2]+g[r2*C+c]+g[r2*C+c2];return !isp[v];}
int local(int r,int c){int b=0;for(int dr=-1;dr<=0;dr++)for(int dc=-1;dc<=0;dc++)b+=blk((r+dr+R)%R,(c+dc+C)%C);return b;}
int main(int argc,char**argv){R=atoi(argv[1]);C=atoi(argv[2]);long it=atol(argv[3]);s+=atoi(argv[4]);N=R*C;
 isp=calloc(4*N+5,1);for(int i=2;i<4*N+5;i++){isp[i]=1;for(int d=2;d*d<=i;d++)if(i%d==0){isp[i]=0;break;}}
 g=malloc(N*4);for(int i=0;i<N;i++)g[i]=i+1;for(int i=N-1;i>0;i--){int j=rnd()%(i+1);int t=g[i];g[i]=g[j];g[j]=t;}
 int cost=0;for(int r=0;r<R;r++)for(int c=0;c<C;c++)cost+=blk(r,c);double T=1.5;int best=cost;
 for(long k=0;k<it&&cost>0;k++){int a=rnd()%N,b=rnd()%N;if(a==b)continue;int ra=a/C,ca=a%C,rb=b/C,cb=b%C;
  int before=local(ra,ca)+local(rb,cb);int t=g[a];g[a]=g[b];g[b]=t;int after=local(ra,ca)+local(rb,cb);
  // overlapping blocks double counted symmetrically; approx ok, recompute exact when accepting
  int d=after-before;
  if(d<=0||(double)(rnd()%1000000)/1e6<exp(-d/T)){cost=0;for(int r=0;r<R;r++)for(int c=0;c<C;c++)cost+=blk(r,c);if(cost<best)best=cost;}
  else{t=g[a];g[a]=g[b];g[b]=t;}
  if(k%5000==0){T*=0.99;if(T<0.05)T=1.0;}}
 printf("%d %d best=%d\n",R,C,best); if(best==0&&cost==0){for(int i=0;i<N;i++)printf("%d%c",g[i],(i%C==C-1)?'\n':' ');}
}
