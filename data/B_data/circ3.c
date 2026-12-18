#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
typedef unsigned long long u64;
int isprime(u64 n){if(n<2)return 0;if(n%2==0)return n==2;for(u64 d=3;d*d<=n;d+=2)if(n%d==0)return 0;return 1;}
int ispp(u64 n){if(n<2)return 0;for(u64 p=2;p*p<=n;p++)if(n%p==0){while(n%p==0)n/=p;return n==1;}return 1;}
int rule,n; int adj[200][200],deg[200],path[200],used[200]; long nodes; clock_t t0; double lim;
int P(int a,int b){switch(rule){
 case 1:return ispp(a+b);
 case 2:return isprime((u64)a*b+1);
 case 3:return isprime((u64)a*a+(u64)a*b+(u64)b*b);
 case 4:return isprime((u64)a*a-(u64)a*b+(u64)b*b);
 case 6:return isprime(a+b)&&isprime(abs(a-b));
 case 7:return isprime((u64)a*b-1);
 case 9:return isprime(a+b)&&isprime((u64)a*b+1);
 case 30:{int x=a,y=b;while(y){int t=x%y;x=y;y=t;} return isprime((u64)a/x*b+1);}
 case 31:return isprime((u64)a*a*a*a+(u64)b*b*b*b);
 case 18:return isprime(2ULL*a*b+1);
 case 15:{int x=a,y=b;while(y){int t=x%y;x=y;y=t;} return isprime((u64)a/x*b+1);}
 } return 0;}
int timeout=0;
int dfs(int k){ if(++nodes%100000==0 && (double)(clock()-t0)/CLOCKS_PER_SEC>lim){timeout=1;return 0;}
 if(k==n) return adj[path[n-1]][path[0]];
 int last=path[k-1]; int cand[200],nc=0;
 for(int v=1;v<=n;v++) if(!used[v]&&adj[last][v]) cand[nc++]=v;
 // order by remaining degree
 int rd[200]; for(int i=0;i<nc;i++){int c=(rand()%3);c=c*0;for(int w=1;w<=n;w++) if(!used[w]&&adj[cand[i]][w])c++; rd[i]=c;}
 for(int i=0;i<nc;i++)for(int j=i+1;j<nc;j++) if(rd[j]<rd[i]||(rd[j]==rd[i]&&(rand()&1))){int t=rd[i];rd[i]=rd[j];rd[j]=t;t=cand[i];cand[i]=cand[j];cand[j]=t;}
 for(int i=0;i<nc;i++){ int v=cand[i]; // prune: unused vertex with 0 unused nbrs
   used[v]=1; path[k]=v; if(dfs(k+1))return 1; used[v]=0; if(timeout)return 0;}
 return 0;}
int main(int c,char**v){rule=atoi(v[1]);int lo=atoi(v[2]),hi=atoi(v[3]),step=atoi(v[4]);lim=atof(v[5]);
 for(n=lo;n<=hi;n+=step){ memset(adj,0,sizeof adj); for(int a=1;a<=n;a++)for(int b=1;b<=n;b++) if(a!=b&&P(a,b))adj[a][b]=1;
  int bad=0; for(int a=1;a<=n;a++){int d=0;for(int b=1;b<=n;b++)d+=adj[a][b]; if(d<2&&n>2)bad=1;}
  int st=1,md=999; for(int a=1;a<=n;a++){int d=0;for(int b=1;b<=n;b++)d+=adj[a][b]; if(d<md){md=d;st=a;}}
  int r=0; double total=lim; clock_t T=clock(); srand(n);
  while(!bad){ memset(used,0,sizeof used); path[0]=st; used[st]=1; nodes=0; timeout=0; t0=clock(); lim=1.0;
   r=dfs(1); if(r||!timeout)break; if((double)(clock()-T)/CLOCKS_PER_SEC>total)break; }
  lim=total;
  printf("n=%d %s",n, r?"YES":(timeout?"TIMEOUT":"NO")); if(bad)printf(" (deg<2)");
  if(r&&n<=24){printf(" :");for(int i=0;i<n;i++)printf(" %d",path[i]);} printf("\n"); fflush(stdout);}
}
