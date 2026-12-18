#include <stdio.h>
#include <stdlib.h>
#include <string.h>
// Wythoff-type: subtract square from one heap, or same square from both. P-positions.
int main(int c,char**v){int N=atoi(v[1]); char *P=calloc((size_t)(N+1)*(N+1),1);
 int sq[200];int ns=0;for(int k=1;k*k<=N;k++)sq[ns++]=k*k;
 for(int a=0;a<=N;a++)for(int b=0;b<=a;b++){int win=0;
   for(int i=0;i<ns&&!win;i++){int s=sq[i];
     if(a>=s){int x=a-s,y=b; if(x<y){int t=x;x=y;y=t;} if(P[(size_t)x*(N+1)+y])win=1;}
     if(!win&&b>=s){int x=a,y=b-s; if(P[(size_t)x*(N+1)+y])win=1;}
     if(!win&&b>=s){int x=a-s,y=b-s; if(P[(size_t)x*(N+1)+y])win=1;}}
   if(!win){P[(size_t)a*(N+1)+b]=1;}}
 // print P positions with b<=a
 for(int a=0;a<=N;a++)for(int b=0;b<=a;b++)if(P[(size_t)a*(N+1)+b])printf("%d %d\n",a,b);}
