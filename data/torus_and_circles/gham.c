// randomized Warnsdorff DFS for Hamiltonian cycle in graph i~j iff f(i,j) prime, vertices 1..n
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define MX 4100
int n; unsigned char *adj; int *nb[MX]; int nd[MX]; int path[MX]; char used[MX]; long long steps, maxsteps;
int mode;
int isp(long long x){if(x<2)return 0;if(x%2==0)return x==2;for(long long d=3;d*d<=x;d+=2)if(x%d==0)return 0;return 1;}
int issq(long long x){if(x<0)return 0;long long r=(long long)__builtin_sqrtl((long double)x);while(r*r>x)r--;while((r+1)*(r+1)<=x)r++;return r*r==x;}

long long f(long long a,long long b){ if(mode==0) return a*a+b*b; if(mode==1) return a*a+a*b+b*b; return a+b;}
int edge(long long a,long long b){ if(mode==3) return issq(a*b+1); if(mode==4) return issq(a*b-1); if(mode==5) return issq(a*b+4); return isp(f(a,b)); }
#define A(i,j) adj[(i)*(n+1)+(j)]
int freedeg(int v){int c=0;for(int k=0;k<nd[v];k++) if(!used[nb[v][k]]) c++; return c;}
int rec(int k){
  if(++steps>maxsteps) return 0;
  if(k==n) return A(path[n-1],1);
  int last=path[k-1]; int cand[MX],cd[MX],m=0;
  for(int t=0;t<nd[last];t++){int v=nb[last][t]; if(!used[v]){cand[m]=v; cd[m]=freedeg(v)*16+(rand()&15); m++;}}
  // sort by cd
  for(int i=1;i<m;i++){int x=cand[i],y=cd[i],j=i-1;while(j>=0&&cd[j]>y){cand[j+1]=cand[j];cd[j+1]=cd[j];j--;}cand[j+1]=x;cd[j+1]=y;}
  for(int i=0;i<m;i++){int v=cand[i]; used[v]=1; path[k]=v; if(rec(k+1)) return 1; used[v]=0; if(steps>maxsteps) return 0;}
  return 0;
}
int main(int c,char**a){ mode=atoi(a[1]); int lo=atoi(a[2]), hi=atoi(a[3]), st=atoi(a[4]);
 for(n=lo;n<=hi;n+=st){ adj=calloc((n+1)*(n+1),1);
  for(int i=1;i<=n;i++){nd[i]=0;nb[i]=malloc(sizeof(int)*(n+1));}
  for(int i=1;i<=n;i++)for(int j=i+1;j<=n;j++) if(edge(i,j)){A(i,j)=A(j,i)=1; nb[i][nd[i]++]=j; nb[j][nd[j]++]=i;}
  int ok=0,tries;
  for(tries=0;tries<200&&!ok;tries++){ srand(tries*7919+n); memset(used,0,sizeof used); used[1]=1; path[0]=1; steps=0; maxsteps=200000; ok=rec(1);}
  printf("%d %s tries=%d\n",n, ok?"OK":"notfound", tries); fflush(stdout);
  for(int i=1;i<=n;i++) free(nb[i]); free(adj);
 }
}
