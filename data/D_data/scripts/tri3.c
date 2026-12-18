#include <stdio.h>
#include <stdlib.h>
// permutations of 1..n with every 3 consecutive (cyclic if C) summing to prime; also 2-consecutive sums prime if mode 2
int n, P[400]; int isp[400]; int used[64]; int cyc, both; long cnt; long lim;
int rec(int k){
  if(++cnt>lim) return -1;
  if(k==n){ if(!cyc) return 1; // check wrap
     if(!isp[P[n-2]+P[n-1]+P[0]] || !isp[P[n-1]+P[0]+P[1]]) return 0; if(both && !isp[P[n-1]+P[0]]) return 0; return 1;}
  for(int v=1;v<=n;v++) if(!used[v]){
    if(k>=2 && !isp[P[k-2]+P[k-1]+v]) continue;
    if(both && k>=1 && !isp[P[k-1]+v]) continue;
    used[v]=1; P[k]=v; int r=rec(k+1); used[v]=0; if(r) return r; }
  return 0;}
int main(int c,char**v){ cyc=atoi(v[1]); both=atoi(v[2]); int N=atoi(v[3]); lim=atol(v[4]);
 for(int i=0;i<400;i++){isp[i]=i>1; for(int d=2;d*d<=i;d++) if(i%d==0){isp[i]=0;break;}}
 for(n=3;n<=N;n++){ cnt=0; for(int i=0;i<64;i++)used[i]=0; int r=rec(0); printf("%d:%s ",n, r==1?"Y":(r==0?"N":"?")); fflush(stdout);} printf("\n"); }
