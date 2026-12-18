// max k: points in [n]^2, no three collinear, all triangle (doubled) areas distinct
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
int n,N,best=0,P[1024][2],cur[32],k=0; char *used; int bestset[32]; clock_t t0; double tl;
int area2(int a,int b,int c){int v=(P[b][0]-P[a][0])*(P[c][1]-P[a][1])-(P[b][1]-P[a][1])*(P[c][0]-P[a][0]);return v<0?-v:v;}
int timeout=0;
void rec(int start){
  if(k>best){best=k;memcpy(bestset,cur,sizeof(int)*k);}
  if((double)(clock()-t0)/CLOCKS_PER_SEC>tl){timeout=1;return;}
  for(int p=start;p<N;p++){
    if(k+ (N-p) <= best) return;
    // check new triangles
    int ok=1,added[600],na=0;
    for(int i=0;i<k&&ok;i++)for(int j=i+1;j<k;j++){int a=area2(cur[i],cur[j],p); if(a==0||used[a]){ok=0;break;} used[a]=1;added[na++]=a;
      // also check duplicates within added handled by used
    }
    if(ok){cur[k++]=p;rec(p+1);k--;}
    for(int t=0;t<na;t++)used[added[t]]=0;
    if(timeout)return;
  }
}
int main(int c,char**v){n=atoi(v[1]);tl=atof(v[2]);N=n*n;for(int i=0;i<N;i++){P[i][0]=i/n;P[i][1]=i%n;}
 used=calloc(2*n*n+5,1);t0=clock();
 // symmetry: first point in lower-left quadrant
 rec(0);
 printf("darea n=%d best=%d %s time=%.1f pts:",n,best,timeout?"LB":"exact",(double)(clock()-t0)/CLOCKS_PER_SEC);
 for(int i=0;i<best;i++)printf(" (%d,%d)",P[bestset[i]][0],P[bestset[i]][1]);printf("\n");}
