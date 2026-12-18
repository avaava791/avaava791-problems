// which n are a+b with a<b, phi(a)=phi(b)? Also sigma version.
#include <stdio.h>
#include <stdlib.h>
int gcdi(int a,int b){while(b){int t=a%b;a=b;b=t;}return a;}
int cmpidx(const void*x,const void*y);
static int *key;
int cmpidx(const void*x,const void*y){int a=*(int*)x,b=*(int*)y; if(key[a]!=key[b]) return key[a]<key[b]?-1:1; return a-b;}
int main(int argc,char**argv){ int N=atoi(argv[1]); int mode=atoi(argv[2]);
 int *phi=malloc(sizeof(int)*(N+1)); for(int i=0;i<=N;i++) phi[i]=i;
 if(mode!=1){ for(int p=2;p<=N;p++) if(phi[p]==p) for(int j=p;j<=N;j+=p) phi[j]-=phi[j]/p; }
 else { long *s=calloc(N+1,sizeof(long)); for(int d=1;d<=N;d++) for(int j=d;j<=N;j+=d) s[j]+=d; for(int i=0;i<=N;i++) phi[i]=(int)(s[i]>2000000000?2000000000:s[i]); }
 key=phi; int *idx=malloc(sizeof(int)*N); for(int i=1;i<=N;i++) idx[i-1]=i; qsort(idx,N,sizeof(int),cmpidx);
 unsigned char *hit=calloc(N+1,1); long pairs=0;
 for(int i=0;i<N;){ int j=i; while(j<N && phi[idx[j]]==phi[idx[i]]) j++;
   for(int a=i;a<j;a++) for(int b=a+1;b<j;b++){ long s=(long)idx[a]+idx[b]; if(s>N) break; if(mode==2 && gcdi(idx[a],idx[b])!=1) continue; if(mode==3 && ((idx[a]&1)==0 || (idx[b]&1)==0)) continue; hit[s]=1;pairs++; }
   i=j; }
 int cnt=0,last=0; printf("non-representable n<=%d: ",N);
 for(int n=3;n<=N;n++) if(!hit[n]){ cnt++; last=n; if(cnt<=150) printf("%d ",n);} 
 printf("\ncount=%d last=%d pairs=%ld\n",cnt,last,pairs);
}
