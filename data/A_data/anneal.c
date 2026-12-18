// generic simulated annealing for bijective labeling: input file: N M ; M edges u v ; then N labels' classes? We use vertex class cls[v] and label class lcls[l]; swaps only between vertices of same class.
// then N*N compat bytes (0/1) as chars '0'/'1' rows.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
int N,M,*eu,*ev,*cls,*lab,**adj,*deg; char *C;
static unsigned long long s=88172645463325252ULL; unsigned long long rnd(){s^=s<<13;s^=s>>7;s^=s<<17;return s;}
int bad(int v){int b=0;for(int k=0;k<deg[v];k++){int w=adj[v][k]; if(!C[(long)lab[v]*N+lab[w]]) b++;}return b;}
int main(int argc,char**argv){ long iters=atol(argv[1]); s+=atoi(argv[2]);
 if(scanf("%d %d",&N,&M)!=2) return 1; eu=malloc(M*4);ev=malloc(M*4);deg=calloc(N,4);
 for(int i=0;i<M;i++){scanf("%d %d",&eu[i],&ev[i]);deg[eu[i]]++;deg[ev[i]]++;}
 adj=malloc(N*sizeof(int*));int*dd=calloc(N,4);for(int i=0;i<N;i++)adj[i]=malloc(deg[i]*4);
 for(int i=0;i<M;i++){adj[eu[i]][dd[eu[i]]++]=ev[i];adj[ev[i]][dd[ev[i]]++]=eu[i];}
 cls=malloc(N*4);lab=malloc(N*4);for(int i=0;i<N;i++)scanf("%d",&cls[i]);for(int i=0;i<N;i++)scanf("%d",&lab[i]);
 C=malloc((long)N*N);char buf[8];for(long i=0;i<(long)N*N;i++){int x;scanf("%d",&x);C[i]=x;}
 int cost=0;for(int i=0;i<M;i++) if(!C[(long)lab[eu[i]]*N+lab[ev[i]]])cost++;
 int best=cost; double T=2.0;
 for(long it=0;it<iters&&cost>0;it++){
   int a=rnd()%N,b=rnd()%N; if(a==b||cls[a]!=cls[b])continue;
   int before=bad(a)+bad(b); int t=lab[a];lab[a]=lab[b];lab[b]=t; int after=bad(a)+bad(b);
   // adjacency between a,b double counted consistently
   int d=after-before;
   if(d<=0 || (double)(rnd()%1000000)/1e6 < exp(-d/T)){cost+=d; if(cost<best)best=cost;}
   else {t=lab[a];lab[a]=lab[b];lab[b]=t;}
   if(it%10000==0){T*=0.995; if(T<0.05)T=0.6;}
 }
 printf("%d\n",cost); if(cost==0){for(int i=0;i<N;i++)printf("%d ",lab[i]);printf("\n");}
}
