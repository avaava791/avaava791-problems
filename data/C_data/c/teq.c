#include <stdio.h>
#include <stdlib.h>
int n; int td(int dx,int dy){dx=((dx%n)+n)%n;dy=((dy%n)+n)%n;if(n-dx<dx)dx=n-dx;if(n-dy<dy)dy=n-dy;return dx*dx+dy*dy;}
int main(int c,char**v){int lo=atoi(v[1]),hi=atoi(v[2]);
 for(n=lo;n<=hi;n++){int found=0;
  for(int a=0;a<n&&!found;a++)for(int b=0;b<n&&!found;b++){if(!a&&!b)continue;int d=td(a,b);
   for(int x=0;x<n&&!found;x++)for(int y=0;y<n;y++){if((!x&&!y)||(x==a&&y==b))continue;
     if(td(x,y)==d&&td(x-a,y-b)==d&&(((long)a*y-(long)b*x)%n+n)%n!=0){printf("%d YES (0,0)(%d,%d)(%d,%d) d2=%d\n",n,a,b,x,y,d);found=1;break;}}}
  if(!found)printf("%d NO\n",n);}
}
