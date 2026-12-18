#include <stdio.h>
#include <stdlib.h>
int main(int c,char**v){ int N=atoi(v[1]); char*semi=calloc(N+1,1); int*om=calloc(N+1,sizeof(int)); 
 for(int i=2;i<=N;i++) if(om[i]==0){ for(long q=i;q<=N;q*=i) for(long m=q;m<=N;m+=q) om[m]++; }
 for(int i=0;i<=N;i++) semi[i]=(om[i]==2);
 int*P=malloc(sizeof(int)*N); int np=0; P[np++]=0;
 for(int n=1;n<=N;n++){ int ok=1; for(int i=0;i<np;i++){ if(semi[n-P[i]]){ok=0;break;} } if(ok) P[np++]=n; }
 for(int i=0;i<np;i++) printf("%d\n",P[i]);
}
