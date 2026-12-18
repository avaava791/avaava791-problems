#include <stdio.h>
#include <stdlib.h>
int D,n,k,N,cur[40],used[200],found=0; long nodes=0;
int dist(int a,int b){int dx=a/n-b/n,dy=a%n-b%n;return (abs(dx)+abs(dy)+abs(dx+dy))/2;}
void rec(int d,int start){
  if(found)return; nodes++;
  if(d==k){found=1;printf("n=%d k=%d FOUND:",n,k);for(int i=0;i<k;i++)printf(" (%d,%d)",cur[i]/n,cur[i]%n);printf("\n");return;}
  for(int p=start;p<N;p++){
    int ok=1,i;
    for(i=0;i<d;i++){int t=dist(cur[i],p); if(t>D||used[t]){ok=0;break;} used[t]=1;}
    if(ok){cur[d]=p;rec(d+1,p+1);}
    for(int j=0;j<i;j++)used[dist(cur[j],p)]=0;
    if(found)return;
  }
}
int main(int c,char**v){n=atoi(v[1]);k=atoi(v[2]);N=n*n;D=atoi(v[3]);
 // WLOG some point on row 0 and some point on column 0 (translate); first point in row 0
 for(int p0=0;p0<n && !found;p0++){cur[0]=p0; rec(1,p0+1);} // first point lexicographically smallest is in row 0
 if(!found)printf("n=%d k=%d NONE nodes=%ld\n",n,k,nodes);}
