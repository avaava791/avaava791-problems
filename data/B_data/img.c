#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#define L 30000002
int main(){ uint32_t *gp=calloc(L+2,4); for(uint64_t p=2;p<=L;p++) if(!gp[p]) for(uint64_t m=p;m<=L;m+=p) gp[m]=p; gp[1]=1;
 int M=200000; char *hit=calloc(M+1,1); uint32_t *first=calloc(M+1,4); char *hit3=calloc(M+1,1);
 for(uint64_t n=3;n<L;n++){ uint64_t v=gp[n-1]+gp[n+1]; if(v<=M&&!hit[v]){hit[v]=1;first[v]=n;} uint64_t w=v+gp[n]; if(w<=M) hit3[w]=1; }
 int c=0; printf("even m<=%d not of form gpf(n-1)+gpf(n+1), n<3e7:",M); for(int m=4;m<=M;m+=2) if(!hit[m]){c++; if(c<60)printf(" %d",m);} printf("  [count %d]\n",c);
 c=0; printf("odd m hit:"); for(int m=3;m<=M;m+=2) if(hit[m]){c++; if(c<40)printf(" %d",m);} printf(" [count %d]\n",c);
 uint32_t mx=0; int am=0; for(int m=4;m<=M;m+=2) if(hit[m]&&first[m]>mx){mx=first[m];am=m;} printf("max least n: m=%d n=%u\n",am,mx);
 c=0; printf("m<=%d not of form gpf(n-1)+gpf(n)+gpf(n+1):",M); for(int m=5;m<=M;m++) if(!hit3[m]){c++; if(c<80)printf(" %d",m);} printf(" [count %d]\n",c);
}
