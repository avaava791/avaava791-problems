// Hamilton cycle search. input: n, then for each vertex i (0..n-1): deg list. args: mode(0 exhaustive,1 heuristic) maxsteps tries
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define MX 5000
int n,*nb[MX],nd[MX],path[MX];char used[MX];long long steps,maxsteps;char *A;
int freedeg(int v){int c=0;for(int k=0;k<nd[v];k++)if(!used[nb[v][k]])c++;return c;}
int rnd;
int rec(int k){ if(maxsteps>0&&++steps>maxsteps)return 0;
 if(k==n) return A[(long)path[n-1]*n+path[0]];
 int last=path[k-1],cand[MX],cd[MX],m=0;
 // prune: any unused vertex with <1 free... (simple check on neighbours of last)
 for(int t=0;t<nd[last];t++){int v=nb[last][t];if(!used[v]){cand[m]=v;cd[m]=freedeg(v)*64+(rnd?(rand()&63):0);m++;}}
 for(int i=1;i<m;i++){int x=cand[i],y=cd[i],j=i-1;while(j>=0&&cd[j]>y){cand[j+1]=cand[j];cd[j+1]=cd[j];j--;}cand[j+1]=x;cd[j+1]=y;}
 for(int i=0;i<m;i++){int v=cand[i];
   // dead-end check: an unused neighbour of last (other than v) with zero free deg after taking v and not adjacent to start -> fail
   used[v]=1;path[k]=v; int bad=0;
   if(k+1<n){ for(int t=0;t<nd[last];t++){} 
     for(int t=0;t<nd[v];t++){int w=nb[v][t]; if(!used[w]){int f=freedeg(w)+(A[(long)w*n+path[0]]?1:0); if(f<1){bad=1;break;}}}}
   if(!bad&&rec(k+1))return 1; used[v]=0; if(maxsteps>0&&steps>maxsteps)return 0;}
 return 0;}
int main(int c,char**a){int mode=atoi(a[1]);maxsteps=atoll(a[2]);int tries=atoi(a[3]);
 if(scanf("%d",&n)!=1)return 1; A=calloc((long)n*n,1);
 for(int i=0;i<n;i++){scanf("%d",&nd[i]);nb[i]=malloc(sizeof(int)*(nd[i]+1));for(int k=0;k<nd[i];k++){scanf("%d",&nb[i][k]);A[(long)i*n+nb[i][k]]=1;}}
 int start=0; for(int i=0;i<n;i++) if(nd[i]<nd[start]) start=i;
 int ok=0,t; rnd=(mode==1);
 for(t=0;t<(mode?tries:1)&&!ok;t++){srand(t*7919+1);memset(used,0,n);used[start]=1;path[0]=start;steps=0;ok=rec(1);}
 if(ok){printf("FOUND");for(int i=0;i<n;i++)printf(" %d",path[i]);printf("\n");}
 else printf(mode==0&&(maxsteps<=0||steps<=maxsteps)?"NONE\n":"NOTFOUND\n");
}
