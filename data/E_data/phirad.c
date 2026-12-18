#include <stdio.h>
#include <stdlib.h>
#include <math.h>
static int *key;
int cmpidx(const void*x,const void*y){int a=*(int*)x,b=*(int*)y; if(key[a]!=key[b]) return key[a]<key[b]?-1:1; return a-b;}
int main(int argc,char**argv){ int M=atoi(argv[1]); int N=2*M; // centers up to M, need numbers up to 2M
 int *phi=malloc(sizeof(int)*(N+1)); for(int i=0;i<=N;i++) phi[i]=i;
 for(int p=2;p<=N;p++) if(phi[p]==p) for(int j=p;j<=N;j+=p) phi[j]-=phi[j]/p;
 key=phi; int *idx=malloc(sizeof(int)*N); for(int i=1;i<=N;i++) idx[i-1]=i; qsort(idx,N,sizeof(int),cmpidx);
 int *rad=malloc(sizeof(int)*(M+1)); for(int i=0;i<=M;i++) rad[i]=0x7fffffff;
 for(int i=0;i<N;){ int j=i; while(j<N && phi[idx[j]]==phi[idx[i]]) j++;
   for(int a=i;a<j;a++) for(int b=a+1;b<j;b++){ int x=idx[a],y=idx[b]; if(((x+y)&1)) continue; long c=((long)x+y)/2; if(c>M) continue; int r=(y-x)/2; if(r<rad[c]) rad[c]=r; }
   i=j; }
 int rec=0; int none=0;
 for(int n=2;n<=M;n++){ if(rad[n]==0x7fffffff){ none++; if(none<=60) printf("[none %d] ",n); continue;} if(rad[n]>rec){rec=rad[n]; printf("\nrecord n=%d d=%d  d/log^2 n=%.3f d/sqrt n=%.3f",n,rec,rec/pow(log(n),2),rec/sqrt(n));} }
 printf("\ncenters without pair (<=%d): %d\n",M,none);
}
