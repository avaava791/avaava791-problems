#include <stdio.h>
#include <stdlib.h>
int n,p[40],used[40]; long long cnt;
void rec(int k){ if(k==n){cnt++;return;}
 for(int v=0;v<n;v++) if(!used[v]){ int ok=1;
   for(int d=1;2*d<=k;d++){int a=p[k-2*d],b=p[k-d]; if(a+v==2*b){ok=0;break;}}
   if(ok){used[v]=1;p[k]=v;rec(k+1);used[v]=0;} } }
int main(int c,char**v){for(n=1;n<=atoi(v[1]);n++){cnt=0;rec(0);printf("%lld,",cnt);fflush(stdout);}}
