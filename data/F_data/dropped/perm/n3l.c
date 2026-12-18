#include <stdio.h>
#include <stdlib.h>
int n,p[32],used[32]; long long cnt;
void rec(int k){ if(k==n){cnt++;return;}
 for(int v=0;v<n;v++) if(!used[v]){ int ok=1;
   for(int a=0;a<k&&ok;a++)for(int b=a+1;b<k;b++){ // collinear (a,p[a]),(b,p[b]),(k,v)
     if((long)(b-a)*(v-p[a]) == (long)(k-a)*(p[b]-p[a])){ok=0;break;}}
   if(ok){used[v]=1;p[k]=v;rec(k+1);used[v]=0;} } }
int main(int c,char**v){for(n=1;n<=atoi(v[1]);n++){cnt=0;rec(0);printf("%d %lld\n",n,cnt);fflush(stdout);}}
