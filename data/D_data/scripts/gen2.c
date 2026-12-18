#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
int main(int argc,char**argv){ int N=atoi(argv[1]); char*kind=argv[2];
 char*in=calloc(N+1,1);
 if(!strcmp(kind,"pow")){ for(long b=2;b*b<=N;b++) for(long q=b*b;q<=N;q*=b) in[q]=1; }
 if(!strcmp(kind,"three")){ for(int m=1;m<=N;m++){int t=m; while(t%4==0)t/=4; if(t%8!=7) in[m]=1;} }
 if(!strcmp(kind,"twocube")){ for(long a=0;a*a*a<=N;a++) for(long b=a;a*a*a+b*b*b<=N;b++) if(a+b>0) in[a*a*a+b*b*b]=1; }
 int *S=malloc(sizeof(int)*(N+1)); int ns=0; for(int m=1;m<=N;m++) if(in[m]) S[ns++]=m;
 unsigned short *g=malloc(2*(N+1)); int maxg=0; static char seen[4096]; int np=0;
 for(int n=0;n<=N;n++){ memset(seen,0,maxg+2); for(int i=0;i<ns&&S[i]<=n;i++) seen[g[n-S[i]]]=1; int m=0; while(seen[m])m++; g[n]=m; if(m>maxg){maxg=m; if(argc>3)fprintf(stderr,"first g=%d at %d\n",m,n);} if(m==0){np++; if(np<=60) printf("%d ",n);} }
 printf("\nN=%d maxg %d P=%d\n",N,maxg,np);
 if(argc>4){ for(int n=0;n<=atoi(argv[4]);n++) printf("%d,",g[n]); printf("\n");}
}
